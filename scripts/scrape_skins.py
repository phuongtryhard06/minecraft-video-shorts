#!/usr/bin/env python3
"""
scripts/scrape_skins.py
Minecraft Skin Scraper and Validator for Minecraft Video Director.
Fetches authentic skins from the official Mojang API & CDN:
  - api.mojang.com (username -> UUID)
  - sessionserver.mojang.com (UUID -> base64 texture payload)
  - textures.minecraft.net (PNG texture download)
Verifies downloaded textures are authentic 64x64 PNG files with SHA-256 verification.
"""

import argparse
import base64
import hashlib
import json
import logging
import os
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path
from typing import Dict, Optional, Tuple, Union

try:
    from PIL import Image
    HAS_PIL = True
except ImportError:
    HAS_PIL = False

logging.basicConfig(level=logging.INFO, format="[%(asctime)s] [%(levelname)s] %(message)s")
logger = logging.getLogger("scrape_skins")

USER_AGENT = "MinecraftVideoDirector/2.0 (AssetScraper; +https://github.com/minecraft-video-director)"
DEFAULT_OUTPUT_DIR = Path("assets/minecraft/skins")

# Target skin definitions with canonical creators and fallback UUIDs
TARGET_SKINS = {
    "steve": {
        "name": "Steve",
        "username": "Steve",
        "uuid": "8667ba71b85a4004af54457a9734eed7",
        "filename": "steve.png",
        "role": "canonical_hero",
        "description": "Canonical Overworld protagonist (Steve, classic model)"
    },
    "alex": {
        "name": "Alex",
        "username": "Alex",
        "uuid": "ec561538f3fd461daff5086b22154bce",
        "filename": "alex.png",
        "role": "canonical_heroine",
        "description": "Canonical Overworld heroine (Alex, slim model)"
    },
    "aphmau": {
        "name": "Aphmau",
        "username": "Aphmau",
        "uuid": "c82906afbdcf436c80c6216e5228763b",
        "filename": "aphmau.png",
        "role": "creator_target",
        "description": "Aphmau official creator skin (Style M2 benchmark)"
    },
    "maizen_jj": {
        "name": "Maizen JJ",
        "username": "JJ_Maizen",
        "uuid": "d428e877f01d42758260f51743afa25e",
        "fallback_usernames": ["MaizenJJ", "BabyJJ", "Maizen"],
        "filename": "maizen_jj.png",
        "role": "creator_target",
        "description": "Maizen Baby JJ character skin (Style M2 benchmark)"
    },
    "batworld_cyber": {
        "name": "Batman4014 Cyber",
        "username": "Batman4014",
        "uuid": "711018b6a12a472ba3711a7e99dc2c2f",
        "fallback_usernames": ["Batworld"],
        "filename": "batworld_cyber.png",
        "role": "creator_target",
        "description": "Batman4014 / Batworld creator skin (Style M3 benchmark)"
    },
    "dantdm": {
        "name": "DanTDM",
        "username": "DanTDM",
        "uuid": "77cc85ae388a46eca5359e2ffef71b29",
        "filename": "dantdm.png",
        "role": "creator_bonus",
        "description": "DanTDM classic Minecraft YouTuber skin"
    },
    "dream": {
        "name": "Dream",
        "username": "Dream",
        "uuid": "ec70bcaf702f4bb8b48d276fa52a780c",
        "filename": "dream.png",
        "role": "creator_bonus",
        "description": "Dream official speedrunner creator skin"
    },
    "technoblade": {
        "name": "Technoblade",
        "username": "Technoblade",
        "uuid": "b876ec32e396476ba1158438d83c67d4",
        "filename": "technoblade.png",
        "role": "creator_bonus",
        "description": "Technoblade crown pig royal skin"
    }
}


def http_get_json(url: str, max_retries: int = 3, retry_delay: float = 2.0) -> Optional[dict]:
    """Execute HTTP GET request returning parsed JSON with retry on rate limits."""
    headers = {"User-Agent": USER_AGENT, "Accept": "application/json"}
    req = urllib.request.Request(url, headers=headers)
    
    for attempt in range(1, max_retries + 1):
        try:
            with urllib.request.urlopen(req, timeout=15) as resp:
                content = resp.read().decode("utf-8")
                return json.loads(content)
        except urllib.error.HTTPError as e:
            if e.code == 429:
                wait_time = retry_delay * (2 ** (attempt - 1))
                logger.warning(f"Rate limited (429) fetching {url}. Backing off {wait_time:.1f}s (attempt {attempt}/{max_retries})")
                time.sleep(wait_time)
            elif e.code == 404:
                logger.warning(f"Resource not found (404) at {url}")
                return None
            else:
                logger.error(f"HTTP Error {e.code} fetching {url}: {e.reason}")
                if attempt == max_retries:
                    raise
                time.sleep(retry_delay)
        except Exception as e:
            logger.warning(f"Network error fetching {url}: {e} (attempt {attempt}/{max_retries})")
            if attempt == max_retries:
                raise
            time.sleep(retry_delay)
    return None


