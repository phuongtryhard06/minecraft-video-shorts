#!/usr/bin/env python3
"""
scripts/scrape_environments.py
Minecraft Environment & Texture Scraper for Minecraft Video Director.
Downloads authentic environment & block textures from official Mojang client JAR:
  - Clouds, sun, moon
  - Core biome block textures (grass, stone, oak, netherrack, sculk, obsidian, etc.)
Generates production-grade environment specification cards:
  - overworld_plains.json
  - village_square.json
  - nether_fortress.json
  - deep_dark_ancient_city.json
  - cyberpunk_voxel_city.json
Creates environments_manifest.json with integrity hashes.
"""

import argparse
import hashlib
import io
import json
import logging
import os
import sys
import time
import urllib.request
import zipfile
from pathlib import Path
from typing import Dict, List, Optional, Tuple

try:
    from PIL import Image
    HAS_PIL = True
except ImportError:
    HAS_PIL = False

logging.basicConfig(level=logging.INFO, format="[%(asctime)s] [%(levelname)s] %(message)s")
logger = logging.getLogger("scrape_environments")

USER_AGENT = "MinecraftVideoDirector/2.0 (AssetScraper; +https://github.com/minecraft-video-director)"
DEFAULT_ENV_DIR = Path("assets/minecraft/environments")
MOJANG_MANIFEST_URL = "https://piston-meta.mojang.com/mc/game/version_manifest_v2.json"

# List of key block and environmental textures to extract from client.jar
TEXTURE_MAPPINGS = {
    # Celestial & Atmosphere
    "assets/minecraft/textures/environment/celestial/sun.png": "textures/celestial/sun.png",
    "assets/minecraft/textures/environment/celestial/moon/full_moon.png": "textures/celestial/full_moon.png",
    "assets/minecraft/textures/environment/clouds.png": "textures/celestial/clouds.png",
    
    # Overworld Terrain & Flora
    "assets/minecraft/textures/block/grass_block_top.png": "textures/blocks/grass_block_top.png",
    "assets/minecraft/textures/block/grass_block_side.png": "textures/blocks/grass_block_side.png",
    "assets/minecraft/textures/block/dirt.png": "textures/blocks/dirt.png",
    "assets/minecraft/textures/block/stone.png": "textures/blocks/stone.png",
    "assets/minecraft/textures/block/cobblestone.png": "textures/blocks/cobblestone.png",
    "assets/minecraft/textures/block/oak_planks.png": "textures/blocks/oak_planks.png",
    "assets/minecraft/textures/block/oak_log.png": "textures/blocks/oak_log.png",
    "assets/minecraft/textures/block/oak_leaves.png": "textures/blocks/oak_leaves.png",
    "assets/minecraft/textures/block/sand.png": "textures/blocks/sand.png",
    
    # Liquid & Volatile
    "assets/minecraft/textures/block/water_still.png": "textures/blocks/water_still.png",
    "assets/minecraft/textures/block/lava_still.png": "textures/blocks/lava_still.png",
    "assets/minecraft/textures/block/tnt_side.png": "textures/blocks/tnt_side.png",
    "assets/minecraft/textures/block/tnt_top.png": "textures/blocks/tnt_top.png",
    
    # Nether Biome
    "assets/minecraft/textures/block/netherrack.png": "textures/blocks/netherrack.png",
    "assets/minecraft/textures/block/nether_bricks.png": "textures/blocks/nether_bricks.png",
    "assets/minecraft/textures/block/glowstone.png": "textures/blocks/glowstone.png",
    "assets/minecraft/textures/block/soul_sand.png": "textures/blocks/soul_sand.png",
    
    # Deep Dark & Cyberpunk Voxel Elements
    "assets/minecraft/textures/block/obsidian.png": "textures/blocks/obsidian.png",
    "assets/minecraft/textures/block/crying_obsidian.png": "textures/blocks/crying_obsidian.png",
    "assets/minecraft/textures/block/sculk.png": "textures/blocks/sculk.png",
    "assets/minecraft/textures/block/sculk_sensor_top.png": "textures/blocks/sculk_sensor_top.png",
    "assets/minecraft/textures/block/deepslate.png": "textures/blocks/deepslate.png",
    "assets/minecraft/textures/block/redstone_lamp_on.png": "textures/blocks/redstone_lamp_on.png",
    "assets/minecraft/textures/block/sea_lantern.png": "textures/blocks/sea_lantern.png"
}

