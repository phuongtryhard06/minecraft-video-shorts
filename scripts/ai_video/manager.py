#!/usr/bin/env python3
"""
scripts/ai_video/manager.py
================================================================================
Provider Manager and Factory for AI Video Generation Providers.
Handles dynamic registration, environment-based resolution, and provider status.
================================================================================
"""

import os
from typing import Dict, Any, Type, Optional, List, Union

from scripts.ai_video.base import VideoProviderAdapter
from scripts.ai_video.mock_provider import MockVideoProvider
from scripts.ai_video.kling_provider import KlingVideoProvider


class ProviderManager:
    """
    Central registry and resolver for AI video providers.
    Supports dynamic registration and retrieval by ID or environment variable.
    """

    def __init__(self):
        self._registry: Dict[str, Type[VideoProviderAdapter]] = {}
        self._instances: Dict[str, VideoProviderAdapter] = {}

        # Register default built-in providers
        self.register_provider("mock", MockVideoProvider)
        self.register_provider("kling", KlingVideoProvider)

    def register_provider(
        self,
        name: str,
        provider_cls: Type[VideoProviderAdapter],
    ) -> None:
        """Register a new provider class under a lowercase string key."""
        key = name.strip().lower()
        if not issubclass(provider_cls, VideoProviderAdapter):
            raise TypeError(f"Provider class {provider_cls} must inherit from VideoProviderAdapter")
        self._registry[key] = provider_cls

    def get_provider(
        self,
        name: Optional[str] = None,
        create_new: bool = False,
        **kwargs,
    ) -> VideoProviderAdapter:
        """
        Retrieves or instantiates a video provider.
        If name is omitted, resolves from environment variable AI_VIDEO_PROVIDER (default: 'mock').
        """
        resolved_name = (name or os.environ.get("AI_VIDEO_PROVIDER", "mock")).strip().lower()

        if resolved_name not in self._registry:
            available = ", ".join(sorted(self._registry.keys()))
            raise KeyError(
                f"Unknown AI video provider '{resolved_name}'. Available providers: [{available}]"
            )

        # If custom kwargs are provided or create_new is requested, instantiate freshly
        if kwargs or create_new:
            return self._registry[resolved_name](**kwargs)

        # Otherwise reuse cached singleton instance
        if resolved_name not in self._instances:
            self._instances[resolved_name] = self._registry[resolved_name]()

        return self._instances[resolved_name]

    def list_providers(self) -> List[Dict[str, Any]]:
        """
        Returns catalog of available providers and their readiness status.
        Ready status indicates credentials/environment are valid for generation.
        """
        metadata = {
            "mock": {"name": "Mock Video Provider", "is_mock": True, "description": "Offline synthetic test generator"},
            "kling": {"name": "Kling AI", "is_mock": False, "description": "Kuaishou Kling AI text-to-video / image-to-video"},
        }

        results = []
        for key in sorted(self._registry.keys()):
            meta = metadata.get(key, {"name": key.title(), "is_mock": False, "description": ""})
            try:
                provider = self.get_provider(key)
                is_ready = bool(provider.authenticate())
            except Exception:
                is_ready = False

            results.append({
                "id": key,
                "name": meta["name"],
                "ready": is_ready,
                "is_mock": meta["is_mock"],
                "description": meta["description"],
            })

        return results


# Global singleton manager instance
default_manager = ProviderManager()


def get_provider(name: Optional[str] = None, **kwargs) -> VideoProviderAdapter:
    """Convenience module-level accessor for default manager."""
    return default_manager.get_provider(name=name, **kwargs)


def list_providers() -> List[Dict[str, Any]]:
    """Convenience module-level accessor for provider listings."""
    return default_manager.list_providers()


def register_provider(name: str, provider_cls: Type[VideoProviderAdapter]) -> None:
    """Convenience module-level registration into default manager."""
    default_manager.register_provider(name, provider_cls)
