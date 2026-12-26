# Отчёт по лабораторной работе №4

**Тема:** «Управление историей коммитов: rebase, reset, revert и интерактивный rebase»

- **Дисциплина:** Системы контроля версий
- **Студент:** Кочкарев Ислам Ильясович
- **Группа:** ПИН-б-о-24-1, курс 3, семестр 5

Вместо GitLab используется GitHub. Блоки `console` содержат вывод команд, выполненных в Linux (Git 2.43.0). Служебные строки подписи коммитов и пути временных каталогов в выводе сокращены.

Скриншоты сняты в терминале облачной среды (приглашение `cloud`) на копии этого репозитория; демонстрации с локальными удалёнными репозиториями и хуками выполнены в отдельных временных каталогах.

## 1. Цель работы

Освоить `reset`, `revert`, `restore`, `commit --amend`, интерактивный rebase и безопасный принудительный push.

## 2. Ход выполнения

Ветки с результатами: `feature/experiment`, `feature/rebase_experiment`, `feature/clean_history`.

### 2.1. git reset (soft, mixed, hard)
```console
$ git checkout -b feature/experiment main
Switched to a new branch 'feature/experiment'
$ git add file1.txt
$ git commit -m "feat: add file1"
[feature/experiment 6fec488] feat: add file1
 1 file changed, 1 insertion(+)
 create mode 100644 lab0402/experiment/file1.txt
$ git add file2.txt
$ git commit -m "feat: add file2"
[feature/experiment 2939005] feat: add file2
 1 file changed, 1 insertion(+)
 create mode 100644 lab0402/experiment/file2.txt
$ git add file3.txt
$ git commit -m "feat: add file3"
[feature/experiment a54d92b] feat: add file3
 1 file changed, 1 insertion(+)
 create mode 100644 lab0402/experiment/file3.txt
$ git log --oneline -3
a54d92b feat: add file3
2939005 feat: add file2
6fec488 feat: add file1
$ git reset --soft HEAD~1
$ git status --short
A  file3.txt
$ git commit -m "feat: add file3"
[feature/experiment a54d92b] feat: add file3
 1 file changed, 1 insertion(+)
 create mode 100644 lab0402/experiment/file3.txt
$ git reset --mixed HEAD~1
$ git status --short
?? file3.txt
$ git add file3.txt
$ git commit -m "feat: add file3"
[feature/experiment a54d92b] feat: add file3
 1 file changed, 1 insertion(+)
 create mode 100644 lab0402/experiment/file3.txt
$ git add file4.txt
$ git commit -m "feat: add file4"
[feature/experiment f94dd1b] feat: add file4
 1 file changed, 1 insertion(+)
 create mode 100644 lab0402/experiment/file4.txt
$ git reset --hard HEAD~1
HEAD is now at a54d92b feat: add file3
$ ls
file1.txt
file2.txt
file3.txt
```

### 2.2. Восстановление через reflog
```console
$ git reflog -3
a54d92b HEAD@{0}: reset: moving to HEAD~1
f94dd1b HEAD@{1}: commit: feat: add file4
a54d92b HEAD@{2}: commit: feat: add file3
$ git branch recovery-branch f94dd1b
$ git log --oneline -2 recovery-branch
f94dd1b feat: add file4
a54d92b feat: add file3
$ git branch -D recovery-branch
Deleted branch recovery-branch (was f94dd1b).
```

### 2.3. git revert
```console
$ git add data.txt
$ git commit -m "feat: add important data"
[feature/experiment 3014bfd] feat: add important data
 1 file changed, 1 insertion(+)
 create mode 100644 lab0402/experiment/data.txt
$ git add data.txt
$ git commit -m "fix: corrupt data"
[feature/experiment ec0df1e] fix: corrupt data
 1 file changed, 1 insertion(+), 1 deletion(-)
$ git revert --no-edit HEAD
[feature/experiment 05172fd] Revert "fix: corrupt data"
 Date: Sat Dec 26 00:55:46 2026 +0300
 1 file changed, 1 insertion(+), 1 deletion(-)
$ cat data.txt
Важные данные
$ git log --oneline -3
05172fd Revert "fix: corrupt data"
ec0df1e fix: corrupt data
3014bfd feat: add important data
```

### 2.4. git restore
```console
$ git status --short
 M data.txt
$ git restore data.txt
$ cat data.txt
Важные данные
$ git add data.txt
$ git restore --staged data.txt
$ git status --short
 M data.txt
$ git restore data.txt
```

### 2.5. git commit --amend
```console
$ git add app.py
$ git commit -m "feat: add app fumction"
[feature/experiment b80ee7b] feat: add app fumction
 1 file changed, 1 insertion(+)
 create mode 100644 lab0402/experiment/app.py
$ git commit --amend -m "feat: add app function"
$ git log -1 --format='%h %s'
fbb787b feat: add app function
```