# Rich Environment Profile Specifications
ENVIRONMENT_PROFILES = {
    "overworld_plains": {
        "id": "overworld_plains",
        "name": "Overworld Sunny Plains",
        "dimension": "overworld",
        "lighting": {
            "sky_color": "#78A7FF",
            "fog_color": "#C0D8FF",
            "ambient_light": 1.0,
            "sun_inclination_degrees": 55,
            "shadow_softness": 0.35
        },
        "atmosphere": {
            "weather": "clear",
            "cloud_height": 192,
            "fog_start": 32,
            "fog_end": 128
        },
        "palette_blocks": [
            "grass_block_top.png",
            "grass_block_side.png",
            "dirt.png",
            "oak_log.png",
            "oak_leaves.png",
            "oak_planks.png"
        ],
        "audio_stems": {
            "ambient_bgm": "assets/minecraft/bgm/overworld_ambient.mp3",
            "footsteps": "assets/minecraft/sfx/footstep_grass.ogg",
            "wind_cue": None
        },
        "recommended_camera": {
            "fov": 70,
            "tilt_degrees": -12,
            "cinematic_dof": True
        }
    },
    "village_square": {
        "id": "village_square",
        "name": "Plains Village Meeting Square",
        "dimension": "overworld",
        "lighting": {
            "sky_color": "#8AB4F8",
            "fog_color": "#D2E3FC",
            "ambient_light": 0.95,
            "sun_inclination_degrees": 45,
            "shadow_softness": 0.4
        },
        "atmosphere": {
            "weather": "clear",
            "cloud_height": 192,
            "fog_start": 24,
            "fog_end": 96
        },
        "palette_blocks": [
            "cobblestone.png",
            "oak_planks.png",
            "oak_log.png",
            "stone.png"
        ],
        "audio_stems": {
            "ambient_bgm": "assets/minecraft/bgm/comedy_pizzicato.mp3",
            "villager_cue": "assets/minecraft/sfx/villager_idle.ogg",
            "cat_cue": "assets/minecraft/sfx/cat_purr.ogg",
            "door_cue": "assets/minecraft/sfx/wooden_door_open.ogg"
        },
        "recommended_camera": {
            "fov": 65,
            "tilt_degrees": -5,
            "cinematic_dof": True
        }
    },
    "nether_fortress": {
        "id": "nether_fortress",
        "name": "Nether Crimson Fortress & Lava Bridges",
        "dimension": "the_nether",
        "lighting": {
            "sky_color": "#330808",
            "fog_color": "#681515",
            "ambient_light": 0.25,
            "lava_glow_intensity": 1.8,
            "shadow_softness": 0.6
        },
        "atmosphere": {
            "weather": "ash_particles",
            "cloud_height": None,
            "fog_start": 8,
            "fog_end": 48
        },
        "palette_blocks": [
            "nether_bricks.png",
            "netherrack.png",
            "lava_still.png",
            "glowstone.png",
            "soul_sand.png"
        ],
        "audio_stems": {
            "ambient_bgm": "assets/minecraft/bgm/cyberpunk_drive.mp3",
            "tension_cue": "assets/minecraft/sfx/creeper_fuse.ogg",
            "explosion_cue": "assets/minecraft/sfx/tnt_explode.ogg",
            "footsteps": "assets/minecraft/sfx/footstep_stone.ogg"
        },
        "recommended_camera": {
            "fov": 75,
            "tilt_degrees": 8,
            "cinematic_dof": False
        }
    },
    "deep_dark_ancient_city": {
        "id": "deep_dark_ancient_city",
        "name": "Deep Dark Ancient Voxel City",
        "dimension": "overworld_underground",
        "lighting": {
            "sky_color": "#02070D",
            "fog_color": "#05131E",
            "ambient_light": 0.08,
            "sculk_bioluminescence": "#00FFCC",
            "shadow_softness": 0.8
        },
        "atmosphere": {
            "weather": "sculk_spores",
            "cloud_height": None,
            "fog_start": 4,
            "fog_end": 36
        },
        "palette_blocks": [
            "sculk.png",
            "sculk_sensor_top.png",
            "deepslate.png",
            "crying_obsidian.png",
            "obsidian.png"
        ],
        "audio_stems": {
            "ambient_bgm": "assets/minecraft/bgm/cyberpunk_drive.mp3",
            "chest_cue": "assets/minecraft/sfx/chest_open.ogg",
            "skeleton_cue": "assets/minecraft/sfx/skeleton_shoot.ogg",
            "footsteps": "assets/minecraft/sfx/footstep_stone.ogg"
        },
        "recommended_camera": {
            "fov": 60,
            "tilt_degrees": 0,
            "cinematic_dof": True
        }
    },
    "cyberpunk_voxel_city": {
        "id": "cyberpunk_voxel_city",
        "name": "Neon Cyberpunk Voxel Metropolis",
        "dimension": "custom_sci_fi",
        "lighting": {
            "sky_color": "#080014",
            "fog_color": "#1C052E",
            "ambient_light": 0.3,
            "neon_magenta": "#FF007F",
            "neon_cyan": "#00F0FF",
            "wet_surface_reflectance": 0.85
        },
        "atmosphere": {
            "weather": "neon_rain",
            "cloud_height": 240,
            "fog_start": 16,
            "fog_end": 80
        },
        "palette_blocks": [
            "obsidian.png",
            "crying_obsidian.png",
            "redstone_lamp_on.png",
            "sea_lantern.png",
            "water_still.png"
        ],
        "audio_stems": {
            "ambient_bgm": "assets/minecraft/bgm/cyberpunk_drive.mp3",
            "anvil_cue": "assets/minecraft/sfx/anvil_use.ogg",
            "levelup_cue": "assets/minecraft/sfx/level_up.ogg",
            "pickup_cue": "assets/minecraft/sfx/item_pickup.ogg"
        },
        "recommended_camera": {
            "fov": 80,
            "tilt_degrees": 15,
            "cinematic_dof": True
        }
    }
}


