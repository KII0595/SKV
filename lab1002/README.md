# Отчёт по лабораторной работе №10

**Тема:** «Итоговый проект «filetool»»

- **Дисциплина:** Системы контроля версий
- **Студент:** Кочкарев Ислам Ильясович
- **Группа:** ПИН-б-о-24-1, курс 3, семестр 5

Вместо GitLab используется GitHub. Блоки `console` содержат вывод команд, выполненных в Linux (Git 2.43.0). Служебные строки подписи коммитов и пути временных каталогов в выводе сокращены.

Скриншоты сняты в терминале облачной среды (приглашение `cloud`) на копии этого репозитория; демонстрации с локальными удалёнными репозиториями и хуками выполнены в отдельных временных каталогах.

## 1. Цель работы

Объединить навыки курса в проекте: ветвление, конфликты, хуки, тесты, CI/CD, окружения, образ и документация.

## 2. Ход выполнения

**Вариант 6:** CLI-утилита для работы с файлами на Python. Команды: `lines`, `hash`, `dups`.

```text
lab1002/
├── src/filetool.py      ├── Dockerfile
├── tests/               ├── README.md, CONTRIBUTING.md
├── scripts/, .githooks/ ├── CHANGELOG.md, LICENSE
└── docs/                └── .gitignore, requirements.txt
```

Пайплайн находится в корне репозитория: [.github/workflows/lab10.yml](../.github/workflows/lab10.yml).

### Запуск
```bash
python3 src/filetool.py lines <файл>
python3 src/filetool.py hash <файл>
python3 src/filetool.py dups <каталог>
```

### 2.1. Feature-ветки и слияние
```console
$ git checkout -b feature/filetool-core main
Switched to a new branch 'feature/filetool-core'
$ git commit -m "feat: add filetool with lines, hash and dups commands"
[feature/filetool-core b2ace1b] feat: add filetool with lines, hash and dups commands
 1 file changed, 57 insertions(+)
 create mode 100644 lab1002/src/filetool.py
$ git commit -m "docs: add changelog"
[feature/filetool-core 4aa0965] docs: add changelog
 1 file changed, 5 insertions(+)
 create mode 100644 lab1002/CHANGELOG.md
$ git checkout -b feature/filetool-tests main
Switched to a new branch 'feature/filetool-tests'
$ git commit -m "test: add filetool tests and changelog entry"
[feature/filetool-tests b9928ef] test: add filetool tests and changelog entry
 2 files changed, 27 insertions(+)
 create mode 100644 lab1002/CHANGELOG.md
 create mode 100644 lab1002/tests/test_filetool.py
$ git checkout main
Switched to branch 'main'
Your branch is ahead of 'origin/main' by 21 commits.
  (use "git push" to publish your local commits)
$ git merge --no-ff feature/filetool-core -m 'merge: feature/filetool-core into main'
Merge made by the 'ort' strategy.
 lab1002/CHANGELOG.md    |  5 +++++
 lab1002/src/filetool.py | 57 +++++++++++++++++++++++++++++++++++++++++++++++++
 2 files changed, 62 insertions(+)
 create mode 100644 lab1002/CHANGELOG.md
 create mode 100644 lab1002/src/filetool.py
```

### 2.2. Разрешение конфликта в CHANGELOG
```console
$ git merge --no-ff feature/filetool-tests -m 'merge: feature/filetool-tests into main'
Auto-merging lab1002/CHANGELOG.md
CONFLICT (add/add): Merge conflict in lab1002/CHANGELOG.md
Automatic merge failed; fix conflicts and then commit the result.
$ git status --short
AA lab1002/CHANGELOG.md
A  lab1002/tests/test_filetool.py
$ cat lab1002/CHANGELOG.md
# Changelog

## [1.0.0]

<<<<<<< HEAD
- Команды lines, hash, dups.
=======
- Модульные тесты на pytest.
>>>>>>> feature/filetool-tests
$ git add lab1002/CHANGELOG.md
$ git commit -m "merge: resolve changelog conflict"
[main 02f90b4] merge: resolve changelog conflict
$ git commit -m "ci: add pipeline, Dockerfile and project documentation"
[main 5563d8b] ci: add pipeline, Dockerfile and project documentation
 12 files changed, 157 insertions(+)
 create mode 100644 .github/workflows/lab10.yml
 create mode 100755 lab1002/.githooks/commit-msg
 create mode 100755 lab1002/.githooks/post-commit
 create mode 100755 lab1002/.githooks/pre-commit
 create mode 100755 lab1002/.githooks/pre-push
 create mode 100644 lab1002/.gitignore
 create mode 100644 lab1002/CONTRIBUTING.md
 create mode 100644 lab1002/Dockerfile
 create mode 100644 lab1002/LICENSE
 create mode 100644 lab1002/docs/architecture.md
 create mode 100644 lab1002/requirements.txt
 create mode 100755 lab1002/scripts/install-hooks.sh
```

