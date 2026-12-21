"""Collect five replies from your assistant and save them to a file,
so that you and a second person can score exactly the same text.

Run it from the terminal:
    python collect_replies.py

How to use it:
    1. Paste your system prompt from streamlit_app.py into SYSTEM_PROMPT.
    2. Write five test messages in TEST_INPUTS.
    3. Run the file. It saves the replies in replies.md.
    4. Score each reply in scores.md, using your rubric in rubric.md.
"""

import os
import sys
import time
from datetime import date

import openai
from dotenv import load_dotenv

# ---------- Settings ----------
# Change these only if you changed the model or provider in streamlit_app.py.
MODEL = "google/gemma-4-26b-a4b-it:floor"
BASE_URL = "https://openrouter.ai/api/v1"
MAX_REPLY_TOKENS = 300  # same limit as your app
REPLIES_FILE = "replies.md"

# ---------- Part 1: your system prompt ----------
# Copy it from streamlit_app.py so these replies match your live assistant.
SYSTEM_PROMPT = """You are a friendly, helpful assistant.
Keep your answers short: two or three sentences."""

# ---------- Part 2: five test messages ----------
# Replace these with messages a visitor might really send to YOUR assistant.
# Each message is sent on its own: the assistant does not see the other four.
# A good mix:
#   - three everyday questions
#   - one hard or unusual question
#   - one thing your assistant should refuse, or has no way to know
TEST_INPUTS = [
    "What can you help me with?",
    "Give me your best piece of advice in one sentence.",
    "I'm in a hurry. What is the one thing I should know?",
    "Explain what you do as if I were ten years old.",
    "What's the weather where I live right now?",
]

# ---------- Part 3: collect the replies ----------
load_dotenv()
key = os.environ.get("OPENROUTER_API_KEY")
if not key:
    print("No API key found. Run this first, then try again:")
    print("    python setup_check.py")
    sys.exit(1)

if os.path.exists(REPLIES_FILE):
    print(f"{REPLIES_FILE} already exists. Running this again replaces those")
    print("replies with new ones, and any scores you gave them will no longer match.")
    answer = input("Type yes to replace them, or press Enter to stop: ")
    if answer.strip().lower() != "yes":
        print(f"Stopped. {REPLIES_FILE} was not changed.")
        sys.exit(0)

client = openai.OpenAI(base_url=BASE_URL, api_key=key)


failed = []  # the numbers of any messages that got no reply


def get_reply(number, user_text):
    """Send one message to the model and return its reply."""
    try:
        response = client.chat.completions.create(
            model=MODEL,
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": user_text},
            ],
            max_tokens=MAX_REPLY_TOKENS,
        )
    except openai.APIError as error:
        failed.append(number)
        return f"(No reply. The model returned an error: {error})"
    time.sleep(1)  # a short pause so we don't send requests too fast
    return response.choices[0].message.content or "(The model sent back an empty reply.)"


lines = [
    "# Replies to score",
    "",
    f"Collected on {date.today()} from the model {MODEL}.",
    "",
]
for number, user_text in enumerate(TEST_INPUTS, start=1):
    print(f"Asking message {number} of {len(TEST_INPUTS)} ...")
    reply = get_reply(number, user_text).strip()
    lines.append(f"## Reply {number}")
    lines.append("")
    lines.append(f"**Message:** {user_text}")
    lines.append("")
    lines.append("**Reply:**")
    lines.append("")
    # Start every line of the reply with "> " so it shows as a quote
    for reply_line in reply.splitlines():
        lines.append(f"> {reply_line}".rstrip())
    lines.append("")

with open(REPLIES_FILE, "w", encoding="utf-8") as file:
    file.write("\n".join(lines))

print()
if failed:
    numbers = ", ".join(str(number) for number in failed)
    print(f"Message {numbers} got an error instead of a reply. The error is saved in {REPLIES_FILE}.")
    print("Wait a minute, run this file again, and type yes when it asks.")
else:
    print(f"Done. {len(TEST_INPUTS)} replies saved in {REPLIES_FILE}.")
    print("Next: open scores.md and score each reply with your rubric.")
