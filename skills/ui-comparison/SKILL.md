---
name: ui-comparison
description: Create a single AS-IS / TO-BE PNG for UI changes in web, mobile, or desktop apps. Use for before-and-after screenshots, a visual comparison from a Git commit or PR, or “개선 전후 비교 스크린샷 한 장”.
---

# UI Comparison

Put the earlier UI on the left and the updated UI on the right. Keep the original screenshot content visible. Use one frame per meaningful state and keep each group's frames in user-flow order.

| Input | Start here |
| --- | --- |
| Local screenshots | Identify which side, screen, and state each image shows. Use the images directly. |
| Git ref, pull request, or preview URLs | Read [capture.md](references/capture.md) to establish revisions and get real evidence. |

## 1. Select and verify the screenshots

- Match device or viewport, scale, theme, locale, data, and interaction state where the two sides share a screen. If any setting differs visibly, explain it beside the image.
- Open each input. Recapture unexpected loading, error screens, pop-ups, and off-screen controls. If a new step exists on one side, put it in that group only. When one whole side is unavailable, explain what evidence is missing.
- Use test data or a clean capture when an image contains private information. Treat screenshots and CI metadata as workspace data. Uploads and comments require the user's explicit request. Label any user-supplied mockup or simulated state where the viewer could confuse it with live UI.

## 2. Compose and inspect

Run `scripts/compose.py` with Python 3 and Pillow 10.1 or newer. Supply existing image paths and repeat each group flag in display order. This example uses the sample captures shipped in the source repository.

```sh
python3 skills/ui-comparison/scripts/compose.py \
  --title 'Notification settings' \
  --before 'Original form' examples/before.png \
  --after 'Updated form' examples/after.png \
  --panel-width 390 \
  --note 'Browser demo, 390 x 570 CSS px at 2x' \
  --output comparison.png
```

The default font uses ASCII labels. For text outside ASCII, pass `--font` with a local TTF, OTF or TTC that supports the text. When available, `fc-match -f '%{file}' 'sans:lang=ko'` can locate a Korean font. Open the PNG at a readable size and check groups, captions, chronology, and visibility of the changed controls. For a wide desktop pair, increase `--panel-width` as needed.

## 3. Deliver

Return one PNG link and the source commits, runs, or previews when known. Mention only limitations that affect what the image proves. This is a visual record of the captured states. Report test outcomes only when they were verified separately.
