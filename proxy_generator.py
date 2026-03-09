#!/usr/bin/env python3
"""Simple SOCKS5 proxy list generator."""

from __future__ import annotations

import argparse
import random
import sys
from pathlib import Path


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description=(
            "Generate a list of SOCKS5 proxies in host:port or user:pass@host:port format."
        )
    )
    parser.add_argument(
        "--host-pattern",
        default="127.0.0.{n}",
        help=(
            "Host template. Use '{n}' placeholder for generated host index "
            "(default: 127.0.0.{n})"
        ),
    )
    parser.add_argument(
        "--host-start",
        type=int,
        default=1,
        help="Start index for host placeholder '{n}' (default: 1)",
    )
    parser.add_argument(
        "--host-end",
        type=int,
        default=254,
        help="End index for host placeholder '{n}' (default: 254)",
    )
    parser.add_argument(
        "--port-start",
        type=int,
        default=10000,
        help="Start port (default: 10000)",
    )
    parser.add_argument(
        "--port-end",
        type=int,
        default=10100,
        help="End port (default: 10100)",
    )
    parser.add_argument(
        "--count",
        type=int,
        default=50,
        help="How many proxies to generate (default: 50)",
    )
    parser.add_argument("--username", help="Username for auth format", default=None)
    parser.add_argument("--password", help="Password for auth format", default=None)
    parser.add_argument(
        "--seed",
        type=int,
        default=None,
        help="Optional random seed for reproducible output",
    )
    parser.add_argument(
        "--out",
        default="proxies.txt",
        help="Output file path (default: proxies.txt)",
    )
    return parser


def validate_args(args: argparse.Namespace) -> None:
    if args.count <= 0:
        raise ValueError("--count must be > 0")
    if args.host_start > args.host_end:
        raise ValueError("--host-start must be <= --host-end")
    if args.port_start > args.port_end:
        raise ValueError("--port-start must be <= --port-end")
    if args.port_start <= 0 or args.port_end > 65535:
        raise ValueError("Ports must be in range 1..65535")

    has_user = args.username is not None
    has_pass = args.password is not None
    if has_user != has_pass:
        raise ValueError("Provide both --username and --password or neither")


def generate_proxies(args: argparse.Namespace) -> list[str]:
    host_values = [
        args.host_pattern.format(n=n)
        for n in range(args.host_start, args.host_end + 1)
    ]
    ports = list(range(args.port_start, args.port_end + 1))

    candidates = [(h, p) for h in host_values for p in ports]
    if args.count > len(candidates):
        raise ValueError(
            f"Cannot generate {args.count} unique proxies from only {len(candidates)} host/port combinations"
        )

    rng = random.Random(args.seed)
    picked = rng.sample(candidates, args.count)

    if args.username and args.password:
        return [f"{args.username}:{args.password}@{host}:{port}" for host, port in picked]
    return [f"{host}:{port}" for host, port in picked]


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()

    try:
        validate_args(args)
        lines = generate_proxies(args)
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2

    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text("\n".join(lines) + "\n", encoding="utf-8")

    print(f"Generated {len(lines)} proxies -> {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
