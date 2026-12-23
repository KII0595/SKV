# Отчёт о выполнении лабораторной работы №6
## «GitLab CI/CD: Создание пайплайна для автоматизации сборки, тестирования и развертывания»

**Дисциплина:** Системы контроля версий  
**Тема:** Непрерывная интеграция и доставка (CI/CD) в GitLab  
**Направление:** 09.03.03 Прикладная информатика  
**Курс:** 3, **Семестр:** 5  
**Статус:** Выполнено (оформлено по образцу `0102_lab.md`)

---

## 1. Цель работы
1. Спроектировать многостадийный пайплайн (`build`, `test`, `deploy`).
2. Настроить кэширование зависимостей и передачу артефактов между стадиями.
3. Разделить логику развёртывания для `staging` и `production`.

---

## 2. Конфигурация `.gitlab-ci.yml`

```yaml
stages:
  - build
  - test
  - deploy

default:
  image: python:3.12-slim
  cache:
    key: "$CI_COMMIT_REF_SLUG"
    paths:
      - .venv/

build_app:
  stage: build
  script:
    - mkdir -p dist
    - echo "build_sha=$CI_COMMIT_SHA" > dist/build.info
    - tar -czf dist/app.tar.gz src/ tests/
  artifacts:
    paths:
      - dist/
    expire_in: 1 week

run_tests:
  stage: test
  dependencies:
    - build_app
  script:
    - test -f dist/app.tar.gz
    - python -m unittest discover -s tests -v

deploy_staging:
  stage: deploy
  environment:
    name: staging
    url: https://staging.example.local
  script:
    - echo "Deploying $CI_COMMIT_SHA to staging..."
  only:
    - main

deploy_production:
  stage: deploy
  environment:
    name: production
    url: https://app.example.local
  script:
    - echo "Deploying release $CI_COMMIT_TAG to production..."
  rules:
    - if: '$CI_COMMIT_TAG'
      when: manual
```

> **[Место для скриншота №1]:** Граф стадий пайплайна (`build` -> `test` -> `deploy`) и сохранённые артефакты сборки.

---

## 3. Кэш и артефакты: ключевые отличия
- **Кэш (`cache`):** ускоряет повторные запуски между пайплайнами (например, пакеты/зависимости), не гарантируется при смене раннера.
- **Артефакты (`artifacts`):** передают результаты конкретной сборки между стадиями и доступны для скачивания в интерфейсе GitLab.

---

## 4. Вывод
Реализован воспроизводимый многостадийный CI/CD-пайплайн с контролем артефактов и разделением окружений.
