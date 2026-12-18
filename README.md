# binderbuddy-data

Deck Ideas list for the Binder Buddy app.

The app downloads `decks.json` each time it opens. To change the Deck Ideas
your nephews see, edit `decks.json` here — no App Store update needed.

- `updated` — the date shown in the app ("Updated Dec 18, 2026").
- `format` — the Standard format the lists are for.
- `decks` — each deck's `name`, `note` (where it placed), `place`, `date`
  (yyyy-MM-dd) and `list` (the decklist in Pokémon TCG Live / Limitless text format).

If the file is ever broken or missing, the app keeps the last good list.
Lists come from tournament results on Limitless TCG.
