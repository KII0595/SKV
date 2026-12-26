# Отчёт по лабораторной работе №9

**Тема:** «Стратегии ветвления: Git Flow, GitLab Flow, Trunk-based Development»

- **Дисциплина:** Системы контроля версий
- **Студент:** Кочкарев Ислам Ильясович
- **Группа:** ПИН-б-о-24-1, курс 3, семестр 5

Вместо GitLab используется GitHub. Блоки `console` содержат вывод команд, выполненных в Linux (Git 2.43.0). Служебные строки подписи коммитов и пути временных каталогов в выводе сокращены.

Скриншоты сняты в терминале облачной среды (приглашение `cloud`) на копии этого репозитория; демонстрации с локальными удалёнными репозиториями и хуками выполнены в отдельных временных каталогах.

## 1. Цель работы

Реализовать Git Flow и GitLab Flow, отработать релиз и hotfix, сравнить стратегии.

## 2. Ход выполнения

### 2.1. Git Flow: develop и три feature-ветки
Для платежей использовано имя `feature/cart-total`, так как `feature/payment` уже есть после ЛР2.

```console
$ git checkout -b develop main
Switched to a new branch 'develop'
$ git commit -m "feat: add user authentication module"
[feature/user-authentication e9b8ee1] feat: add user authentication module
 1 file changed, 2 insertions(+)
 create mode 100644 lab0902/gitflow/auth.py
$ git checkout develop
Switched to branch 'develop'
$ git merge --no-ff feature/user-authentication -m 'merge: feature/user-authentication into develop'
Merge made by the 'ort' strategy.
 lab0902/gitflow/auth.py | 2 ++
 1 file changed, 2 insertions(+)
 create mode 100644 lab0902/gitflow/auth.py
$ git commit -m "feat: add registration module"
[feature/registration 0ea61cb] feat: add registration module
 1 file changed, 5 insertions(+)
 create mode 100644 lab0902/gitflow/registration.py
$ git checkout develop
Switched to branch 'develop'
$ git merge --no-ff feature/registration -m 'merge: feature/registration into develop'
Merge made by the 'ort' strategy.
 lab0902/gitflow/registration.py | 5 +++++
 1 file changed, 5 insertions(+)
 create mode 100644 lab0902/gitflow/registration.py
$ git commit -m "feat: add payment module"
[feature/cart-total 4da796a] feat: add payment module
 1 file changed, 2 insertions(+)
 create mode 100644 lab0902/gitflow/payment.py
$ git checkout develop
Switched to branch 'develop'
$ git merge --no-ff feature/cart-total -m 'merge: feature/cart-total into develop'
Merge made by the 'ort' strategy.
 lab0902/gitflow/payment.py | 2 ++
 1 file changed, 2 insertions(+)
 create mode 100644 lab0902/gitflow/payment.py
```

### 2.2. Релиз v1.0.0
```console
$ git checkout -b release/v1.0.0 develop
Switched to a new branch 'release/v1.0.0'
$ git commit -m "chore(release): bump version to 1.0.0"
[release/v1.0.0 9a6269b] chore(release): bump version to 1.0.0
 1 file changed, 1 insertion(+)
 create mode 100644 lab0902/gitflow/version.py
$ git commit -m "fix: round payment total in release"
[release/v1.0.0 c7bfc3a] fix: round payment total in release
 1 file changed, 1 insertion(+), 1 deletion(-)
$ git checkout main
Switched to branch 'main'
Your branch is ahead of 'origin/main' by 5 commits.
  (use "git push" to publish your local commits)
$ git merge --no-ff release/v1.0.0 -m 'merge: release/v1.0.0 into main'
Merge made by the 'ort' strategy.
 lab0902/gitflow/auth.py         | 2 ++
 lab0902/gitflow/payment.py      | 2 ++
 lab0902/gitflow/registration.py | 5 +++++
 lab0902/gitflow/version.py      | 1 +
 4 files changed, 10 insertions(+)
 create mode 100644 lab0902/gitflow/auth.py
 create mode 100644 lab0902/gitflow/payment.py
 create mode 100644 lab0902/gitflow/registration.py
 create mode 100644 lab0902/gitflow/version.py
$ git tag -a v1.0.0 -m 'Release v1.0.0'
$ git checkout develop
Switched to branch 'develop'
$ git merge --no-ff release/v1.0.0 -m 'merge: release/v1.0.0 into develop'
Merge made by the 'ort' strategy.
 lab0902/gitflow/payment.py | 2 +-
 lab0902/gitflow/version.py | 1 +
 2 files changed, 2 insertions(+), 1 deletion(-)
 create mode 100644 lab0902/gitflow/version.py
```