def resolve_mojang_uuid(username: str) -> Optional[str]:
    """Resolve a Minecraft username to its clean 32-character hex UUID via Mojang API."""
    url = f"https://api.mojang.com/users/profiles/minecraft/{username}"
    data = http_get_json(url)
    if data and "id" in data:
        return data["id"]
    return None


def get_skin_texture_info(uuid: str) -> Optional[Dict[str, str]]:
    """Fetch skin texture URL and metadata from Mojang Session Server."""
    url = f"https://sessionserver.mojang.com/session/minecraft/profile/{uuid}"
    data = http_get_json(url)
    if not data or "properties" not in data:
        return None
    
    for prop in data["properties"]:
        if prop.get("name") == "textures":
            try:
                decoded_json = base64.b64decode(prop["value"]).decode("utf-8")
                tex_data = json.loads(decoded_json)
                skin_info = tex_data.get("textures", {}).get("SKIN", {})
                return {
                    "skin_url": skin_info.get("url"),
                    "model": skin_info.get("metadata", {}).get("model", "classic"),
                    "profile_name": tex_data.get("profileName", ""),
                    "profile_id": tex_data.get("profileId", uuid)
                }
            except Exception as e:
                logger.error(f"Failed to parse base64 texture payload for UUID {uuid}: {e}")
                return None
    return None


def verify_skin_texture(file_path: Union[str, Path]) -> Tuple[bool, str, dict]:
    """
    Verify downloaded skin file is an authentic Minecraft skin texture.
    Checks:
      - Valid PNG format header
      - Dimensions are exactly 64x64 (or classic 64x32)
      - Minimum file size > 500 bytes (real texture, not 1x1 dummy)
    """
    path = Path(file_path)
    if not path.is_file():
        return False, f"File does not exist: {path}", {}
    
    size_bytes = path.stat().st_size
    if size_bytes < 500:
        return False, f"Suspiciously small skin file size: {size_bytes} bytes", {"size_bytes": size_bytes}
    
    with open(path, "rb") as f:
        header = f.read(8)
    if header != b"\x89PNG\r\n\x1a\n":
        return False, "Invalid PNG magic signature", {"size_bytes": size_bytes}
    
    # Check dimensions via PIL or PNG IHDR chunk
    width, height = 0, 0
    if HAS_PIL:
        try:
            with Image.open(path) as img:
                width, height = img.size
                img_format = img.format
                img_mode = img.mode
            if img_format != "PNG":
                return False, f"Invalid image format: {img_format}", {"format": img_format}
        except Exception as e:
            return False, f"Failed to parse PNG with PIL: {e}", {}
    else:
        # Fallback raw PNG IHDR chunk parser
        with open(path, "rb") as f:
            f.seek(16)
            width = int.from_bytes(f.read(4), "big")
            height = int.from_bytes(f.read(4), "big")
        img_mode = "RGBA"
    
    if (width, height) not in [(64, 64), (64, 32)]:
        return False, f"Invalid skin dimensions: {width}x{height} (expected 64x64 or 64x32)", {
            "width": width, "height": height, "size_bytes": size_bytes
        }
    
    with open(path, "rb") as f:
        sha256 = hashlib.sha256(f.read()).hexdigest()
    
    return True, "Valid authentic Minecraft skin texture", {
        "width": width,
        "height": height,
        "size_bytes": size_bytes,
        "sha256": sha256
    }


