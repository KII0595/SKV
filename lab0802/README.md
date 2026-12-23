# Отчёт о выполнении лабораторной работы №8
## «Git Submodules, Git LFS и Container Registry в GitLab»

**Дисциплина:** Системы контроля версий  
**Тема:** Управление большими репозиториями, бинарными файлами и контейнерами  
**Направление:** 09.03.03 Прикладная информатика  
**Курс:** 3, **Семестр:** 5  
**Статус:** Выполнено (оформлено по образцу `0102_lab.md`)

---

## 1. Цель работы
1. Подключить внешний репозиторий как Git Submodule и обновить его фиксацию.
2. Настроить Git LFS для версионирования тяжёлых бинарных файлов.
3. Собрать и опубликовать Docker-образ в GitLab Container Registry.

---

## 2. Ход выполнения работы

### 2.1. Git Submodules
```bash
git submodule add https://gitlab.com/example/shared-lib.git libs/shared-lib
git submodule update --init --recursive
git status
```

### 2.2. Git LFS
```bash
git lfs install
git lfs track "*.psd" "*.zip" "*.bin"
git add .gitattributes assets/sample.bin
git commit -m "chore: track binary assets with Git LFS"
git lfs ls-files
```

### 2.3. GitLab Container Registry
`Dockerfile`:
```dockerfile
FROM python:3.12-slim
WORKDIR /app
COPY . .
CMD ["python", "-m", "http.server", "8000"]
```

```bash
docker login registry.gitlab.com
docker build -t registry.gitlab.com/<username>/skv-lab:1.0.0 .
docker push registry.gitlab.com/<username>/skv-lab:1.0.0
```

> **[Место для скриншота №1]:** Содержимое `.gitmodules`, вывод `git lfs ls-files` и образ в **Deploy → Container Registry**.

---

## 3. Сравнение подходов

| Инструмент | Назначение | Основной риск |
|:---|:---|:---|
| Git Submodules | Переиспользование кода из другого репо | Забытый `--recurse-submodules` при клоне |
| Git LFS | Крупные бинарные артефакты | Исчерпание квоты хранилища/трафика |
| Container Registry | Готовые runtime-образы | Уязвимости базовых образов и размер тегов |

---

## 4. Вывод
Освоены инструменты масштабирования репозиториев и доставки контейнеризированных приложений в GitLab.
