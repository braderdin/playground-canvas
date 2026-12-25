# HTML5, CSS3 & Vanilla JavaScript (Tanpa Framework)
## Struktur Modul Bersih
- Pecahkan aplikasi web kepada `index.html` (struktur semantik), `style.css` (pemboleh ubah `:root`, CSS Grid & Flexbox), dan `app.js` (DOM manipulation, `fetch` API, dan `localStorage`).
- Elakkan menyuntik rentetan pengguna terus ke `innerHTML` tanpa fungsi `escapeHtml()` bagi mencegah XSS.

## Penyimpanan Tempatan (`localStorage`) & Event Delegation
- Simpan keadaan aplikasi sebagai JSON: `localStorage.setItem("app_state", JSON.stringify(data))` dan baca semula menggunakan `try { JSON.parse(...) } catch {}`.
- Gunakan *event delegation* pada kontena induk (`container.addEventListener("click", (e) => { const btn = e.target.closest("[data-id]"); ... })`) supaya item dinamik kekal responsif.
