# Easy PIL examples

Ten static designs and a looping GIF. Each preview links to its Python source.
The scripts use the fonts bundled with Easy PIL and the images in [assets/](assets/).
Keep that directory next to the scripts to run them offline.

From the repository root, install Easy PIL 0.9.1 or later and run the weather card.

```bash
python -m pip install "easy-pil>=0.9.1"
python examples/weather_card.py
```

The script saves [weather_card.png](outputs/weather_card.png). To render the full gallery, run this in a POSIX shell.

```bash
for example in examples/*.py; do python "$example"; done
```

## [Weather card](weather_card.py)

Set the daily highs, lows and conditions in `forecast`. Each day uses a fixed-width cell, and `Row` centers the temperatures under icons drawn with shapes and a gradient mask.

[![Weather card](outputs/weather_card.png)](weather_card.py)

## [Music card](music_card.py)

Use an album cover twice. Blur a copy for the background, then layer the sharp sleeve over a vinyl record. Change `ELAPSED` to move the color boundary along the waveform.

[![Music card](outputs/music_card.png)](music_card.py)

## [Profile card](profile_card.py)

Crop an avatar from a portrait sheet, fit the member name with `overflow="shrink"`, and arrange four statistics with `Grid`. The XP total controls the progress bar.

[![Profile card](outputs/profile_card.png)](profile_card.py)

## [Event ticket](event_ticket.py)

Draw a concert ticket with a perforated stub. The rosette uses rotated ellipses rendered at twice the display size for smoother lines. Change `ARTIST` and `SERIAL` to personalize the ticket.

[![Event ticket](outputs/event_ticket.png)](event_ticket.py)

## [Leaderboard](leaderboard.py)

Sort members by distance and scale each bar against the leader. Each row pairs a circular portrait with a name and hike count. `Column` sizes the board to the number of members.

[![Leaderboard](outputs/leaderboard.png)](leaderboard.py)

## [Stats dashboard](stats_dashboard.py)

Change the minutes for each day and the weekly goal. The chart highlights the most active day and draws a progress ring from the same data.

[![Stats dashboard](outputs/stats_dashboard.png)](stats_dashboard.py)

## [Welcome banner](welcome_banner.py)

Fade one side of the landscape with a transparent gradient. `Column` stacks the greeting and member name, and the font shrinks to fit longer names.

[![Welcome banner](outputs/welcome_banner.png)](welcome_banner.py)

## [Crypto ticker](crypto_ticker.py)

Map evenly spaced sample prices to chart coordinates. Close the line with a gradient polygon to shade the area underneath. The displayed price and percentage change come from the sample data.

[![Crypto ticker](outputs/crypto_ticker.png)](crypto_ticker.py)

## [Effects showcase](effects_showcase.py)

Compare Duotone, Glitch, Pixelate, Sketch and Thermal on copies of one photograph. Each caption stays with its image in a `Column`, and `Grid` arranges the six tiles.

[![Effects showcase](outputs/effects_showcase.png)](effects_showcase.py)

## [Quote card](quote_card.py)

Measure the wrapped quote with `measure_text_box()` to center it above the trees. Position the signature relative to `last_text_bbox` so it follows the final line.

[![Quote card](outputs/quote_card.png)](quote_card.py)

## [Animated GIF bonus](animated_gif.py)

Draw the static portrait once, then animate the arcs, stars and highlight over 40 frames. `GifEditor` adds the member name to every frame when saving the two-second loop.

[![Animated GIF](outputs/animated_gif.gif)](animated_gif.py)
