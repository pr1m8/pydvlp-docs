#!/usr/bin/env python3
"""Restructure pydvlp.docs to pydvlp_docs as a root-level package.

This script properly restructures the package from a nested namespace
(src/pydvlp/docs) to a root-level package (src/pydvlp_docs).
"""

import os
import shutil
from pathlib import Path
from typing import List, Tuple


def update_imports_in_file(file_path: Path) -> bool:
    """Update imports in a single file."""
    try:
        content = file_path.read_text()
        original_content = content

        # Replace all variations of the old import
        replacements = [
            ("from pydvlp_docs", "from pydvlp_docs"),
            ("import pydvlp_docs", "import pydvlp_docs"),
            ("pydvlp_docs.", "pydvlp_docs."),
            ('"pydvlp_docs"', '"pydvlp_docs"'),
            ("'pydvlp_docs'", "'pydvlp_docs'"),
        ]

        for old, new in replacements:
            content = content.replace(old, new)

        if content != original_content:
            file_path.write_text(content)
            return True
        return False
    except Exception as e:
        print(f"⚠️  Error updating {file_path}: {e}")
        return False


def main():
    """Main restructuring process."""
    print("🚀 Restructuring from src/pydvlp/docs to src/pydvlp_docs")

    # Step 1: Check if source exists
    src_path = Path("src/pydvlp/docs")
    if not src_path.exists():
        print("❌ Source path src/pydvlp/docs not found!")
        return

    # Step 2: Move to new location
    dst_path = Path("src/pydvlp_docs")
    if dst_path.exists():
        print("⚠️  Destination src/pydvlp_docs already exists, removing...")
        shutil.rmtree(dst_path)

    print(f"📁 Moving {src_path} → {dst_path}")
    shutil.move(str(src_path), str(dst_path))

    # Step 3: Clean up empty pydvlp directory
    pydvlp_dir = Path("src/pydvlp")
    if pydvlp_dir.exists() and not any(pydvlp_dir.iterdir()):
        pydvlp_dir.rmdir()
        print("🗑️  Removed empty src/pydvlp directory")

    # Step 4: Update all imports
    print("\n🔄 Updating imports throughout the codebase...")

    updated_files = 0
    for py_file in Path(".").rglob("*.py"):
        if ".venv" in str(py_file) or "__pycache__" in str(py_file):
            continue

        if update_imports_in_file(py_file):
            print(f"  ✅ Updated {py_file}")
            updated_files += 1

    # Step 5: Update pyproject.toml
    print("\n⚙️  Updating pyproject.toml...")
    pyproject_path = Path("pyproject.toml")
    if pyproject_path.exists():
        content = pyproject_path.read_text()

        # Update package configuration
        content = content.replace(
            'packages = [{ include = "pydvlp", from = "src" }]',
            'packages = [{ include = "pydvlp_docs", from = "src" }]',
        )

        # Update script entry point
        content = content.replace(
            'pydvlp-docs = "pydvlp_docs.cli.main:cli"',
            'pydvlp-docs = "pydvlp_docs.cli.main:cli"',
        )

        # Update coverage
        content = content.replace('"--cov=pydvlp.docs"', '"--cov=pydvlp_docs"')

        pyproject_path.write_text(content)
        print("  ✅ Updated pyproject.toml")

    # Step 6: Update documentation files
    print("\n📝 Updating documentation...")
    doc_files = [
        Path("README.md"),
        Path("docs/source/conf.py"),
        Path("DEPLOYMENT_SETUP.md"),
    ]

    for doc_file in doc_files:
        if doc_file.exists() and update_imports_in_file(doc_file):
            print(f"  ✅ Updated {doc_file}")

    # Step 7: Update CI/CD files
    print("\n🔧 Updating CI/CD configuration...")
    ci_files = list(Path(".github/workflows").glob("*.yml"))
    ci_files.extend(Path(".").glob("*.yaml"))

    for ci_file in ci_files:
        if ci_file.exists() and update_imports_in_file(ci_file):
            print(f"  ✅ Updated {ci_file}")

    print(f"\n✅ Restructuring complete!")
    print(f"📊 Updated {updated_files} Python files")
    print("\n📋 Next steps:")
    print("1. Run tests: poetry run pytest")
    print("2. Build docs: poetry run sphinx-build docs/source docs/build")
    print("3. Verify imports: poetry run python -c 'import pydvlp_docs'")
    print("4. Update any remaining references")
    print("5. Commit changes")


if __name__ == "__main__":
    main()
