# -*- coding: utf-8 -*-
"""开机自启开关。

exe 版以管理员清单运行，直接写 Run 键会在每次登录时弹 UAC，所以用「登录时运行 +
最高权限」的计划任务，启动过程不弹窗。脚本版以当前用户身份写 Run 键，保持普通权限。
两种方式都只影响当前用户，关闭时会把两种残留一起清掉。
"""

from __future__ import annotations

import os
import subprocess
import sys

BASE_DIR = (os.path.dirname(os.path.abspath(sys.executable))
            if getattr(sys, "frozen", False)
            else os.path.dirname(os.path.abspath(__file__)))

TASK_NAME = "性能悬浮窗"
RUN_KEY = r"Software\Microsoft\Windows\CurrentVersion\Run"

CREATE_NO_WINDOW = getattr(subprocess, "CREATE_NO_WINDOW", 0)


def _frozen() -> bool:
    return bool(getattr(sys, "frozen", False))


def _decode(data: bytes) -> str:
    for encoding in ("mbcs", "utf-8"):
        try:
            return data.decode(encoding)
        except (UnicodeDecodeError, LookupError):
            continue
    return data.decode("utf-8", "replace")


def _run(args: list[str]) -> tuple[int, str]:
    try:
        proc = subprocess.run(args, capture_output=True, timeout=20,
                              creationflags=CREATE_NO_WINDOW)
        output = _decode(proc.stdout or b"") + _decode(proc.stderr or b"")
        return proc.returncode, output
    except Exception as exc:
        return -1, f"{type(exc).__name__}: {exc}"


def _pythonw() -> str:
    candidate = os.path.join(os.path.dirname(sys.executable), "pythonw.exe")
    return candidate if os.path.exists(candidate) else sys.executable


def command_line() -> str:
    """返回登录时要执行的完整命令行。"""
    if _frozen():
        return '"%s"' % os.path.abspath(sys.executable)
    return '"%s" "%s"' % (_pythonw(), os.path.join(BASE_DIR, "perf_overlay.pyw"))


def _task_exists() -> bool:
    code, _ = _run(["schtasks.exe", "/Query", "/TN", TASK_NAME])
    return code == 0


def _run_value() -> str | None:
    try:
        import winreg
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, RUN_KEY) as key:
            value, _ = winreg.QueryValueEx(key, TASK_NAME)
        return str(value)
    except OSError:
        return None


def enabled() -> bool:
    """任务或 Run 键任一存在即视为已开启。"""
    return _task_exists() or _run_value() is not None


def set_enabled(on: bool) -> tuple[bool, str]:
    """开启/关闭自启，返回 (是否成功, 失败原因)。"""
    if on:
        if _frozen():
            return _enable_task()
        return _enable_run()
    return _disable_all()


def _enable_task() -> tuple[bool, str]:
    try:
        import ctypes
        if not ctypes.windll.shell32.IsUserAnAdmin():
            return False, "创建静默提权的计划任务需要管理员权限，请用「启动(管理员).bat」运行。"
    except Exception:
        pass
    code, out = _run(["schtasks.exe", "/Create", "/TN", TASK_NAME,
                      "/TR", command_line(), "/SC", "ONLOGON",
                      "/RL", "HIGHEST", "/F"])
    if code == 0:
        return True, ""
    return False, f"创建计划任务失败（返回码 {code}）。\n{out.strip()[:300]}"


def _enable_run() -> tuple[bool, str]:
    try:
        import winreg
        with winreg.CreateKeyEx(winreg.HKEY_CURRENT_USER, RUN_KEY, 0,
                                winreg.KEY_SET_VALUE) as key:
            winreg.SetValueEx(key, TASK_NAME, 0, winreg.REG_SZ, command_line())
        return True, ""
    except Exception as exc:
        return False, f"{type(exc).__name__}: {exc}"


def _disable_all() -> tuple[bool, str]:
    problems = []
    try:
        import winreg
        with winreg.CreateKeyEx(winreg.HKEY_CURRENT_USER, RUN_KEY, 0,
                                winreg.KEY_SET_VALUE) as key:
            try:
                winreg.DeleteValue(key, TASK_NAME)
            except FileNotFoundError:
                pass
    except Exception as exc:
        problems.append(f"清理启动项失败：{type(exc).__name__}: {exc}")
    if _task_exists():
        code, out = _run(["schtasks.exe", "/Delete", "/TN", TASK_NAME, "/F"])
        if code != 0:
            problems.append(f"删除计划任务失败（返回码 {code}）。\n{out.strip()[:300]}")
    if problems:
        return False, "\n".join(problems)
    return True, ""