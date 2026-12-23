(() => {
  const badge = document.getElementById("statusBadge");
  const btn = document.getElementById("pingBtn");
  const log = document.getElementById("consoleLog");
  let count = 0;

  badge.textContent = "ONLINE";

  btn.addEventListener("click", () => {
    count += 1;
    const ts = new Date().toLocaleTimeString("ms-MY", { hour12: false });
    log.textContent += `\n[${ts}] PING #${count} OK — Vanilla JS aktif.`;
  });
})();
