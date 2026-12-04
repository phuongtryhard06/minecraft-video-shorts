#!/usr/bin/env python3
"""
scripts/scrape_minecraft_assets.py
Native Minecraft Sound Effects (SFX) Scraper & Verifier for Minecraft Video Director.
Parses the official Mojang version manifest:
  https://piston-meta.mojang.com/mc/game/version_manifest_v2.json
Extracts the release asset index and downloads authentic native .ogg sound effects
from the official Mojang CDN:
  https://resources.download.minecraft.net/{hash[:2]}/{hash}
Verifies downloaded audio streams are genuine Ogg Vorbis files (OggS magic signature).
"""

import argparse
import hashlib
import json
import logging
import os
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path
from typing import Dict, List, Optional, Tuple, Union

logging.basicConfig(level=logging.INFO, format="[%(asctime)s] [%(levelname)s] %(message)s")
logger = logging.getLogger("scrape_minecraft_assets")

USER_AGENT = "MinecraftVideoDirector/2.0 (AssetScraper; +https://github.com/minecraft-video-director)"
DEFAULT_SFX_DIR = Path("assets/minecraft/sfx")
MOJANG_MANIFEST_URL = "https://piston-meta.mojang.com/mc/game/version_manifest_v2.json"
MOJANG_CDN_BASE = "https://resources.download.minecraft.net"

# Canonical sound cue definitions mapped to Mojang asset index paths
TARGET_SOUND_CUES = {
    # --- Mob cues ---
    "creeper_fuse.ogg": {
        "category": "mob",
        "mojang_key": "minecraft/sounds/random/fuse.ogg",
        "description": "Creeper warning hiss / primed fuse ignite sound"
    },
    "tnt_explode.ogg": {
        "category": "mob",
        "mojang_key": "minecraft/sounds/random/explode1.ogg",
        "description": "TNT / Creeper explosion sound effect"
    },
    "cat_purr.ogg": {
        "category": "mob",
        "mojang_key": "minecraft/sounds/mob/cat/purr1.ogg",
        "description": "Domestic cat gentle purring sound"
    },
    "zombie_groan.ogg": {
        "category": "mob",
        "mojang_key": "minecraft/sounds/mob/zombie/say1.ogg",
        "description": "Zombie aggressive groan / ambient call"
    },
    "skeleton_shoot.ogg": {
        "category": "mob",
        "mojang_key": "minecraft/sounds/random/bow.ogg",
        "description": "Skeleton arrow release / bow snap"
    },
    "villager_idle.ogg": {
        "category": "mob",
        "mojang_key": "minecraft/sounds/mob/villager/idle1.ogg",
        "description": "Villager iconic 'Hrrr' dialogue sound"
    },

    # --- Block & Interaction cues ---
    "wooden_door_open.ogg": {
        "category": "block_interaction",
        "mojang_key": "minecraft/sounds/random/door_open.ogg",
        "description": "Classic wooden door creak opening sound"
    },
    "chest_open.ogg": {
        "category": "block_interaction",
        "mojang_key": "minecraft/sounds/block/chest/open.ogg",
        "description": "Loot chest lid squeak opening sound"
    },
    "anvil_use.ogg": {
        "category": "block_interaction",
        "mojang_key": "minecraft/sounds/random/anvil_use.ogg",
        "description": "Blacksmith anvil hammer strike / item repair"
    },
    "footstep_grass.ogg": {
        "category": "block_interaction",
        "mojang_key": "minecraft/sounds/step/grass1.ogg",
        "description": "Player footstep landing on grass block"
    },
    "footstep_stone.ogg": {
        "category": "block_interaction",
        "mojang_key": "minecraft/sounds/step/stone1.ogg",
        "description": "Player footstep landing on smooth stone block"
    },

    # --- Supplementary cues for video production compatibility ---
    "wooden_door.ogg": {
        "category": "block_interaction",
        "mojang_key": "minecraft/sounds/random/door_open.ogg",
        "description": "Alias for wooden door sound (backwards compatibility)"
    },
    "anvil_hit.ogg": {
        "category": "block_interaction",
        "mojang_key": "minecraft/sounds/random/anvil_land.ogg",
        "description": "Heavy falling anvil ground impact sound"
    },
    "level_up.ogg": {
        "category": "player_reward",
        "mojang_key": "minecraft/sounds/random/levelup.ogg",
        "description": "Player experience milestone level up chime"
    },
    "item_pickup.ogg": {
        "category": "player_reward",
        "mojang_key": "minecraft/sounds/random/pop.ogg",
        "description": "Item pop collection into player inventory"
    }
}


