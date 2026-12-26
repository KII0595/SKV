# Отчёт по лабораторной работе №8

**Тема:** «Git Submodules, Git LFS и Container Registry»

- **Дисциплина:** Системы контроля версий
- **Студент:** Кочкарев Ислам Ильясович
- **Группа:** ПИН-б-о-24-1, курс 3, семестр 5

Вместо GitLab используется GitHub. Блоки `console` содержат вывод команд, выполненных в Linux (Git 2.43.0). Служебные строки подписи коммитов и пути временных каталогов в выводе сокращены.

Скриншоты сняты в терминале облачной среды (приглашение `cloud`) на копии этого репозитория; демонстрации с локальными удалёнными репозиториями и хуками выполнены в отдельных временных каталогах.

## 1. Цель работы

Подключить зависимости через submodules, хранить бинарные файлы в LFS и опубликовать Docker-образ в реестре.

## 2. Ход выполнения

### 2.1. Два submodule
Чтобы не заводить отдельные репозитории, библиотеки размещены в этом же репозитории в независимых ветках `shared-library` и `shared-assets`. До отправки на GitHub их адрес временно перенаправлялся на локальную копию (`url.*.insteadOf`).

```console
$ git submodule add -b shared-library https://github.com/KII0595/SKV.git lab0802/libs/shared
Cloning into '~/SKV/lab0802/libs/shared'...
done.
$ git submodule add -b shared-assets https://github.com/KII0595/SKV.git lab0802/libs/assets
Cloning into '~/SKV/lab0802/libs/assets'...
done.
$ git submodule status
 898bfb86d5ca0831d5e62b0fb651b22e4d58b28e lab0802/libs/assets (heads/shared-assets)
 afcfce660db413c1430dee55b6440f7519c1724c lab0802/libs/shared (heads/shared-library)
$ cat .gitmodules
[submodule "lab0802/libs/shared"]
	path = lab0802/libs/shared
	url = https://github.com/KII0595/SKV.git
	branch = shared-library
[submodule "lab0802/libs/assets"]
	path = lab0802/libs/assets
	url = https://github.com/KII0595/SKV.git
	branch = shared-assets
$ git commit -m "feat: add shared-library and shared-assets submodules"
[main 558c8ae] feat: add shared-library and shared-assets submodules
 3 files changed, 10 insertions(+)
 create mode 100644 .gitmodules
 create mode 160000 lab0802/libs/assets
 create mode 160000 lab0802/libs/shared
```

### 2.2. Обновление submodule
```console
$ git submodule update --remote lab0802/libs/shared
From ~/skv
   9ba5eff..64aaf71  shared-library -> origin/shared-library
Submodule path 'lab0802/libs/shared': checked out '6281e0d459b984dcf13151ae051fe0f38e456a4b'
$ git diff --submodule=log -- lab0802/libs/shared
Submodule lab0802/libs/shared 9ba5eff..64aaf71:
  > feat: add multiply function
$ git commit -m "chore: update shared-library submodule"
[main 256e22e] chore: update shared-library submodule
 1 file changed, 1 insertion(+), 1 deletion(-)
```

### 2.3. Git LFS
Настроено отслеживание типов файлов, правила записаны в [.gitattributes](.gitattributes).

```console
$ git lfs track '*.png' '*.pdf' '*.zip' '*.mp3' '*.mp4'
Tracking "*.png"
Tracking "*.pdf"
Tracking "*.zip"
Tracking "*.mp3"
Tracking "*.mp4"
```

**Не выполнено:** бинарные файлы в репозиторий не добавлены. Выполнить и вставить сюда вывод:

```bash
git lfs install
cd lab0802
head -c 1048576 /dev/urandom > sample.png
head -c 524288 /dev/urandom > document.pdf
git add sample.png document.pdf
git commit -m "feat: add binary files via Git LFS"
git push origin main
git lfs ls-files -s
git cat-file -p HEAD:lab0802/sample.png
```

### 2.4. Клонирование вместе с submodules
Проверено на локальной копии.

```console
$ git clone --recurse-submodules https://github.com/KII0595/SKV.git skv-clone
$ ls ~/skv-clone/lab0802/libs/shared ~/skv-clone/lab0802/libs/assets
~/skv-clone/lab0802/libs/assets:
README.md
style.css

~/skv-clone/lab0802/libs/shared:
README.md
utils.py
```

### 2.5. Приложение использует код из submodule
```console
$ cd lab0802 && python3 -B -c 'from app import app; print(app.test_client().get("/").get_json())'
{'message': 'Hello, Container Registry!', 'version': '1.0.0'}
```

**Рисунок 1 — Submodules и правила Git LFS.**

![Submodules и правила Git LFS](./img/1.png)

### 2.6. Container Registry
[Dockerfile](Dockerfile) и [.github/workflows/lab08.yml](../.github/workflows/lab08.yml): проверка LFS и submodules, сборка образа, проверка запуском, публикация `ghcr.io/kii0595/skv-lab08:1.0.0` и его загрузка отдельным заданием. Образ собирается в GitHub Actions.

**Рисунок 2 — Задания пайплайна lab08-registry.**

![Задания пайплайна lab08-registry](./img/2.png)

### Submodule и subtree

| Критерий | Submodule | Subtree |
|:---|:---|:---|
| Хранение | ссылка на коммит | копия файлов |
| Клонирование | нужен `--recurse-submodules` | ничего дополнительного |
| Изменения | отдельный коммит и обновление ссылки | обычный коммит |

### Скриншоты выполнения

Снимки сделаны в терминале облачной среды (приглашение `cloud`) при проверке репозитория.

**Рисунок 1 — Submodules и правила Git LFS.**

![Рисунок 1](./img/1.png)

**Рисунок 2 — Задания пайплайна lab08-registry.**

![Рисунок 2](./img/2.png)

## 3. Действия в веб-интерфейсе GitHub (выполнить и приложить скриншоты)

- [ ] Actions → `lab08-registry`: успешная сборка и публикация.
- [ ] Профиль → Packages: образ `skv-lab08`.

## 4. Контрольные вопросы

**1. Что такое submodule?**

Вложенный репозиторий, закреплённый на конкретном коммите.

**2. Как добавить?**

`git submodule add <url> <путь>`, затем коммит.

**3. Как клонировать со всеми submodules?**

`git clone --recurse-submodules <url>`.

**4. Что такое Git LFS?**

Расширение: в Git хранятся указатели, большие файлы лежат отдельно.

**5. Как настроить LFS?**

`git lfs install`, `git lfs track "*.png"`, закоммитить `.gitattributes`.

**6. Что хранить в LFS?**

Крупные бинарные файлы: изображения, видео, архивы, макеты.

**7. Что такое Container Registry?**

Хранилище Docker-образов, доступное из CI/CD.

**8. Как опубликовать образ?**

`docker login`, `docker build -t реестр/имя:тег .`, `docker push`.

**9. Submodules и Subtree?**

См. таблицу выше.

**10. Как использовать образ в другом проекте?**

`docker pull ghcr.io/владелец/имя:тег` или `FROM` в Dockerfile при наличии доступа.

## 5. Вывод

Подключены два submodule, одна зависимость обновлена, настроены правила Git LFS (загрузка бинарных файлов ещё не выполнена), подготовлен пайплайн публикации образа.
