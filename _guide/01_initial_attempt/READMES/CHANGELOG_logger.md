# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/),
and this project adheres to [Semantic Versioning](https://semver.org/).

---

## [0.1.0] - 2026-10-24

### ✨ Added

#### SimpleLogger

* `SimpleLogger(*, enabled, name, level, default_level, file_path, encoding, console, colored, console_level, file_level, stream, message_format, date_format, utc, max_bytes, backup_count, console_output, file_output, json_default)` — a configured stdlib `logging.Logger` behind a small calling interface; every argument is keyword-only and validated before the first handler exists
* `log(message, *args, level=None, **kwargs)` and `logger("text")` — write at `level`, or at `default_level` when none is given; `level` is keyword-only, so a `%` placeholder value is never read as the level
* `log_debug`, `log_info`, `log_success`, `log_warning`, `log_error`, `log_critical` — one method per level, with `%` placeholders as in `logging`; no validation on this path, the levels are constants
* `log_exception` — ERROR with the traceback of the exception being handled (or of `exc_info=<exception>`)
* File, line and function of a record are the caller's, for every public method; a `stacklevel` given by the caller still counts from their own call
* `enabled` — a switch (readable and assignable) that stops all output; `is_enabled_for(level=None)` — whether a record of that level would be written now, the switch included
* `set_level(level)`, read-only `logger` (the underlying `logging.Logger`), `name` and `level`
* `default_level` starts at `level` when it is not given, so a bare `logger("text")` is not silently below the logger's own level at creation
* `close()` and the context manager (`with SimpleLogger(...) as logger:`) — close every handler, the log file included, and stop writing; a late call does not reach Python's "last resort" handler
* A `SimpleLogger` wraps the logger of the standard registry under its name, so the same name gives the same logger

#### Lifecycle

* `create_logger(*, name, level, file_path, encoding, console, colored, console_level, file_level, stream, message_format, date_format, utc, max_bytes, backup_count, propagate, console_output, file_output, json_default)` — builds a configured `logging.Logger` with no duplicate handlers however often it is called
* Every handler is built, and the log file opened, before the logger under that name is touched, so a failure leaves its previous configuration in place
* Both formats and both outputs are validated even when no handler uses them
* A logger with no handler (`console=False`, no file) gets a `NullHandler` instead of falling back to standard error
* `propagate` (default `False`) decides whether records also reach the handlers of parent loggers
* `close_logger(logger)` — detaches and closes every handler of a logger; a handler that fails to close does not keep the others open

#### Handlers

* `build_console_handler(*, level, stream, message_format, date_format, colored, utc, output, json_default)` — a stream handler, standard error by default; the stream may be any object with `write`
* `build_file_handler(file_path, *, level, encoding, message_format, date_format, utc, max_bytes, backup_count, output, json_default)` — a file handler that creates its file and folder; with `max_bytes` it is a `RotatingFileHandler` keeping `backup_count` files
* A handler has no level of its own unless `level` is given, so lowering the level of the logger later takes effect; `console_level` and `file_level` are extra filters that have to be asked for
* The file is always plain text or JSON, never colored
* A log file that cannot be opened is an `AccessError` card, not a bare `PermissionError`; the card keeps the original exception type, so `except PermissionError` still works

#### Formatting

* `build_formatter(*, message_format, date_format, colored, utc, output, json_default)` — the one place a formatter is made, validated and defaulted
* `ColoredFormatter(fmt, datefmt)` — colors the level name by the level of the record; the padding of `%(levelname)-8s` counts the visible name, so the console columns stay straight; a custom level takes the style of the nearest level below it and CRITICAL has a style of its own
* `ColoredFormatter` leaves the line plain when there is nothing to color or styles are off, and for a precision such as `%(levelname).3s`; it follows the `simplibs-style` switch and gives the record back as it was found
* `JsonFormatter(*, utc, default)` — one JSON object per line (JSON Lines): `time`, `level`, `logger`, `message`, `function`, `file`, `line`, then the fields added with `extra=` as flat keys (a name the formatter owns is written as `extra_<name>`), then `exception` and `stack` when there are any
* JSON output is valid even with `NaN` and infinities (written as strings), keeps non-ASCII text readable, and writes the time in ISO 8601 with milliseconds and a zone (`...Z` for UTC)
* `default` turns a value JSON cannot hold into one it can; the built-in fallback handles dates, Enums, sets, dataclasses, bytes and anything else as text
* `utc=True` switches the timestamps of one formatter to UTC without touching any other logger in the process

#### Levels

* `resolve_level(level=None)` — a level given as a number or a name (any letter case) as the number; `None` is INFO
* `register_success_level()` — names the number 25 `SUCCESS` in `logging`, once, and never overwrites a name another library has given it

#### Definitions

* `LoggerLevel` — a positive number or a level name; the default is INFO; a bool and zero are refused, and there is no upper bound
* `LoggerName` — a name that cannot reach the root logger; the default is `"simplibs"`, the parent of the other simplibs loggers
* `DateFormat` — a `time.strftime` format checked with the function the formatter uses; the default is `"%Y-%m-%d %H:%M:%S"`
* `MessageFormat` — a `%`-style message format whose syntax is checked and whose field names are not, so `%(request_id)s` is allowed; the default is `"%(asctime)s | %(levelname)-8s | %(name)s | %(message)s"`
* `OutputFormat` — `"text"` (default) or `"json"`
* `OUTPUT_FORMATS` — the two output formats
* `LEVEL_NAMES` — the six level names and their numbers, read-only
* `OUTPUT_FORMATS` — the two output formats
* 
#### Annotations

* `BackupCount` — how many rotated files to keep; at least one (the standard handler reads zero as "never rotate")
* `LogStream` — any object with `write`, or `None` for standard error
* `MaxBytes` — a size limit in bytes greater than zero, or `None` for a file that is never rotated

#### Exceptions

* The library defines no exceptions of its own; an invalid value raises the card of `simplibs-object` or `simplibs-validate`, and a log file that cannot be opened is an `AccessError` from `simplibs-exception`
* Error names: `LOGGER_FILE_OPEN_FAILED`

#### Typing

* `py.typed` marker — the package ships its type information (declared in `package-data`, so it is part of the built wheel)

#### Documentation

* Main `README.md` with a quick start in four levels, the package structure, a quick reference and the table of error names
* Detailed references in `docs/`: `README_LOGGER_SIMPLELOGGER`, `README_LOGGER_LIFECYCLE`, `README_LOGGER_HANDLERS`, `README_LOGGER_FORMATTING`, `README_LOGGER_LEVELS`, `README_LOGGER_DEFINITIONS` and `README_LOGGER_ANNOTATIONS` — one card per function, class or method, with a view under the hood

#### Tests & CI

* Test suite with 100 % coverage
* GitHub Actions workflow (`.github/workflows/tests.yml`) running the test suite with coverage on Linux, Windows and macOS with Python 3.11, 3.12 and 3.13, and a `tests` badge in the README
* `dev` extra: `pytest>=9.0` and `pytest-cov>=5.0`

#### Dependencies

* `simplibs-exception` — `AccessError` for a log file that cannot be opened
* `simplibs-object` — `SimpleConstant`, the base of the validated atoms
* `simplibs-validate` — `@validate_call` on the public functions and the predicates behind the annotations
* `simplibs-path` — `ensure_file` and `PathLike` for the log file
* `simplibs-style` — the style presets that color level names, and the switch that turns colors off
* `simplibs-file` — `EncodingName` for the encoding of the log file

---

## Legend

* 🔄 **Changed** — modifications to existing functionality
* ✨ **Added** — new features and components
* 🐛 **Fixed** — bug fixes
* 📋 **Improved** — enhancements to existing features
* ⚠️ **Deprecated** — deprecated functionality (not used yet in this project)
* 🗑️ **Removed** — removed functionality (not used yet in this project)
