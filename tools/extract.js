// Run in a browser tab open on any limitlesstcg.com page.
// Set IDS to the Limitless tournament ids to read (newest first), e.g. [587, 586].
// Returns JSON: [{tournament, date, players, decks:[{place, title, cards:[{count,name,set,number,type}]}]}]
const IDS = [587, 586];
const out = [];
for (const id of IDS) {
  const html = await fetch(`/tournaments/${id}/decklists`).then(r => r.text());
  const doc = new DOMParser().parseFromString(html, 'text/html');
  const head = [...doc.querySelectorAll('div')].map(d => d.textContent.replace(/\s+/g, ' ').trim())
    .find(t => /\d{4} • \d+ Players/.test(t) && t.length < 300) || '';
  const m = head.match(/(Regional|International|Special Event|Championships?|Cup)[^•]*?(\d{1,2}(?:st|nd|rd|th) \w+ \d{4}) • (\d+) Players • ([^•]+?)(?: Pairings| Roster|$)/);
  const decks = [...doc.querySelectorAll('.tournament-decklist')].map(t => {
    const d = t.querySelector('.decklist');
    return {
      place: parseInt(t.querySelector('.decklist-toggle').textContent),
      title: d.dataset.title,
      cards: [...d.querySelectorAll('.decklist-card')].map(c => ({
        count: +c.querySelector('.card-count').textContent,
        name: c.dataset.name, set: c.dataset.set, number: c.dataset.number, type: c.dataset.type
      }))
    };
  });
  out.push({ id, header: head.slice(0, 200), name: (doc.querySelector('title')?.textContent || '').replace(/ [-–].*$/, '').trim(), decks });
}
JSON.stringify(out);
