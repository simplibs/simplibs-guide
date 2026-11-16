<!-- TEMPLATE of a helper README (docs/README_<LIB>_<DOMAIN>.md). Rules: README_GUIDE_DOCS.md.
     Replace every <PLACEHOLDER>; delete the comments. One card = one function, method or constant group. -->

# <EMOJI> `<package/path>` — <Short Title>

<One or two sentences: what this domain is and the one job it does. Then what it contains,
in one sentence.>

```python
from simplibs.<NAME> import <a_name>, <another_name>

<a three-line example that shows the domain at its most typical>
```

## A note on <the one decision a reader would otherwise wonder about>

<Why it is the way it is — immutability, a strict type, a single source of truth. 3–6 lines.
Add further "A note on …" sections only for decisions with a real reason.>

---

## 🧭 Table of Contents

* [`<first_name>`](#<anchor>)
* [`<second_name>`](#<anchor>)
* [Errors of this <class/package>](#errors-of-this-<class/package>)

[⬅️ Back to main README](../../LIBS/02-03__STYLE/simplibs-style/README.md#<anchor-of-this-domain-in-the-main-README>)

---

### `<first_name>`

<One sentence: what it does and when you reach for it.>

**Parameters:**
* `<param>` (*<type>*): <what it is; the default if there is one>.
* `<flag>` (*bool*, keyword-only, default `False`): <what True does>.

**Returns:**
* `<type>`: <what comes back, including the "always a …" guarantees>.

**Raises:**
* `ParamError` (`<PREFIX_ERROR_NAME>`): <the exact condition>.

**Example usage:**
```python
<call>                      # -> <result>
<call that fails>           # -> raises: <why, in a few words>
```

<Optional explanatory paragraphs. Start each with a bold lead: **Why a strict `bool`.** …>

**Under the hood:**
```python
<the real code, simplified only by removing noise — never pseudocode>
```

> 💡 <One fact that is easy to get wrong or surprising. At most one or two per card.>

[▲ Back to top](#-table-of-contents)

---

### Errors of this <class/package>

Every error is a structured [`ParamError`](https://pypi.org/project/simplibs-exception/) card; the
name starts with `<PREFIX_>`.

| Error name        | Wraps        | Raised by      | When                  |
|-------------------|--------------|----------------|-----------------------|
| `<PREFIX_NAME>`   | `ValueError` | `<function>`   | <the exact condition> |

[▲ Back to top](#-table-of-contents)

---

[⬅️ Back to main README](../../LIBS/02-03__STYLE/simplibs-style/README.md#<anchor-of-this-domain-in-the-main-README>)