def get_latest_client_jar_url() -> Tuple[str, str]:
    """Fetch latest release client JAR download URL and SHA-1 hash."""
    req = urllib.request.Request(MOJANG_MANIFEST_URL, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=15) as resp:
        manifest = json.loads(resp.read().decode("utf-8"))
    
    latest_release = manifest.get("latest", {}).get("release", "1.21.4")
    version_url = None
    for v in manifest.get("versions", []):
        if v.get("id") == latest_release:
            version_url = v.get("url")
            break
    
    if not version_url:
        raise RuntimeError(f"Version URL for {latest_release} not found.")
    
    req_v = urllib.request.Request(version_url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req_v, timeout=15) as resp_v:
        v_data = json.loads(resp_v.read().decode("utf-8"))
    
    client_dl = v_data["downloads"]["client"]
    return client_dl["url"], client_dl.get("sha1", "")


def extract_environment_textures(output_dir: Path) -> Dict[str, dict]:
    """Download client.jar in-memory and extract target environment/block textures."""
    client_url, expected_sha1 = get_latest_client_jar_url()
    logger.info(f"Downloading official Minecraft client JAR from {client_url}...")
    
    req = urllib.request.Request(client_url, headers={"User-Agent": USER_AGENT})
    t0 = time.time()
    with urllib.request.urlopen(req, timeout=60) as resp:
        jar_bytes = resp.read()
    t1 = time.time()
    logger.info(f"Downloaded client JAR ({len(jar_bytes)} bytes) in {t1 - t0:.2f}s.")
    
    actual_sha1 = hashlib.sha1(jar_bytes).hexdigest()
    if expected_sha1 and actual_sha1 != expected_sha1:
        logger.warning(f"SHA1 mismatch for client JAR: {actual_sha1} != {expected_sha1}")
    
    extracted_records = {}
    with zipfile.ZipFile(io.BytesIO(jar_bytes)) as zf:
        namelist_set = set(zf.namelist())
        for jar_path, rel_dest in TEXTURE_MAPPINGS.items():
            dest_file = output_dir / rel_dest
            dest_file.parent.mkdir(parents=True, exist_ok=True)
            
            if jar_path in namelist_set:
                tex_data = zf.read(jar_path)
                with open(dest_file, "wb") as f:
                    f.write(tex_data)
                
                sha256 = hashlib.sha256(tex_data).hexdigest()
                size_bytes = len(tex_data)
                width, height = (0, 0)
                if HAS_PIL:
                    try:
                        with Image.open(io.BytesIO(tex_data)) as im:
                            width, height = im.size
                    except Exception:
                        pass
                
                extracted_records[rel_dest] = {
                    "source_jar_path": jar_path,
                    "dest_path": str(dest_file.as_posix()),
                    "size_bytes": size_bytes,
                    "sha256": sha256,
                    "dimensions": [width, height],
                    "status": "EXTRACTED"
                }
                logger.info(f"Extracted texture '{rel_dest}' ({width}x{height}, {size_bytes} bytes)")
            else:
                logger.warning(f"Texture path '{jar_path}' not found inside client JAR.")
                extracted_records[rel_dest] = {
                    "source_jar_path": jar_path,
                    "status": "MISSING_IN_JAR"
                }
    
    return extracted_records


