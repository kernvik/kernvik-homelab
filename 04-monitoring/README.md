# 04. Развёртывание Uptime Kuma

**Статус:** Проверено

## Задача

Развернуть локальный мониторинг на основе воспроизводимой конфигурации Docker Compose.

## Конфигурация

Источник — [MonitorBox Foundation v0.1.0](https://github.com/kernvik/kernvik-monitoring/releases/tag/v0.1.0). Лабораторный образ Uptime Kuma зафиксирован на 2.5.12. Это версия исторического эксперимента; для новой эксплуатации требуется проверка обновлений и безопасности.

```yaml
name: monitorbox
services:
  uptime-kuma:
    image: louislam/uptime-kuma:2.5.12
    restart: unless-stopped
    ports:
      - "127.0.0.1:3001:3001"
    volumes:
      - kuma-data:/app/data
volumes:
  kuma-data:
```

Порт привязан к loopback гостевой ОС. Для повторения проверяю актуальный Docker Engine ≥ 28.0.0; до этой версии существовало [ограничение L2-изоляции](https://docs.docker.com/engine/network/port-publishing/). VM работает без Bridged и проброса портов VirtualBox. Именованный том хранит данные отдельно от файловой системы контейнера.

## Выполнение

В отдельном каталоге для лаборатории:

```bash
git clone --branch v0.1.0 https://github.com/kernvik/kernvik-monitoring.git monitorbox-lab &&
cd monitorbox-lab &&
sudo docker compose -f deploy/compose.yaml config &&
sudo docker compose -f deploy/compose.yaml up -d --wait --wait-timeout 180 &&
sudo docker compose -f deploy/compose.yaml ps &&
curl --noproxy "*" --max-time 15 -I http://127.0.0.1:3001/
```

При ошибке запуска не переходи к curl: сначала проверь журнал контейнера, а также свободен ли порт 3001. При первом входе в браузере гостевой ОС выбираю SQLite и создаю уникальную учётную запись администратора. Пароль не публикую.

## Результат

Контейнер достиг состояния healthy. Первоначальный HTTP-ответ 302 с перенаправлением на /setup-database означал переход к настройке базы, а не отказ сервиса. SQLite настроена, вход в панель выполнен.

## Критерии приёмки

- [x] Compose валидируется.
- [x] Контейнер запускается.
- [x] HTTP-интерфейс доступен.
- [x] База настроена и авторизация работает.

Остановка без удаления данных: `sudo docker compose -f deploy/compose.yaml down`. При выполнении следующих работ сначала убираю отдельно созданный тестовый контейнер либо оставляю сеть работающей.

[К оглавлению](../README.md)
