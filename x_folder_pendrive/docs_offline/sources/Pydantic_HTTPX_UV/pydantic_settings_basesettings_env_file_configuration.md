# pydantic-settings — BaseSettings env_file configuration

- Category: Pydantic_HTTPX_UV
- Library ID: /pydantic/pydantic-settings
- Source: Context7 MCP

### Load .env via model_config env_file

Source: https://github.com/pydantic/pydantic-settings/blob/main/docs/index.md

Set env_file and env_file_encoding in SettingsConfigDict to load a dotenv file. The file path can be absolute or relative to the current working directory.

```python
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file='.env', env_file_encoding='utf-8')
```

--------------------------------

### Dotenv (.env) support

Source: https://github.com/pydantic/pydantic-settings/blob/main/docs/index.md

Dotenv files (generally named `.env`) are a common pattern that make it easy to use environment variables in a
platform-independent manner.

A dotenv file follows the same general principles of all environment variables, and it looks like this:

```bash title=".env"
# ignore comment
ENVIRONMENT="production"
REDIS_ADDRESS=localhost:6379
MEANING_OF_LIFE=42
MY_VAR='Hello world'
```

Once you have your `.env` file filled with variables, *pydantic* supports loading it in two ways:

1. Setting the `env_file` (and `env_file_encoding` if you don't want the default encoding of your OS) on `model_config`
in the `BaseSettings` class:
   ````py hl_lines="4 5"
   from pydantic_settings import BaseSettings, SettingsConfigDict


   class Settings(BaseSettings):
       model_config = SettingsConfigDict(env_file='.env', env_file_encoding='utf-8')
   ````
2. Instantiating the `BaseSettings` derived class with the `_env_file` keyword argument
(and the `_env_file_encoding` if needed):
   ````py hl_lines="8"
   from pydantic_settings import BaseSettings, SettingsConfigDict


   class Settings(BaseSettings):
       model_config = SettingsConfigDict(env_file='.env', env_file_encoding='utf-8')


   settings = Settings(_env_file='prod.env', _env_file_encoding='utf-8')
   ````
In either case, the value of the passed argument can be any valid path or filename, either absolute or relative to the
current working directory. From there, *pydantic* will handle everything for you by loading in your variables and
validating them.

--------------------------------

### BaseSettings with env_prefix, env_file, and secrets_dir

Source: https://github.com/pydantic/pydantic-settings

Defines a Settings class with configuration for environment variable prefix, dotenv file, and secrets directory. The precedence order is: init kwargs, then environment variables, then .env file, then secrets file, then required field.

```python
from pydantic import ValidationError
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix='APP_', env_file='.env', secrets_dir='/run/secrets')

    db_url: str          # init kwarg > APP_DB_URL env var > .env line > secrets file > (required)

# Precedence: Settings(db_url='x') beats APP_DB_URL, which beats the .env file
```

--------------------------------

### Load .env via _env_file keyword argument

Source: https://github.com/pydantic/pydantic-settings/blob/main/docs/index.md

Pass _env_file and _env_file_encoding to the BaseSettings constructor to override the model_config env_file. This method takes priority over the class-level setting.

```python
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file='.env', env_file_encoding='utf-8')


settings = Settings(_env_file='prod.env', _env_file_encoding='utf-8')
```

--------------------------------

### Define and instantiate settings with env prefix and .env file

Source: https://github.com/pydantic/pydantic-settings

Shows the minimal setup for pydantic-settings: a Settings class with model_config using env_prefix and env_file. On instantiation, values are resolved from a priority chain: init kwargs, environment variables, .env files, secret files, then field defaults. The example reads APP_API_KEY from the environment or .env file and prints the port.

```python
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix='APP_', env_file='.env')

    api_key: str
    debug: bool = False
    port: int = 8000


settings = Settings()  # reads APP_API_KEY from the environment / .env file
print(settings.port)
```
