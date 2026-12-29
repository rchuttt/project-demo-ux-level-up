/* Đổi màu sáng/tối, dùng chung cho mọi trang. Mặc định theo hệ thống, bấm nút thì nhớ lựa chọn. */
(function () {
  var root = document.documentElement, mq = matchMedia("(prefers-color-scheme: dark)"), picked = null;
  function stored() { try { return localStorage.getItem("theme"); } catch (e) { return picked; } }
  function apply() { var t = stored(); root.classList.toggle("dark", t ? t === "dark" : mq.matches); }
  apply();
  mq.addEventListener("change", apply);
  addEventListener("storage", apply);
  addEventListener("pageshow", apply);
  document.addEventListener("click", function (e) {
    if (!e.target.closest("[data-theme-toggle]")) return;
    picked = root.classList.contains("dark") ? "light" : "dark";
    try { localStorage.setItem("theme", picked); } catch (err) {}
    root.classList.toggle("dark", picked === "dark");
  });
})();
