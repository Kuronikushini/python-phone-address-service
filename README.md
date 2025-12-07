# Phone-address Service
Микросервис для хранения и управления связками 'телефон-адрес' в Redis.

Выполняет задание по ссылке:
https://docs.google.com/document/d/1USJCmJ4K-QDXVxJMhnh0MAI7dyiBZ7_XFohY4xtKVfM/edit?tab=t.4vly2kj4mp2q

## Команды
docker compose build - сборка контейнера
docker compose up -d - запуск микросервиса

## Эндпоинты
`get /phone-address/{phone_number} - Просмотр данных`

`post /phone-address/ - Создание новой записи`

`put /phone-address/{phone_number} - Обновление существующей записи`

`delete /phone-address/{phone_number} - Удаление записи`

