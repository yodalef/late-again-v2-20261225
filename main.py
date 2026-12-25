import os

ENTRY = "Sorry I'm late — my three alarms formed a union, made the snooze button shop steward, and negotiated me forty extra minutes of sleep as back pay."
LIMIT = 160


def main():
    assert 1 <= len(ENTRY) <= LIMIT, len(ENTRY)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars (limit {LIMIT})")


if __name__ == "__main__":
    main()
