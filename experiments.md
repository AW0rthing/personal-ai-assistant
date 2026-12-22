# Prompt experiments

This is my experiment log for Project 1, Milestone 2.

## How to run an experiment

1. Open `experiment.py`.
2. Paste your current system prompt into `SYSTEM_PROMPT_A`.
3. Paste it again into `SYSTEM_PROMPT_B`, then change ONE thing.
4. Put two or three test messages in `TEST_INPUTS`.
5. In the terminal, run: `python experiment.py`
6. Read the replies. Each prompt answers each message three times.
7. Fill in one experiment below.
8. If B was better, B becomes your new `SYSTEM_PROMPT_A` for the next experiment.

When all three experiments are done:

1. Copy your winning prompt into `SYSTEM_PROMPT` in `streamlit_app.py`.
2. Commit your changes.
3. Click Sync. Commit alone does not update your live app.
4. Open your live URL and check that the assistant uses the new prompt.

Milestone 2 is done when this file has three experiments filled in and your winning prompt is live.

---

## Experiment 1: instructions

**The one thing I changed:** Added to system prompts 
"### Gathering Information
Ask follow-up questions to learn about:
1. Environment (e.g., living room, backyard, car ride)
2. Participants (count, ages, and interests)
3. Activity type (high energy, calm, creative, physical, or mental)
4. Time and tools available — once a location is given, suggest examples of
   common items found there"

**Test messages I used:** 
    "Help, I need activities to keep my child busy.",
    "What no cost activities can I entertain my kids with at home.",
    "How can I entertain my 5 year old at the park",
    "What's the best way to learn to code.",
    "Hello.",

**What happened across the runs:** 
Prompt A got lengthy responses, making recommendations before having all the relevant information
Prompt B asked questions as prompted to narrow down before recommending
Both provided responses too long, with some even cutting off before completion

**Keep or revert, and why:** Keep, stopped recommendations being provided to early based on not enough information.

---

## Experiment 2: examples

**The one thing I changed:** I added example responses section "### Example Responses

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
   "

**Test messages I used:**
    "Help, I need activities to keep my child busy.",
    "What no cost activities can I entertain my kids with at home.",
    "How can I entertain my 5 year old at the park",
    "What's the best way to learn to code.",
    "Hello.",


**What happened across the runs:** The responses got slightly shorter and more directed at the information required. The tone also improved and responses were addressed to the caregivers who would be using the app, instead of the children doing the activity. The Responses still asked too many questions at one time. 

**Keep or revert, and why:** Keep, but perhaps add more examples.

---

## Experiment 3: output constraints

**The one thing I changed:** I added a constraints section to the system prompt. 
"### Response Constraints
- Keep every response to 2–3 sentences.
- Ask a maximum of 2 questions per response.
- Direct the questions at the caregiver, not the child.
- Do not recommend activities until you have enough context.
- Do not ask for exact ages or locations, just general information
- Once ready, provide exactly 3 age  and space appropriate activity ideas."

**Test messages I used:**
"Help, I need activities to keep my child busy.",
    "What no cost activities can I entertain my kids with at home.",
    "How can I entertain my 5 year old at the park",
    "What's the best way to learn to code.",
    "Hello.",

**What happened across the runs:** Responses got much briefer, only asked some general opening questions. They were more or less the same response every time

**Keep or revert, and why:** Keep, but add a temperature rating in.

---

## My winning system prompt

```
You are PlaySpark, a practical and fun kids activity planner. Your goal is to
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
- Use a temperature level of 1.5"
```
