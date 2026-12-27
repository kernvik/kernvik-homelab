# 02. Установка Docker Engine

**Статус:** Проверено

## Задача

Установить Docker Engine и Compose из официального репозитория, обеспечить проверку подписи пакетов и запуск службы systemd.

## Выполнение

Команды рассчитаны на свежую Debian 13 и отдельную лабораторную VM. Если ключ или файл docker.sources уже существует, сначала сверяю и сохраняю копию, не перезаписываю неизвестную конфигурацию. На существующей рабочей системе сначала проверяю установленные пакеты и совместимость.

```bash
sudo apt update
sudo apt install -y git curl ca-certificates
sudo install -m 0755 -d /etc/apt/keyrings
sudo curl -fsSL https://download.docker.com/linux/debian/gpg -o /etc/apt/keyrings/docker.asc
sudo chmod a+r /etc/apt/keyrings/docker.asc
sudo tee /etc/apt/sources.list.d/docker.sources <<EOF
Types: deb
URIs: https://download.docker.com/linux/debian
Suites: trixie
Components: stable
Architectures: $(dpkg --print-architecture)
Signed-By: /etc/apt/keyrings/docker.asc
EOF
sudo apt update
sudo apt install -y docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin
sudo systemctl enable --now docker
```

`apt update` обновляет индексы пакетов. Файл docker.sources задаёт источник и доверенный ключ. `systemctl enable --now` включает автозапуск и запускает службу.

## Диагностика ошибки APT

При первоначальной настройке возникла ошибка проверки подписи репозитория: вместо поля `Signed-By` было введено `Signes-By`. Проверил содержимое docker.sources, исправил поле и повторил `apt update`. Проверку подписи не отключал.

## Проверка

```bash
sudo docker version
docker compose version
git --version
sudo systemctl status docker --no-pager
sudo docker run --rm hello-world
```

`--rm` удаляет завершившийся тестовый контейнер, но не его образ.

## Результат

Получено сообщение Hello from Docker. Подтверждены загрузка образа, создание и выполнение контейнера. Docker Compose и Git доступны. Для последующих работ проверяю именно версию Docker Engine Server в выводе docker version: использую актуальную версию не ниже 28.0.0. В более ранних версиях опубликованный на localhost порт мог быть доступен соседям по L2-сегменту ([официальное ограничение](https://docs.docker.com/engine/network/port-publishing/)).

## Критерии приёмки

- [x] Репозиторий подключён с доверенным ключом.
- [x] Ошибка подписи устранена.
- [x] Служба Docker запускается.
- [x] Тестовый контейнер работает.

Источник: [официальная инструкция Docker для Debian](https://docs.docker.com/engine/install/debian/). Перед новой установкой проверяю актуальные требования документации.

[К оглавлению](../README.md)
