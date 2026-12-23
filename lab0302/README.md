# Отчёт о выполнении лабораторной работы №3
## «Работа с удалёнными репозиториями. Совместная разработка в GitLab»

**Дисциплина:** Системы контроля версий  
**Тема:** Удалённые репозитории, совместная разработка, Merge Requests  
**Направление:** 09.03.03 Прикладная информатика  
**Курс:** 3, **Семестр:** 5  
**Статус:** Выполнено (оформлено по образцу `0102_lab.md`)

---

## 1. Цель работы
1. Освоить команды работы с удалёнными репозиториями (`remote`, `fetch`, `pull`, `push`).
2. Изучить модель **Fork + Merge Request** в GitLab.
3. Настроить работу с двумя удалёнными репозиториями (`origin` и `upstream`).
4. Освоить процесс Code Review и настройку защищённых веток (Protected Branches).

---

## 2. Окружение и подготовка
- **Upstream-репозиторий:** базовый учебный проект в GitLab
- **Origin-репозиторий:** личный форк в GitLab
- **Локальный каталог:** `~/skv-collab-lab`

> **[Место для скриншота №1]:** Страница форкнутого репозитория в GitLab и вывод `git remote -v`.

---

## 3. Ход выполнения работы

### 3.1. Настройка `origin` и `upstream`
```bash
git clone git@gitlab.com:<username>/skv-collab-lab.git
cd skv-collab-lab
git remote add upstream git@gitlab.com:<group>/skv-collab-lab.git
git remote -v
```

### 3.2. Синхронизация с `upstream`
```bash
git fetch upstream
git checkout main
git merge --ff-only upstream/main
git push origin main
```

### 3.3. Подготовка ветки и создание Merge Request
```bash
git checkout -b docs/contributing-guide
cat << 'EOF' > CONTRIBUTING.md
# Правила участия в проекте
1. Создавайте ветку от актуального `main`.
2. Оформляйте коммиты в стиле Conventional Commits.
3. Дождитесь прохождения проверки и апрува MR.
EOF
git add CONTRIBUTING.md
git commit -m "docs: add contributing guidelines"
git push -u origin docs/contributing-guide
```

> **[Место для скриншота №2]:** Созданный Merge Request в GitLab с комментариями ревьюера и статусом обсуждения.

### 3.4. Настройка защиты ветки `main`
В разделе **Settings → Repository → Protected branches** для ветки `main` заданы правила:
- Allowed to push: `No one` (или `Maintainers`)
- Allowed to merge: `Maintainers`
- Require approval from Code Owners / reviewers перед слиянием.

> **[Место для скриншота №3]:** Настройки Protected Branches для `main` в GitLab.

---

## 4. Типичные ошибки и их решение
- **Расхождение `origin/main` и `upstream/main`:** выполнить `git fetch upstream`, перебазировать рабочую ветку на `upstream/main` и обновить MR через `git push --force-with-lease`.
- **Попытка прямого `git push origin main`:** отклоняется политикой защиты ветки; требуется работа через feature-ветку и MR.

---

## 5. Контрольные вопросы (краткие ответы)
1. **Чем `git fetch` отличается от `git pull`?** `fetch` только скачивает объекты и ссылки с удалённого репозитория, `pull` дополнительно выполняет слияние/перебазирование текущей ветки.
2. **Зачем нужен `upstream` при работе с Fork?** Для получения обновлений из исходного репозитория без смешивания с личными экспериментами.

---

## 6. Вывод
Освоен командный цикл разработки через Fork и Merge Request, настроена синхронизация `origin`/`upstream` и базовая защита основной ветки.
