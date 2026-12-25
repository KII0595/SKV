# Отчёт по лабораторной работе №7

**Тема:** «Окружения, Review Apps и управление развёртыванием»

- **Дисциплина:** Системы контроля версий
- **Студент:** Кочкарев Ислам Ильясович
- **Группа:** ПИН-б-о-24-1, курс 3, семестр 5

Вместо GitLab используется GitHub. Блоки `console` содержат вывод команд, выполненных в Linux (Git 2.43.0). Служебные строки подписи коммитов и пути временных каталогов в выводе сокращены.

## 1. Цель работы

Настроить окружения staging и production, временные окружения для запросов на слияние, ручной деплой и откат.

## 2. Ход выполнения

Приложение [app.py](app.py) берёт окружение и версию из переменных. Скрипт [deploy.sh](deploy.sh) выполняет учебный деплой.

### 2.1. Тесты
```console
$ python -m pytest tests -v -p no:cacheprovider
============================= test session starts ==============================
platform linux -- Python 3.13.18, pytest-9.1.1, pluggy-1.6.0 -- /usr/local/bin/python
rootdir: ~/SKV/lab0702
plugins: platformdirs-4.13.5, anyio-4.15.1, cov-7.1.0
collecting ... collected 2 items

tests/test_app.py::test_environment_from_variable PASSED                 [ 50%]
tests/test_app.py::test_version_from_variable PASSED                     [100%]

============================== 2 passed in 0.07s ===============================
```

### 2.2. Проверка деплоя (локально)
```console
$ ./deploy.sh staging 3101
{"environment":"staging","message":"Hello from Environments!"}
Deploy to staging: OK
$ ./deploy.sh production 3102
{"environment":"production","message":"Hello from Environments!"}
Deploy to production: OK
```

### 2.3. Пайплайн
Файл [.github/workflows/lab07.yml](../.github/workflows/lab07.yml):

- push в `main`: тесты и деплой в `staging`;
- Pull Request: окружение `review/pr-N`, при закрытии выполняется `stop_review`;
- ручной запуск с флажком: деплой в `production` и release notes;
- [Dockerfile](Dockerfile) описывает образ приложения.

Постоянного хостинга нет, поэтому публичного URL у окружений нет: приложение поднимается на время выполнения задания.

## 3. Действия в веб-интерфейсе GitHub (выполнить и приложить скриншоты)

- [ ] Открыть Pull Request с изменением в `lab0702` и снять окружение `review/pr-N`; закрыть PR и показать `stop_review`.
- [ ] Settings → Environments → production: добавить Required reviewers.
- [ ] Для `staging` и `production` задать переменные окружения (Environment variables).
- [ ] Откат: в Actions открыть предыдущий успешный запуск и нажать Re-run jobs.

## 4. Контрольные вопросы

**1. Что такое окружение и какие бывают?**

Именованная цель развёртывания: статические, динамические, review, защищённые.

**2. Что такое Review Apps?**

Временное окружение для проверки изменений из запроса на слияние.

**3. Как создать его автоматически?**

Задание на событие запроса на слияние с динамическим именем окружения.

**4. Как сделать ручной деплой в production?**

GitLab: `when: manual`. GitHub: `workflow_dispatch` или обязательное одобрение окружения.

**5. Как ограничить, кто деплоит?**

Защищённое окружение с перечнем разрешённых пользователей.

**6. Как остановить Review App?**

GitLab: `on_stop` и `action: stop`. GitHub: задание на событие `pull_request: closed`.

**7. Что такое динамические окружения?**

Окружения, имя которых формируется из переменных, например номера PR.

**8. Переменные только для окружения?**

Задаются в настройках конкретного окружения.

**9. Как посмотреть историю и откатиться?**

В разделе окружений видна история деплоев; откат это повторный деплой прошлой версии.

**10. Continuous Deployment и Delivery?**

Deployment выкатывает в production автоматически, Delivery готовит релиз, а выкатывает человек.

## 5. Вывод

Описаны три типа окружений, скрипт деплоя проверен локально для staging и production.
