document.querySelectorAll(".filters").forEach(group => group.hidden = false);
const filters = [...document.querySelectorAll('[data-filter]')];
const cards = [...document.querySelectorAll('[data-category]')];
filters.forEach(btn => btn.addEventListener('click', () => {
  const choice = btn.dataset.filter;
  filters.forEach(b => b.setAttribute('aria-pressed', String(b === btn)));
  cards.forEach(card => { card.hidden = choice !== 'all' && !card.dataset.category.split(' ').includes(choice); });
  const total=cards.filter(card=>!card.hidden).length;
  document.getElementById('result-count').textContent=total+' projects shown for '+btn.textContent;
}));
document.querySelectorAll('.reel').forEach(box => box.addEventListener('toggle', () => {
  if (!box.open) { box.querySelector('iframe')?.remove(); return; }
  const frame=document.createElement('iframe');
  frame.title='CHNND campus poster match cut on Instagram';
  frame.src=box.querySelector('a').href+'embed/';
  frame.referrerPolicy='no-referrer';
  box.append(frame);
}));
