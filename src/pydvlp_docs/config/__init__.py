"""Configuration management for PyDvlp Documentation Tools.

This module handles all configuration-related functionality including
discovery, validation, debugging, and management of Sphinx configurations
for various project types.

Modules:
    base: Core configuration management and loading
    discovery: Automatic configuration discovery from projects
    debug: Configuration debugging and troubleshooting utilities

Classes:
    ConfigManager: Main configuration management class
    ConfigDiscovery: Automatic configuration discovery
    ConfigDebugger: Configuration debugging tools

Example:
    Loading and using configuration::

        from pydvlp_docs.config import ConfigManager

        # Load configuration for a project
        config = ConfigManager.load_project("/path/to/project")

        # Access configuration values
        print(config.project_name)
        print(config.sphinx_extensions)

        # Discover configuration automatically
        from pydvlp_docs.config.discovery import discover_config
        config = discover_config("/path/to/project")

Note:
    Configuration supports multiple project types including Poetry,
    Setuptools, Flit, and more. It automatically detects and adapts
    to the project structure.
"""

from pydvlp_docs.config.base import ConfigManager, get_haive_config
from pydvlp_docs.config.discovery import ConfigDiscovery, PyDevelopConfig

__all__ = [
    "ConfigManager",
    "get_haive_config",
    "ConfigDiscovery",
    "PyDevelopConfig",
]
