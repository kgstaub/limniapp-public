// The hero is pinned while the water rises over it. In one column it is taller
// than the screen, so it first scrolls until its end is in view.
const hero = document.querySelector(".above");
const tide = document.querySelector(".tide");
const front = document.querySelector(".surface .front");
const mark = document.querySelector(".mark");
const notice = document.querySelector(".alert");
const oneColumn = matchMedia("(max-width: 800px)");
const lessMotion = matchMedia("(prefers-reduced-motion: reduce)");

function pin() {
  const height = hero.offsetHeight - parseFloat(getComputedStyle(hero).paddingBottom);
  const top = oneColumn.matches ? Math.min(0, innerHeight - height) : 0;
  hero.style.setProperty("--pin", `${top}px`);
  check();
}

// Where the front wave meets the left edge, beside the gauge. The wave is
// close to a sine, one per screen width, 34 px high around 80 px.
function waterline() {
  const drift = new DOMMatrix(getComputedStyle(front).transform).m41;
  return tide.getBoundingClientRect().top + 80 + 34 * Math.sin(2 * Math.PI * -drift / innerWidth);
}

// The notification comes when the water reaches the red mark, and goes when
// the hero is all under water or the water falls back.
function check() {
  // Without the pinned hero, the water never meets the mark.
  const level = lessMotion.matches ? innerHeight * 0.4 : mark.getBoundingClientRect().bottom;
  const flooded = tide.getBoundingClientRect().bottom < innerHeight * 0.45;
  notice.classList.toggle("shown", !flooded && waterline() <= level);
}

new ResizeObserver(pin).observe(hero);
addEventListener("resize", pin);
addEventListener("scroll", check, { passive: true });
pin();

// The pinned links can be under water when reached with the keyboard.
hero.addEventListener("focusin", (event) => {
  if (event.target.matches(":focus-visible")) scrollTo({ top: 0 });
});
