#!/usr/bin/env python3
"""The Seriously Upgraded Fried Rice Recipe.

Writes the complete recipe entry to /output/entry.txt.
Pure text entry: nothing is cooked, nothing is bought.
Run: python3 main.py
"""

import os
import stat

RECIPE = """THE SERIOUSLY UPGRADED FRIED RICE
Golden Miso-Butter Fried Rice with Crispy Spam, Charred Sweetcorn
and Garlic-Chilli Crunch

One plain bowl of leftover rice, rebuilt into the fried rice you
crave at 11 pm: smoky, buttery, savoury-sweet, with crisp-edged
meat, jammy egg ribbons and grains that stay separate. No special
equipment beyond a wok or a large frying pan.

Serves: 2 as a main, 4 as a side
Total time: 25 minutes (10 minutes prep, 15 minutes cooking)
Difficulty: beginner-friendly. If you can fry an egg, you can
make this.

============================================================
INGREDIENTS (exact amounts)
============================================================

RICE
- 400 g cooked jasmine rice, day-old and chilled overnight
  (about 2 1/2 cups cooked; cook 180 g / 1 cup raw rice the
  day before)

THE SAUCE (mix together in a small bowl before you start)
- 1 tablespoon (15 ml) light soy sauce
- 1 teaspoon (5 ml) dark soy sauce (for colour)
- 1 tablespoon (15 ml) oyster sauce
- 1 tablespoon (15 ml) mirin
- 1 teaspoon (5 g) white miso paste
- 1 teaspoon (5 ml) toasted sesame oil
- 1/2 teaspoon (2 g) white pepper
- 1 teaspoon (4 g) sugar

PROTEIN
- 150 g Spam, cut into 1 cm cubes (about 1 cup)
- 3 large eggs (about 150 g total), beaten with a pinch of salt

VEGETABLES
- 80 g frozen sweetcorn kernels (about 1/2 cup)
- 80 g frozen peas (about 1/2 cup)
- 1 small carrot (60 g), peeled and diced into 5 mm cubes
- 2 spring onions, thinly sliced (greens and whites kept apart)

AROMATICS
- 4 garlic cloves (12 g), finely minced
- 1 tablespoon (8 g) fresh ginger, finely grated
- 1 tablespoon (15 g) chilli crisp, plus extra to serve

FAT AND FINISHING
- 2 tablespoons (30 ml) neutral oil (peanut or vegetable)
- 1 tablespoon (15 g) unsalted butter
- 1 teaspoon (5 ml) rice vinegar, to finish
- Extra spring-onion greens and chilli crisp, to serve

============================================================
METHOD (step by step, with times and heat levels)
============================================================

PREP (10 minutes, no heat)
1. Mix the sauce: whisk the light soy, dark soy, oyster sauce,
   mirin, miso, sesame oil, white pepper and sugar in a small
   bowl until the miso dissolves. Set beside the stove.
2. Break the cold rice apart with wet hands until every grain
   is separate. Cold, clumpy rice is the number one cause of
   soggy fried rice; do this now, not in the pan.
3. Beat the eggs with a pinch of salt. Dice the Spam, mince
   the garlic, grate the ginger, dice the carrot and slice the
   spring onions. Put everything within arm's reach: once the
   wok is hot, there is no time to chop.

STEP 1 - Crisp the Spam (3 minutes, high heat)
4. Heat 1 tablespoon of oil in a wok or large pan over high
   heat until it shimmers and just starts to smoke, about
   1 minute. Add the Spam in a single layer. Do not stir for
   90 seconds; let the cubes brown and crisp on one side.
   Toss once and fry 90 seconds more until golden at the
   edges. Scoop out and set aside, leaving the fat in the pan.

STEP 2 - Char the sweetcorn (2 minutes, high heat)
5. With the pan still on high heat, add the sweetcorn in a
   single layer. Leave it untouched for 60 seconds until some
   kernels blacken at the edges, then toss and fry 60 seconds
   more. Remove and set aside with the Spam. Charred corn is
   the smoky-sweet surprise that makes this rice taste like
   it came off a street wok.

STEP 3 - Make the egg ribbons (1 minute, medium-high heat)
6. Lower the heat to medium-high. Add 1 teaspoon of oil and
   pour in the beaten eggs. Let them set for 20 seconds, then
   push gently with a spatula into large, soft ribbons for
   40 seconds. Take them out while they are still slightly
   glossy and underdone; they finish cooking in the rice.
   Overcooked egg turns rubbery and grey.

STEP 4 - Bloom the aromatics (1 minute, medium-high heat)
7. Add the remaining oil and the butter to the pan. When the
   butter foams, add the garlic, ginger and the white parts
   of the spring onions. Stir-fry for 45 to 60 seconds until
   fragrant and just golden. Do not let the garlic brown past
   pale gold, or it turns bitter.

STEP 5 - Fry the rice (4 to 5 minutes, highest heat)
8. Turn the heat to its highest setting. Add the carrot and
   peas and stir-fry for 30 seconds. Tip in all the rice and
   the chilli crisp. Spread the rice out, press it flat
   against the pan, and leave it alone for 60 seconds so the
   grains touching the metal toast and pick up wok hei, the
   smoky breath of the wok. Then toss, spread flat again,
   and repeat twice more, about 3 minutes total. The rice
   should hiss and jump, never steam.
9. Pour the sauce around the edges of the pan, not on top of
   the rice, and toss for 60 seconds until every grain is
   evenly golden and the sauce has evaporated. The pan should
   look almost dry.

STEP 6 - Bring it together (2 minutes, high heat)
10. Return the Spam, sweetcorn and egg ribbons to the pan.
    Toss for 60 seconds to warm everything through. Kill the
    heat, splash in the rice vinegar and toss once more. The
    vinegar lifts the butter and soy the way lemon lifts
    fish. Taste and add a pinch more salt only if needed;
    the soy and miso already carry the salt.
11. Serve immediately in warm bowls, scattered with spring
    onion greens and an extra spoon of chilli crisp.

============================================================
TWO VARIATION IDEAS
============================================================

1. LAP CHEONG AND PRAWN (richer, restaurant-style)
   Swap the Spam for 100 g lap cheong (Chinese sausage),
   sliced on the diagonal, and 120 g raw prawns. Fry the
   lap cheong exactly as the Spam in Step 1 so its fat
   renders into the pan, then fry the prawns for 90 seconds
   per side until pink before you start the egg. The
   sausage fat replaces the butter; skip the butter and
   keep everything else the same.

2. MUSHROOM AND MISO, VEGETARIAN (deepest umami)
   Swap the Spam and eggs for 200 g king oyster mushrooms,
   torn into strips, and one extra teaspoon of miso in the
   sauce. Fry the mushrooms in a dry pan over high heat
   for 3 minutes until they brown and shrink, then add the
   oil and proceed from Step 4. Finish with a soft-yolked
   fried egg on top of each bowl instead of egg ribbons.

============================================================
THREE TIPS FOR GRAINS THAT STAY SEPARATE, SMOKY
AND NEVER SOGGY
============================================================

1. USE COLD, DAY-OLD RICE. Freshly cooked rice holds too
   much steam and collapses into mush. Cook it the day
   before, chill it uncovered in the fridge overnight, and
   break the clumps apart with wet hands before it touches
   the pan. This one change fixes most soggy fried rice.

2. LET THE RICE SIT, DO NOT STIR IT TO DEATH. Constant
   stirring cools the pan and steams the rice. Spread the
   rice flat, press it down, and leave it untouched for a
   full 60 seconds so the bottom layer toasts and smokes.
   That stillness is where wok hei comes from.

3. SAUCE AROUND THE EDGES, AT THE END. Pouring sauce
   straight onto the rice drowns it. Pour it around the
   hot rim of the pan so it sizzles, reduces and coats the
   grains instead of pooling. Measure the sauce exactly;
   extra splashes of soy are the fastest way to a wet,
   salty pan of mush.

============================================================
WHY THIS IS AN UPGRADE, NOT JUST FRIED RICE
============================================================

Plain fried rice is rice plus soy plus egg. This version
rebuilds every layer: miso and butter give the sauce a
round, savoury depth soy alone cannot reach; charred corn
adds smoky sweetness; crisped Spam adds salty crunch;
chilli crisp adds heat and texture; and the vinegar finish
keeps the richness from getting heavy. Every ingredient
earns its place, every step has a reason, and a beginner
can follow it start to finish in 25 minutes.
"""

OUTPUT_PATH = "/output/entry.txt"


def main():
    text = RECIPE
    if not text.strip():
        raise SystemExit("recipe text is empty")
    data = text.encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "wb") as f:
        f.write(data)
    os.chmod(OUTPUT_PATH, 0o644)
    # Read back and verify byte-for-byte.
    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    if written != data:
        raise SystemExit("verification failed: /output/entry.txt differs from recipe text")
    mode = stat.S_IMODE(os.stat(OUTPUT_PATH).st_mode)
    if mode != 0o644:
        raise SystemExit("verification failed: mode is %o, expected 0644" % mode)
    print("wrote %s (%d bytes, mode %04o, verified byte-for-byte)" % (OUTPUT_PATH, len(data), mode))


if __name__ == "__main__":
    main()
