# Как сделать свои скриншоты

Команды выполняются в вашем терминале, в папке свежего клона. После каждого блока сделайте снимок и замените им файл в `img/` соответствующей лабораторной. Затем уберите из отчёта фразу про облачную среду (или оставьте у тех снимков, которые не меняли).

```bash
sudo apt install git-lfs python3-pytest python3-flask flake8 curl
git clone --recurse-submodules git@github.com:KII0595/SKV.git skv-shots
cd skv-shots
```

## ЛР4
```bash
git log --oneline --graph -8 origin/feature/experiment
git log --oneline --graph -6 origin/feature/clean_history
```

## ЛР5 (в отдельной папке)
```bash
SKV=$(pwd); mkdir ~/hooks-demo && cd ~/hooks-demo && git init -q -b main
bash $SKV/lab0502/scripts/install-hooks.sh
printf 'def hello(:\n' > test.py; git add test.py; git commit -m 'feat: add test file'
echo 'print(1)' > test.py; git add test.py; git commit -m 'add test file'
git commit -m 'feat: add test file'
cd $SKV
```

## ЛР6 и ЛР7
```bash
(cd lab0602 && python3 -m pytest tests -v)
(cd lab0702 && ./deploy.sh staging 3101 && ./deploy.sh production 3102)
```

## ЛР8
```bash
git submodule status
cat .gitmodules lab0802/.gitattributes
```

## ЛР9
```bash
git log --oneline --graph -19 origin/develop
(cd lab0902/trunk && NEW_GREETING=1 python3 -c 'from app import greeting; print(greeting("Ислам"))')
```

## ЛР10
```bash
(cd lab1002 && python3 -m pytest tests -v && python3 src/filetool.py --version)
```

## ЛР3
Нужны учебные репозитории «оригинал» и «форк»: повторите команды из раздела 2 отчёта с двумя локальными bare-репозиториями (`git init --bare`).

## Пайплайны
Снимки успешных запусков делаются в браузере: https://github.com/KII0595/SKV/actions
