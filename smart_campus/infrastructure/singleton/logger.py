"""Thread-safe singleton Logger for centralized application logging."""

from __future__ import annotations

import logging
import sys
import threading
from typing import Any, TextIO


class Logger:
    """
    Singleton wrapper around the standard library logging module.

    Only one Logger instance exists per process, even under concurrent access.
    """

    _instance: Logger | None = None
    _init_lock = threading.Lock()

    def __new__(cls, *args: Any, **kwargs: Any) -> Logger:
        if cls._instance is None:
            with cls._init_lock:
                if cls._instance is None:
                    cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(
        self,
        name: str = "smart_campus",
        *,
        level: int = logging.INFO,
        stream: TextIO | None = None,
    ) -> None:
        if getattr(self, "_initialized", False):
            return

        with self._init_lock:
            if getattr(self, "_initialized", False):
                return

            self._logger = logging.getLogger(name)
            self._logger.setLevel(level)
            self._logger.propagate = False

            if not self._logger.handlers:
                handler = logging.StreamHandler(stream or sys.stdout)
                handler.setFormatter(
                    logging.Formatter(
                        "%(asctime)s | %(levelname)s | %(name)s | %(message)s",
                        datefmt="%Y-%m-%d %H:%M:%S",
                    )
                )
                self._logger.addHandler(handler)

            self._initialized = True

    @classmethod
    def get_instance(cls) -> Logger:
        """Explicit accessor (preferred over bare Logger() in application code)."""
        return cls()

    def debug(self, message: str, *args: object) -> None:
        self._logger.debug(message, *args)

    def info(self, message: str, *args: object) -> None:
        self._logger.info(message, *args)

    def warning(self, message: str, *args: object) -> None:
        self._logger.warning(message, *args)

    def error(self, message: str, *args: object) -> None:
        self._logger.error(message, *args)

    def critical(self, message: str, *args: object) -> None:
        self._logger.critical(message, *args)

    @classmethod
    def reset_for_tests(cls) -> None:
        """Clear the singleton instance (testing only)."""
        with cls._init_lock:
            if cls._instance is not None:
                inner = getattr(cls._instance, "_logger", None)
                if inner is not None:
                    inner.handlers.clear()
            cls._instance = None
