# Error Log -- After the Big Commit

## Attempt 1: Start the server

```
$ python -m app.main
Traceback (most recent call last):
  File "app/main.py", line 3, in <module>
    from app.database import Database
  File "app/database.py", line 15, in <module>
    password=os.environ.get('DB_PASSWORD')
NameError: name 'os' is not defined
```

## Attempt 2: After adding `import os` to database.py

```
$ python -m app.main
Traceback (most recent call last):
  File "app/main.py", line 6, in <module>
    db = Database(config['database'])
  File "app/database.py", line 10, in __init__
    maxconn=config['pool_size'],
KeyError: 'pool_size'
```

Wait, config.yaml HAS pool_size... let me check...

Oh. The load_config function loads `config.yaml` but main.py passes `config['database']` which should have `pool_size`. But the error says it's missing?

## Attempt 3: After debugging config loading

Actually the issue was that the old .env has `DB_PASSWORD` but the new .env renamed it to `DATABASE_PASSWORD`. The Database class still reads `DB_PASSWORD`. Let me fix that...

```
$ python -m app.main
Traceback (most recent call last):
  File "app/main.py", line 1, in <module>
    from app.api_routes import app
  File "app/api_routes.py", line 4, in <module>
    config = load_config('config.yaml')
FileNotFoundError: [Errno 2] No such file or directory: 'config.yaml'
```

The config file is at `config/config.yaml` but the code references `config.yaml` (the old location was `config.json` in the root). The file was moved AND renamed but only the extension change was updated in the code.

## Summary of Errors Found

1. Missing `import os` in database.py
2. Environment variable renamed in .env (`DB_PASSWORD` -> `DATABASE_PASSWORD`) but code still references old name
3. Config file path wrong -- file moved to new location but code path not updated

All three errors are simple individually but EXTREMELY confusing when encountered together because:

- Error 1 masks error 2 (can't test DB connection until import is fixed)
- Error 2 masks error 3 (can't test config loading until DB connects)
- The errors cascade -- fixing one reveals the next
