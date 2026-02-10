from app.apiRoutes import app
from app.configLoader import loadConfig

config = loadConfig('config.json')

if __name__ == '__main__':
    app.run(port=config['server']['port'], debug=config['server']['debug'])
