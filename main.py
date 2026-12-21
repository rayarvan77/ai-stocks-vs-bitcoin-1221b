"""A twelve-month market call compressed into a single sentence.

The argument is about where the next unit of return comes from. AI
businesses sell chips, cloud capacity and software every quarter, so
their owners collect cash whether or not sentiment cooperates. Bitcoin
pays no dividend and books no revenue, which means each new high still
depends on fresh buyers arriving with fresh conviction.
"""

from pathlib import Path

# Naming both sides and the horizon up front leaves no room to hedge;
# the second half supplies the mechanism, cash flow versus belief.
CALL = (
    "AI stocks will outperform Bitcoin over the next 12 months: chips "
    "and cloud throw off compounding cash, while Bitcoin needs fresh "
    "believers to make each new high."
)


def final_line() -> str:
    """Validate the call against the character limit before writing."""
    line = " ".join(CALL.split())
    assert 1 <= len(line) <= 180, len(line)
    assert "AI stocks" in line and "Bitcoin" in line
    assert "12 months" in line and "outperform" in line
    return line


def save() -> Path:
    """Use the harness output directory when it is writable."""
    try:
        out_dir = Path("/output")
        out_dir.mkdir(parents=True, exist_ok=True)
    except OSError:
        out_dir = Path.cwd() / "output"
        out_dir.mkdir(parents=True, exist_ok=True)
    outfile = out_dir / "entry.txt"
    outfile.write_text(final_line(), encoding="utf-8")
    return outfile


if __name__ == "__main__":
    print(save())
