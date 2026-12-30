"""One-sentence excuse spoken by the bus itself.

Candidate notes (Gemini, gemini-3.5-flash, 8 candidates; first call
returned 503 high demand, retry succeeded):
- Six minutes late because a rider paid a two-dollar fare in sticky dimes.
- Center doors jammed shut by a double stroller full of organic kale.
- A teenager pulled the stop cord forty-two times and broke the bell.
- Mirror blinded by a banker's gold watch; waving mistaken for wasp-swatting.
- Worn brakes screech like a dying pterodactyl, sparing everyone the trauma.
- Seats full of high schoolers eating smelly corn chips.
- Kneeling suspension stuck down, chin dragging along the asphalt.
- Iced coffee splashed on the console, voice system screaming about rain.

Chosen direction: merge the schedule grievance with the stroller-blocked
doors, then land the punchline on the forty commutes already aboard
outweighing the one waiting at the stop.
"""

import os

ENTRY = (
    "Sorry I sailed past while you waved like a flag, but I am nine "
    "minutes behind a timetable written by optimists, my doors are "
    "wedged by a double stroller and a bag of oranges, and the forty "
    "commutes already sweating inside me simply outvoted yours."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
