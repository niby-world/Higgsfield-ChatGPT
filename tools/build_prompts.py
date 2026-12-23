"""Turn a project.json into full scene prompts.

    python tools/build_prompts.py examples/lantern_courier

Character and place text lives in project.json once, so every scene uses the exact
same words. The script stops if shot times have gaps or a name is unknown.
"""
import json
import sys
from pathlib import Path


def check(project):
    problems = []
    for scene in project["scenes"]:
        name, length, clock = scene["id"], scene["seconds"], 0
        if not 3 <= length <= 45:
            problems.append(f"{name}: length must be 3 to 45 seconds")
        for start, end, *_ in scene["shots"]:
            if start != clock or end <= start:
                problems.append(f"{name}: shot {start}-{end}s should start at {clock}s")
            clock = end
        if clock != length:
            problems.append(f"{name}: shots end at {clock}s, scene is {length}s")
        for who in scene["cast"]:
            if who not in project["cast"]:
                problems.append(f"{name}: unknown character {who}")
        if scene["place"] not in project["places"]:
            problems.append(f"{name}: unknown place {scene['place']}")
        if len(scene["cast"]) + 1 > 10:
            problems.append(f"{name}: more than 10 references")
    return problems


def build(project, scene):
    refs = [f"Image {n}: character sheet of {who}." for n, who in enumerate(scene["cast"], 1)]
    refs.append(f"Image {len(refs) + 1}: the place, {scene['place']}.")
    cast = []
    for who, state in scene["cast"].items():
        person = project["cast"][who]
        cast.append(f"{who}: {person['identity']}\nWearing: {person['outfit']}\nState: {state}")
    shots = [f"{a}-{b}s: {frame} {action} Sound: {sound}" for a, b, frame, action, sound in scene["shots"]]
    s = scene["settings"]
    parts = [
        ("FORMAT", f"{scene['seconds']} seconds, {project['shape']}, {s['frame_rate']} frames per second, {project['language']} dialogue."),
        ("LOOK", project["look"]),
        ("REFERENCES", "\n".join(refs)),
        ("CAST", "\n\n".join(cast)),
        ("PLACE", project["places"][scene["place"]]),
        ("START FRAME", scene["start"]),
        ("TIMED SHOTS", "\n".join(shots)),
        ("END FRAME", scene["end"]),
        ("AVOID", project["avoid"]),
    ]
    body = "\n\n".join(f"{title}\n{text}" for title, text in parts)
    return (
        f"# Scene {scene['id']}: {scene['title']}\n\n"
        f"**What it is for:** {scene['purpose']}\n\n"
        f"| Genre | Tempo | Frame rate | Color | Cost 480p | Cost 1080p |\n| --- | --- | --- | --- | --- | --- |\n"
        f"| {s['genre']} | {s['tempo']} | {s['frame_rate']} | {s['color']} | {scene['seconds']} | {scene['seconds'] * 2.5:g} |\n\n"
        f"```\n{body}\n```\n\n**Watch out for:** {scene['risk']}\n"
    )


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    folder = Path(sys.argv[1])
    project = json.loads((folder / "project.json").read_text(encoding="utf-8"))
    problems = check(project)
    if problems:
        sys.exit("\n".join(problems))
    out = folder / "scenes"
    out.mkdir(exist_ok=True)
    for scene in project["scenes"]:
        (out / f"scene_{scene['id']}.md").write_text(build(project, scene), encoding="utf-8")
    print(f"wrote {len(project['scenes'])} prompts to {out}")


if __name__ == "__main__":
    main()
