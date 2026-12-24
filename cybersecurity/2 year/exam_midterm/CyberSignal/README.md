# CyberSignal

A four-round exam draw for a classroom. Each time you start a new student, the numbered tickets move to different positions. The signal travels over actual links, slows down and stops on one ticket.

## Start the exam

Extract the ZIP first. For the quickest start, double-click **CyberSignal.html**. It contains the fonts, questions, diagrams and task descriptions. No build step or package installer is needed.

For localhost, use Python 3.8 or later.

- **Windows** — run **Start-Windows.bat**.
- **macOS** — run **Start-Mac.command**. If it does not open, open Terminal in this folder and run `python3 start.py`.
- **Linux** — open a terminal in this folder and run `python3 start.py`.
- **Windows terminal** — the equivalent command is `py -3 start.py`.

Your browser opens [the local exam](http://127.0.0.1:8790/). Keep the terminal open. Stop with Ctrl+C. If the port is occupied, use the address printed in the terminal. The server serves only the exam page, only on this computer. The standalone file and each different port have separate browser storage.

## Four draws

1. **Theory** draws one of 22 original PDF pages. Use **Text** for the Russian questions in large type or **Save PDF** for a one-page copy. The page number follows the bottom-right PDF footer, starting at 01. The top-left design counter starts at 00. Page 22 contains question 43 alone.
2. **PortSwigger** draws one of the ten Web Security Academy labs chosen by the teacher.
3. **DIY web lab** draws one of five projects. Use **Download Markdown** for the selected brief. The complete teacher set is in **DIY/en** and **DIY/ru**. Students build the small site themselves in a separate folder. Use HTML, CSS, JavaScript and Python 3. Only the book search needs Python’s built-in sqlite3. The exercise only uses fictional local data.
4. **Hack The Box** draws Meow, Fawn, Dancing or Redeemer. Open the machine on HTB and use the optional concept hint. Find all four descriptions in **How it works** → **Machine guide**.

Press **Space**, click the central lightning bolt or choose **Launch signal**. The browser chooses every ticket with equal probability before the animation starts. The next round opens from the ticket. Select a completed row to see it again. The progress counter counts draws. The teacher checks solutions separately.

After the final draw, choose **Save summary** for a Markdown file with the questions, both external links and the full project brief. Save it before choosing **New student**. A new student starts a fresh draw, so tickets can repeat across students.

## Classroom settings

- Switch **EN / RU** at any time. The original theory questions stay in Russian.
- The gear controls quick draw, PDF or text display and HTB hints. The system’s reduced-motion preference also skips the animation.
- Use the speaker button for sound. Full screen is available in supported desktop browsers.
- Current results are kept in this browser on this device when local storage is enabled. Tabs at the same address share the draw. Use separate browser profiles for simultaneous students on the same device.
- The draw works offline. Opening PortSwigger or Hack The Box needs internet and may need a platform account. The exam does not connect to either platform in the background. It does not collect usernames, passwords or grades.
- This is a classroom randomizer. It cannot prevent someone with control of the device from resetting local data. Run it on the teacher's computer for a supervised draw.

---

# CyberSignal по-русски

Распакуйте архив. Для быстрого запуска откройте **CyberSignal.html** в браузере. Для localhost запустите **Start-Windows.bat** на Windows или **Start-Mac.command** на macOS. Нужен Python 3.8 или новее. Другой вариант для macOS и Linux — открыть терминал в папке проекта и выполнить `python3 start.py`. На Windows подходит `py -3 start.py`.

Откройте адрес из терминала. Обычно это [127.0.0.1:8790](http://127.0.0.1:8790/). Оставьте терминал открытым до конца экзамена. Для остановки нажмите Ctrl+C.

## Как провести экзамен

1. Переключите язык на **RU**. Нажмите пробел, молнию в центре или **Запустить сигнал**. Все номера равновероятны. Результат выбирается до начала анимации.
2. Первый этап выдаёт одну из 22 страниц с вопросами. Номер билета соответствует номеру в правом нижнем углу оригинала. Декоративный счётчик слева начинается с 00. На странице 22 только вопрос 43. Можно открыть текст или скачать одну страницу PDF.
3. Второй этап выбирает одну из десяти лабораторных работ PortSwigger.
4. Третий этап выдаёт один из пяти проектов. Скачайте задание в Markdown. Ученик создаёт отдельный сайт на localhost с выдуманными данными, показывает ошибку, исправляет её и повторяет тест. Все задания для преподавателя лежат в папках **DIY/ru** и **DIY/en**.
5. Четвёртый этап выбирает одну из машин Meow, Fawn, Dancing и Redeemer. Краткие описания доступны через **Как это работает** → **О машинах HTB**. В настройках можно отключить подсказки.
6. Нажатие на завершённый этап снова открывает билет. В конце нажмите **Сохранить задания**. Затем выберите **Новый ученик** и подтвердите сброс. У разных учеников билеты могут повторяться.

Жеребьёвка работает без интернета. Внешние лаборатории требуют интернета и могут попросить вход в аккаунт. Счётчик показывает число выбранных билетов. Решения проверяет преподаватель.

Браузер сохраняет текущий выбор локально, если разрешено хранилище. Вкладки одного профиля по одному адресу используют общий результат. Для одновременного экзамена за одним устройством нужны разные профили браузера. Для жеребьёвки под контролем преподавателя откройте сайт на его компьютере.

## References

The assignment links come from the supplied course list. The Markdown briefs link to the relevant defensive references.

- [Python sqlite3 documentation](https://docs.python.org/3/library/sqlite3.html#how-to-use-placeholders-to-bind-values-in-sql-queries)
- [Python virtual paths](https://docs.python.org/3/library/pathlib.html#pure-paths)
- [OWASP Input Validation](https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html)
- [OWASP Authentication](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html)
- [OWASP Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)
- [RFC 9309, section 3](https://www.rfc-editor.org/rfc/rfc9309.html#section-3)
- [Hack The Box Starting Point](https://help.hackthebox.com/en/articles/6007919-introduction-to-starting-point)

The standalone page embeds the Space Grotesk and Inter fonts from the original CyberSpin design. SIL Open Font License notices are included in its source.
