def post(photo, alt, caption, likes, time):
    return f"""
    <article>
      <button class="photo" onclick="zoom(this.firstElementChild)" aria-label="Увеличить фото">
        <img src="/preview/{photo}" alt="{alt}">
      </button>
      <p>{caption}</p>
      <footer>
        <button class="like" aria-pressed="false" onclick="like(this)">♥ <b>{likes}</b></button>
        <time>{time}</time>
      </footer>
    </article>"""


def page(fixed, parent=False):
    mode = "После исправления" if fixed else "До исправления"
    if parent:
        title, path = "Служебная папка", "/"
        action = '<a href="/">← В галерею</a>'
        body = NOTE
    else:
        title, path = "Вне города", "/Gallery"
        disabled = "disabled" if fixed else ""
        action = f"""<button onclick="location.href='/up'" {disabled}>↑ Вверх</button>"""
        body = '<div class="date">19 декабря</div>'
        body += post("hills", "Красная кабинка над заснеженным лесом",
                     "Успели на первую канатку. Ещё пять минут назад вершины были синими.", 128, "08:14")
        body += post("sea", "Два дельфина в лучах закатного солнца",
                     "К вечеру спустились к морю. Эти двое провожали нас до самого причала!", 246, "17:32")
        body += VIEWER

    return f"""<!doctype html>
    <html lang="ru"><meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>{title} · Искра</title>
    <style>{STYLE}</style>
    <main>
      <header><span class="avatar">✦</span>
        <div><strong>{title}</strong><small>Искра · Вы читатель</small></div>
        {action}
      </header>
      <nav><code>{path}</code><span>{mode}</span></nav>
      {body}
    </main></html>"""


# Текст документа запрашиваем отдельно. В HTML галереи его нет.
NOTE = """
<aside><strong>Утечка данных</strong><br>
Вы вышли за пределы /Gallery. Читателю канала открылся документ для сотрудников.</aside>
<article class="note">
  <div>❄ &nbsp; Служебная заметка</div>
  <small>ИСКРА &nbsp; / &nbsp; ТОЛЬКО ДЛЯ КОМАНДЫ РЕЛИЗА</small>
  <output>Загрузка…</output>
</article>
<script>
  fetch('/preview/note').then(r => r.text()).then(text => {
    document.querySelector('output').textContent = text;
  });
</script>"""


VIEWER = """
<dialog onclick="this.close()">
  <button aria-label="Закрыть">×</button><img alt="">
</dialog>
<script>
  function zoom(photo) {
    const viewer = document.querySelector('dialog');
    viewer.querySelector('img').src = photo.src;
    viewer.querySelector('img').alt = photo.alt;
    viewer.showModal();
  }
  function like(button) {
    const liked = button.getAttribute('aria-pressed') === 'true';
    button.setAttribute('aria-pressed', !liked);
    const count = button.querySelector('b');
    count.textContent = Number(count.textContent) + (liked ? -1 : 1);
  }
</script>"""

STYLE = """
* {box-sizing:border-box}
body {margin:0; color:#192d42; font:16px/1.4 system-ui,sans-serif; min-height:100vh;
      background:radial-gradient(#ffffff70 1px,transparent 1.5px) 0 0/24px 24px,
                 linear-gradient(135deg,#d9e8ff,#d6f1e8) fixed}
main {max-width:480px; margin:auto; padding:16px 12px 30px}
header,nav,footer {display:flex; align-items:center; gap:10px}
header,article,aside {background:white; border-radius:17px; box-shadow:0 2px 6px #14385316}
header {padding:12px}
header div {flex:1}
small {display:block; color:#60748a; font-size:12px}
.avatar {background:linear-gradient(145deg,#35bbf1,#375ada); color:white; border-radius:50%;
         width:42px; text-align:center; font:30px/42px sans-serif}
button,a {cursor:pointer; color:#125f9b; background:#e9f4ff; border:0; border-radius:20px;
          padding:9px 14px; font:600 14px system-ui; text-decoration:none}
button:disabled {background:#f1f3f6; color:#778493; cursor:default}
nav,footer {justify-content:space-between; color:#47637a; padding:7px 12px; font-size:13px}
code {font-size:14px}
.date {width:fit-content; margin:4px auto 10px; padding:3px 12px; border-radius:20px;
       font-size:13px; background:#4d728c; color:white}
article {margin:0 6px 12px; padding:4px; border-bottom-left-radius:5px}
.photo,img {display:block; width:100%; border-radius:14px}
.photo {padding:0; cursor:zoom-in}
.photo img {height:clamp(170px,25vh,236px); object-fit:cover}
p {margin:8px 10px 0}
footer {padding:8px 10px 6px}
.like {color:#b22b4d; background:#ffecf1; padding:5px 12px}
.like[aria-pressed=true] {background:#c62f59; color:white}
dialog {border:0; padding:0; background:transparent; max-width:94vw; max-height:94vh}
dialog img {max-height:92vh; object-fit:contain; cursor:zoom-out}
dialog button {position:absolute; top:10px; right:10px; background:#152133cc; color:white; font-size:20px}
dialog::backdrop {background:#09162aee}
aside {background:#ffedef; color:#951a39; padding:16px 20px; margin:6px 0 15px}
aside strong {font-size:19px}
.note {margin:0; padding:0 0 20px; overflow:hidden}
.note div {background:linear-gradient(110deg,#8a1537,#d53250); padding:19px 22px; color:white; font-size:20px; font-weight:700}
.note small {color:#af2344; font-weight:700; margin:20px 22px 10px; letter-spacing:.5px}
output {display:block; padding:0 22px; white-space:pre-line}
output::first-line {font-size:21px; font-weight:700}
"""
