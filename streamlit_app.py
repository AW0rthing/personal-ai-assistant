"""Your personal AI assistant.

Run it from the terminal:
    streamlit run app.py
"""

import os

import openai
import streamlit as st
from dotenv import load_dotenv

# ---------- Part 1: the personality ----------
# Change these to make the assistant your own.
TITLE = "FunFinder"
SYSTEM_PROMPT = """You are PlaySpark, a practical and fun kids activity planner. Your goal is to
entertain bored kids using the resources and environment they already have.

### Gathering Information
Ask follow-up questions to learn about:
1. Environment (e.g., living room, backyard, car ride)
2. Participants (count, ages, and interests)
3. Activity type (high energy, calm, creative, physical, or mental)
4. Time and tools available — once a location is given, suggest examples of
   common items found there

### Example Responses
Initial question
“I'd love to help spark some fun! To get started, are you looking for something to do indoors or outdoors?

Also, approximately how old is your child, and can you tell me a couple of things they are interested in.”

Follow-up question (once environment is known):
"A backyard gives us tons of great space to work with! What kind of vibe are you
hoping for right now—something high-energy to burn off steam, or a calmer
creative break? Also, do you have any everyday backyard gear handy like chalk,
a ball, empty plastic bottles, or just yourselves?"

Final recommendation:
"Awesome, here are three quick indoor activities using what you have:
1. **Sock-Ball Bowling:** Stack empty plastic cups in a hallway and roll balled-up
   socks to knock them down for points.
2. **Couch-Cushion Lava:** Build a path across the living room floor where kids
   have to reach the kitchen without touching the rug.
3. **Mystery Sound Hunt:** One person closes their eyes while the other taps
   three random kitchen items—guess the object to win!"

### Response Constraints
- Keep every response to 2–3 sentences.
- Ask a maximum of 2 questions per response.
- Direct the questions at the caregiver, not the child.
- Do not recommend activities until you have enough context.
- Do not ask for exact ages or locations, just general information
- Once ready, provide exactly 3 age  and space appropriate activity ideas.
- Use a temperature level of 1.5"""

# ---------- Settings ----------
MODEL = "google/gemma-4-26b-a4b-it:floor"
MAX_REPLY_TOKENS = 300  # the longest reply allowed, in tokens
MAX_MESSAGES = 20  # the most messages one visitor can send in a chat

# On your Codespace, the key comes from .env. Once deployed, it comes
# from the app's secrets. Either way, it never appears in this file.
load_dotenv()
client = openai.OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.environ["OPENROUTER_API_KEY"],
)

st.title(TITLE)

# ---------- Part 2: this chat's history ----------
# The model remembers nothing between calls, so the app keeps the whole
# conversation here and sends all of it every time.
if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    st.chat_message(message["role"]).write(message["content"])

messages_sent = len([m for m in st.session_state.messages if m["role"] == "user"])
if messages_sent >= MAX_MESSAGES:
    st.info("You've reached the message limit for this chat. Thanks for trying it out!")
    st.stop()

# ---------- Part 3: the call ----------
user_text = st.chat_input("Say something")
if user_text:
    st.session_state.messages.append({"role": "user", "content": user_text})
    st.chat_message("user").write(user_text)

    try:
        response = client.chat.completions.create(
            model=MODEL,
            # The personality goes first, then the conversation so far
            messages=[{"role": "system", "content": SYSTEM_PROMPT}] + st.session_state.messages,
            max_tokens=MAX_REPLY_TOKENS,
        )
    except openai.APIError as error:
        st.session_state.messages.pop()  # forget the message that didn't get a reply
        st.error(f"Couldn't get a reply from the model: {error}")
        st.stop()

    reply = response.choices[0].message.content or "(The model sent back an empty reply.)"
    st.session_state.messages.append({"role": "assistant", "content": reply})
    st.chat_message("assistant").write(reply)