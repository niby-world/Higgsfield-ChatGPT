# Higgsfield + ChatGPT: make your own anime

A complete beginner-friendly guide by [niby-world](https://github.com/niby-world) to planning anime in ChatGPT and making it with Higgsfield Anime Studio.

It covers the whole path: connecting the two, finding a story, designing characters, writing prompts, making clips, and joining them into a short film.

## Start here

| You want to | Open |
| --- | --- |
| Connect ChatGPT to Higgsfield | [docs/01](docs/01_connect_chatgpt.md) |
| Make a clip in the next few minutes | [docs/02](docs/02_first_clip_in_chatgpt.md) |
| Copy a finished prompt | [prompts/genres](prompts/genres/README.md) |
| Borrow a character | [Character bank](prompts/character_bank.md) |
| Start with a small project | [Last Stop, Moon Street](examples/last_stop_moon_street/README.md) |
| See a bigger project | [The Lantern Courier](examples/lantern_courier/README.md) |
| Build a prompt by filling in a form | [Higgsfield Prompt Builder](https://github.com/niby-world/Higgsfield-Prompt-Builder) |
| Fix something that looks wrong | [docs/13](docs/13_fixing_problems.md) |

**Before you generate anything in ChatGPT**, paste the [credit guard](prompts/chatgpt/00_credit_guard.md). Clips made through ChatGPT always spend credits, even if your plan has Unlimited models.

## The short version

1. Plan the story in ChatGPT.
2. Design each character once and save the sheet.
3. Make each place with nobody in it.
4. Write scenes with exact seconds: one action and one camera move per shot.
5. Test at 480p. Change one thing at a time.
6. Make the good ones again at 1080p.
7. Cut them together and add music and titles in an editor.

## What's inside

```
docs/        14 guides in reading order, plus experiments and a glossary
prompts/
  chatgpt/   8 helpers to paste into ChatGPT
  genres/    8 complete scene prompts
  character_bank.md  12 original characters
  location_bank.md   10 places
  camera_moves.md, movement_phrases.md, look_blocks.md
examples/
  lantern_courier/   a 70-second short, fully planned
  last_stop_moon_street/   a 53-second short, the easier first project
  chatgpt_session/   what a planning chat looks like
  vertical_short/    a 15-second 9:16 clip
templates/   blank sheets, scene prompt, continuity and take logs
tools/       credit calculator and prompt builder
tests/       checks for the tools
```

## Tools

Python 3.8 or newer, nothing to install.

```
python tools/credits.py --seconds 10 --quality 1080p --takes 3
python tools/build_prompts.py examples/lantern_courier
python -m unittest discover tests
```

## Good to know

- Settings and prices were checked on December 23, 2026. Anime Studio is new, so check the app if something looks different. See [SOURCES.md](SOURCES.md).
- The example prompts have not been generated yet. Expect to adjust them.
- Unofficial guide, not affiliated with Higgsfield or OpenAI. Written with help from Claude.
