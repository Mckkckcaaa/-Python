# Результаты синхронизации

| Шаг | Результат |
| --- | --- |
| Первый `push` | [Изменение первого файла](https://github.com/choppaonmeeee/-Python/commit/e8e23fb) опубликовано в `main` |
| Отправка из второй копии | [Изменение второго файла](https://github.com/choppaonmeeee/-Python/commit/16fea43) появилось на GitHub |
| Отправка из первой копии | Git отклонил `push`, поскольку в удалённой ветке появилось новое изменение |
| `pull` и повторный `push` | [Коммит слияния](https://github.com/choppaonmeeee/-Python/commit/1fb2cb2) опубликован в `main` |

Фрагмент вывода при первой попытке отправить [изменение третьего файла](https://github.com/choppaonmeeee/-Python/commit/135efba):

```text
 ! [rejected]        main -> main (fetch first)
error: failed to push some refs to 'https://github.com/choppaonmeeee/-Python.git'
```

После повторного `push` команда `git status --short --branch` вывела `## main...origin/main`. Проверка через `git ls-remote` подтвердила, что обе ветки указывали на коммит `1fb2cb2`.
