# 📒 `logger/SimpleLogger` — The Ready-to-Use Logger

`SimpleLogger` is the front door of the library: a configured stdlib `logging.Logger` behind a
small calling interface. One constructor builds the console, the optional rotating file, the colors
and the JSON output; `log_info("text %s", value)` and `logger("text")` write the records. It is also
a context manager that closes its handlers on exit.

```python
from simplibs.logger import SimpleLogger

logger = SimpleLogger(file_path="logs/app.log")
logger.log_info("Application started")
```

## A note on the hot path

The `log_*` methods check **one bool** (`enabled`) and call the standard library. They do no
validation, because their levels are constants. Only an explicit `level=` of `log()` is validated;
the default level was validated when the logger was created.

## A note on the place in the traceback

A record carries the file, the line and the function of the code that **called** the logger. Every
public method calls one private writer, `_emit`, and `_emit` adds exactly two frames to the
`stacklevel` (`caller → public method → _emit → Logger.log`). `__call__` is the very same function as
`log`, so it keeps the depth equal. A `stacklevel` given by the caller still counts from their own call.

```python
logger = SimpleLogger(message_format="%(funcName)s:%(lineno)d | %(message)s")

def run():
    logger.log_info("started")        # -> "run:4 | started"   (not "log_info:…")
```

## A note on the same name

A `SimpleLogger` wraps the logger of the standard `logging` registry **under its name**. A second
`SimpleLogger(name="x")` reconfigures the first one, because both are the same object. Give
different loggers different names. The default name, `"simplibs"`, is the parent of every `simplibs.*` logger and
receives what other simplibs libraries log through plain `logging`; a `SimpleLogger` does not pass its
own records up.

---

## 🧭 Table of Contents