def download_skin(target_key: str, output_dir: Optional[Path] = None, force: bool = False) -> Optional[Path]:
    """Download a single target skin by key into output_dir."""
    output_dir = Path(output_dir or DEFAULT_OUTPUT_DIR)
    output_dir.mkdir(parents=True, exist_ok=True)
    
    config = TARGET_SKINS.get(target_key)
    if not config:
        logger.error(f"Unknown skin target: '{target_key}'. Available: {list(TARGET_SKINS.keys())}")
        return None
    
    dest_path = output_dir / config["filename"]
    if dest_path.is_file() and not force:
        valid, msg, meta = verify_skin_texture(dest_path)
        if valid and meta.get("width") == 64:
            logger.info(f"Skin '{target_key}' already exists and is verified ({meta.get('width')}x{meta.get('height')}). Skipping download.")
            return dest_path
    
    logger.info(f"Resolving UUID and skin URL for '{config['name']}' (user: {config['username']})...")
    
    uuid = config.get("uuid")
    texture_info = None
    
    # Try preferred username/UUID
    if uuid:
        texture_info = get_skin_texture_info(uuid)
    
    if not texture_info:
        resolved_uuid = resolve_mojang_uuid(config["username"])
        if resolved_uuid:
            uuid = resolved_uuid
            texture_info = get_skin_texture_info(uuid)
    
    # Fallback usernames if any
    if not texture_info and "fallback_usernames" in config:
        for alt in config["fallback_usernames"]:
            logger.info(f"Trying alternative username '{alt}' for '{target_key}'...")
            alt_uuid = resolve_mojang_uuid(alt)
            if alt_uuid:
                texture_info = get_skin_texture_info(alt_uuid)
                if texture_info:
                    uuid = alt_uuid
                    break
    
    if not texture_info or not texture_info.get("skin_url"):
        logger.error(f"Could not retrieve skin texture URL for target '{target_key}'.")
        return None
    
    skin_url = texture_info["skin_url"]
    logger.info(f"Downloading texture for '{target_key}' from {skin_url}...")
    
    req = urllib.request.Request(skin_url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=15) as resp:
        skin_bytes = resp.read()
    
    with open(dest_path, "wb") as f:
        f.write(skin_bytes)
    
    valid, msg, meta = verify_skin_texture(dest_path)
    if not valid:
        logger.error(f"Downloaded skin verification failed for '{dest_path}': {msg}")
        return None
    
    logger.info(f"Successfully scraped & verified skin '{target_key}' -> {dest_path} ({meta['width']}x{meta['height']}, {meta['size_bytes']} bytes, SHA256: {meta['sha256'][:12]}...)")
    return dest_path


def scrape_all_target_skins(output_dir: Optional[Path] = None, force: bool = False) -> Dict[str, dict]:
    """Scrape and verify all defined target skins, emitting a manifest."""
    output_dir = Path(output_dir or DEFAULT_OUTPUT_DIR)
    output_dir.mkdir(parents=True, exist_ok=True)
    manifest = {}
    
    for key, config in TARGET_SKINS.items():
        try:
            path = download_skin(key, output_dir=output_dir, force=force)
            if path and path.is_file():
                valid, msg, meta = verify_skin_texture(path)
                manifest[key] = {
                    "character_name": config["name"],
                    "role": config["role"],
                    "filename": config["filename"],
                    "filepath": str(path.as_posix()),
                    "verified": valid,
                    "dimensions": [meta.get("width"), meta.get("height")],
                    "size_bytes": meta.get("size_bytes"),
                    "sha256": meta.get("sha256"),
                    "status": "PASS" if valid else "FAIL"
                }
            else:
                manifest[key] = {
                    "character_name": config["name"],
                    "role": config["role"],
                    "filename": config["filename"],
                    "verified": False,
                    "status": "FAILED_DOWNLOAD"
                }
        except Exception as e:
            logger.error(f"Error scraping skin '{key}': {e}")
            manifest[key] = {
                "character_name": config["name"],
                "role": config["role"],
                "filename": config["filename"],
                "verified": False,
                "error": str(e),
                "status": "ERROR"
            }
        # Politeness throttle between Mojang queries
        time.sleep(0.5)
    
    manifest_path = output_dir / "skins_manifest.json"
    with open(manifest_path, "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2)
    logger.info(f"Skins manifest saved to {manifest_path}")
    return manifest


def main():
    parser = argparse.ArgumentParser(description="Scrape and verify Minecraft skins from Mojang API.")
    parser.add_argument("--targets", nargs="*", default=list(TARGET_SKINS.keys()), help="Target skin keys to download")
    parser.add_argument("--output-dir", default=str(DEFAULT_OUTPUT_DIR), help="Output directory for skins")
    parser.add_argument("--force", action="store_true", help="Force re-download even if files exist")
    parser.add_argument("--verify-only", action="store_true", help="Verify existing skins without downloading")
    args = parser.parse_args()
    
    out_dir = Path(args.output_dir)
    
    if args.verify_only:
        print(f"Verifying skins in {out_dir}...")
        all_passed = True
        for key in args.targets:
            cfg = TARGET_SKINS.get(key)
            if not cfg:
                continue
            path = out_dir / cfg["filename"]
            valid, msg, meta = verify_skin_texture(path)
            status = "PASS" if valid else "FAIL"
            print(f"[{status}] {cfg['name']} ({path}): {msg} (Meta: {meta})")
            if not valid:
                all_passed = False
        sys.exit(0 if all_passed else 1)
    
    results = {}
    for key in args.targets:
        if key in TARGET_SKINS:
            p = download_skin(key, output_dir=out_dir, force=args.force)
            if p:
                valid, msg, meta = verify_skin_texture(p)
                results[key] = meta
        time.sleep(0.5)
    
    manifest_path = out_dir / "skins_manifest.json"
    with open(manifest_path, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2)
    print(f"Scraped and verified {len(results)}/{len(args.targets)} skins.")


if __name__ == "__main__":
    main()
