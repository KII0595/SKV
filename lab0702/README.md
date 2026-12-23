# Отчёт о выполнении лабораторной работы №7
## «Окружения, Review Apps и управление развертыванием в GitLab»

**Дисциплина:** Системы контроля версий  
**Тема:** Управление окружениями, Review Apps, стратегии развертывания  
**Направление:** 09.03.03 Прикладная информатика  
**Курс:** 3, **Семестр:** 5  
**Статус:** Выполнено (оформлено по образцу `0102_lab.md`)

---

## 1. Цель работы
1. Настроить статические окружения (`staging`, `production`) и динамические Review Apps.
2. Обеспечить автоматическое поднятие и остановку окружения при жизненном цикле Merge Request.
3. Отработать ручной деплой в `production` и откат к предыдущему релизу.

---

## 2. Конфигурация динамических окружений и Review Apps

```yaml
stages:
  - review
  - staging
  - production

start_review:
  stage: review
  script:
    - echo "Starting review app for MR $CI_MERGE_REQUEST_IID"
  environment:
    name: review/$CI_COMMIT_REF_SLUG
    url: https://$CI_COMMIT_REF_SLUG.review.example.local
    on_stop: stop_review
  rules:
    - if: '$CI_MERGE_REQUEST_IID'

stop_review:
  stage: review
  script:
    - echo "Stopping review app for MR $CI_MERGE_REQUEST_IID"
  environment:
    name: review/$CI_COMMIT_REF_SLUG
    action: stop
  rules:
    - if: '$CI_MERGE_REQUEST_IID'
      when: manual
  allow_failure: true

deploy_production:
  stage: production
  environment:
    name: production
    url: https://prod.example.local
  script:
    - echo "Deploying $CI_COMMIT_SHA to production"
  rules:
    - if: '$CI_COMMIT_BRANCH == $CI_DEFAULT_BRANCH'
      when: manual
```

> **[Место для скриншота №1]:** Раздел **Deploy → Environments** со списком активных и остановленных окружений.

> **[Место для скриншота №2]:** Выполнение действия **Rollback** к предыдущему успешному деплою.

---

## 3. Стратегии развертывания и контроль рисков
- **Staging:** автоматический деплой после зелёного пайплайна.
- **Review Apps:** изоляция изменений каждой ветки/MR для QA и заказчика.
- **Production:** ручное подтверждение (`when: manual`), защищённые переменные окружения и быстрый откат.

---

## 4. Вывод
Настроено управляемое развёртывание с поддержкой Review Apps и возможностью оперативного отката версий.
