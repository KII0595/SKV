#!/bin/bash
# Учебный деплой: запускает приложение с настройками окружения и проверяет его
# Использование: ./deploy.sh <окружение> <порт>
set -euo pipefail
cd "$(dirname "$0")"
ENVIRONMENT="$1" PORT="$2" python3 app.py > "/tmp/$1.log" 2>&1 &
pid=$!
trap 'kill $pid' EXIT
for _ in $(seq 20); do
    curl -sf "http://127.0.0.1:$2/health" > /dev/null && break
    sleep 0.5
done
curl -sf "http://127.0.0.1:$2/"
echo "Deploy to $1: OK"
