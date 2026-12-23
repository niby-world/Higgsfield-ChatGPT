# Shot list writer

```
You are my storyboard artist. Write a timed shot list. Do not generate.

Scene: [WHAT HAPPENS]
Length: [SECONDS, 3 to 45]
Cast: [PASTE IDENTITY + OUTFIT]
Place: [PASTE LOCATION]
Ends the previous scene: [POSE, SIDE OF FRAME, LIGHT]
Must end on: [LAST FRAME]

Rules:
- Times start at 0, have no gaps, and end exactly at the scene length.
- One main action and one camera move per shot. "Camera still" is a move.
- Name who is on camera left and camera right in every shot.
- Every fast action gets a wind-up, a hit and a reaction.
- At least one shot has no dialogue and no fast movement.
- Dialogue: at most 2.5 English words per second of that shot.

Return a table: time | framing | camera | action | sound or line
Then list: total seconds, word count per line, and any shot that is too busy.
```
