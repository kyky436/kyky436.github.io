document.querySelectorAll(".filters").forEach(group => group.hidden = false);
const filters = [...document.querySelectorAll('[data-filter]')];
const cards = [...document.querySelectorAll('[data-category]')];
filters.forEach(btn => btn.addEventListener('click', () => {
  const choice = btn.dataset.filter;
  filters.forEach(b => b.setAttribute('aria-pressed', String(b === btn)));
  cards.forEach(card => { card.hidden = choice !== 'all' && !card.dataset.category.split(' ').includes(choice); });
}));

const review = document.querySelector('#review');
review?.addEventListener('click', () => {
  const linked = review.getAttribute('aria-pressed') !== 'true';
  review.setAttribute('aria-pressed', String(linked));
  review.textContent = linked ? 'Undo link' : 'Accept link';
  document.querySelector('#link-state').textContent = linked
    ? '01 Illustration → applied to → 02 T-shirt · Both originals retained'
    : 'Two source records · Link awaiting review';
});

const notes = [
  ['A creator’s name can travel with a sticker even when their legal identity stays private.', 'describing an image', 2],
  ['An archive can keep a source and its interpretation separate, even when they refer to the same object.', 'naming a source', 0],
  ['Alt text can describe a sticker’s visible lettering without guessing who made it.', 'observation vs. interpretation', 1]
];
let current = 0;
const choices = [...document.querySelectorAll('[data-note]')];
const follow = document.querySelector('#follow');
function selectNote(i) {
  current = i;
  choices.forEach((button, index) => button.setAttribute('aria-pressed', String(index === i)));
  const [body, relation, target] = notes[i];
  document.querySelector('#note').textContent = body;
  follow.textContent = 'Follow “' + relation + '” → 0' + (target + 1);
}
choices.forEach((button, i) => button.addEventListener('click', () => selectNote(i)));
follow?.addEventListener('click', () => selectNote(notes[current][2]));
