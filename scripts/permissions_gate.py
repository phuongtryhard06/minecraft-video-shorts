#!/usr/bin/env python3
"""
scripts/permissions_gate.py
Permissions & Access Rights Auditor for Minecraft Video Director.
Governs compliance with dispatch protocol:
  "If any resource or API requires paid access, restricted proxy, or user credentials,
   report it explicitly so the user can be notified."
Audits all core endpoints, optional cloud providers, and outputs assets/minecraft/permissions_report.json.
"""

import argparse
import json
import logging
import os
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path
from typing import Dict, List, Optional, Tuple

logging.basicConfig(level=logging.INFO, format="[%(asctime)s] [%(levelname)s] %(message)s")
logger = logging.getLogger("permissions_gate")

USER_AGENT = "MinecraftVideoDirector/2.0 (PermissionsAuditor; +https://github.com/minecraft-video-director)"
DEFAULT_REPORT_PATH = Path("assets/minecraft/permissions_report.json")

# Core endpoints required for free, legal, programmatic asset collection
CORE_ENDPOINTS = [
    {
        "service": "Mojang Profile API",
        "url": "https://api.mojang.com/users/profiles/minecraft/Steve",
        "category": "skin_resolution",
        "auth_required": False,
        "pricing_tier": "Free / Public"
    },
    {
        "service": "Mojang Session Server",
        "url": "https://sessionserver.mojang.com/session/minecraft/profile/8667ba71b85a4004af54457a9734eed7",
        "category": "skin_texture_payload",
        "auth_required": False,
        "pricing_tier": "Free / Public"
    },
    {
        "service": "Mojang Version Manifest",
        "url": "https://piston-meta.mojang.com/mc/game/version_manifest_v2.json",
        "category": "asset_catalog",
        "auth_required": False,
        "pricing_tier": "Free / Public"
    },
    {
        "service": "Mojang Resource CDN",
        "url": "https://resources.download.minecraft.net/b9/b9a550ba1e028c027557572aeb928b760864efe4",
        "category": "native_sfx",
        "auth_required": False,
        "pricing_tier": "Free / Public"
    },
    {
        "service": "YouTube Public oEmbed",
        "url": "https://www.youtube.com/oembed?url=https://www.youtube.com/watch?v=En4ZYnf5g6A&format=json",
        "category": "benchmark_metadata",
        "auth_required": False,
        "pricing_tier": "Free / Public"
    },
    {
        "service": "Google Translate TTS HTTP",
        "url": "https://translate.google.com/translate_tts?ie=UTF-8&q=Minecraft&tl=en&client=tw-ob",
        "category": "audio_tts_fallback",
        "auth_required": False,
        "pricing_tier": "Free / Public"
    }
]

# Optional premium cloud services that require user credentials or paid subscriptions
OPTIONAL_CLOUD_SERVICES = [
    {
        "service": "ElevenLabs Premium TTS",
        "env_var": "ELEVENLABS_API_KEY",
        "category": "premium_voiceover",
        "purpose": "Studio-grade neural character voices (Adam, Brian, Antoni)",
        "pricing_tier": "Freemium / Paid Tier (Subscription)",
        "fallback_available": True,
        "fallback_mechanism": "Google Translate TTS + Windows SAPI (Microsoft David/Zira)"
    },
    {
        "service": "Google Gemini Multimodal API",
        "env_var": "GEMINI_API_KEY",
        "category": "ai_script_and_vision",
        "purpose": "Directing prompts & storyboard evaluation",
        "pricing_tier": "Pay-as-you-go / Freemium API",
        "fallback_available": True,
        "fallback_mechanism": "Local 5-Stage Heartbeat Engine & prompt contracts"
    },
    {
        "service": "Freesound API",
        "env_var": "FREESOUND_API_KEY",
        "category": "custom_foley_sfx",
        "purpose": "Secondary atmospheric foley sounds (wind, water, thunder)",
        "pricing_tier": "Free with Developer API Key registration",
        "fallback_available": True,
        "fallback_mechanism": "Native Mojang sound index (15 authentic Minecraft SFX)"
    },
    {
        "service": "YouTube Data API v3",
        "env_var": "YOUTUBE_API_KEY",
        "category": "extended_youtube_analytics",
        "purpose": "Automated batch search and viewer engagement analytics",
        "pricing_tier": "Google Cloud Console Quota (Free tier / Key required)",
        "fallback_available": True,
        "fallback_mechanism": "YouTube oEmbed API + Innertube player metadata"
    }
]


