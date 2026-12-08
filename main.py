"""BTC tomorrow price call (V2).

Basis: BTC live at $47,584 on Dec 8, 2026, 18:49 UTC. Resistance sits at
$48,500, where recent bounces were capped; support sits at $46,500, which
doubles as the exact invalidation level for this call.

Writes one deterministic entry to /output/entry.txt, falling back to
./entry.txt when /output is not writable. Standard library only, no network.
"""

from pathlib import Path

ENTRY = (
    "BTC climbs to $48,900 tomorrow: the priced-in 25bp FOMC hike leaves the "
    "dot plot as the only surprise, and Dec 7's $214M spot-ETF inflow ends "
    "the outflow streak that capped every bounce at $48,500. This call is "
    "dead on an hourly close below $46,500."
)


def main() -> None:
    try:
        target = Path("/output/entry.txt")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(ENTRY, encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
