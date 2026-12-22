// Tap the rosary to count. Nothing is stored or sent.
const rosary = document.querySelector('.rosary');
const beads = [...rosary.querySelectorAll('.b')];
const number = rosary.querySelector('.n');
const said = document.querySelector('.said'); // read out by screen readers
let count = 0;
rosary.addEventListener('click', () => {
  count += 1;
  const lit = (count - 1) % beads.length;
  beads.forEach((b, i) => { b.classList.toggle('on', i <= lit); b.classList.toggle('now', i === lit); });
  number.textContent = said.textContent = count;
});
