# Prompts · Lab 50 Pewter Street

## Minimal

Use the pour-stream skill to pour an espresso shot down the hero and land it in a band of crema across the page.

## Recreate

Build a one-page site for Pewter Street, a made-up espresso roaster in Worcester, Massachusetts whose bags ship with their recipe and a grind to start from, as one HTML file with no build step: Tailwind v4 browser build, Lucide icons, Motion, a 12-column grid (8 on tablet, 4 on phone) with a G key that toggles a column overlay.

- Faces: Young Serif (400) for display, Figtree for text. Page `#efe5d6`, card `#faf5ec`, ink `#21150e`, soft text `#5e4a3c`, copper `#9c4a1c` for focus rings and the reply rule.
- Hero: "Your third shot is the good one." in columns 1 to 6 with "Espresso roasted on Pewter Street in Worcester. Every bag ships with its recipe and a grind to start from. Tell us how a shot tasted and we'll tell you the one thing to change." A counter card in columns 9 to 12: Harbor Blend, roasted five days ago, "18 g in, 36 g out, 26 to 30 seconds.", Finer and Coarser buttons around the grind number (starts at 11), a "Pull a shot" button, live seconds and grams, a verdict, one line of advice, a "Set grind to N" button and the last three shots.
- The pour: a canvas behind the hero. A stream falls from above the top edge down the gutter between columns 7 and 8 into an edge-to-edge band at the foot of the hero (the page's one grid break). Shot time `28 + (9 - grind) * 3.5` s, stop at 36 g. Beads during pre-infusion, then a rope whose color runs dark to hazel to blonde with noise striping, faster shots paler and wider, slower shots darker and thinner. Draw each run of slices as one path with a vertical gradient of their colors and a round shading overlay. The band fills to the grams that have landed, crema on top. Verdicts: under 26 s "Sour, N seconds." and go one finer; over 30 s "Bitter, N seconds." and go one coarser; else "That's the one." Grind 9 lands at 28 s, so the third shot of a fresh bag is right.
- Sections: "Two coffees, each with its recipe." (Harbor Blend $21, Kibira $24, each recipe as one serif line and an add button that counts in the nav bag); "Tell us how it tasted." with three messages and the one-line replies; a dark band "A fresh bag every two weeks." at $18 a bag; "Or bring your basket to the counter." with the address and hours.
- Footer: only "Built by Lupo" linked to https://humanlup.com.
- Reduced motion: no pour, the band and verdict land at once. Controls 44 px or more. On tablets and phones the stream starts under the nav.

## Remix

Keep the mechanism (a stream timed to a real process, each slice keeping the color and width of its moment, landing in an edge-to-edge band filled to the amount poured) and change the subject. Ideas: a honey farm whose hero pours a spoonful that darkens from spring to fall harvest; a taproom whose pour foams at the end and sets a head on the band; a resin studio pouring two tints that marble where they land; an hourglass maker whose sand runs grain by grain. Pick a new made-up brand with its own palette and face, its own curve and its own verdicts.