### 2.3. Hotfix v1.0.1
```console
$ git checkout -b hotfix/critical-bug main
Switched to a new branch 'hotfix/critical-bug'
$ git commit -m "fix: reject empty password"
[hotfix/critical-bug ea80fb2] fix: reject empty password
 1 file changed, 2 insertions(+)
$ git checkout main
Switched to branch 'main'
Your branch is ahead of 'origin/main' by 14 commits.
  (use "git push" to publish your local commits)
$ git merge --no-ff hotfix/critical-bug -m 'merge: hotfix/critical-bug into main'
Merge made by the 'ort' strategy.
 lab0902/gitflow/auth.py | 2 ++
 1 file changed, 2 insertions(+)
$ git tag -a v1.0.1 -m 'Hotfix v1.0.1'
$ git checkout develop
Switched to branch 'develop'
$ git merge --no-ff hotfix/critical-bug -m 'merge: hotfix/critical-bug into develop'
Merge made by the 'ort' strategy.
 lab0902/gitflow/auth.py | 2 ++
 1 file changed, 2 insertions(+)
$ git checkout main
Switched to branch 'main'
Your branch is ahead of 'origin/main' by 16 commits.
  (use "git push" to publish your local commits)
```

### 2.4. GitLab Flow
```console
$ git checkout -b feature/add-calculator main
Switched to a new branch 'feature/add-calculator'
$ git commit -m "feat: add calculator module"
[feature/add-calculator 117f7f5] feat: add calculator module
 1 file changed, 8 insertions(+)
 create mode 100644 lab0902/gitlabflow/calc.py
$ git checkout main
Switched to branch 'main'
Your branch is ahead of 'origin/main' by 16 commits.
  (use "git push" to publish your local commits)
$ git merge --no-ff feature/add-calculator -m 'merge: feature/add-calculator into main'
Merge made by the 'ort' strategy.
 lab0902/gitlabflow/calc.py | 8 ++++++++
 1 file changed, 8 insertions(+)
 create mode 100644 lab0902/gitlabflow/calc.py
```

Ветки окружений:

```console
$ git branch staging main
$ git branch production staging
```

**Рисунок 1 — Деплой веток staging и production.**

![Деплой веток staging и production](./img/1.png)

### 2.5. Trunk-based: feature-флаг
```console
$ git checkout -b feature/greeting-flag main
Switched to a new branch 'feature/greeting-flag'
$ git commit -m "feat: add greeting behind feature flag"
[feature/greeting-flag 01425a8] feat: add greeting behind feature flag
 1 file changed, 8 insertions(+)
 create mode 100644 lab0902/trunk/app.py
$ git checkout main
Switched to branch 'main'
Your branch is ahead of 'origin/main' by 18 commits.
  (use "git push" to publish your local commits)
$ git merge --no-ff feature/greeting-flag -m 'merge: feature/greeting-flag into main'
Merge made by the 'ort' strategy.
 lab0902/trunk/app.py | 8 ++++++++
 1 file changed, 8 insertions(+)
 create mode 100644 lab0902/trunk/app.py
$ git branch -d feature/greeting-flag
Deleted branch feature/greeting-flag (was 01425a8).
$ cd lab0902/trunk && python3 -c 'from app import greeting; print(greeting("Ислам"))'
Привет, Ислам
$ cd lab0902/trunk && NEW_GREETING=1 python3 -B -c 'from app import greeting; print(greeting("Ислам"))'
Добро пожаловать, Ислам!
$ git commit -m "ci: add GitLab Flow pipeline and strategies comparison"
[main 2b356d1] ci: add GitLab Flow pipeline and strategies comparison
 2 files changed, 46 insertions(+)
 create mode 100644 .github/workflows/lab09.yml
 create mode 100644 lab0902/STRATEGIES.md
```