**Рисунок 1 — Слияние feature-веток с разрешением конфликта.**

![Слияние feature-веток с разрешением конфликта](./img/1.png)

### 2.3. Тесты и линтер
```console
$ python3 -m pytest tests -v -p no:cacheprovider
============================= test session starts ==============================
platform linux -- Python 3.13.18, pytest-9.1.1, pluggy-1.6.0 -- /usr/local/bin/python3
rootdir: ~/SKV/lab1002
plugins: platformdirs-4.13.5, anyio-4.15.1, cov-7.1.0
collecting ... collected 3 items

tests/test_filetool.py::test_count_lines PASSED                          [ 33%]
tests/test_filetool.py::test_find_duplicates PASSED                      [ 66%]
tests/test_filetool.py::test_missing_file_returns_error PASSED           [100%]

============================== 3 passed in 0.02s ===============================
$ flake8 src tests --max-line-length=120 --count
0
```

**Рисунок 2 — Тесты, линтер и работа утилиты.**

![Тесты, линтер и работа утилиты](./img/2.png)

### 2.4. Демонстрация и релизный тег
```console
$ python3 src/filetool.py lines ~/one.txt
2
$ python3 src/filetool.py hash ~/one.txt
911169ddaaf146aff539f58c26c489af3b892dff0fe283c1c264c65ae5aa59a2
$ python3 src/filetool.py dups ~/files
~/files/x = ~/files/y
$ git tag -a filetool-v1.0.0 -m 'filetool 1.0.0'
$ git tag -n1
filetool-v1.0.0 filetool 1.0.0
v1.0.0          Release v1.0.0
v1.0.1          Hotfix v1.0.1
```

### 2.5. Обоснование решений
Проект ведёт один автор, поэтому выбраны feature-ветки от `main` и теги релизов. Пайплайн: тесты и flake8, публикация образа в ghcr.io, деплой в `staging`, ручной запуск `production`. Деплой учебный: проверяется запуск утилиты.

**Рисунок 3 — Задания пайплайна lab10-filetool.**

![Задания пайплайна lab10-filetool](./img/3.png)

### Скриншоты выполнения

Снимки сделаны в терминале облачной среды (приглашение `cloud`) при проверке репозитория.

**Рисунок 1 — Тесты, линтер и работа утилиты.**

![Рисунок 1](./img/1.png)

**Рисунок 2 — Слияние feature-веток с разрешением конфликта.**

![Рисунок 2](./img/2.png)

**Рисунок 3 — Задания пайплайна lab10-filetool.**

![Рисунок 3](./img/3.png)

## 3. Действия в веб-интерфейсе GitHub (выполнить и приложить скриншоты)

- [ ] Actions → `lab10-filetool`: все задания зелёные; затем ручной запуск production.
- [ ] Packages: образ `skv-filetool`.
- [ ] Провести один Pull Request с комментарием ревью.
- [ ] Releases → создать релиз из тега `filetool-v1.0.0`.

## 4. Контрольные вопросы

**1. Какая стратегия выбрана и почему?**

Feature-ветки от `main`: проект небольшой, отдельная `develop` не нужна.

**2. Как устроен пайплайн?**

test, publish, staging, production, связанные через `needs`.

**3. Какие хуки настроены?**

pre-commit, commit-msg, post-commit, pre-push из ЛР5.

**4. Как управляются окружения?**

staging после push в `main`, production только вручную.

**5. Какие средства автоматизации использованы?**

Git Hooks, GitHub Actions, Docker, ghcr.io.

**6. Как организовано тестирование?**

pytest локально, в хуке pre-push и в пайплайне.

**7. Как проводится ревью?**

Через Pull Request по правилам из CONTRIBUTING.md.

**8. Что исключено из репозитория?**

Кэш Python и тестов, `.env`, настройки IDE, сборки: они генерируются или содержат локальные данные.

**9. Как защищаются секреты?**

Проверка в pre-commit, Secrets в настройках, `.env` в `.gitignore`.

**10. Что улучшить?**

Добавить фильтры для `dups`, прогресс для больших каталогов и публикацию пакета.

## 5. Вывод

Собран рабочий проект с тестами, документацией, пайплайном и релизным тегом.
