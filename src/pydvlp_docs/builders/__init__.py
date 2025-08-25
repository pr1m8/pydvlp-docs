"""Documentation builders for PyDvlp Documentation Tools.

This module provides various documentation builders that handle the actual
generation of documentation from source files. The builders support different
project types including single packages, monorepos, and custom configurations.

Modules:
    sphinx: Core Sphinx documentation builders for various project types
    smart: Smart builder with automatic detection and optimization

Classes:
    BaseDocumentationBuilder: Core builder with shared functionality
    SinglePackageBuilder: Builder for individual Python packages
    MonorepoBuilder: Builder for multi-package repositories
    CustomConfigBuilder: Builder for custom project configurations
    SmartDocBuilder: Intelligent builder with auto-detection
    get_builder: Factory function to get appropriate builder

Example:
    Building documentation for a single package::

        from pydvlp_docs.builders import SinglePackageBuilder
        from pathlib import Path

        # Create builder instance
        builder = SinglePackageBuilder(
            project_path=Path("/path/to/project"),
            config={"name": "my-package"}
        )

        # Build documentation
        builder.build(clean=True, parallel=True)

    Building monorepo documentation::

        from pydvlp_docs.builders import MonorepoBuilder

        # Builder discovers packages automatically
        builder = MonorepoBuilder(
            project_path=Path("/path/to/monorepo"),
            config={"name": "my-monorepo"}
        )

        # Build all packages
        builder.build_all(clean=True)

    Using the smart builder::

        from pydvlp_docs.builders import SmartDocBuilder

        # Smart builder with monitoring
        builder = SmartDocBuilder("/path/to/project")
        builder.build_monitored_packages()

Note:
    Builders support various output formats including HTML, PDF, ePub,
    and LaTeX. They also integrate with build monitoring for real-time
    feedback and error recovery.
"""

from pydvlp_docs.builders.smart import SmartDocBuilder
from pydvlp_docs.builders.sphinx import (
    BaseDocumentationBuilder,
    CustomConfigBuilder,
    MonorepoBuilder,
    SinglePackageBuilder,
    get_builder,
)

__all__ = [
    "BaseDocumentationBuilder",
    "SinglePackageBuilder",
    "MonorepoBuilder",
    "CustomConfigBuilder",
    "SmartDocBuilder",
    "get_builder",
]