**Рисунок 2 — Feature-флаг.**

![Feature-флаг](./img/2.png)

### 2.6. Граф и теги
```console
$ git tag -n1 -l 'v1*'
v1.0.0          Release v1.0.0
v1.0.1          Hotfix v1.0.1
$ git log --oneline --graph -28 main
* 2b356d1 ci: add GitLab Flow pipeline and strategies comparison
*   dfc73e1 merge: feature/greeting-flag into main
|\  
| * 01425a8 feat: add greeting behind feature flag
|/  
*   b72b909 merge: feature/add-calculator into main
|\  
| * 117f7f5 feat: add calculator module
|/  
*   d55cf31 merge: hotfix/critical-bug into main
|\  
| * ea80fb2 fix: reject empty password
|/  
*   7e234b0 merge: release/v1.0.0 into main
|\  
| * c7bfc3a fix: round payment total in release
| * 9a6269b chore(release): bump version to 1.0.0
| *   6545ab9 merge: feature/cart-total into develop
| |\  
| | * 4da796a feat: add payment module
| |/  
| *   0772b43 merge: feature/registration into develop
| |\  
| | * 0ea61cb feat: add registration module
| |/  
| * fd6d9cf merge: feature/user-authentication into develop
|/| 
| * e9b8ee1 feat: add user authentication module
|/  
* 8624de6 fix: run pre-push tests with pytest
* 313612f ci: add hooks, apps and workflows for labs 5-8
* 5305168 chore: configure Git LFS tracking
* 256e22e chore: update shared-library submodule
* 558c8ae feat: add shared-library and shared-assets submodules
* c22ea58 Update README.md
* 0df20c1 Add files via upload
* 32dc84c Create README.md
* 77448d5 Create README.md
* bae2450 Create README.md
* fd9309e Create README.md
* 20918bd Create README.md
```

Сравнение и тезисы презентации: [STRATEGIES.md](STRATEGIES.md). Деплой веток `staging` и `production` описан в [lab09.yml](../.github/workflows/lab09.yml).

**Рисунок 3 — Граф веток Git Flow и GitLab Flow.**

![Граф веток Git Flow и GitLab Flow](./img/3.png)

### Скриншоты выполнения

Снимки сделаны в терминале облачной среды (приглашение `cloud`) при проверке репозитория.

**Рисунок 1 — Граф веток Git Flow и GitLab Flow.**

![Рисунок 1](./img/1.png)

**Рисунок 2 — Feature-флаг.**

![Рисунок 2](./img/2.png)

**Рисунок 3 — Деплой веток staging и production.**

![Рисунок 3](./img/3.png)

## 3. Действия в веб-интерфейсе GitHub (выполнить и приложить скриншоты)

- [ ] Insights → Network: снять граф веток.
- [ ] Actions → `lab09-gitlab-flow`: запуски для `staging` и `production`.
- [ ] Для следующих изменений использовать Pull Request вместо локального merge и приложить один пример.

## 4. Контрольные вопросы

**1. Основные ветки Git Flow?**

`main` и `develop`.

**2. Зачем `develop`?**

Собирает изменения для следующего релиза.

**3. Как создаётся и сливается release-ветка?**

От `develop`; после подготовки вливается в `main` (с тегом) и в `develop`.

**4. Отличие hotfix от feature?**

Hotfix создаётся от `main` и вливается в `main` и `develop`.

**5. Ветки GitLab Flow?**

`main`, feature-ветки и ветки окружений.

**6. Деплой на staging в GitLab Flow?**

Обновление ветки `staging` запускает пайплайн деплоя.

**7. Суть Trunk-based?**

Одна основная ветка, короткие feature-ветки, частые слияния.

**8. Что дают feature-флаги?**

Незаконченный код можно слить, не включая пользователям.

**9. Стратегия для стартапа?**

Trunk-based при наличии автотестов: быстрые релизы и мало накладных расходов.

**10. Когда Git Flow?**

Плановые версионные релизы и поддержка выпущенных версий.

## 5. Вывод

На практике пройдены релиз и hotfix по Git Flow, feature-цикл GitLab Flow и feature-флаг. Git Flow требует заметно больше слияний, чем остальные подходы.
