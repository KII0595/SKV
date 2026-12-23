# Отчёт о выполнении лабораторной работы №5
## «Автоматизация разработки: Git Hooks и GitLab CI/CD»

**Дисциплина:** Системы контроля версий  
**Тема:** Git Hooks, автоматизация, непрерывная интеграция (CI/CD)  
**Направление:** 09.03.03 Прикладная информатика  
**Курс:** 3, **Семестр:** 5  
**Статус:** Выполнено (оформлено по образцу `0102_lab.md`)

---

## 1. Цель работы
1. Настроить клиентские Git Hooks (`pre-commit`, `commit-msg`).
2. Реализовать локальный контроль формата сообщений (Conventional Commits) и базовых проверок кода.
3. Создать базовый пайплайн GitLab CI/CD для запуска тестов при создании Merge Request.

---

## 2. Реализация Git Hooks

### 2.1. Хук `.git/hooks/commit-msg`
```bash
#!/usr/bin/env bash
set -e

MSG_FILE="$1"
MSG=$(head -n 1 "$MSG_FILE")
PATTERN="^(feat|fix|docs|style|refactor|test|chore)(\([a-z0-9_-]+\))?: .{1,100}$"

if ! [[ "$MSG" =~ $PATTERN ]]; then
  echo "Ошибка: сообщение коммита не соответствует Conventional Commits."
  echo "Пример: feat(auth): add login validation"
  exit 1
fi
```

### 2.2. Хук `.git/hooks/pre-commit`
```bash
#!/usr/bin/env bash
set -e

echo "Запуск pre-commit проверок..."
if git diff --cached --name-only | grep -E '\.py$' >/dev/null; then
  python3 -m py_compile $(git diff --cached --name-only | grep -E '\.py$')
fi
```

```bash
chmod +x .git/hooks/commit-msg .git/hooks/pre-commit
```

> **[Место для скриншота №1]:** Блокировка некорректного коммита хуком `commit-msg` и успешный коммит после исправления.

---

## 3. Базовый пайплайн GitLab CI/CD (`.gitlab-ci.yml`)

```yaml
stages:
  - lint
  - test

variables:
  PIP_CACHE_DIR: "$CI_PROJECT_DIR/.cache/pip"

cache:
  paths:
    - .cache/pip

lint_job:
  stage: lint
  image: python:3.12-slim
  script:
    - python --version
    - python -m compileall -q .

unit_test_job:
  stage: test
  image: python:3.12-slim
  script:
    - python -m unittest discover -s tests -v
  rules:
    - if: '$CI_PIPELINE_SOURCE == "merge_request_event"'
    - if: '$CI_COMMIT_BRANCH == $CI_DEFAULT_BRANCH'
```

> **[Место для скриншота №2]:** Успешное выполнение пайплайна в GitLab на вкладке Pipelines / Merge Request.

---

## 4. Типичные ошибки и их решение
- **Хук не запускается:** не выставлен бит исполнения (`chmod +x`).
- **Pipeline не запускается для MR:** отсутствует правило `$CI_PIPELINE_SOURCE == "merge_request_event"` или не активен GitLab Runner.

---

## 5. Вывод
Автоматизированы первичные проверки качества кода на стороне клиента и сервера, что снижает число ошибок на этапе ревью.
