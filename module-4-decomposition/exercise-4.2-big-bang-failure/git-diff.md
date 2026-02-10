# Full Git Diff

## File 1: requirements.txt

```diff
- flask==2.3.3
- psycopg2-binary==2.9.7
- redis==4.6.0
- pydantic==1.10.13
- requests==2.31.0
+ flask==3.0.1
+ psycopg2-binary==2.9.9
+ redis==5.0.1
+ pydantic==2.5.3
+ requests==2.31.0
+ pyyaml==6.0.1
```

## File 2: config.json → config.yaml (file renamed)

```diff
- {
-   "database": {
-     "host": "localhost",
-     "port": 5432,
-     "name": "myapp",
-     "user": "app_user"
-   },
-   "redis": {
-     "host": "localhost",
-     "port": 6379
-   },
-   "server": {
-     "port": 8080,
-     "debug": false
-   }
- }
+ database:
+   host: localhost
+   port: 5432
+   name: myapp
+   user: app_user
+   pool_size: 20
+   max_overflow: 10
+
+ redis:
+   host: localhost
+   port: 6379
+
+ server:
+   port: 8080
+   debug: false
```

## File 3: app/dataHandler.py → app/data_handler.py (file renamed)

```diff
- def getRecords(db, filters=None):
+ def get_records(db: Database, filters: dict | None = None) -> list[dict]:
      """Fetch records from database."""
-     query = buildQuery(filters)
+     query = build_query(filters)
      return db.execute(query)

- def buildQuery(filters):
+ def build_query(filters: dict | None = None) -> str:
      base = "SELECT * FROM records"
      if not filters:
          return base
-     conditions = [f"{k} = '{v}'" for k, v in filters.items()]
+     conditions = [f"{k} = %s" for k in filters.keys()]
      return f"{base} WHERE {' AND '.join(conditions)}"

- def saveRecord(db, record):
+ def save_record(db: Database, record: dict) -> int:
-     return db.insert("records", record)
+     with db.get_connection() as conn:
+         cursor = conn.cursor()
+         cursor.execute("INSERT INTO records ...", record)
+         conn.commit()
+         return cursor.lastrowid
```

## File 4: app/apiRoutes.py → app/api_routes.py (file renamed)

```diff
  from flask import Flask, request, jsonify
- from app.dataHandler import getRecords, saveRecord
- from app.configLoader import loadConfig
+ from app.data_handler import get_records, save_record
+ from app.config_loader import load_config

  app = Flask(__name__)
- config = loadConfig('config.json')
+ config = load_config('config.yaml')

- @app.route('/api/records', methods=['GET'])
- def handleGetRecords():
+ @app.route('/api/records', methods=['GET'])
+ def handle_get_records():
-     records = getRecords(db, request.args)
+     records = get_records(db, request.args)
      return jsonify(records)

- @app.route('/api/records', methods=['POST'])
- def handleSaveRecord():
+ @app.route('/api/records', methods=['POST'])
+ def handle_save_record():
      data = request.get_json()
-     result = saveRecord(db, data)
+     result = save_record(db, data)
      return jsonify({'id': result}), 201
```

## File 5: app/configLoader.py → app/config_loader.py (file renamed)

```diff
- import json
+ import yaml

- def loadConfig(path):
+ def load_config(path: str) -> dict:
-     with open(path) as f:
-         return json.load(f)
+     with open(path) as f:
+         return yaml.safe_load(f)
```

## File 6: app/database.py (new connection pooling)

```diff
+ import psycopg2
+ from psycopg2 import pool
+
+ class Database:
+     def __init__(self, config: dict):
+         self.pool = pool.ThreadedConnectionPool(
+             minconn=5,
+             maxconn=config['pool_size'],
+             host=config['host'],
+             port=config['port'],
+             database=config['name'],
+             user=config['user'],
+             password=os.environ.get('DB_PASSWORD')
+         )
+
+     def get_connection(self):
+         return self.pool.getconn()
+
+     def return_connection(self, conn):
+         self.pool.putconn(conn)
+
+     def execute(self, query, params=None):
+         conn = self.get_connection()
+         try:
+             cursor = conn.cursor()
+             cursor.execute(query, params)
+             results = cursor.fetchall()
+             return results
+         finally:
+             self.return_connection(conn)
```

## File 7: app/main.py

```diff
- from app.apiRoutes import app
- from app.configLoader import loadConfig
+ from app.api_routes import app
+ from app.config_loader import load_config
+ from app.database import Database

- config = loadConfig('config.json')
+ config = load_config('config.yaml')
+ db = Database(config['database'])

  if __name__ == '__main__':
-     app.run(port=config['server']['port'], debug=config['server']['debug'])
+     app.run(port=config['server']['port'], debug=config['server']['debug'])
```

## File 8: .env

```diff
- DB_PASSWORD=localdev123
+ DATABASE_PASSWORD=localdev123
```
