# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/),
and this project adheres to [Semantic Versioning](https://semver.org/).

---

## [0.1.0] - YYYY-MM-DD

### ✨ Added

#### <Domain 1 — named like its docs/ README, e.g. Base Class>

* `name(params)` — what it does, in one line
* `other_name` — what it does

#### <Domain 2>

* …

#### Exceptions

* The library defines no exceptions of its own; every invalid argument raises `ParamError` from `simplibs-exception`
* Error names: `PREFIX_ONE`, `PREFIX_TWO`, …            <!-- EVERY name from the code, no more, no less -->

#### Typing

* `py.typed` marker — the package ships its type information (declared in `package-data`, so it is part of the built wheel)

#### Documentation

* Main `README.md` and detailed references in `docs/`: `README_<NAME>_<DOMAIN>` …

#### Tests & CI

* GitHub Actions workflow (`.github/workflows/tests.yml`) running the test suite with coverage on Linux, Windows and macOS with Python 3.11, 3.12 and 3.13, and a `tests` badge in the README
* `dev` extra: `pytest>=9.0` and `pytest-cov>=5.0`

#### Dependencies

* `simplibs-exception` — what it is used for

---

## Legend

* 🔄 **Changed** — modifications to existing functionality
* ✨ **Added** — new features and components
* 🐛 **Fixed** — bug fixes
* 📋 **Improved** — enhancements to existing features
* ⚠️ **Deprecated** — deprecated functionality (not used yet in this project)
* 🗑️ **Removed** — removed functionality (not used yet in this project)
