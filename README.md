# Программа генерации прокси

Простой генератор списка SOCKS5 прокси в формате:

- `host:port`
- `user:pass@host:port`

## Запуск

```bash
python3 proxy_generator.py --count 100 --out proxies.txt
```

## Примеры

Без авторизации:

```bash
python3 proxy_generator.py \
  --host-pattern "10.0.0.{n}" \
  --host-start 1 \
  --host-end 20 \
  --port-start 1080 \
  --port-end 1100 \
  --count 50 \
  --out proxies.txt
```

С авторизацией:

```bash
python3 proxy_generator.py \
  --host-pattern "192.168.1.{n}" \
  --host-start 1 \
  --host-end 10 \
  --port-start 5000 \
  --port-end 5100 \
  --count 30 \
  --username user1 \
  --password pass1 \
  --out proxies_auth.txt
```

Повторяемый результат:

```bash
python3 proxy_generator.py --count 10 --seed 42
```

## Проверка

```bash
python3 proxy_generator.py --count 5 --out sample.txt
cat sample.txt
```
