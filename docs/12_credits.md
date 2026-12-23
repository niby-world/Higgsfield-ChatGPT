# 12. Credits and budget

Prices from Higgsfield's guides, checked December 2026. Look at the price in the app before you generate, because these change.

| Thing | Credits |
| --- | --- |
| Video 480p | 1 per second |
| Video 1080p | 2.5 per second |
| Character image 1K | 1 |
| Character image 2K | 1.75 |
| Character image 4K | 2.75 |

A batch of 4 costs 4 times as much.

| Clip | 480p | 1080p |
| --- | --- | --- |
| 5 seconds | 5 | 12.5 |
| 10 seconds | 10 | 25 |
| 25 seconds | 25 | 62.5 |
| 45 seconds | 45 | 112.5 |

## Work it out

```
python tools/credits.py --seconds 10 --quality 480p --takes 3
python tools/credits.py --project examples/lantern_courier/project.json
```

## Spend less
1. Test at 480p. Pay for 1080p when timing and design are settled.
2. Test 3 to 5 seconds of the hard part, not the whole scene.
3. Finish the character sheet first. A bad sheet ruins every clip after it.
4. Plan 2 to 4 takes per scene. Expecting one perfect take is how budgets break.
5. If you have Unlimited models, use them on the website. They do not apply in ChatGPT.
6. Two failed takes with the same problem means the prompt is wrong. Stop and rewrite.

Next: [Fixing problems](13_fixing_problems.md)
