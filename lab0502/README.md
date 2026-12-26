# Отчёт по лабораторной работе №5

**Тема:** «Автоматизация разработки: Git Hooks и CI/CD»

- **Дисциплина:** Системы контроля версий
- **Студент:** Кочкарев Ислам Ильясович
- **Группа:** ПИН-б-о-24-1, курс 3, семестр 5

Вместо GitLab используется GitHub. Блоки `console` содержат вывод команд, выполненных в Linux (Git 2.43.0). Служебные строки подписи коммитов и пути временных каталогов в выводе сокращены.

Скриншоты сняты в терминале облачной среды (приглашение `cloud`) на копии этого репозитория; демонстрации с локальными удалёнными репозиториями и хуками выполнены в отдельных временных каталогах.

## 1. Цель работы

Настроить клиентские хуки `pre-commit`, `commit-msg`, `post-commit`, `pre-push` и автоматическую проверку на сервере.

## 2. Ход выполнения

Хуки лежат в [.githooks](.githooks), установка выполняется скриптом [scripts/install-hooks.sh](scripts/install-hooks.sh). Проверялись в отдельном репозитории `hooks-demo`.

### 2.1. Установка
```console
$ bash ~/SKV/lab0502/scripts/install-hooks.sh
Хуки установлены в .git/hooks
```

### 2.2. Отклонение файла с синтаксической ошибкой
```console
$ git add test.py
$ git commit -m 'feat: add test file'
Проверка синтаксиса: test.py
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import ast,sys; ast.parse(open(sys.argv[1], encoding="utf-8").read(), sys.argv[1])
                    ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/local/lib/python3.13/ast.py", line 50, in parse
    return compile(source, filename, mode, flags,
                   _feature_version=feature_version, optimize=optimize)
  File "test.py", line 2
    print("Hello"
         ^
SyntaxError: '(' was never closed
Коммит отклонён: исправьте замечания.
```

**Рисунок 1 — Установка хуков и отклонение синтаксической ошибки.**

![Установка хуков и отклонение синтаксической ошибки](./img/1.png)

### 2.3. Отклонение неверного сообщения
```console
$ git add test.py
$ git commit -m 'add test file'
Проверка синтаксиса: test.py
pre-commit: проверки пройдены
Сообщение не соответствует Conventional Commits: add test file
Пример: feat(auth): add login
```

### 2.4. Успешный коммит и post-commit
```console
$ git commit -m "feat: add test file with proper syntax"
Проверка синтаксиса: test.py
pre-commit: проверки пройдены
[main (root-commit) 2186c69] feat: add test file with proper syntax
 1 file changed, 2 insertions(+)
 create mode 100644 test.py
$ sed 's/ created.*/ created/' .git/commit.log
Commit 2186c69 created
```

### 2.5. Запрет секретов
```console
$ git add config.py
$ git commit -m 'feat: add config'
Проверка синтаксиса: config.py
1:password = "123456"
  Обнаружен потенциальный секрет в файле: config.py
Коммит отклонён: исправьте замечания.
```

**Рисунок 2 — Проверка сообщения, секретов и успешный коммит.**

![Проверка сообщения, секретов и успешный коммит](./img/2.png)

### 2.6. Проверка Markdown
```console
$ git add notes.md
$ git commit -m 'docs: add notes'
Проверка Markdown: notes.md
  notes.md: первая строка должна быть заголовком первого уровня
Коммит отклонён: исправьте замечания.
```

### 2.7. Пайплайн
Файл [.github/workflows/lab05.yml](../.github/workflows/lab05.yml) заменяет `.gitlab-ci.yml`: стадии lint, security и build, проверка Markdown, артефакт, переменная `APP_VERSION`. Запускается при push и Pull Request.

**Рисунок 3 — Запуск пайплайна lab05-checks.**

![Запуск пайплайна lab05-checks](./img/3.png)

### Скриншоты выполнения

Снимки сделаны в терминале облачной среды (приглашение `cloud`) при проверке репозитория.

**Рисунок 1 — Установка хуков и отклонение синтаксической ошибки.**

![Рисунок 1](./img/1.png)

**Рисунок 2 — Проверка сообщения, секретов и успешный коммит.**

![Рисунок 2](./img/2.png)

**Рисунок 3 — Запуск пайплайна lab05-checks.**

![Рисунок 3](./img/3.png)

## 3. Действия в веб-интерфейсе GitHub (выполнить и приложить скриншоты)

- [ ] Actions → `lab05-checks`: снять скриншот успешного запуска (https://github.com/KII0595/SKV/actions/workflows/lab05.yml).
- [ ] Settings → Secrets and variables → Actions → Variables: задать `APP_VERSION` = `1.0.1`, перезапустить workflow.
- [ ] Для проверки блокировки: в отдельной ветке добавить в `lab0502` `.py`-файл с ошибкой и открыть Pull Request.

Значок статуса:

![lab05](https://github.com/KII0595/SKV/actions/workflows/lab05.yml/badge.svg)

Автоматическое создание тега из пайплайна (пункт 6 комплексного задания) не настраивалось: теги ставятся вручную.

## 4. Контрольные вопросы

**1. Что такое Git Hooks и какие они бывают?**

Скрипты, запускаемые Git при событиях. Клиентские (pre-commit, commit-msg, post-commit, pre-push) и серверные (pre-receive, post-receive).

**2. Как установить хук?**

Положить исполняемый файл с нужным именем в `.git/hooks` или указать каталог через `core.hooksPath`.

**3. Для чего `pre-commit`?**

Проверить изменения до создания коммита.

**4. Как проверить формат сообщения?**

Хук `commit-msg` получает путь к файлу сообщения и проверяет первую строку регулярным выражением.

**5. Что такое CI/CD?**

Автоматическая проверка, сборка и доставка изменений.

**6. Какие стадии бывают?**

lint, test, security, build, publish, deploy.

**7. Как запускать пайплайн только для запроса на слияние?**

GitLab: `rules` с `CI_PIPELINE_SOURCE == "merge_request_event"`. GitHub Actions: `on: pull_request`.

**8. Что такое артефакты?**

Файлы, сохранённые по итогам задания для скачивания или передачи дальше.

**9. Как требовать успешный CI перед слиянием?**

В правилах защиты ветки включить обязательные проверки статуса.

**10. Клиентские и серверные хуки?**

Клиентские можно обойти (`--no-verify`), серверные проверки обязательны для всех.

## 5. Вывод

Настроены четыре хука, проверено отклонение ошибочных коммитов, добавлен серверный пайплайн.