* [`SimpleLogger`](#simplelogger)
* [`logger`, `name`, `level`, `enabled`](#logger-name-level-enabled)
* [`is_enabled_for`](#is_enabled_for)
* [`set_level`](#set_level)
* [`log` and `__call__`](#log-and-__call__)
* [The level methods](#the-level-methods)
* [`log_exception`](#log_exception)
* [`close` and the context manager](#close-and-the-context-manager)

[⬅️ Back to main README](../README.md#-simplelogger--the-ready-to-use-logger)

---

### `SimpleLogger`

Creates the logger and its handlers. Every argument is keyword-only, and the levels are resolved
first, so a wrong one fails before any handler exists.

**Parameters:**
* `enabled` (*bool*, keyword-only, default `True`): `False` writes nothing until `enabled` is set to `True`.
* `name` (*str | None*, keyword-only, default `None`): The logger's name. `None` is `"simplibs"`.
* `level` (*int | str | None*, keyword-only, default `None`): The level of the logger, as a number or a
  name (`"debug"`). `None` is INFO.
* `default_level` (*int | str | None*, keyword-only, default `None`): The level of a bare `log(...)` /
  `logger(...)`. `None` takes the value of `level` at creation.
* `file_path` (*str | Path | None*, keyword-only, default `None`): If given, a file handler writes here.
* `encoding` (*EncodingName*, keyword-only, default `"utf-8"`): The text encoding of the log file.
* `console` (*bool*, keyword-only, default `True`): `True` attaches a console handler.
* `colored` (*bool*, keyword-only, default `True`): `True` colors the level name on the console.
* `console_level` (*int | str | None*, keyword-only, default `None`): An extra level filter of the console handler.
* `file_level` (*int | str | None*, keyword-only, default `None`): An extra level filter of the file handler.
* `stream` (*LogStream*, keyword-only, default `None`): Where the console writes. `None` is standard error.
* `message_format` (*str | None*, keyword-only, default `None`): The `%`-style line format of every text handler.
* `date_format` (*str | None*, keyword-only, default `None`): The `strftime` format of the timestamp of every text handler.
* `utc` (*bool*, keyword-only, default `False`): `True` writes timestamps in UTC.
* `max_bytes` (*MaxBytes*, keyword-only, default `None`): Rotate the log file at this size. `None` never rotates.
* `backup_count` (*BackupCount*, keyword-only, default `3`): How many rotated files to keep.
* `console_output` (*str | None*, keyword-only, default `None`): `"text"` (default) or `"json"` for the console.
* `file_output` (*str | None*, keyword-only, default `None`): `"text"` (default) or `"json"` for the file.
* `json_default` (*Callable[[Any], Any] | None*, keyword-only, default `None`): For JSON output, turns a value
  JSON cannot hold into one it can. `None` is the built-in fallback.

**Returns:**
* `SimpleLogger`: A logger with its handlers attached.

**Raises:**
* A validation card (from `simplibs-object`): a level, name, format or output is not valid.
* A validation card (from `simplibs-validate`): an argument has the wrong type, or `max_bytes` /
  `backup_count` / `stream` is not acceptable.
* `AccessError` (`LOGGER_FILE_OPEN_FAILED`): the log file cannot be opened.

**Example usage:**
```python
SimpleLogger()                                                  # console only, INFO, colored
SimpleLogger(name="my_app", level="debug", file_path="logs/app.log")
SimpleLogger(file_path="logs/app.log", console=False)           # only the file
SimpleLogger(console_output="text", file_output="json", file_path="logs/app.jsonl")

SimpleLogger(level="loud")            # -> raises: unknown level name
SimpleLogger(max_bytes=0)             # -> raises: zero would mean "never rotate"
```

**Why `default_level` starts at `level`.** With `level="warning"`, a bare `logger("text")` at INFO would be
silently below the level of the logger. Starting from `level` makes the shortest call the one that
writes. After that it stays: `set_level` changes the logger, not `default_level`, so a verbosity switch
(`set_level("error")`) quiets bare calls too instead of promoting them to ERROR.

**Under the hood** *(the body of `__init__`, which is decorated with `@validate_call`)*:
```python
# 1. Resolve the levels first, so a wrong one fails before any handler exists
resolved_level = resolve_level(level)
resolved_default = resolved_level if default_level is None else resolve_level(default_level)

# 2. Build the underlying stdlib logger
self._logger = create_logger(
    name=name, level=resolved_level, file_path=file_path, encoding=encoding,
    console=console, colored=colored, console_level=console_level, file_level=file_level,
    stream=stream, message_format=message_format, date_format=date_format, utc=utc,
    max_bytes=max_bytes, backup_count=backup_count, console_output=console_output,
    file_output=file_output, json_default=json_default,
)

# 3. Store the switch and the level used by a bare `log(...)`
self._enabled = enabled
self._default_level = resolved_default
```

> 💡 `SimpleLogger` does not expose `propagate`: its logger never passes records on to parent
> loggers. Use [`create_logger`](README_LOGGER_LIFECYCLE.md#create_logger) 
> or logger.logger.propagate = True, when you need it.

[▲ Back to top](#-table-of-contents)

---

### `logger`, `name`, `level`, `enabled`

The state of the logger.

| Attribute | Type             | Description                                                              |
|-----------|------------------|--------------------------------------------------------------------------|
| `logger`  | `logging.Logger` | The underlying stdlib logger, for direct access. Read-only.              |
| `name`    | `str`            | The name of the logger. Read-only.                                       |
| `level`   | `int`            | The level of the logger as a number. Read-only; change it with `set_level`. |
| `enabled` | `bool`           | The switch: `False` means nothing is written, whatever the level. Assignable. |

**Raises:**
* A validation card (from `simplibs-validate`): `enabled` is assigned something that is not a `bool`.

**Example usage:**
```python
logger.name                  # -> "simplibs"
logger.level                 # -> 20
logger.enabled = False       # silence it
logger.log_error("hidden")   # -> writes nothing
logger.enabled = "no"        # -> raises: not a bool
repr(logger)                 # -> "SimpleLogger(name='simplibs', level=20, enabled=False)"
```

[▲ Back to top](#-table-of-contents)

---

### `is_enabled_for`

Whether a record of a level would be written now — worth asking before building an expensive message.

**Parameters:**
* `level` (*int | str | None*, default `None`): The level to ask about. `None` is `default_level`.

**Returns:**
* `bool`: `True` if the logger is enabled **and** its own level lets the level through.

**Raises:**
* A validation card (from `simplibs-object`): `level` is not a valid level.

**Example usage:**
```python
logger = SimpleLogger(level="warning")
logger.is_enabled_for("error")      # -> True
logger.is_enabled_for("info")       # -> False
logger.is_enabled_for()             # -> True   (default_level follows level: WARNING)
logger.enabled = False
logger.is_enabled_for("critical")   # -> False  (the switch comes first)
```

**Under the hood:**
```python
if not self._enabled:
    return False

resolved = self._default_level if level is None else resolve_level(level)
return self._logger.isEnabledFor(resolved)
```

[▲ Back to top](#-table-of-contents)

---

### `set_level`

Changes the level of the logger.

**Parameters:**
* `level` (*int | str*): A positive number or a level name.

**Returns:**
* `None`.

**Raises:**
* A validation card (from `simplibs-object`): `level` is not a valid level.

**Example usage:**
```python
logger.set_level("debug")      # the logger now lets DEBUG through
logger.set_level(15)           # a custom level is fine
logger.set_level(0)            # -> raises: a level must be positive
```

Handlers follow the logger unless they were given a level of their own (`console_level`,
`file_level`), so lowering the level of the logger takes effect everywhere at once.

[▲ Back to top](#-table-of-contents)

---

### `log` and `__call__`

Writes a message at an explicit level, or at `default_level` when none is given. `logger("text")` is
`logger.log("text")` — the very same function.

**Parameters:**
* `message` (*object*): The message; may contain `%` placeholders filled from `args`.
* `*args` (*Any*): Values for the placeholders, as in `logging`.
* `level` (*int | str | None*, keyword-only, default `None`): A number or a name that replaces
  `default_level` for this call.
* `**kwargs` (*Any*): Forwarded to `logging.Logger.log` (`exc_info`, `extra`, `stack_info`, `stacklevel`).

**Returns:**
* `None`.

**Raises:**
* A validation card (from `simplibs-object`): an explicit `level` is not valid.

**Example usage:**
```python
logger("Disk almost full", level="warning")
logger.log("user %s logged in", name)                  # `name` fills the placeholder
logger.log("slow query", extra={"ms": 840})
logger.log("done", level="loud")                       # -> raises: unknown level name
```

**Why `level` is keyword-only.** `log("user %s", name)` must read `name` as a placeholder value, as
`logging` does, and never as the level.

**Under the hood:**
```python
def log(self, message, *args, level=None, **kwargs):
    target_level = self._default_level if level is None else resolve_level(level)
    self._emit(target_level, message, args, kwargs)

__call__ = log
```

[▲ Back to top](#-table-of-contents)

---

### The level methods

One method per level, with `%` placeholders as in `logging`. They take `(message, *args, **kwargs)` and
return `None`.

| Method         | Level      | Number |
|----------------|------------|--------|
| `log_debug`    | `DEBUG`    | 10     |
| `log_info`     | `INFO`     | 20     |
| `log_success`  | `SUCCESS`  | 25     |
| `log_warning`  | `WARNING`  | 30     |
| `log_error`    | `ERROR`    | 40     |
| `log_critical` | `CRITICAL` | 50     |

**Example usage:**
```python
logger.log_info("Application started")
logger.log_success("Import finished: %d rows", 120)
logger.log_warning("Disk almost full")
logger.log_error("Request failed", extra={"request_id": "r-7"})
```

**Under the hood:**
```python
def log_info(self, message, *args, **kwargs):
    self._emit(logging.INFO, message, args, kwargs)

def _emit(self, level, message, args, kwargs):
    if not self._enabled:
        return
    kwargs["stacklevel"] = kwargs.get("stacklevel", 1) + 2
    self._logger.log(level, message, *args, **kwargs)
```

> 💡 `log_success` writes at the level 25, which `simplibs-style` colors with its `SUCCESS` preset. The
> name `SUCCESS` is registered in `logging` when a logger is created
> ([`register_success_level`](README_LOGGER_LEVELS.md#register_success_level)).

[▲ Back to top](#-table-of-contents)

---

### `log_exception`

ERROR with the traceback of the exception being handled. Meant for an `except` block.

**Parameters:**
* `message` (*object*): The message; may contain `%` placeholders.
* `*args` (*Any*): Values for the placeholders.
* `**kwargs` (*Any*): Forwarded to `logging.Logger.log`. `exc_info=<exception>` logs one that is not being handled.

**Returns:**
* `None`.

**Example usage:**
```python
try:
    int("x")
except ValueError:
    logger.log_exception("Import failed")      # ERROR + the traceback

logger.log_exception("Failed", exc_info=error)  # an exception object kept for later
```

**Under the hood:**
```python
def log_exception(self, message, *args, **kwargs):
    kwargs.setdefault("exc_info", True)
    self._emit(logging.ERROR, message, args, kwargs)
```

In JSON output the traceback becomes the `exception` key.

[▲ Back to top](#-table-of-contents)

---

### `close` and the context manager

Closes every handler (the log file included) and stops writing.

**Parameters:**
* *(none)*

**Returns:**
* `None`.

**Example usage:**
```python
logger.close()
logger.log_error("late")                 # -> writes nothing

with SimpleLogger(file_path="logs/app.log") as logger:
    logger.log_info("inside")            # the handlers are closed on the way out
```

`close()` switches `enabled` off **first**, so a late `log_error` does not reach Python's "last
resort" handler and appear on standard error. The logger can be created again under the same name.
`with` does not suppress an exception raised in its block.

**Under the hood:**
```python
def close(self) -> None:
    self._enabled = False
    close_logger(self._logger)

def __enter__(self):
    return self

def __exit__(self, exc_type, exc_value, traceback) -> None:
    self.close()
```

[▲ Back to top](#-table-of-contents)

---

[⬅️ Back to main README](../README.md#-simplelogger--the-ready-to-use-logger)
