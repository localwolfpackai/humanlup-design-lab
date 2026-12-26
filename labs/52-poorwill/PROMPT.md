# Prompts · Lab 52 Poorwill

## Minimal

Use the split-flap-drum skill to make a departures board the hero, with a headline that flips to the train you pick.

## Recreate

Build a one-page site for Poorwill, a made-up company running overnight sleeper trains out of Oakland and Los Angeles, as one HTML file with no build step: Tailwind v4 browser build, Lucide icons, Motion, a 12-column grid (8 on tablet, 4 on phone) with a G key that toggles a column overlay.

- Faces: Antonio (600) for flaps and headings, Hanken Grotesk for text. Night `#0d1220`, housing `#070a12`, cream `#efe6d2`, soft text `#aab1c3`, lamp amber `#f2b04a` with `#1a1206` on it.
- Nav: a moon icon and "Poorwill", links Cabins and The night, a live Oakland clock on desktop, an amber "Book a berth" button.
- Hero, edge to edge: "Fall asleep in" over 11 big split-flap cells reading OAKLAND, "Wake up in" over 11 cells reading PORTLAND, then "Leaves Oakland at 21:40 from platform 2. Off in Portland at 07:55, after coffee." Below, "Tonight", a From Oakland and From Los Angeles switch, and four trains as buttons. Each has time (5 cells), destination (11), arrival (5), status (10). Oakland: 21:40 Portland 07:55 Boarding; 22:15 Los Angeles 07:30 On time; 22:50 Reno 06:45 Last cabin; 23:20 San Diego 09:10 On time. Los Angeles: 21:55 Oakland 07:20 Boarding; 22:30 Tucson 07:45; 23:05 Las Vegas 06:50; 23:40 Flagstaff 08:15 Last cabin.
- The flaps turn forward through the drum `" A to Z, 0 to 9, colon, period, hyphen"` one flap at a time, 46 ms a flap, staggered by cell and row. Picking a train rolls the second word to its destination and turns that destination amber. Switching origin turns the whole board. Under 760 px each train takes two lines.
- Sections: "Two ways to sleep." (Roomette $219 and Cabin for two $389, four lines each with icons); "Oakland to Portland, one night." as five times from 21:40 to 07:55; an amber panel "We go slow on purpose." about parking on a siding so nobody wakes at four; "Book by six for tonight." with the desk number, both platforms and a hold form (train, night, berth) that answers in one line.
- Footer: only "Built by Lupo" linked to https://humanlup.com.
- Reduced motion: every flap lands at once. Rows and controls 44 px or more.

## Remix

Keep the mechanism (cells that turn forward through an ordered drum to their target, staggered so a change ripples, sized from the grid, with rows as buttons that drive a big flapped headline) and change the subject. Ideas: a ferry line whose board flips to the island you picked; a restaurant pass where the ticket rail flips as each course fires; a wine bar whose board turns over to tonight's six pours at five o'clock; a venue whose board flips the next band's name and set time. Pick a new made-up brand with its own palette, flap colors and drum.