def generate_environment_cards(output_dir: Path) -> List[str]:
    """Write rich environment definition cards into output_dir."""
    card_files = []
    for env_id, profile in ENVIRONMENT_PROFILES.items():
        card_path = output_dir / f"{env_id}.json"
        with open(card_path, "w", encoding="utf-8") as f:
            json.dump(profile, f, indent=2)
        card_files.append(str(card_path.as_posix()))
        logger.info(f"Generated environment specification card: {card_path}")
    return card_files


def scrape_all_environments(output_dir: Optional[Path] = None) -> dict:
    """Orchestrate environment texture scraping, card generation, and manifest writing."""
    out_dir = Path(output_dir or DEFAULT_ENV_DIR)
    out_dir.mkdir(parents=True, exist_ok=True)
    
    textures_meta = extract_environment_textures(out_dir)
    card_paths = generate_environment_cards(out_dir)
    
    manifest = {
        "generated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "environment_profiles": list(ENVIRONMENT_PROFILES.keys()),
        "environment_cards": card_paths,
        "textures_extracted_count": sum(1 for t in textures_meta.values() if t.get("status") == "EXTRACTED"),
        "textures": textures_meta
    }
    
    manifest_path = out_dir / "environments_manifest.json"
    with open(manifest_path, "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2)
    logger.info(f"Saved environments manifest to {manifest_path}")
    return manifest


def main():
    parser = argparse.ArgumentParser(description="Scrape authentic Minecraft environment textures and build environment specification cards.")
    parser.add_argument("--output-dir", default=str(DEFAULT_ENV_DIR), help="Output directory for environment assets")
    args = parser.parse_args()
    
    manifest = scrape_all_environments(Path(args.output_dir))
    count = manifest.get("textures_extracted_count", 0)
    cards = len(manifest.get("environment_cards", []))
    print(f"Successfully scraped {count} environmental textures and created {cards} environment cards.")


if __name__ == "__main__":
    main()