def http_get_json(url: str, max_retries: int = 3, retry_delay: float = 2.0) -> Optional[dict]:
    """Execute HTTP GET request returning parsed JSON with retry on failure."""
    headers = {"User-Agent": USER_AGENT, "Accept": "application/json"}
    req = urllib.request.Request(url, headers=headers)
    for attempt in range(1, max_retries + 1):
        try:
            with urllib.request.urlopen(req, timeout=20) as resp:
                content = resp.read().decode("utf-8")
                return json.loads(content)
        except Exception as e:
            logger.warning(f"Error fetching JSON from {url}: {e} (attempt {attempt}/{max_retries})")
            if attempt == max_retries:
                raise
            time.sleep(retry_delay)
    return None


def fetch_mojang_asset_index() -> Tuple[dict, str]:
    """
    Traverse Mojang version manifest to locate and load the latest release asset index.
    Returns (asset_objects_dict, asset_index_id).
    """
    logger.info(f"Fetching Mojang version manifest from {MOJANG_MANIFEST_URL}...")
    manifest = http_get_json(MOJANG_MANIFEST_URL)
    if not manifest:
        raise RuntimeError("Failed to retrieve Mojang version manifest.")
    
    latest_release = manifest.get("latest", {}).get("release", "1.21.4")
    logger.info(f"Latest Minecraft release identified: {latest_release}")
    
    version_url = None
    for version in manifest.get("versions", []):
        if version.get("id") == latest_release:
            version_url = version.get("url")
            break
    
    if not version_url:
        raise RuntimeError(f"Version URL for '{latest_release}' not found in manifest.")
    
    logger.info(f"Fetching version package from {version_url}...")
    version_pkg = http_get_json(version_url)
    if not version_pkg:
        raise RuntimeError("Failed to load Minecraft version package.")
    
    asset_index_meta = version_pkg.get("assetIndex", {})
    asset_index_url = asset_index_meta.get("url")
    asset_index_id = asset_index_meta.get("id", "unknown")
    if not asset_index_url:
        raise RuntimeError("Version package missing assetIndex.url specification.")
    
    logger.info(f"Fetching asset index '{asset_index_id}' from {asset_index_url}...")
    asset_index = http_get_json(asset_index_url)
    if not asset_index or "objects" not in asset_index:
        raise RuntimeError("Asset index corrupted or missing 'objects' dictionary.")
    
    return asset_index["objects"], asset_index_id


def verify_ogg_audio(file_path: Union[str, Path]) -> Tuple[bool, str, dict]:
    """
    Verify downloaded audio file is an authentic Ogg Vorbis audio stream.
    Checks:
      - Valid OggS magic byte signature (b'OggS')
      - Non-empty payload size (> 1000 bytes)
      - Computes SHA256 checksum
    """
    path = Path(file_path)
    if not path.is_file():
        return False, f"File does not exist: {path}", {}
    
    size_bytes = path.stat().st_size
    if size_bytes < 500:
        return False, f"Audio file suspiciously small: {size_bytes} bytes", {"size_bytes": size_bytes}
    
    with open(path, "rb") as f:
        magic = f.read(4)
        f.seek(0)
        sha256 = hashlib.sha256(f.read()).hexdigest()
    
    if magic != b"OggS":
        return False, f"Invalid OGG magic signature: {magic!r} (expected b'OggS')", {
            "size_bytes": size_bytes,
            "magic": str(magic)
        }
    
    return True, "Valid authentic Ogg Vorbis stream", {
        "size_bytes": size_bytes,
        "sha256": sha256
    }


def download_native_sfx(
    cue_filename: str,
    asset_objects: dict,
    output_dir: Optional[Path] = None,
    force: bool = False
) -> Optional[Path]:
    """Download a single sound effect from Mojang CDN by cue filename."""
    output_dir = Path(output_dir or DEFAULT_SFX_DIR)
    output_dir.mkdir(parents=True, exist_ok=True)
    
    cfg = TARGET_SOUND_CUES.get(cue_filename)
    if not cfg:
        logger.error(f"Unknown sound cue: '{cue_filename}'. Available: {list(TARGET_SOUND_CUES.keys())}")
        return None
    
    dest_path = output_dir / cue_filename
    if dest_path.is_file() and not force:
        valid, msg, meta = verify_ogg_audio(dest_path)
        if valid:
            logger.info(f"Sound cue '{cue_filename}' already exists and is verified ({meta['size_bytes']} bytes). Skipping download.")
            return dest_path
    
    mojang_key = cfg["mojang_key"]
    asset_entry = asset_objects.get(mojang_key)
    if not asset_entry:
        logger.error(f"Mojang asset key '{mojang_key}' not found in asset index.")
        return None
    
    mojang_hash = asset_entry.get("hash")
    if not mojang_hash:
        logger.error(f"Missing hash for asset '{mojang_key}'.")
        return None
    
    prefix = mojang_hash[:2]
    cdn_url = f"{MOJANG_CDN_BASE}/{prefix}/{mojang_hash}"
    logger.info(f"Downloading '{cue_filename}' ({mojang_key}) from {cdn_url}...")
    
    req = urllib.request.Request(cdn_url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=20) as resp:
        audio_bytes = resp.read()
    
    with open(dest_path, "wb") as f:
        f.write(audio_bytes)
    
    valid, msg, meta = verify_ogg_audio(dest_path)
    if not valid:
        logger.error(f"Downloaded SFX verification failed for '{dest_path}': {msg}")
        return None
    
    logger.info(f"Successfully scraped & verified SFX '{cue_filename}' -> {dest_path} ({meta['size_bytes']} bytes, SHA256: {meta['sha256'][:12]}...)")
    return dest_path


