import os
from pathlib import Path

ENTRY = """Seven-Day Desk-Break Plan (max 5 min/day, no equipment)
Safety: move gently, never force; stop if dizzy, in pain, or numb.
Day 1 Neck & Eyes (4 min): chin tucks 8x, ear-to-shoulder stretch 20s per side, look 6 metres away for 20s, blink slowly 10x.
Day 2 Shoulders (4 min): shoulder rolls 10x each direction, clasp hands behind back for chest opener 30s, wall angels 8x.
Day 3 Wrists & Hands (3 min): prayer stretch 20s, reverse prayer 20s, spread fingers wide 10x, shake hands loose 15s.
Day 4 Posture Reset (5 min): sit tall, feet flat; glute squeezes 10x5s, seated marching 30s, shoulder-blade squeezes 10x.
Day 5 Hips & Legs (5 min): stand holding desk; calf raises 12x, mini squats toward chair 8x, hip-flexor stretch 30s per side.
Day 6 Back & Breathing (4 min): seated cat-cow 8x, side bends 20s per side, box breathing 4-4-4-4 for 4 rounds.
Day 7 Full Reset (5 min): walk 1 min, gentle neck half-circles 5x, chest opener 30s, rest eyes 20s, 6 slow breaths. Repeat weekly."""


def validate(text: str) -> None:
    """Guard the plan's structure so a future edit cannot drop a day."""
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} out of range"
    assert "Safety:" in text, "safety note missing"
    for day in range(1, 8):
        assert f"Day {day} " in text, f"Day {day} missing"


def main() -> None:
    text = ENTRY.strip()
    validate(text)
    out_dir = Path("/output") if os.path.isdir("/output") and os.access("/output", os.W_OK) else Path("./output")
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "entry.txt"
    path.write_text(text + "\n", encoding="utf-8")
    print(f"wrote {path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
