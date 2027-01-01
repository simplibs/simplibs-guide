# 🚀 Guide: Releasing a Library

Status: 🟡 **in use**. Written from the author's upload notes and from the itinerary of the first release of `simplibs-validate` (0.1.0).

How a library gets from the finished folder to **GitHub and PyPI**: the first release, every later release, the checks after the upload and what to do when something goes wrong. What must be true **before** the release is in the
[checklist of the structure guide](README_GUIDE_STRUCTURE.md#8-checklists); this guide starts where that list ends.

Like the other guides it is a direction and not a law: it describes the path the author walks, and says where the path has a choice.

---

## 🧭 Table of Contents

* [1. The order and why](#1-the-order-and-why)
* [2. Once, not per library](#2-once-not-per-library)
* [3. The first release](#3-the-first-release)
* [4. Every later release](#4-every-later-release)
* [5. After the upload](#5-after-the-upload)
* [6. Options the author does not use](#6-options-the-author-does-not-use)
* [7. When something goes wrong](#7-when-something-goes-wrong)
* [8. Open questions](#8-open-questions)

---

## 1. The order and why

```
commit and push  ──►  build, check the wheel  ──►  tag  ──►  GitHub Release  ──►  upload to PyPI
   (can be undone)                                                                (cannot be undone)
```

**The rule:** the steps that can be undone come first, and the upload to PyPI is **last**.
*Why:* PyPI never takes a file back. A version that was uploaded **cannot be uploaded again**, not even after it is deleted, so a mistake found after the upload costs a new version number. A mistake found before it costs a
commit.

The build comes before the tag because a defect that only the wheel shows (a missing `py.typed`) is then found while nothing is public yet. The tag marks exactly the commit that is uploaded, and the text of the GitHub Release is the text of the [CHANGELOG](README_GUIDE_STRUCTURE.md#46-changelogmd) for that version, so both come from the state that is released.

[▲ Back to top](#-table-of-contents)

---

## 2. Once, not per library

These are done once and are not part of a release:

* **The GitHub organization** `simplibs`: every library has its repository there, and its address is `github.com/simplibs/simplibs-<NAME>`.
* **The PyPI account** with two-factor authentication, and **an API token** for the uploads.

**The rule:** the token is kept **outside the project**, in a password manager. It is typed at the prompt of `twine`, as `__token__` for the user name and the token (it begins with `pypi-`) for the password.
*Why:* a token in the folder is a token in every zip, backup and conversation the folder is handed to ([chapter 6 of the structure guide](README_GUIDE_STRUCTURE.md#6-outside-the-repository)).

[▲ Back to top](#-table-of-contents)

---

## 3. The first release

### Before 3.1: a library that is older than the guide

A library that was made before the guide is first **brought in line**, in this order, and only then released as in 3.1 to 3.5:

1. **Make what is missing:** `simplibs-guide new .` in the folder of the library, **without `--force`**. It makes only the files that are missing (the `.gitattributes` and `__DOC__/_tools/` with the six tools among them) and skips every file that exists. *Warning:* `--force` overwrites the existing files with the templates, the README and the `pyproject.toml` of the library included.
2. **Copy the `.gitignore` from the template** (`src/simplibs/guide/templates/files/.gitignore.tmpl`, without `.tmpl`). It is a copy, so `check` reports `file-differs` until it is identical.
3. **Normalize the line endings, in a commit of its own:** `git add --renormalize .`, then the commit `chore: normalize line endings`. *Why alone:* it touches every file whose endings changed, and among so many lines the real changes of another commit would be lost. It changes what git holds (the index), not the files of the working folder.
4. **Make the disk agree, once:** run `_fix_line_endings.py` from `__DOC__/_tools/` (it works on the library two folders up, or on the folder that it is given as an argument). It turns CRLF into LF in the working folder; `--dry-run` lists the files first.
5. **Check:** `simplibs-guide check` until nothing is reported (a deviation that is meant goes into `pyproject.toml` with its reason), then the tests, and then the release.

*Why this order:* the missing files come first so that every copy exists to be compared, and the line endings are settled before the real work, so that every later change shows only what really changed.

### 3.1 The repository on GitHub

On the page of the organization: *New repository*.

| Field | Value | Why |
|---|---|---|
| Repository name | `simplibs-<NAME>` | the same as the name on PyPI ([chapter 2 of the structure guide](README_GUIDE_STRUCTURE.md#2-names-one-name-three-shapes)) |
| Visibility | Public | a library on PyPI is open |
| README, `.gitignore`, licence | **all three left empty** | the repository must be empty; the files are already on the author's machine, and files made by GitHub would make the first push fail |

Copy the address of the new repository: `https://github.com/simplibs/simplibs-<NAME>.git`.

### 3.2 The first commit and the push

In the terminal, in the root of the library:

```bash
git init
git branch -M main
git remote add origin https://github.com/simplibs/simplibs-<NAME>.git
git remote -v
git add .
git commit -m "chore: initial release of simplibs-<NAME> v0.1.0"
git push -u origin main
```

* **`git remote -v` is a check, not a step:** it shows the address that was set. The name in it should be **the name of this library**; an address of another library (copied from the previous release) pushes the code to the wrong repository.
* **The message** `chore: initial release of simplibs-<NAME> v0.1.0` (later `chore: bump to X.Y.Z`) is the form the author uses: a type, a colon and a short sentence. Any other short form does, when the libraries keep the same one.
* **Before `git add .` look at `git status`:** nothing from the table of [chapter 5](README_GUIDE_STRUCTURE.md#5-what-appears-by-itself) may be in the list, and the root holds only the allowed items.

### 3.3 The build

Delete what the last build left, then build:

```bash
rm -rf dist build src/*.egg-info                      # Linux, macOS
```

```powershell
Remove-Item -Recurse -Force dist, build, src\*.egg-info -ErrorAction SilentlyContinue    # Windows (PowerShell)
```

```bash
python -m pip install --upgrade build
python -m build
```

*Why the clean-up:* the upload takes **everything in `dist/`**, so an old file left there is uploaded again and the upload fails on it. The `egg-info` of these libraries lies in `src/`, not in the root.

*Check the wheel:* `python -m zipfile -l dist/*.whl` lists its files, and `py.typed` is among them ([4.8 of the structure guide](README_GUIDE_STRUCTURE.md#48-srcsimplibsimport)).

A library that **ships data files** looks for them in the wheel too. The wheel of `simplibs-guide` must hold the templates: `templates/MANIFEST.toml`, the six scripts of `templates/scripts/`, and `templates/files/.gitignore.tmpl` and the other files that begin with a dot (the pattern `templates/**/*` leaves those out, so `pyproject.toml` lists `templates/**/.*` as well).

Only when the wheel is as it should be does the tag follow ([3.4](#34-the-tag-and-the-github-release)).

### 3.4 The tag and the GitHub Release

The build is done and its wheel is checked; the tag marks the commit that was built.

```bash
git tag -a v0.1.0 -m "v0.1.0"
git push origin v0.1.0
```

An annotated tag (`-a`) remembers who made it and when. A plain `git tag vX.Y.Z` works as well, but the libraries keep one form.

Then on GitHub: *Releases* → *Draft a new release*, choose the tag `v0.1.0`, the title is `v0.1.0`, and the description is **the text of the section `[0.1.0]` of `CHANGELOG.md`**. *Publish release.*

### 3.5 The upload

```bash
python -m pip install --upgrade twine
twine upload dist/*
```

It asks for the user name (`__token__`) and the password (the token). When it ends without an error, the library is on PyPI.

[▲ Back to top](#-table-of-contents)

---

## 4. Every later release

The same order, shorter. For the version `X.Y.Z`:

1. **Edit:** the code, the `version` in `pyproject.toml`, and a new section `## [X.Y.Z] - YYYY-MM-DD` at the top of `CHANGELOG.md` ([4.6](README_GUIDE_STRUCTURE.md#46-changelogmd)). The checklist is ready ([chapter 8](README_GUIDE_STRUCTURE.md#8-checklists)). A library that comes into the form of this guide after earlier releases writes the section like any later one: only what changed ([4.6](README_GUIDE_STRUCTURE.md#a-library-that-already-has-releases)).
   A library that keeps **generated files** in the repository renews them in this step and commits them with the edit. `simplibs-guide` keeps the sets of [`docs/zips/`](../zips/README_ZIPS.md): `python docs/zips/_create_guide_sets.py --check` says whether they are stale, and the script without `--check` makes them again.
2. **Commit and push:** `chore: bump to X.Y.Z` (in PyCharm: *Commit* and *Push*).
3. **Build and check the wheel:** as in [3.3](#33-the-build).
4. **Tag:**
   ```bash
   git tag -a vX.Y.Z -m "vX.Y.Z"
   git push origin vX.Y.Z
   ```
5. **GitHub Release:** from the tag, with the text of the new section of `CHANGELOG.md`.
6. **Upload:** as in [3.5](#35-the-upload).

### From 0.x to 1.0.0

A library usually starts as `0.x` (Alpha) and grows by being used. The step to `1.0.0` is a release like any other,
with a few things worth doing before it:

* **Check it once more against the guide:** `simplibs-guide check`, then the checklists of the code, tests and README
  guides. A library written along the guide from the start should need only small corrections.
* **`Development Status`** in `pyproject.toml` goes to `5 - Production/Stable`.
* **The CHANGELOG** gets the section of `1.0.0`, with what changed since the last release.
* **The lower bounds** of the `simplibs-*` dependencies are worth a look.
* **The year in `LICENSE`** stays: it is the year of the first release ([4.3 of the structure guide](README_GUIDE_STRUCTURE.md#43-license)).

**The version is the same in four places:** `pyproject.toml`, the heading of the CHANGELOG, the tag and the title of the Release ([chapter 7 of the structure guide](README_GUIDE_STRUCTURE.md#7-the-same-fact-in-several-places)).

[▲ Back to top](#-table-of-contents)

---

## 5. After the upload

* **The page of the package:** `https://pypi.org/project/simplibs-<NAME>/`. Look at how the README is shown (the links, the badges, the code blocks) and at the metadata (the version, Python, the licence, the classifiers). A new release may take a moment to appear.
* **A clean install:** in a fresh virtual environment, **not** the one of the project.

  ```bash
  python -m venv .check-venv
  .check-venv/bin/pip install simplibs-<NAME>              # Windows: .check-venv\Scripts\pip install simplibs-<NAME>
  .check-venv/bin/python -c "import simplibs.<IMPORT>"
  ```

  *Why a fresh one:* the environment of the project has the code installed from the folder, so it cannot show that the **published** package works.
* **The badges of the README:** the PyPI badge shows the new version, and the `tests` badge is green. A badge that says *no status* means that the workflow has not run on `main` yet, or that the file is not called `tests.yml`.

[▲ Back to top](#-table-of-contents)

---

## 6. Options the author does not use

They are not part of the path, and each can be added when the author wants it.

| Option | What it is | Why it is left out |
|---|---|---|
| **`twine check dist/*`** | checks that the description of the package can be shown on PyPI, before the upload | a conscious choice: more than twenty libraries were released without it (on 21 November 2026). It is a step that may be added, and it is **skipped knowingly**, not forgotten |
| **TestPyPI** | a separate, harmless copy of PyPI for a rehearsal: `twine upload --repository testpypi dist/*`, and an install with `pip install --index-url https://test.pypi.org/simple/ --extra-index-url https://pypi.org/simple/ simplibs-<NAME>` (the second address is for the dependencies, which TestPyPI does not have) | the path goes straight to PyPI; a rehearsal is useful only for a first release that is risky |
| **Trusted Publishing** 🟡 | an upload from GitHub Actions without a token: PyPI trusts a workflow of the repository | no library has a publishing workflow yet, and it needs a setting on PyPI for every library. Not tried; read the current documentation of PyPI before using it |

[▲ Back to top](#-table-of-contents)

---

## 7. When something goes wrong

| What happened | What to do |
|---|---|
| The upload ends with *file already exists* | an old file is in `dist/`, or the version was already uploaded. Clean `dist/` ([3.3](#33-the-build)) and build again; if the version really was uploaded, it needs a new number |
| A mistake was found **before** the upload | fix it and commit; if the tag was already pushed, delete it (`git tag -d vX.Y.Z`, then `git push origin --delete vX.Y.Z`) and make it again on the fixed commit (a GitHub Release that was already published is deleted on GitHub first: *Releases* → the release → *Delete*); build again. Nothing is lost |
| A mistake was found **after** the upload | the version stays as it is; fix it in a new version (`X.Y.Z+1`) with a CHANGELOG entry that says what was fixed. PyPI also lets a release be marked *yanked*; this guide does not cover it |
| The push was refused, or went to the wrong repository | `git remote -v` shows where `origin` points; correct it with `git remote set-url origin <the right address>`. What already went to a wrong repository must be removed there by hand, and that repository may belong to another library |
| The README looks wrong on PyPI | the text of the PyPI page is fixed at the upload, so it is corrected in a new version |

[▲ Back to top](#-table-of-contents)

---

## 8. Open questions

* **Publishing from GitHub Actions** (Trusted Publishing) is open ([chapter 6](#6-options-the-author-does-not-use)).
* **A script for the release** (the clean-up, the build, the check of the wheel) is planned among the tools; none exists yet.

[▲ Back to top](#-table-of-contents)