def test_endpoint(endpoint: dict) -> Tuple[str, Optional[str], Optional[int]]:
    """Test HTTP accessibility of an endpoint. Returns (status, error_message, http_code)."""
    url = endpoint["url"]
    headers = {"User-Agent": USER_AGENT}
    req = urllib.request.Request(url, headers=headers)
    
    try:
        with urllib.request.urlopen(req, timeout=10) as resp:
            code = resp.status
            if 200 <= code < 300:
                return "OPERATIONAL", None, code
            return f"UNEXPECTED_STATUS_{code}", None, code
    except urllib.error.HTTPError as e:
        if e.code == 401:
            return "UNAUTHORIZED_REQUIRES_CREDENTIALS", str(e.reason), e.code
        elif e.code == 403:
            return "FORBIDDEN_OR_PROXY_RESTRICTED", str(e.reason), e.code
        elif e.code == 429:
            return "RATE_LIMITED", str(e.reason), e.code
        return f"HTTP_ERROR_{e.code}", str(e.reason), e.code
    except Exception as e:
        return "NETWORK_UNREACHABLE", str(e), None


def audit_permissions(output_path: Optional[Path] = None) -> dict:
    """Run comprehensive permissions and access audit."""
    out_file = Path(output_path or DEFAULT_REPORT_PATH)
    out_file.parent.mkdir(parents=True, exist_ok=True)
    
    report = {
        "audited_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "overall_status": "PASS",
        "core_services_ready": True,
        "action_required_from_user": False,
        "core_endpoints": [],
        "optional_premium_services": [],
        "user_notifications": []
    }
    
    logger.info("Auditing core free endpoints...")
    all_core_ok = True
    for ep in CORE_ENDPOINTS:
        status, err, code = test_endpoint(ep)
        entry = {
            "service": ep["service"],
            "url": ep["url"],
            "category": ep["category"],
            "pricing_tier": ep["pricing_tier"],
            "status": status,
            "http_status_code": code
        }
        if err:
            entry["error"] = err
        report["core_endpoints"].append(entry)
        
        if status != "OPERATIONAL":
            all_core_ok = False
            logger.warning(f"Core endpoint issue: {ep['service']} -> {status}")
            report["user_notifications"].append({
                "severity": "WARNING",
                "service": ep["service"],
                "message": f"Core free endpoint returned {status} (HTTP {code}). Check network connection.",
                "action": "Ensure internet connection to Mojang / YouTube CDN is not blocked by local firewall."
            })
        else:
            logger.info(f"Core endpoint OK: {ep['service']} (HTTP {code})")
    
    report["core_services_ready"] = all_core_ok
    
    logger.info("Auditing optional premium cloud services...")
    for opt in OPTIONAL_CLOUD_SERVICES:
        env_var = opt["env_var"]
        val = os.environ.get(env_var)
        is_configured = bool(val and len(val.strip()) > 0)
        
        entry = {
            "service": opt["service"],
            "env_var": env_var,
            "category": opt["category"],
            "purpose": opt["purpose"],
            "pricing_tier": opt["pricing_tier"],
            "configured": is_configured,
            "status": "CONFIGURED" if is_configured else "OPTIONAL_KEY_NOT_SET",
            "fallback_available": opt["fallback_available"],
            "fallback_mechanism": opt["fallback_mechanism"]
        }
        report["optional_premium_services"].append(entry)
        
        if not is_configured:
            logger.info(f"Optional key not set: {env_var} ({opt['service']}). Local/free fallback active: {opt['fallback_mechanism']}")
            report["user_notifications"].append({
                "severity": "INFO",
                "service": opt["service"],
                "message": f"Optional API key '{env_var}' is not set in environment. System will automatically use free/local fallback: {opt['fallback_mechanism']}.",
                "action": f"If you desire premium {opt['purpose']}, set the environment variable: $env:{env_var} = '<your_key>'"
            })
    
    if not all_core_ok:
        report["overall_status"] = "ACTION_REQUIRED_CORE_UNREACHABLE"
        report["action_required_from_user"] = True
    else:
        report["overall_status"] = "ALL_CORE_FREE_OPERATIONAL"
        report["action_required_from_user"] = False
    
    with open(out_file, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2)
    logger.info(f"Permissions audit report saved to {out_file}")
    return report


def main():
    parser = argparse.ArgumentParser(description="Audit API permissions and credentials for Minecraft Video Director.")
    parser.add_argument("--output", default=str(DEFAULT_REPORT_PATH), help="Output path for permissions report JSON")
    args = parser.parse_args()
    
    report = audit_permissions(Path(args.output))
    print(f"Permissions Audit Complete: Status = {report['overall_status']}")
    print(f"Core Services Ready: {report['core_services_ready']}")
    print(f"Action Required from User: {report['action_required_from_user']}")
    if report["user_notifications"]:
        print("\nNotifications for User:")
        for notif in report["user_notifications"]:
            print(f" - [{notif['severity']}] {notif['service']}: {notif['message']}")


if __name__ == "__main__":
    main()
