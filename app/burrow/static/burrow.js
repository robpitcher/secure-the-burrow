// Search suggestions while typing.
document.querySelectorAll("[data-suggest]").forEach((form) => {
  const input = form.querySelector("input");
  const box = document.getElementById("suggestions");
  let timer;
  input.addEventListener("input", () => {
    clearTimeout(timer);
    const term = input.value.trim();
    if (!term) {
      box.hidden = true;
      return;
    }
    timer = setTimeout(async () => {
      const url = new URL(form.action);
      url.search = new URLSearchParams({ q: term, partial: "1" });
      const response = await fetch(url);
      box.innerHTML = await response.text();
      box.hidden = false;
    }, 200);
  });
  input.addEventListener("keydown", (event) => {
    if (event.key === "Escape") box.hidden = true;
  });
  document.addEventListener("click", (event) => {
    if (!form.parentElement.contains(event.target)) box.hidden = true;
  });
});

// Reserve card: calendar picks and a live total.
const reserve = document.getElementById("reserve");
if (reserve) {
  const checkIn = reserve.elements.check_in;
  const checkOut = reserve.elements.check_out;
  const total = reserve.querySelector("output");
  const seeds = Number(reserve.dataset.seeds);
  const days = [...document.querySelectorAll(".cal button[data-date]")];
  const dayMs = 86400000;

  const update = () => {
    checkOut.min = checkIn.value
      ? new Date(Date.parse(checkIn.value) + dayMs).toISOString().slice(0, 10)
      : checkIn.min;
    const nights = Math.round((Date.parse(checkOut.value) - Date.parse(checkIn.value)) / dayMs);
    total.textContent = nights > 0
      ? `${nights} night${nights === 1 ? "" : "s"} \u00d7 ${seeds} seeds = ${nights * seeds} seeds`
      : "Pick your dates to see the total.";
    days.forEach((day) => {
      const date = day.dataset.date;
      day.classList.toggle("picked", date === checkIn.value || date === checkOut.value);
      day.classList.toggle("between", Boolean(checkOut.value) && date > checkIn.value && date < checkOut.value);
    });
  };

  days.forEach((day) => day.addEventListener("click", () => {
    const date = day.dataset.date;
    if (!checkIn.value || checkOut.value || date <= checkIn.value) {
      checkIn.value = date;
      checkOut.value = "";
    } else {
      checkOut.value = date;
    }
    update();
  }));
  checkIn.addEventListener("change", update);
  checkOut.addEventListener("change", update);
  update();
}

// Photo gallery: show the chosen photo in the large frame.
document.querySelectorAll(".gallery").forEach((gallery) => {
  const photo = gallery.querySelector("figure img");
  const caption = gallery.querySelector("figcaption");
  const links = gallery.querySelectorAll(".thumbs a");
  links.forEach((link) => link.addEventListener("click", (event) => {
    event.preventDefault();
    photo.src = link.href;
    photo.alt = link.dataset.caption;
    caption.textContent = link.dataset.caption;
    links.forEach((other) => other.removeAttribute("aria-current"));
    link.setAttribute("aria-current", "true");
  }));
});