**Рисунок 1 — Ветка с reset, revert и amend.**

![Ветка с reset, revert и amend](./img/1.png)

### 2.6. Интерактивный rebase: reword
Редактор заменён скриптами, чтобы шаги повторялись автоматически. Вручную то же делается правкой списка в редакторе. Скрипт `reword.sh` заменяет `feat: add line N` на `docs: update line N with description` для строк 3–5.

```console
$ git checkout -q -b feature/rebase_experiment main
$ git log --oneline -5
fe50b6c feat: add line 5
63fc7e0 feat: add line 4
2f6e454 feat: add line 3
381f8bd feat: add line 2
6818bb2 feat: add line 1
$ GIT_SEQUENCE_EDITOR="sed -i 's/^pick/reword/'" GIT_EDITOR=~/reword.sh git rebase -i HEAD~3
[detached HEAD 2cb9e16] docs: update line 3 with description
 Date: Sat Dec 26 00:55:47 2026 +0300
 1 file changed, 1 insertion(+)
[detached HEAD 17cc495] docs: update line 4 with description
 Date: Sat Dec 26 00:55:47 2026 +0300
 1 file changed, 1 insertion(+)
[detached HEAD f24358e] docs: update line 5 with description
 Date: Sat Dec 26 00:55:47 2026 +0300
 1 file changed, 1 insertion(+)
Successfully rebased and updated refs/heads/feature/rebase_experiment.
$ git log --oneline -5
f24358e docs: update line 5 with description
17cc495 docs: update line 4 with description
2cb9e16 docs: update line 3 with description
381f8bd feat: add line 2
6818bb2 feat: add line 1
```

### 2.7. squash
```console
$ GIT_SEQUENCE_EDITOR="sed -i '2,3s/^pick/squash/'" GIT_EDITOR=true git rebase -i HEAD~5
[detached HEAD 692447c] feat: add line 1
 Date: Sat Dec 26 00:55:46 2026 +0300
 1 file changed, 3 insertions(+)
 create mode 100644 lab0402/rebase/file.txt
Successfully rebased and updated refs/heads/feature/rebase_experiment.
$ git log --oneline -3
2681539 docs: update line 5 with description
4641789 docs: update line 4 with description
692447c feat: add line 1
$ git log -1 --format=%B HEAD~2 | grep -v -e '^Co-' -e '^Claude-' -e '^$'
feat: add line 1
feat: add line 2
docs: update line 3 with description
```

### 2.8. drop
```console
$ git log --oneline -4
7b90bed chore: add debug file
2681539 docs: update line 5 with description
4641789 docs: update line 4 with description
692447c feat: add line 1
$ GIT_SEQUENCE_EDITOR="sed -i '/add debug file/s/^pick/drop/'" git rebase -i HEAD~2
Successfully rebased and updated refs/heads/feature/rebase_experiment.
$ git log --oneline -3
2681539 docs: update line 5 with description
4641789 docs: update line 4 with description
692447c feat: add line 1
$ ls
file.txt
```

### 2.9. edit
```console
$ GIT_SEQUENCE_EDITOR="sed -i '1s/^pick/edit/'" git rebase -i HEAD~2
Stopped at 4641789...  docs: update line 4 with description
You can amend the commit now, with

  git commit --amend '-S'

Once you are satisfied with your changes, run

  git rebase --continue
$ git add note.txt
$ git commit --amend --no-edit -q
$ git rebase --continue
Successfully rebased and updated refs/heads/feature/rebase_experiment.
$ git log --oneline -3
6afb1a3 docs: update line 5 with description
27329a5 docs: update line 4 with description
692447c feat: add line 1
```

### 2.10. Принудительный push
Перед переписыванием истории ветка была отправлена в тестовый удалённый репозиторий, поэтому обычный push отклоняется.

```console
$ git push ~/fork.git feature/rebase_experiment
To ~/fork.git
 ! [rejected]        feature/rebase_experiment -> feature/rebase_experiment (non-fast-forward)
error: failed to push some refs to '~/fork.git'
hint: Updates were rejected because the tip of your current branch is behind
hint: its remote counterpart. If you want to integrate the remote changes,
hint: use 'git pull' before pushing again.
hint: See the 'Note about fast-forwards' in 'git push --help' for details.
$ git push --force-with-lease=feature/rebase_experiment:$(git ls-remote ~/fork.git feature/rebase_experiment | cut -f1) ~/fork.git feature/rebase_experiment
To ~/fork.git
 + fe50b6c...6afb1a3 feature/rebase_experiment -> feature/rebase_experiment (forced update)
```

