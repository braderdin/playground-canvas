# twilio — Client messages.create sms whatsapp webhook python

- Category: Messaging_Bots_MQTT_IoT
- Library ID: /twilio/twilio-python
- Source: Context7 MCP

### MessagingResponse.message() builds the TwiML <Message> reply

Source: https://github.com/twilio/twilio-python/blob/main/twilio/twiml/messaging_response.py

The MessagingResponse class from twilio.twiml.messaging_response builds the TwiML a webhook endpoint returns. Its message(body, to, from_) method nests a <Message> element inside <Response> — the TwiML used to reply to an inbound message in the webhook (for a reply you set to=the inbound From and from_=your number).

```python
    def message(
        self,
        body=None,
        to=None,
        from_=None,
        action=None,
        method=None,
        status_callback=None,
        **kwargs
    ):
        # ...
        return self.nest(
            Message(
                body=body,
                to=to,
                from_=from_,
                action=action,
                method=method,
                status_callback=status_callback,
                **kwargs
            )
        )
```

--------------------------------

### Send SMS with Twilio Python

Source: https://github.com/twilio/twilio-python/blob/main/README.md

Python script to send an SMS message using the Twilio client. Update account_sid, auth_token, and from_ phone number with your Twilio account values. The to phone number is your own mobile phone. Save as send_sms.py and run with python3 send_sms.py.

```python
from twilio.rest import Client

# Your Account SID and Auth Token from console.twilio.com
account_sid = "ACXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX"
auth_token  = "your_auth_token"

client = Client(account_sid, auth_token)

message = client.messages.create(
    to="+15558675309",
    from_="+15017250604",
    body="Hello from Python!")

print(message.sid)
```

--------------------------------

### Typical Twilio REST API request

Source: https://github.com/twilio/twilio-python/blob/main/advanced-examples/custom-http-client.md

A standard example of creating a Twilio client and sending an SMS message using the default http_client.

```python
client = Client(account_sid, auth_token)

message = client.messages \
    .create(
        to="+15558675310",
        body="Hey there!",
        from_="+15017122661"
    )

```

--------------------------------

### Sending an SMS message with a custom http_client

Source: https://github.com/twilio/twilio-python/blob/main/advanced-examples/custom-http-client.md

Shows how to create a custom HTTP client class and pass it to the Client constructor via the http_client parameter. Includes environment variable loading and prints the message SID.

```python
import os
from twilio.rest import Client
from custom_client import MyRequestClass

from dotenv import load_dotenv
load_dotenv()

# Custom HTTP Class
my_request_client = MyRequestClass()

client = Client(os.getenv("ACCOUNT_SID"), os.getenv("AUTH_TOKEN"),
                http_client=my_request_client)

message = client.messages \
    .create(
        to="+15558675310",
        body="Hey there!",
        from_="+15017122661"
    )

print('Message SID: {}'.format(message.sid))

```

--------------------------------

### README.md > Installation > Test your installation

Source: https://github.com/twilio/twilio-python/blob/main/README.md

### Test your installation

Try sending yourself an SMS message. Save the following code sample to your computer with a text editor. Be sure to update the `account_sid`, `auth_token`, and `from_` phone number with values from your [Twilio account](https://console.twilio.com). The `to` phone number will be your own mobile phone.

```python
from twilio.rest import Client

# Your Account SID and Auth Token from console.twilio.com
account_sid = "ACXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX"
auth_token  = "your_auth_token"

client = Client(account_sid, auth_token)

message = client.messages.create(
    to="+15558675309",
    from_="+15017250604",
    body="Hello from Python!")

print(message.sid)
```

Save the file as `send_sms.py`. In the terminal, `cd` to the directory containing the file you just saved then run:

```shell
python3 send_sms.py
```

After a brief delay, you will receive the text message on your phone.

> **Warning**
> It's okay to hardcode your credentials when testing locally, but you should use environment variables to keep them secret before committing any code or deploying to production. Check out [How to Set Environment Variables](https://www.twilio.com/blog/2017/01/how-to-set-environment-variables.html) for more information.
