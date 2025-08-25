"""Utilities package for PyDvlp Documentation Tools.

This package provides various utility modules that support the core documentation
functionality. These utilities handle display management, general operations,
and interactive user interfaces.

Modules:
    display: Enhanced CLI display with rich formatting and logging
    general: Haive-specific monorepo documentation management
    interactive: Interactive prompts and user input handling

Classes:
    EnhancedDisplay: Rich terminal display manager with operation logging
    HaiveDocumentationManager: Specialized manager for Haive monorepo docs

Example:
    Using display utilities::

        from pydvlp_docs.utils.display import EnhancedDisplay

        display = EnhancedDisplay(debug=True)
        display.log_operation("Build", "Building documentation")
        display.show_operations_summary()

    Managing Haive documentation::

        from pydvlp_docs.utils.general import HaiveDocumentationManager

        manager = HaiveDocumentationManager(Path("/path/to/haive"))
        results = manager.rebuild_all_documentation()

Note:
    The utilities in this package are designed to work together to provide
    a seamless documentation building experience with comprehensive feedback
    and error handling.
"""

from pydvlp_docs.utils.display import EnhancedDisplay
from pydvlp_docs.utils.general import HaiveDocumentationManager

__all__ = ["EnhancedDisplay", "HaiveDocumentationManager"]
