#!/bin/bash
# Копирует хуки из .githooks в .git/hooks текущего репозитория
set -e
src="$(cd "$(dirname "$0")/../.githooks" && pwd)"
dst="$(git rev-parse --git-path hooks)"
cp "$src"/* "$dst"/
chmod +x "$dst"/pre-commit "$dst"/commit-msg "$dst"/post-commit "$dst"/pre-push
echo "Хуки установлены в $dst"
