# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [0.3.0] - 2026-12-27

### 💥 Breaking Changes
- 🐍 Drop support for Python 3.9 and 3.10 (both end of life)

### ✨ Features
- 🐍 Add Python 3.15 support

### 🐛 Fixes
- 🏷️ Report the real version in `img2gif.__version__` (it was stuck at `0.1.0`)
- 💻 Show the correct `imgif` command in the `--help` examples

### 📚 Documentation
- 📦 Use the correct `img2gif` module name in all code examples
- 📝 Correct the development install and release instructions

### 🔄 CI/CD
- 🧪 Test on Python 3.11 to 3.15, plus Windows and macOS on 3.15

## [0.2.2] - 2025-10-29

### ✨ Features
- 🐍 Add Python 3.14 support

### 📚 Documentation
- 📝 Update documentation to reflect Python 3.14 support
- 🔧 Use the `uv run` prefix in all development commands

### 🔄 CI/CD
- 🧪 Test on Python 3.9, 3.11 and 3.14

## [0.2.1] - 2025-10-29

### 🔧 Chore
- ⚙️ Update pyproject.toml with uv best practices
- 📦 Update Renovate config to best practices
- 🏠 Add GitHub housekeeping files
- 🎯 Configure and activate pre-commit hooks

### 📚 Documentation
- 🎨 Update badges to for-the-badge style with improved colors
- 🖼️ Update README with new banner and badges
- 📖 Add Read the Docs configuration
- 📝 Update pre-commit setup instructions
- 📋 Update test documentation for new structure

### 🐛 Fixes
- ✅ Correct Codecov v5 parameter from 'file' to 'files'
- 🔄 Update renovate config for uv projects
- 🔌 Remove autorefs plugin from mkdocs config
- 📦 Use project docs dependencies in workflow
- 🔗 Correct GitHub repository URLs
- 🧹 Resolve linting issues in generate_test_images.py

### 🔄 CI/CD
- 🚀 Update Codecov action to v5 with token
- 📚 Add documentation deployment workflow

### ♻️ Refactor
- 🧪 Reorganize test suite with improved structure and fixtures

## [0.2.0] - 2025-10-XX

### ✨ Features
- 🎬 Initial release of img2gif library
- 🖼️ Convert image sequences to animated GIFs
- 🎨 Rich logging and pretty tracebacks
- 💻 CLI interface with click

### 🧪 Testing
- ✅ Unit tests for individual components
- 🔄 E2E integration tests
- 📊 100% test coverage
- 🐍 Matrix testing across Python 3.9, 3.11, 3.13

[Unreleased]: https://github.com/atick-faisal/img2gif/compare/v0.3.0...HEAD
[0.3.0]: https://github.com/atick-faisal/img2gif/compare/v0.2.2...v0.3.0
[0.2.2]: https://github.com/atick-faisal/img2gif/compare/v0.2.1...v0.2.2
[0.2.1]: https://github.com/atick-faisal/img2gif/compare/v0.2.0...v0.2.1
[0.2.0]: https://github.com/atick-faisal/img2gif/releases/tag/v0.2.0
