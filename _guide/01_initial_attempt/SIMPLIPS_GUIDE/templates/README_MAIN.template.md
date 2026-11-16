<!-- TEMPLATE of a main README (README.md). Rules: README_GUIDE_DOCS.md.
     Everything from "## ☯️ About simplibs" to the end is copied VERBATIM from the newest library. -->

# <EMOJI> `simplibs-<NAME>`

[![PyPI](https://img.shields.io/pypi/v/simplibs-<NAME>)](https://pypi.org/project/simplibs-<NAME>/)
[![Python](https://img.shields.io/badge/python-3.11%2B-blue)](https://www.python.org/downloads/)
[![Licence](https://img.shields.io/badge/licence-MIT-green)](https://github.com/simplibs/simplibs-<NAME>/blob/main/LICENSE)
[![tests](https://github.com/simplibs/simplibs-<NAME>/actions/workflows/tests.yml/badge.svg)](https://github.com/simplibs/simplibs-<NAME>/actions)

**<One bold sentence — the promise of the library.>**

<One paragraph: what it is, the central idea, what the reader gets. No feature list.>

```python
from simplibs.<NAME> import <a>, <b>

<4–6 lines that show the library at its best, with a comment on the interesting lines>
```

> <Optional: how it relates to a sister library, in two or three lines.>

---

## 🧭 The Core Philosophy

<Short paragraph: the problem with the usual way of doing this.>

* **<Principle in a few words.>** <One or two sentences of what it means in practice.>
* **<Principle.>** <…>
* **Layers that only look left.** `<a>` ← `<b>` ← `<c>` — every layer imports only from those before it.

```python
<One snippet that shows a principle in action — usually an error being refused>
```

---

## 📦 Installation

```bash
pip install simplibs-<NAME>
```

Requires Python 3.11+. <Runtime dependencies, and what each is for.>

---

## 🚀 Quick Start in 60 Seconds

### Level 1: <The simplest thing>

```python
<runnable code>
```

### Level 2: <The next step>

```python
<runnable code>
```

<Three or four levels in total, each runnable on its own, each a step up.>

---

## 🛠️ Architecture & Package Structure

```
src/simplibs/<NAME>/
├── <folder>/     ◄── <what it holds>
└── <folder>/     ◄── <what it holds>
```

<One paragraph: what the root of the package exports and what has to be imported from a
folder. Then a two-line import example.>

---

## <EMOJI> <Domain heading — the anchor is derived from it; the helper README links back to it>

<Two to four sentences: what the domain is. A short code or table block if it helps.>

➡️ [README_<NAME>_<DOMAIN>](https://github.com/simplibs/simplibs-<NAME>/blob/main/docs/README_<NAME>_<DOMAIN>.md)

<…one such section per helper README, in the order they were written…>

---

## 📖 Quick Reference

### <EMOJI> `<folder>/` — <what it is>

| Function     | Description / Parameters                          |
|--------------|---------------------------------------------------|
| `<name>`     | <one line> (`param`, `flag=False`).               |

➡️ [README_<NAME>_<DOMAIN>](https://github.com/simplibs/simplibs-<NAME>/blob/main/docs/README_<NAME>_<DOMAIN>.md)

---

## ⚠️ Exceptions

<One paragraph: every error is a structured card; the names start with `<PREFIX_>`.>

| Error name        | Wraps        | Raised when           |
|-------------------|--------------|-----------------------|
| `<PREFIX_NAME>`   | `ValueError` | <the exact condition> |

---

## 🔗 Related libraries

* **[`simplibs-exception`](https://pypi.org/project/simplibs-exception/)** — <what it does here>.

---

<!-- ## ☯️ About simplibs … Contributing & Community … License — pasted verbatim, see README_GUIDE_DOCS.md -->
