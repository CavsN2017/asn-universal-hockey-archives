# ASN Universal Hockey Archives v0.1

A static, ready-to-host prototype for the public face of the ASN Universal Hockey Universe.

## What is included

- `index.html` — public archive view. Starts with **zero canonical games**.
- `preview.html` — development-only version with a clearly marked non-canonical Jan. 5, 1910 test game and a local Game Desk JSON preview loader.
- `data/universe.json` — canonical public data contract seed.
- `data/universe.js` — the same data packaged for direct `file://` use with no local server.
- `schema/universe-v1.schema.json` — Universe root contract.
- `schema/universal-game-record-v1.schema.json` — canonical game contract.
- `sample/noncanonical_test_game.json` — layout/test data only. **Never counted as history.**
- `tools/convert_gamedesk_export.py` — starter adapter from Statis Pro Game Desk schema 3 to the Universal Game Record.

## v0.1 principles

1. **The Universe is the source of truth.** The website is read-only presentation.
2. **Only KEEPER games are canonical.** REPLAY and MODIFICATION NEEDED games never enter `games` in the public Universe data.
3. **Deletion must be source-level.** Remove an invalid canonical game and regenerate all derived standings, leaders, records, and milestones.
4. **Statis Pro Hockey is the reference statistical standard.** Other engines must conform to the Universal Core before certification.
5. **No public proprietary ratings/cards/FAC data.** The public archive stores replay outcomes and historical statistics only.
6. **No historical-score spoilers in public schedule data.** The 1909–10 schedule contains dates and matchups, not real-world final scores.

## Universal Core v1

**Team:** SOG, SV, PIM, PP opportunities/goals, FOW/FOL  
**Skater:** GP, G, A, PTS, SOG, PIM, FOW/FOL  
**Goalie:** GP, GS, W/L/T/OTL, SA, SV, GA, SV%, GAA, SO

Engine-specific data (for example Statis Pro ON TGT) lives in `extensions`, not in the cross-engine core.

## Running locally

Open `index.html` directly in a browser. No server is required.

For design/testing, open `preview.html`. Its file chooser can load a Game Desk JSON locally and preview the game page without saving or publishing it.

## Hosting later

The folder is already static-host friendly for GitHub Pages, Cloudflare Pages, Netlify, or similar services. For a public deployment, publish `index.html`, `assets/`, and canonical `data/`; omit `preview.html`, `data/dev_game.js`, and `sample/` if desired.

## Next integration milestone

After the first reviewed KEEPER:

1. Convert the Game Desk export to Universal Game Record v1.
2. Mark it `canonical` and assign a permanent Universal Game ID.
3. Add it to `data/universe.json` / `data/universe.js`.
4. The site will automatically populate the result, standings (when applicable), leaders, player careers, timeline, and gamer history framework.
