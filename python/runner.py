"""
Runs a student's program inside the app.

Called from Kotlin (MainActivity) as:
    runner.run(code, filename, bridge, workdir) -> JSON string

`bridge` is a Kotlin object with:
    write(stream, text)   send output to the screen ("stdout" / "stderr")
    readLine(prompt)      wait for the student to type a line (None = stop)
    stopRequested         True when the student pressed Stop
"""
import builtins
import json
import linecache
import os
import sys
import time
import traceback
import types

MAX_OUTPUT = 200_000  # characters, protects the app from endless print loops


class _Stop(BaseException):
    """Raised to stop the program (Stop button or output limit)."""


class _Stream:
    def __init__(self, bridge, name, state):
        self.bridge = bridge
        self.name = name
        self.state = state
        self.buf = []
        self.size = 0
        self.last = time.monotonic()

    def write(self, s):
        if isinstance(s, bytes):
            s = s.decode("utf-8", "replace")
        elif not isinstance(s, str):
            s = str(s)
        if not s:
            return 0
        self.state["total"] += len(s)
        if self.state["total"] > MAX_OUTPUT:
            self.flush()
            self.bridge.write("stderr", "\n[Output limit reached - program stopped]\n")
            raise _Stop()
        self.buf.append(s)
        self.size += len(s)
        now = time.monotonic()
        if self.size > 8192 or ("\n" in s and now - self.last > 0.05):
            self.flush()
        return len(s)

    def flush(self):
        if self.buf:
            self.bridge.write(self.name, "".join(self.buf))
            self.buf.clear()
            self.size = 0
        self.last = time.monotonic()

    def isatty(self):
        return False

    @property
    def encoding(self):
        return "utf-8"


def _prepare_workdir(workdir):
    """Lets students import their own modules and open files by name."""
    if not workdir:
        return
    os.makedirs(workdir, exist_ok=True)
    os.chdir(workdir)
    if workdir not in sys.path:
        sys.path.insert(0, workdir)
    # Forget modules loaded from the student's folder, so edits are picked up.
    for name, module in list(sys.modules.items()):
        path = getattr(module, "__file__", None) or ""
        if path.startswith(workdir):
            del sys.modules[name]
    import importlib
    importlib.invalidate_caches()


def run(code, filename, bridge, workdir=None):
    state = {"total": 0}
    out = _Stream(bridge, "stdout", state)
    err = _Stream(bridge, "stderr", state)
    saved = (sys.stdout, sys.stderr, builtins.input)

    def _input(prompt=""):
        prompt = str(prompt)
        if prompt:
            out.write(prompt)
        out.flush()
        line = bridge.readLine(prompt)
        if line is None:
            raise _Stop()
        return str(line)

    # Checks the Stop button from time to time (also stops endless loops).
    counter = [0]

    def _tracer(frame, event, arg):
        counter[0] += 1
        if counter[0] >= 2000:
            counter[0] = 0
            if bridge.stopRequested:
                raise _Stop()
        return _tracer

    # Lets tracebacks show the student's source lines.
    linecache.cache[filename] = (len(code), None, code.splitlines(True), filename)

    _prepare_workdir(workdir)
    saved_argv = sys.argv
    sys.argv = [filename]
    # The student's program is the real __main__ module (unittest.main() needs this).
    saved_main = sys.modules.get("__main__")
    main_module = types.ModuleType("__main__")
    main_module.__file__ = filename
    main_module.__builtins__ = builtins
    sys.modules["__main__"] = main_module
    sys.stdout, sys.stderr, builtins.input = out, err, _input
    result = {"code": 0}
    try:
        compiled = compile(code, filename, "exec")
        sys.settrace(_tracer)
        try:
            exec(compiled, main_module.__dict__)
        finally:
            sys.settrace(None)
    except _Stop:
        result = {"code": 130, "stopped": True}
    except SystemExit as e:
        result = {"code": e.code if isinstance(e.code, int) else 0}
    except BaseException as e:  # the student's error
        out.flush()
        tb = e.__traceback__
        # Hide this runner's own frames, keep only the student's file.
        while tb is not None and tb.tb_frame.f_code.co_filename != filename:
            tb = tb.tb_next
        try:
            err.write("".join(traceback.format_exception(type(e), e, tb)))
        except _Stop:
            pass

        if isinstance(e, SyntaxError):
            line = e.lineno
            msg = e.msg
        else:
            line = None
            t = tb
            while t is not None:
                if t.tb_frame.f_code.co_filename == filename:
                    line = t.tb_lineno
                t = t.tb_next
            msg = str(e)
        result = {"code": 1, "errorType": type(e).__name__, "errorMsg": msg, "line": line}
    finally:
        try:
            out.flush()
            err.flush()
        finally:
            sys.stdout, sys.stderr, builtins.input = saved
            sys.argv = saved_argv
            if saved_main is not None:
                sys.modules["__main__"] = saved_main
    return json.dumps(result)
