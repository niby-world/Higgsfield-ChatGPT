# The Lantern Courier

A 70-second anime short, planned from idea to final edit.

**Story:** On the night the lighthouse goes dark, a young courier has to carry one small flame through a storm, so she uses the lantern her late father left her as the light itself.

**Feeling at the end:** relief.

## Read in this order
1. `script.fountain`: the script. You can upload it to Anime Studio.
2. `characters.md` and `places.md`: sheet prompts.
3. `scenes/`: six finished video prompts.
4. `edit_plan.md`: how it goes together.

`project.json` holds everything the scene prompts are built from. Change a character there, then run:

```
python tools/build_prompts.py examples/lantern_courier
```

## Budget
Four tries per sheet at 2K, two 480p tests and two 1080p finals per scene:

| Part | Credits |
| --- | --- |
| 7 sheets x 4 tries | 49 |
| Tests at 480p | 140 |
| Finals at 1080p | 350 |
| **Total** | **539** |

With two finals per scene and no wasted takes, this fits inside 1,200 credits. Real projects usually need spare credits, so plan extra.

## Which scene to test first
Scene 04. It has the storm, the jump and the most movement. If it does not work, simplify it before paying for the others.
