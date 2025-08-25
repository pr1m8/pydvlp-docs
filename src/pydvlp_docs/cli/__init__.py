"""Command-line interface for PyDvlp Documentation Tools.

This module provides the CLI functionality for the documentation generator,
including commands for initialization, building, serving, and managing
documentation projects.

Modules:
    main: Main CLI entry point and command group
    commands: Individual CLI commands implementation
    refactor: Refactoring utilities for CLI
    config_consolidation: Configuration consolidation utilities

Example:
    The CLI can be invoked from the command line::

        $ pydvlp-docs --help
        $ pydvlp-docs init
        $ pydvlp-docs build --watch
        $ pydvlp-docs serve --port 8080

    Or programmatically::

        from pydvlp_docs.cli.main import cli

        # Run CLI with custom arguments
        cli(['init', '--project-dir', '/path/to/project'])

Note:
    The CLI uses Click for command parsing and Rich for enhanced output.
"""

from pydvlp_docs.cli.main import cli

__all__ = ["cli"]
