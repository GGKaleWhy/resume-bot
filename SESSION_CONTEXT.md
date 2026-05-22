# Session Context — Resume Bot Deployment

## Что это за проект
Claude Code-агент: читает вакансию → собирает PDF резюме под неё (Vasily Kamnev, QA Automation Engineer).
Логика в `.claude/skills/tailor-resume/SKILL.md`, генерация PDF — `.claude/skills/tailor-resume/generate_pdf.py`.

## Идея автоматизации
Hirify-бот шлёт вакансии в Telegram → пользователь форвардит в своего бота → бот тригерит агента → агент собирает PDF → отправляет PDF обратно в Telegram.

## Что уже сделано

### Код (в репозитории)
- `bot.py` — Telegram бот (python-telegram-bot v20, long polling). Принимает текст/форвард, вызывает tailor.py, отправляет PDF обратно.
- `tailor.py` — вызывает Anthropic API (claude-sonnet-4-6) с промптом из SKILL.md + CLAUDE.md, генерирует MD, запускает generate_pdf.py, возвращает путь к PDF.
- `requirements.txt` — anthropic>=0.40, python-telegram-bot>=20.7, fpdf2>=2.7, python-dotenv>=1.0
- `.env.example` — шаблон переменных окружения
- `generate_pdf.py` — пофиксен: кросс-платформенные пути (Windows/Linux), исправлен ensure_deps (import fpdf → sys.executable)
- `.claude/skills/tailor-resume/SKILL.md` — обновлён шаг 5 (команда запуска для Linux и Windows)

### Сервер на Wispbyte
- Аккаунт: user_jfm2td
- Сервер: `resume-bot`, ID `ec0a6b75`, Python 3.11, 512MB RAM, 1GB Disk, Free план
- URL управления: https://wispbyte.com/client/servers/ec0a6b75/console
- Startup команда задана:
  ```
  if [[ -f /home/container/requirements.txt ]]; then pip install -U --prefix .local -r /home/container/requirements.txt; fi; /usr/local/bin/python /home/container/bot.py
  ```

## Что осталось сделать

1. **Создать Telegram бота** → @BotFather → /newbot → получить BOT_TOKEN

2. **Узнать свой Telegram chat_id** → написать @userinfobot → скопировать Id

3. **Залить файлы на сервер** — два варианта:
   - Через вкладку **GitHub BETA** в консоли сервера (если репо на GitHub)
   - Через вкладку **Files** (загрузить вручную)
   
   Нужно залить: `bot.py`, `tailor.py`, `requirements.txt`, `CLAUDE.md`, `.claude/` (папку целиком), `resume/` (папку с PDF)

4. **Создать `.env` на сервере** через Files с содержимым:
   ```
   TELEGRAM_BOT_TOKEN=...
   OWNER_CHAT_ID=...
   ANTHROPIC_API_KEY=...
   ```

5. **Запустить сервер** — кнопка Play в консоли

## Архитектурное решение
`claude -p` не используется (нет Node.js в Python-контейнере Wispbyte).
Вместо этого — прямой вызов Anthropic Python SDK в `tailor.py`.
Бот работает через long polling (не нужен публичный URL/webhook).

## Ключевые файлы
- Консоль сервера: https://wispbyte.com/client/servers/ec0a6b75/console
- Startup: https://wispbyte.com/client/servers/ec0a6b75/startup
- Files: https://wispbyte.com/client/servers/ec0a6b75/files
