#!/usr/bin/env python3
"""
NoteMind - AI-Powered Terminal Markdown Note Manager
A lightweight, zero-dependency (core) intelligent note management system for terminal.

Author: gitstq
License: MIT
Repository: https://github.com/gitstq/NoteMind
"""

__version__ = "1.0.0"
__author__ = "gitstq"
__license__ = "MIT"

from .note import NoteManager
from .database import NoteDatabase
from .config import Config

__all__ = ["NoteManager", "NoteDatabase", "Config", "__version__"]
