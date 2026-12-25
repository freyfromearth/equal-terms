"""Show how a JSON round trip can change the next request in a tied queue."""

import argparse
import json
from collections.abc import Sequence

Queue = list[tuple[str, int]]


def checkpoint(queue: Queue, *, ordered: bool) -> str:
    """Save distinct request IDs and due times with deterministic key sorting."""
    if len(dict(queue)) != len(queue):
        raise ValueError("Request IDs must be unique")
    return json.dumps(queue if ordered else dict(queue), sort_keys=True)


def restore(snapshot: str) -> Queue:
    """Read either representation produced by this example."""
    data = json.loads(snapshot)
    entries = data.items() if isinstance(data, dict) else data
    return [(name, due) for name, due in entries]


def dispatch_order(queue: Queue) -> list[str]:
    """Earlier due times win. Stable sorting preserves arrival order for ties."""
    return [name for name, _ in sorted(queue, key=lambda request: request[1])]


def demonstrate(names: Sequence[str]) -> None:
    queue = [(name, 7) for name in names]
    expected = dispatch_order(queue)
    print("Uninterrupted     ", " -> ".join(expected))
    for label, ordered in (("Sorted object", False), ("Ordered list", True)):
        snapshot = checkpoint(queue, ordered=ordered)
        recovered = restore(snapshot)
        actual = dispatch_order(recovered)
        same_records = dict(recovered) == dict(queue)
        print(f"{label:<18} {' -> '.join(actual)}")
        print(f"  Checkpoint       {snapshot}")
        print(f"  Same records?    {same_records}")
        print(f"  Same order?      {actual == expected}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("names", nargs="*", help="Unique IDs in arrival order")
    args = parser.parse_args()
    if args.names:
        if len(args.names) < 2 or len(set(args.names)) != len(args.names):
            parser.error("Supply at least two distinct request IDs")
        demonstrate(args.names)
    else:
        demonstrate(["Zebra", "Amber"])
        print()
        demonstrate(["Amber", "Zebra"])


if __name__ == "__main__":
    main()