### 2.11. Комплексное задание: пять коммитов и «секрет»
```console
$ git checkout -q -b feature/clean_history main
$ git reset --soft HEAD~1
$ git commit -m "feat: add final part"
[feature/clean_history 5b212a7] feat: add final part
 1 file changed, 1 insertion(+)
 create mode 100644 lab0402/clean/part5.txt
$ git add secret.txt
$ git commit -m "fix: add secret"
[feature/clean_history ea8f7c6] fix: add secret
 1 file changed, 1 insertion(+)
 create mode 100644 lab0402/clean/secret.txt
$ git log --oneline main..HEAD
ea8f7c6 fix: add secret
5b212a7 feat: add final part
65a2a09 feat: add part 4
f800dca feat: add part 3
3c129aa feat: add part 2
0280342 feat: add part 1
```

Удаление файла из всей истории ветки:

```console
$ FILTER_BRANCH_SQUELCH_WARNING=1 git filter-branch --force --index-filter 'git rm --cached --ignore-unmatch lab0402/clean/secret.txt' --prune-empty main..HEAD
Rewrite ea8f7c61ef556c97616f2f18cb7c7cce7323fc0c (6/6) (0 seconds passed, remaining 0 predicted)    rm 'lab0402/clean/secret.txt'

Ref 'refs/heads/feature/clean_history' was rewritten
$ git log --oneline main..HEAD
a70a264 feat: add final part
509d445 feat: add part 4
1c5cad7 feat: add part 3
f13b425 feat: add part 2
57582c1 feat: add part 1
$ git log --oneline HEAD -- lab0402/clean/secret.txt
```

Переименование 2-го и 4-го коммитов (скрипт `reword2.sh` меняет их префикс на `docs:`):

```console
$ GIT_SEQUENCE_EDITOR="sed -i -e '2s/^pick/reword/' -e '4s/^pick/reword/'" GIT_EDITOR=~/reword2.sh git rebase -i HEAD~5
[detached HEAD 6e3e6a1] docs: describe part 2
 Date: Sat Dec 26 00:55:49 2026 +0300
 1 file changed, 1 insertion(+)
 create mode 100644 lab0402/clean/part2.txt
[detached HEAD 7232d29] docs: describe part 4
 Date: Sat Dec 26 00:55:49 2026 +0300
 1 file changed, 1 insertion(+)
 create mode 100644 lab0402/clean/part4.txt
Successfully rebased and updated refs/heads/feature/clean_history.
$ git log --oneline main..HEAD
dcea61d feat: add final part
7232d29 docs: describe part 4
708615f feat: add part 3
6e3e6a1 docs: describe part 2
57582c1 feat: add part 1
```

`filter-branch` считается устаревшим, на практике используют `git filter-repo`. Пароль, уже попавший на сервер, всё равно нужно сменить.

**Рисунок 2 — История после интерактивного rebase.**

![История после интерактивного rebase](./img/2.png)

### Скриншоты выполнения

Снимки сделаны в терминале облачной среды (приглашение `cloud`) при проверке репозитория.

**Рисунок 1 — Ветка с reset, revert и amend.**

![Рисунок 1](./img/1.png)

**Рисунок 2 — История после интерактивного rebase.**

![Рисунок 2](./img/2.png)

## 3. Действия в веб-интерфейсе GitHub (выполнить и приложить скриншоты)

- [ ] Открыть Pull Request из `feature/clean_history` в `main` и снять скриншот списка коммитов. Сливать не обязательно.

## 4. Контрольные вопросы

**1. Разница между `reset` и `revert`?**

`reset` сдвигает ветку и переписывает историю, `revert` добавляет обратный коммит. Для опубликованных коммитов нужен `revert`.

**2. Чем опасен `reset --hard`?**

Удаляет незакоммиченные изменения без возможности восстановления.

**3. Что умеет интерактивный rebase?**

pick, reword, edit, squash, fixup, drop, exec, а также менять порядок коммитов.

**4. Как объединить коммиты с сохранением сообщений?**

Действие `squash`: сообщения собираются в общее.

**5. Как изменить сообщение последнего коммита?**

`git commit --amend -m "..."`. Формально создаётся новый коммит с другим хешем вместо старого.

**6. Почему `push --force` опасен?**

Может стереть чужие коммиты на сервере.

**7. Чем лучше `--force-with-lease`?**

Отказывает, если удалённая ветка изменилась с ожидаемого состояния.

**8. Как восстановить коммит после `reset --hard`?**

Найти хеш в `git reflog` и создать ветку: `git branch recovery <хеш>`.

**9. Когда `revert`, а когда `reset`?**

`revert` для общих веток, `reset` для своих неопубликованных коммитов.

**10. Почему не делать rebase общих веток?**

Хеши меняются, и истории участников расходятся.

## 5. Вывод

Изучены способы отмены изменений и переписывания истории. Проверено на практике, что потерянный коммит восстанавливается через reflog, а `--force-with-lease` позволяет безопаснее обновить переписанную ветку.
