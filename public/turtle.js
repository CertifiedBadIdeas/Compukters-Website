"use strict";

(() => {
  const letter = document.querySelector("#full-letter");
  const turtle = document.querySelector(".turtle");
  const nest = document.querySelector(".nest");
  const list = document.querySelector(".gallery");
  const reduced = matchMedia("(prefers-reduced-motion: reduce)");
  let roaming = false;
  let frame, patrol, arrival, card, previousCard;

  function move(x, y, size, duration) {
    // Scale the artwork only, keeping a usable hit area even in narrow margins.
    turtle.style.setProperty("--size", size / 42);
    turtle.style.transition = duration ? `transform ${duration}ms ease-in-out` : "none";
    turtle.style.transform = `translate(${x - 21}px,${y - 21}px)`;
  }

  function dock() {
    clearTimeout(arrival);
    turtle.classList.remove("loose");
    turtle.style.removeProperty("--size");
    turtle.style.removeProperty("transition");
    turtle.style.removeProperty("transform");
  }

  function recall() {
    roaming = false;
    clearTimeout(patrol);
    cancelAnimationFrame(frame);
    frame = null;
    card = null;
    turtle.disabled = true;
    if (reduced.matches || !turtle.classList.contains("loose")) return dock();
    const home = nest.getBoundingClientRect();
    // Fly out through the top if the reader has already passed the quarry.
    move(home.left + home.width / 2, Math.max(-40, home.top), home.width, 620);
    clearTimeout(arrival);
    arrival = setTimeout(dock, 630);
  }

  function visitNext() {
    patrol = null;
    if (!turtle.matches(":hover, :focus-visible")) card = null;
    schedule();
  }

  function follow() {
    frame = null;
    const width = document.documentElement.clientWidth;
    const height = innerHeight;
    const story = letter.getBoundingClientRect();
    const gallery = list.getBoundingClientRect();
    const size = width < 760 ? 32 : 42;
    const cards = gallery.top >= height || gallery.bottom <= 0 ? [] : Array.from(list.children).filter(item => {
      const box = item.getBoundingClientRect();
      return item.matches("a") && box.top >= 0 && box.top < height - 60;
    });
    if (cards.length) {
      if (!cards.includes(card)) {
        const choices = cards.filter(item => item !== previousCard);
        card = choices[Math.floor(Math.random() * choices.length)] || cards[0];
        previousCard = card;
      }
      const box = card.getBoundingClientRect();
      move(box.right - 42, box.top + 31, size, 580);
      if (!patrol && cards.length > 1) patrol = setTimeout(visitNext, 2400 + Math.random() * 1600);
      return;
    }
    clearTimeout(patrol);
    patrol = null;
    card = null;
    // Keep the text column and gallery links clear while following the reader.
    const progress = Math.min(1, Math.max(0, (height / 2 - story.top) /
      Math.max(1, gallery.top - story.top)));
    const byQuarry = width > 760 && story.bottom > height;
    const gutter = (width - list.offsetWidth) / 2;
    const x = byQuarry ? story.left - 34 : gutter / 2;
    const travelSize = byQuarry ? size : Math.min(size, gutter - 1);
    const y = Math.min(height - 30, height * (.32 + .45 * progress), gallery.bottom + height * .8);
    move(x, story.top > height ? height + size : y, travelSize, 460);
  }

  function schedule() {
    if (roaming && !frame) frame = requestAnimationFrame(follow);
  }

  function leave() {
    if (!letter.open || reduced.matches) return recall();
    clearTimeout(arrival);
    const home = nest.getBoundingClientRect();
    roaming = true;
    turtle.disabled = false;
    turtle.classList.add("loose");
    move(home.left + home.width / 2, Math.max(-30, home.top), home.width, 0);
    turtle.getBoundingClientRect(); // Commit the starting transform before the first transition.
    schedule();
  }

  letter.addEventListener("toggle", leave);
  turtle.addEventListener("click", recall);
  reduced.addEventListener("change", recall);
  addEventListener("scroll", schedule, {passive: true});
  addEventListener("resize", schedule);
  if (letter.open) leave();
})();

const closeLetter = document.querySelector("#letter .again");
if (closeLetter) {
  closeLetter.hidden = false;
  closeLetter.addEventListener("click", () => {
    const letter = closeLetter.closest("details");
    letter.open = false;
    letter.querySelector("summary").focus({preventScroll: true});
    document.querySelector("#letter").scrollIntoView();
  });
}
