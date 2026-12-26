# Отчёт по лабораторной работе №3

**Тема:** «Работа с удалёнными репозиториями. Совместная разработка»

- **Дисциплина:** Системы контроля версий
- **Студент:** Кочкарев Ислам Ильясович
- **Группа:** ПИН-б-о-24-1, курс 3, семестр 5

Вместо GitLab используется GitHub. Блоки `console` содержат вывод команд, выполненных в Linux (Git 2.43.0). Служебные строки подписи коммитов и пути временных каталогов в выводе сокращены.

Скриншоты сняты в терминале облачной среды (приглашение `cloud`) на копии этого репозитория; демонстрации с локальными удалёнными репозиториями и хуками выполнены в отдельных временных каталогах.

## 1. Цель работы

Освоить `remote`, `fetch`, `pull`, `push`, модель Fork + Pull Request, работу с `origin` и `upstream`, ревью и защиту веток.

## 2. Ход выполнения

Модель «оригинал и форк» воспроизведена на двух локальных bare-репозиториях: `upstream.git` (оригинал) и `fork.git` (копия).

### 2.1. Настройка origin и upstream
```console
$ git remote -v
origin	~/fork.git (fetch)
origin	~/fork.git (push)
$ git remote add upstream ~/upstream.git
$ git remote -v
origin	~/fork.git (fetch)
origin	~/fork.git (push)
upstream	~/upstream.git (fetch)
upstream	~/upstream.git (push)
```

**Рисунок 1 — Удалённые репозитории origin и upstream.**

![Удалённые репозитории origin и upstream](./img/1.png)

### 2.2. Feature-ветка и отправка в форк
```console
$ git checkout -b feature/calculator
Switched to a new branch 'feature/calculator'
$ git add calc.py CONTRIBUTORS.md
$ git commit -m "feat: add calculator function"
[feature/calculator 7545412] feat: add calculator function
 2 files changed, 3 insertions(+)
 create mode 100644 calc.py
$ git push -u origin feature/calculator
To ~/fork.git
 * [new branch]      feature/calculator -> feature/calculator
branch 'feature/calculator' set up to track 'origin/feature/calculator'.
```

### 2.3. Правки по результатам ревью
Замечание при самопроверке: у функции нет документации.

```console
$ git add calc.py
$ git commit -m "fix: add docstrings to calculator"
[feature/calculator 2f0a9d7] fix: add docstrings to calculator
 1 file changed, 4 insertions(+)
$ git push origin feature/calculator
To ~/fork.git
   7545412..2f0a9d7  feature/calculator -> feature/calculator
```

### 2.4. Синхронизация с upstream, слияние и тег
В оригинале появился новый коммит. Он получен через `fetch` и влит в локальный `main`.

```console
$ git checkout main
Switched to branch 'main'
Your branch is up to date with 'origin/main'.
$ git fetch upstream
From ~/upstream
 * [new branch]      main       -> upstream/main
$ git log --oneline main..upstream/main
9e838ff docs: add README
$ git merge upstream/main
Updating 77e5a0f..9e838ff
Fast-forward
 README.md | 1 +
 1 file changed, 1 insertion(+)
 create mode 100644 README.md
$ git merge --no-ff feature/calculator -m 'merge: feature/calculator into main'
Merge made by the 'ort' strategy.
 CONTRIBUTORS.md | 1 +
 calc.py         | 6 ++++++
 2 files changed, 7 insertions(+)
 create mode 100644 calc.py
$ git push origin main
To ~/fork.git
   77e5a0f..49afbbb  main -> main
$ git tag -a v0.3 -m 'lab 3'
$ git push origin v0.3
To ~/fork.git
 * [new tag]         v0.3 -> v0.3
```

### 2.5. История
Копия сохранена в файле [history.txt](history.txt).

```console
$ git log --oneline --graph --all
*   49afbbb merge: feature/calculator into main
|\  
| * 2f0a9d7 fix: add docstrings to calculator
| * 7545412 feat: add calculator function
* | 9e838ff docs: add README
|/  
* 77e5a0f docs: add CONTRIBUTORS.md
```

**Рисунок 2 — История слияний и тег.**

![История слияний и тег](./img/2.png)

### Скриншоты выполнения

Снимки сделаны в терминале облачной среды (приглашение `cloud`) при проверке репозитория.

**Рисунок 1 — Удалённые репозитории origin и upstream.**

![Рисунок 1](./img/1.png)

**Рисунок 2 — История слияний и тег.**

![Рисунок 2](./img/2.png)

## 3. Действия в веб-интерфейсе GitHub (выполнить и приложить скриншоты)

- [ ] Pull Request №1 (https://github.com/KII0595/SKV/pull/1): в `lab0302/CONTRIBUTORS.md` заменить строку-заглушку «Твоё Имя» на своё имя, оставить комментарий к строке, затем выполнить слияние.
- [ ] Settings → Branches (или Rules): защитить ветку `main`, потребовать Pull Request перед слиянием. Делать это после отправки всех лабораторных.
- [ ] Для настоящего форка нужен второй аккаунт или напарник.

## 4. Контрольные вопросы

**1. Что такое форк и зачем он нужен?**

Копия репозитория в своём аккаунте. Позволяет предлагать изменения без права записи в оригинал.

**2. В чём разница между `git fetch` и `git pull`?**

`fetch` только загружает объекты и ссылки. `pull` загружает и сразу выполняет слияние или rebase.

**3. Зачем добавлять `upstream`?**

Чтобы получать изменения из оригинального репозитория.

**4. Что такое Pull Request (Merge Request)?**

Запрос на слияние ветки с обсуждением и проверками перед вливанием.

**5. Какие этапы проходит запрос на слияние?**

Создание, автоматические проверки, ревью, правки, одобрение, слияние, удаление ветки.

**6. Что такое Code Review?**

Проверка изменений другим участником: поиск ошибок и обмен знаниями.

**7. Как обновить форк?**

`git fetch upstream`, `git merge upstream/main`, `git push origin main`.

**8. Зачем нужны защищённые ветки?**

Запрещают прямой и принудительный push и требуют выполнения условий перед слиянием.

**9. Чем отличаются Merge commit, Squash и Rebase?**

Merge commit сохраняет ветвление; Squash объединяет все коммиты в один; Rebase переносит коммиты линейно без merge-коммита.

**10. Как добавить участников в проект?**

На GitHub: Settings → Collaborators → Add people. На GitLab: Project → Members.

## 5. Вывод

Отработан цикл совместной разработки: два remote, feature-ветка, правки после ревью, синхронизация с оригиналом, слияние и тег.
