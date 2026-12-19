<p align="center"><img src="cover.png" width="480" alt="Watchpost"></p>

Присылает новые стабильные релизы GitHub в личный чат Telegram.

<p align="center"><a href="README.md">English</a> · <a href="https://github.com/Sheggi46">Все проекты</a></p>

![Подписка на studio/atlas и уведомление со ссылкой при выходе v1.1.](media/demo.gif)

Анимация иллюстрирует локальный пример. Открой `media/replay.html` в браузере для пошагового просмотра. Подписка на studio/atlas и уведомление со ссылкой при выходе v1.1.

## Быстрый запуск

Нужен Python 3.11 или новее. Выполни команды из корня проекта в отдельном окружении.

```sh
python watchpost.py --demo
```

## Скриншоты

<a href="media/terminal.png"><img width="49%" src="media/terminal.png" alt="Local command output"></a>
<a href="media/result.png"><img width="49%" src="media/result.png" alt="Final replay step"></a>

## Как пользоваться

Личный бот для отслеживания релизов GitHub. Для демонстрации запусти `python watchpost.py --demo`. Для реальных уведомлений создай бота через @BotFather, задай переменные окружения `BOT_TOKEN` и `OWNER_ID` (твой числовой ID в Telegram), запусти `python watchpost.py` и отправь боту `/watch cli/cli`. Бот проверяет последний стабильный релиз каждые 15 минут, пока работает процесс.

## Тесты

Запусти `python -m unittest -v` из корня проекта. Для тестов не нужны токены.
