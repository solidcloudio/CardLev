# CardLev MakerWorld submission

Contest: [Master Challenge: Magnetic Levitation](https://makerworld.com/en/contests/172)

Deadline: December 6, 2026 at 23:59 UTC (4:59 PM Arizona time)

## Listing

### Title

CardLev — Levitating Graded Card Display

### Short description

A modular display that floats, lights and spins a graded trading card with the Bambu Lab ZC008 Magnetic Levitation DIY Kit.

### Full description

CardLev gets a favorite graded card off the shelf and into the air.

The ZC008 kit carries a printed cradle with a clear PSA insert. The kit's built-in light shines through the insert and into the slab, while the contact-free cradle turns with a gentle push to show both sides of the card.

The design solves three practical problems:

- **Balance:** six chambers under the cradle accept printed plugs. Start with six matching plugs, then replace the plug nearest the high side to trim a once-per-turn wobble. No loose metal weights are used near the magnetic system.
- **Modularity:** the slab holder is a separate drop-in insert. This release fits PSA slabs; inserts for other case formats can be added without redesigning the floating cradle.
- **Presentation:** the cradle narrows toward the magnetic float and the shell has a contrasting edge, making the air gap readable from across the room. A translucent insert carries the kit's light into the slab.

The model is designed around the Bambu Lab Magnetic Levitation DIY Kit (ZC008), including its base, magnetic float, built-in light and 12 V adapter. The levitation is functional rather than decorative: it is what lets the card float and spin freely.

### Assembly

1. Print the base shell, cradle, balance plugs and PSA insert using the settings in the supplied print profile.
2. With power disconnected, seat the ZC008 base in the shell, route the cable and keep all cooling vents open.
3. Seat the kit float in the underside of the cradle with its light aimed through the center opening.
4. Install six matching balance plugs, turn the cradle upright and drop in the clear PSA insert.
5. Add the slab on the bench. Weigh the complete floating assembly and do not exceed the kit's 200 g load limit.
6. Put the powered base on a level surface. Hold the cradle level, lower it slowly over the center and release it when the field supports it.
7. Give it a light spin. If the low side rotates with the card, remove the cradle and use the printed plugs to add weight on the high side. Change one position at a time.

Practice catching the field without the card first. Remove the cradle from the field before installing or adjusting any part.

### Safety note

Levitation requires continuous power. A power loss, impact or overload can make the cradle fall. Use it on a stable, level surface with a clear, short landing area. Keep the vents open, keep magnetic metal and loose magnets away, and do not adjust the assembly while it is floating.

### Bill of materials

- 1 × Bambu Lab Magnetic Levitation DIY Kit (ZC008)
- Black filament for the base shell, cradle and balance plugs
- Clear or translucent filament for the PSA insert
- 1 × PSA graded card for display

### Suggested tags

`magnetic levitation`, `ZC008`, `display stand`, `trading card`, `graded card`, `PSA`, `CardLev`, `CardFinity`

## Upload order

1. Upload `models/CardLev-H2D-111726.3mf` and the individual parts in `models/stl/`. The 3MF is a Bambu Studio project for the H2D, 0.4 mm nozzle, with seven plates and no sliced toolpaths.
2. Slice it in Bambu Studio, then upload that tested print profile with the per-plate settings.
3. Set ZC008 as the Maker's Supply bill-of-materials item.
4. Use `images/hero.jpg` as the cover.
5. Add `images/gap.jpg`, `images/angle.jpg`, `images/back.jpg` and `images/spin-poster.jpg` to the gallery.
6. Upload `images/spin.mp4` as the demonstration video if MakerWorld accepts MP4 in the listing flow.
7. Paste the listing copy above.
8. Select the Magnetic Levitation contest before publishing.
9. Choose the intended model license; do not accept a license without reviewing its sharing and commercial-use terms.
10. Preview every plate, image and link, then publish before the deadline.

## After publishing

The listing is live and entered in contest 172:

https://makerworld.com/en/models/3759978-cardlev-levitating-graded-card-psa-cgc-slabs#profileId-4327757

Published 10:18 AM Arizona time on December 6, 2026. The profile is “0.2mm layer, 2 walls, 15% infill,” seven plates, about 19.2 hours, PLA and PETG. The license on the model is MakerWorld Exclusive.

1. The homepage and build guide now use that model URL.
2. Confirm the entry shows on the contest page.
3. Use that URL in any social post.
4. Optional spotlight post: share the inspiration, balancing system and prototype video in MakerWorld Community with `#MaglevDesign` and `#Contests`, plus the direct model link.

## Sales

The site offers a printed kit for $49.95. The files are free on the MakerWorld listing above, under the MakerWorld Exclusive license, so the homepage no longer sells the files for $9.99 or points them at Thangs. The printed kit does not include the ZC008 or the rubber feet. Those links are the Bambu Lab store and Amazon ASIN B0DXH5D1FQ. Card checkout needs a Stripe Payment Link for the $49.95 kit; until that URL exists, the button emails info@cardfinity.app.

## Remaining hard blockers

- The MakerWorld profile is sliced and public. `models/CardLev-H2D-111726.3mf` in the repository is still the unsliced project.
- A signed-in MakerWorld session must pass the site's human-verification screen.
- `cardlev.com` currently resolves to GoDaddy infrastructure; deploying this repository requires access to the domain's hosting or DNS settings.
