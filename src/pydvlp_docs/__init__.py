"""PyDvlp Documentation Tools.

A comprehensive documentation generator for Python projects with 40+ Sphinx
extensions pre-configured. Provides zero-configuration setup for beautiful,
professional documentation.

Key Features:
    - 40+ Sphinx extensions pre-configured and ready to use
    - Automatic project detection (Poetry, Setuptools, Flit, etc.)
    - Beautiful themes (Furo, PyData, RTD, and more)
    - Smart configuration discovery
    - Interactive setup wizard
    - Build monitoring and error recovery
    - Template management system

Modules:
    cli: Command-line interface and commands
    config: Configuration management and discovery
    builders: Documentation builders (Sphinx, etc.)
    setup: Project setup and initialization
    monitoring: Build monitoring and error classification
    utils: Display utilities and helpers
    templates: Pre-configured templates

Example:
    Basic usage from command line::

        $ pydvlp-docs init
        $ pydvlp-docs build
        $ pydvlp-docs serve

    Or use as a module::

        from pydvlp_docs.setup import setup_project
        from pydvlp_docs.builders import build_docs

        setup_project(".")
        build_docs(".")

Version:
    0.1.3

Author:
    William R. Astley

License:
    MIT
"""

__version__ = "0.1.3"
__author__ = "William R. Astley"
__email__ = "will@astley.dev"
__license__ = "MIT"

# Public API exports
__all__ = [
    "__version__",
    "__author__",
    "__email__",
    "__license__",
    # Submodules
    "cli",
    "config",
    "builders",
    "setup",
    "monitoring",
    "utils",
    "templates",
]