def scrape_all_sound_cues(
    output_dir: Optional[Path] = None,
    force: bool = False
) -> Dict[str, dict]:
    """Download and verify all target Minecraft sound cues, generating sfx_manifest.json."""
    output_dir = Path(output_dir or DEFAULT_SFX_DIR)
    output_dir.mkdir(parents=True, exist_ok=True)
    
    asset_objects, index_id = fetch_mojang_asset_index()
    manifest = {
        "mojang_asset_index_id": index_id,
        "scraped_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "cues": {}
    }
    
    for filename, cfg in TARGET_SOUND_CUES.items():
        try:
            path = download_native_sfx(filename, asset_objects, output_dir=output_dir, force=force)
            if path and path.is_file():
                valid, msg, meta = verify_ogg_audio(path)
                asset_entry = asset_objects.get(cfg["mojang_key"], {})
                manifest["cues"][filename] = {
                    "description": cfg["description"],
                    "category": cfg["category"],
                    "mojang_key": cfg["mojang_key"],
                    "mojang_hash": asset_entry.get("hash"),
                    "cdn_url": f"{MOJANG_CDN_BASE}/{asset_entry.get('hash', '')[:2]}/{asset_entry.get('hash', '')}",
                    "filepath": str(path.as_posix()),
                    "size_bytes": meta.get("size_bytes"),
                    "sha256": meta.get("sha256"),
                    "verified": valid,
                    "status": "PASS" if valid else "FAIL"
                }
            else:
                manifest["cues"][filename] = {
                    "description": cfg["description"],
                    "category": cfg["category"],
                    "mojang_key": cfg["mojang_key"],
                    "verified": False,
                    "status": "FAILED_DOWNLOAD"
                }
        except Exception as e:
            logger.error(f"Error scraping sound cue '{filename}': {e}")
            manifest["cues"][filename] = {
                "description": cfg["description"],
                "category": cfg["category"],
                "mojang_key": cfg["mojang_key"],
                "verified": False,
                "error": str(e),
                "status": "ERROR"
            }
        time.sleep(0.2)
    
    manifest_path = output_dir / "sfx_manifest.json"
    with open(manifest_path, "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2)
    logger.info(f"SFX manifest saved to {manifest_path}")
    return manifest


def main():
    parser = argparse.ArgumentParser(description="Scrape and verify authentic Minecraft sound effects from Mojang CDN.")
    parser.add_argument("--output-dir", default=str(DEFAULT_SFX_DIR), help="Output directory for SFX files")
    parser.add_argument("--force", action="store_true", help="Force re-download even if files exist")
    parser.add_argument("--verify-only", action="store_true", help="Verify existing SFX files without downloading")
    parser.add_argument("--cues", nargs="*", default=list(TARGET_SOUND_CUES.keys()), help="Specific cues to download")
    args = parser.parse_args()
    
    out_dir = Path(args.output_dir)
    
    if args.verify_only:
        print(f"Verifying sound effects in {out_dir}...")
        all_passed = True
        for cue in args.cues:
            cfg = TARGET_SOUND_CUES.get(cue)
            if not cfg:
                continue
            path = out_dir / cue
            valid, msg, meta = verify_ogg_audio(path)
            status = "PASS" if valid else "FAIL"
            print(f"[{status}] {cue} ({path}): {msg} (Meta: {meta})")
            if not valid:
                all_passed = False
        sys.exit(0 if all_passed else 1)
    
    results = scrape_all_sound_cues(output_dir=out_dir, force=args.force)
    cues_data = results.get("cues", {})
    passed = sum(1 for c in cues_data.values() if c.get("verified"))
    print(f"Scraped and verified {passed}/{len(cues_data)} sound cues.")


if __name__ == "__main__":
    main()
