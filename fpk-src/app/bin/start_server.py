#!/usr/bin/env python3
"""Create the gateway Unix socket as root, drop to the app user, then exec the server."""
import os
import socket
import sys


def main() -> None:
    if len(sys.argv) != 6:
        sys.exit(64)
    path, uid, gid, python, server = (
        sys.argv[1],
        int(sys.argv[2]),
        int(sys.argv[3]),
        sys.argv[4],
        sys.argv[5],
    )
    try:
        os.unlink(path)
    except FileNotFoundError:
        pass
    sock = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
    sock.bind(path)
    sock.listen(128)
    os.chmod(path, 0o660)
    os.chown(path, 0, gid)
    os.set_inheritable(sock.fileno(), True)
    os.setgroups([gid])
    os.setgid(gid)
    os.setuid(uid)
    env = dict(os.environ)
    env["GATEWAY_SOCKET_FD"] = str(sock.fileno())
    os.execve(python, [python, server], env)


if __name__ == "__main__":
    main()
