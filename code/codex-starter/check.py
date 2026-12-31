# check.py - what can this computer run? Nothing is installed or changed.
import os, platform, shutil, subprocess

def memory_gb():
    if platform.system() == "Windows":
        import ctypes
        class Status(ctypes.Structure):
            _fields_ = [("length", ctypes.c_ulong), ("load", ctypes.c_ulong)] + \
                       [(name, ctypes.c_ulonglong) for name in ("total", "free", "a", "b", "c", "d", "e")]
        status = Status()
        status.length = ctypes.sizeof(status)
        ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(status))
        return status.total / 1e9
    return os.sysconf("SC_PAGE_SIZE") * os.sysconf("SC_PHYS_PAGES") / 1e9

def pick(memory):
    """Leave room for the computer itself. Returns a model and how to work."""
    if memory < 7:   return None, "Too small for a useful model. Do the rest of the book on it anyway."
    if memory < 15:  return "qwen3.5:4b", "One question at a time, with ask.py"
    if memory < 30:  return "qwen3.5:9b", "One question at a time, with ask.py"
    return "gpt-oss:20b", "ask.py, or an agent with OpenCode"

if __name__ == "__main__":
    memory, disk = memory_gb(), shutil.disk_usage(os.path.expanduser("~")).free / 1e9
    print(f"{platform.system()}, {memory:.0f} GB of memory, {disk:.0f} GB of free disk\n")
    for tool in ("git", "python3" if os.name != "nt" else "python", "docker", "podman", "ollama", "opencode"):
        print(f"  {'yes' if shutil.which(tool) else 'no ':4} {tool}")
    model, how = pick(memory)
    if model:
        print(f"\nTry:  ollama pull {model}")
    print(f"{how}")
