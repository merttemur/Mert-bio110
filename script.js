const deck = document.querySelector("#deck");
const slides = Array.from(document.querySelectorAll(".slide"));
const dots = Array.from(document.querySelectorAll(".slide-rail button"));
const progress = document.querySelector("#progress-bar");
const counter = document.querySelector("#counter");
const prev = document.querySelector("#prev");
const next = document.querySelector("#next");

let current = 0;

function clampIndex(index) {
  return Math.max(0, Math.min(slides.length - 1, index));
}

function setActive(index, scroll = false) {
  current = clampIndex(index);

  dots.forEach((dot, i) => {
    dot.classList.toggle("active", i === current);
  });

  counter.textContent = `${current + 1} / ${slides.length}`;
  progress.style.width = `${((current + 1) / slides.length) * 100}%`;
  prev.disabled = current === 0;
  next.disabled = current === slides.length - 1;

  if (scroll) {
    slides[current].scrollIntoView({ behavior: "smooth", block: "start" });
  }
}

function nearestSlide() {
  const viewportMiddle = window.innerHeight / 2;
  let bestIndex = 0;
  let bestDistance = Infinity;

  slides.forEach((slide, index) => {
    const rect = slide.getBoundingClientRect();
    const distance = Math.abs(rect.top + rect.height / 2 - viewportMiddle);
    if (distance < bestDistance) {
      bestDistance = distance;
      bestIndex = index;
    }
  });

  return bestIndex;
}

function syncFromScroll() {
  setActive(nearestSlide(), false);
}

dots.forEach((dot) => {
  dot.addEventListener("click", () => setActive(Number(dot.dataset.jump), true));
});

prev.addEventListener("click", () => setActive(current - 1, true));
next.addEventListener("click", () => setActive(current + 1, true));

document.addEventListener("keydown", (event) => {
  const keysNext = ["ArrowRight", "ArrowDown", "PageDown", " "];
  const keysPrev = ["ArrowLeft", "ArrowUp", "PageUp"];

  if (keysNext.includes(event.key)) {
    event.preventDefault();
    setActive(current + 1, true);
  }

  if (keysPrev.includes(event.key)) {
    event.preventDefault();
    setActive(current - 1, true);
  }

  if (event.key === "Home") {
    event.preventDefault();
    setActive(0, true);
  }

  if (event.key === "End") {
    event.preventDefault();
    setActive(slides.length - 1, true);
  }
});

deck.addEventListener("scroll", () => {
  window.requestAnimationFrame(syncFromScroll);
});

window.addEventListener("scroll", () => {
  window.requestAnimationFrame(syncFromScroll);
});

setActive(0, false);
