# Add this import at the top of the file
from flask import Flask, request

# ... (rest of your bot's code remains unchanged) ...

# Add this at the very end of the file
app = Flask(__name__)

@app.route('/')
def hello():
    return "Telegram Bot is running!"

if __name__ == "__main__":
    main()