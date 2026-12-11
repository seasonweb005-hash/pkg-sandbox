import re
import sys

SENSITIVE = [".ssh", ".aws", "/etc/shadow"]
NORMAL_PORTS = {0, 53, 443}

OPEN = re.compile(r'openat\([^,]+, "([^"]+)"')
CONNECT = re.compile(r'connect\(.*sin_port=htons\((\d+)\).*inet_addr\("([^"]+)"\)')
EXEC = re.compile(r'execve\("([^"]+)"')


def scan(path):
    findings = []
    with open(path, errors="replace") as f:
        for line in f:
            m = OPEN.search(line)
            if m and any(s in m.group(1) for s in SENSITIVE):
                findings.append(("secret file", m.group(1)))
            m = CONNECT.search(line)
            if m and int(m.group(1)) not in NORMAL_PORTS:
                findings.append(("odd connection", m.group(2) + ":" + m.group(1)))
            m = EXEC.search(line)
            if m and "= -1" not in line:
                findings.append(("process", m.group(1)))
    return findings


if __name__ == "__main__":
    findings = scan(sys.argv[1])
    for kind, detail in findings:
        print(f"{kind:15} {detail}")
    alerts = [f for f in findings if f[0] != "process"]
    if alerts:
        print("\nVerdict: SUSPICIOUS")
        sys.exit(1)
    print("\nVerdict: CLEAN")
