"""Shared registry-based factory helper to avoid duplicated create logic."""

from __future__ import annotations

from typing import Generic, TypeVar, cast

T = TypeVar("T")

# Per-factory registries (subclasses must not share one ClassVar dict).
_REGISTRIES: dict[type, dict[object, type]] = {}


class RegistryFactory(Generic[T]):
    """Maps keys to constructors and builds instances from kwargs."""

    @classmethod
    def _registry(cls) -> dict[object, type[T]]:
        if cls not in _REGISTRIES:
            _REGISTRIES[cls] = {}
        return cast(dict[object, type[T]], _REGISTRIES[cls])

    @classmethod
    def register(cls, key: object, target: type[T]) -> None:
        cls._registry()[key] = target

    @classmethod
    def supported_keys(cls) -> tuple[object, ...]:
        return tuple(cls._registry().keys())

    @classmethod
    def create(cls, key: object, **kwargs: object) -> T:
        registry = cls._registry()
        try:
            constructor = registry[key]
        except KeyError as exc:
            available = ", ".join(str(item) for item in registry)
            raise ValueError(
                f"Unsupported key {key!r}. Available: {available or 'none'}"
            ) from exc
        return constructor(**kwargs)
