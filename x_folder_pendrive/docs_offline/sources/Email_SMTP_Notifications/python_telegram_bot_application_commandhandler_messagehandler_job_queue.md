# python-telegram-bot — Application CommandHandler MessageHandler job_queue

- Category: Email_SMTP_Notifications
- Library ID: /python-telegram-bot/python-telegram-bot
- Source: Context7 MCP

### Schedule dynamic jobs with context.job_queue in handlers

Source: https://github.com/python-telegram-bot/python-telegram-bot/wiki/Extensions---JobQueue

Schedules a job in response to a user command using context.job_queue.run_once. Attaches custom parameters via data and chat_id to access them inside the scheduled job callback.

```python
from telegram import Update
from telegram.ext import CommandHandler, Application, ContextTypes
 
async def callback_alarm(context: ContextTypes.DEFAULT_TYPE):
    # Beep the person who called this alarm:
    await context.bot.send_message(chat_id=context.job.chat_id, text=f'BEEP {context.job.data}!')
 
 
async def callback_timer(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.message.chat_id
    name = update.effective_chat.full_name
    await context.bot.send_message(chat_id=chat_id, text='Setting a timer for 1 minute!')
    # Set the alarm:
    context.job_queue.run_once(callback_alarm, 60, data=name, chat_id=chat_id)
 
application = Application.builder().token('TOKEN').build()
timer_handler = CommandHandler('timer', callback_timer)
application.add_handler(timer_handler)
application.run_polling()
```

--------------------------------

### ApplicationBuilder.job_queue

Source: https://github.com/python-telegram-bot/python-telegram-bot/blob/master/docs/source/telegram.ext.applicationbuilder.rst

Sets a JobQueue instance for the application. If not called, a job queue will be instantiated if the requirements of JobQueue are installed.

```APIDOC
## ApplicationBuilder.job_queue

### Description
Sets a JobQueue instance for the application.

### Method
ApplicationBuilder.job_queue

### Parameters
- **job_queue** (InJQ) - Required - The JobQueue instance to set.

### Returns
ApplicationBuilder[BT, CCT, UD, CD, BD, InJQ]
```

--------------------------------

### telegram.ext.CommandHandler

Source: https://github.com/python-telegram-bot/python-telegram-bot/blob/master/docs/source/telegram.ext.commandhandler.rst

Handler class to handle Telegram commands. Commands are Telegram messages that start with a BOT_COMMAND entity (so with /, optionally followed by an @ and the bot's name and/or some additional text). The handler will add a list to the CallbackContext named args, containing the text following the command split on whitespace.

```APIDOC
## telegram.ext.CommandHandler

### Description
Handler class to handle Telegram commands. Commands are Telegram messages that start with a BOT_COMMAND entity (so with /, optionally followed by an @ and the bot's name and/or some additional text). The handler will add a list to the CallbackContext named args, containing the text following the command split on whitespace.

### Method
__init__

### Parameters
- **command** (str | Collection[str]) - Required - The command or list of commands this handler should listen for. Case-insensitive.
- **callback** (coroutine function) - Required - The callback function for this handler. Signature: async def callback(update: Update, context: CallbackContext)
- **filters** (telegram.ext.filters.BaseFilter, optional) - Optional - A filter inheriting from BaseFilter. Standard filters can be found in telegram.ext.filters. Filters can be combined using bitwise operators (& for and, | for or, ~ for not).
- **block** (bool, optional) - Optional - Determines whether the return value of the callback should be awaited before processing the next handler in Application.process_update. Defaults to True.
- **has_args** (bool | int, optional) - Optional - Determines whether the command handler should process the update or not. If True, the handler will process any non-zero number of args. If False, the handler will only process if there are no args. If int, the handler will only process if there are exactly that many args. Defaults to None, which means the handler will process any or no args.

### Raises
- **ValueError** - When the command is too long or has illegal chars.

### Attributes
- **commands** (frozenset[str]) - The set of commands this handler should listen for.
- **callback** (coroutine function) - The callback function for this handler.
- **filters** (telegram.ext.filters.BaseFilter) - Optional. Only allow updates with these filters.
- **block** (bool) - Determines whether the return value of the callback should be awaited before processing the next handler in Application.process_update.
- **has_args** (bool | int | None) - Optional argument, otherwise all implementations of CommandHandler will break. Defaults to None, which means the handler will process any args or no args.
```

--------------------------------

### ApplicationBuilder > telegram.ext.ApplicationBuilder.job_queue

Source: https://github.com/python-telegram-bot/python-telegram-bot/blob/master/docs/source/telegram.ext.applicationbuilder.rst

Sets a :class:`telegram.ext.JobQueue` instance for
:attr:`telegram.ext.Application.job_queue`. If not called, a job queue will be
instantiated if the requirements of :class:`telegram.ext.JobQueue` are installed.

--------------------------------

### Application > telegram.ext.Application.job_queue

Source: https://github.com/python-telegram-bot/python-telegram-bot/blob/master/docs/source/telegram.ext.application.rst

:class:`telegram.ext.JobQueue`: The :class:`JobQueue` used by the
    :class:`telegram.ext.Application`.
