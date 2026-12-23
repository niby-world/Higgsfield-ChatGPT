"""Work out Higgsfield Anime Studio credits before you spend them.

    python tools/credits.py --seconds 10 --quality 480p --takes 3
    python tools/credits.py --project examples/lantern_courier/project.json

Prices were checked in December 2026. Update RATES if Higgsfield changes them.
"""
import argparse
import json

RATES = {"480p": 1.0, "1080p": 2.5}
IMAGES = {"1K": 1.0, "2K": 1.75, "4K": 2.75}


def video(seconds, quality, takes=1):
    if not 3 <= seconds <= 45:
        raise ValueError("a scene must be 3 to 45 seconds long")
    if takes < 1:
        raise ValueError("takes must be 1 or more")
    return seconds * RATES[quality] * takes


def project_plan(project, test_takes=2, final_takes=2, sheet_takes=4):
    """Sheets at 2K, tests at 480p, finals at 1080p."""
    seconds = [scene["seconds"] for scene in project["scenes"]]
    sheets = (len(project["cast"]) + len(project["places"])) * sheet_takes * IMAGES["2K"]
    tests = sum(video(s, "480p", test_takes) for s in seconds)
    finals = sum(video(s, "1080p", final_takes) for s in seconds)
    return {"sheets": sheets, "tests": tests, "finals": finals, "total": sheets + tests + finals}


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--seconds", type=float)
    parser.add_argument("--quality", choices=RATES, default="480p")
    parser.add_argument("--takes", type=int, default=1)
    parser.add_argument("--project")
    args = parser.parse_args()
    if args.project:
        with open(args.project, encoding="utf-8") as file:
            plan = project_plan(json.load(file))
        for name, credits in plan.items():
            print(f"{name:<8}{credits:>8g} credits")
    elif args.seconds is not None:
        try:
            print(f"{video(args.seconds, args.quality, args.takes):g} credits")
        except ValueError as error:
            parser.error(str(error))
    else:
        parser.error("use --seconds or --project")


if __name__ == "__main__":
    main()
