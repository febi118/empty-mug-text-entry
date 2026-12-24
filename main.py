# Candidates considered:
# 1. it's me, your mug, 3pm: empty since 10, you've lifted me twice hoping coffee respawned. please refill me before i apply for a job as a pen holder.
# 2. 3pm. your mug here: empty since the meeting, lifted twice like coffee respawns, now auditioning as a pen holder. refill me and save us both.
# 3. hi, it's ur mug, 3pm check-in: i'm empty, you're blinking at a spreadsheet like it owes you money. refill me and we'll call it productivity.
# 4. it's your mug texting at 3pm: empty since lunch, emotionally a coaster now. pour coffee in me before you ask the printer for a hug.
# Picked #1: mug identifies itself first, specific physical gag (lifted twice / respawn),
# explicit refill plea, and the pen-holder career twist lands at the end.
import os

TEXT = (
    "it's me, your mug, 3pm: empty since 10, you've lifted me twice "
    "hoping coffee respawned. please refill me before i apply for a "
    "job as a pen holder."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
