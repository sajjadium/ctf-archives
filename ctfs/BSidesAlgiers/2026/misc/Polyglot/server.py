#!/usr/bin/env python3
import base64, binascii, os, random, resource, signal, string, subprocess, sys, tempfile

MAX_SIZE = 4096
TIMEOUT = 3

LANGS = [
    ("python3", ["python3"], "reversed",  lambda t: t[::-1]),
    ("node",    ["node"],    "uppercase", lambda t: t.upper()),
    ("ruby",    ["ruby"],    "twice",     lambda t: t * 2),
    ("bash",    ["bash"],    "length",    lambda t: str(len(t))),
]

BANNER = r"""
+-------------------+
|  P O L Y G L O T  |
+-------------------+
"""

def say(msg=""):
    print(msg, flush=True)

def limits():
    resource.setrlimit(resource.RLIMIT_CPU, (TIMEOUT, TIMEOUT))
    resource.setrlimit(resource.RLIMIT_FSIZE, (1 << 20, 1 << 20))

def run(cmd, path, token):
    try:
        p = subprocess.Popen(cmd + [path], stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                             stderr=subprocess.DEVNULL, cwd="/tmp", user="nobody", group="nogroup",
                             env={"PATH": "/usr/local/bin:/usr/bin:/bin", "HOME": "/tmp"},
                             preexec_fn=limits, start_new_session=True)
    except OSError:
        return None
    try:
        out, _ = p.communicate((token + "\n").encode(), timeout=TIMEOUT)
    except subprocess.TimeoutExpired:
        out = None
    finally:
        try:
            os.killpg(p.pid, signal.SIGKILL)
        except ProcessLookupError:
            pass
        p.wait()
    return out

def main():
    token = random.choice(string.ascii_lowercase) + "".join(
        random.choices(string.ascii_lowercase + string.digits, k=15))
    token = "".join(random.sample(token, len(token)))

    say(BANNER)
    for name, _, rule, _ in LANGS:
        say(f"{name:8} -> {rule}")
    say()
    say(f"token: {token}")
    say("file (base64):")

    line = sys.stdin.buffer.readline().strip()
    try:
        code = base64.b64decode(line, validate=True)
    except (binascii.Error, ValueError):
        say("[-] That is not valid base64.")
        return
    if not code or len(code) > MAX_SIZE:
        say("[-] Empty or too big.")
        return

    workdir = tempfile.mkdtemp(dir="/tmp")
    os.chmod(workdir, 0o755)
    path = os.path.join(workdir, "polyglot")
    with open(path, "wb") as f:
        f.write(code)
    os.chmod(path, 0o644)

    say()
    ok = True
    for name, cmd, _, expect in LANGS:
        out = run(cmd, path, token)
        want = expect(token)
        if out is None:
            say(f"  [x] {name:8} timeout")
            ok = False
            continue
        got = out.decode(errors="replace").strip()
        if got == want:
            say(f"  [v] {name:8} {got}")
        else:
            say(f"  [x] {name:8} expected {want!r}, got {got[:40]!r}")
            ok = False

    os.unlink(path)
    os.rmdir(workdir)

    say()
    if ok:
        with open("/flag.txt") as f:
            say("[+] Everyone understood you: " + f.read().strip())
    else:
        say("[-] Not everyone understood you. Try again.")

if __name__ == "__main__":
    main()
