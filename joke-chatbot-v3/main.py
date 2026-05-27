import random
import json
import os
from flask import Flask, request, jsonify, send_from_directory

app = Flask(__name__, static_folder="static")

USER_JOKES_FILE = "user_jokes.json"

def load_user_jokes():
    if os.path.exists(USER_JOKES_FILE):
        with open(USER_JOKES_FILE, "r") as f:
            return json.load(f)
    return []

def save_user_jokes(jokes):
    with open(USER_JOKES_FILE, "w") as f:
        json.dump(jokes, f, indent=2)

# ── Built-in Jokes ─────────────────────────────────────────────────────────────

JOKES = [
    ("Why don't scientists trust atoms?", "Because they make up everything!"),
    ("Why did the scarecrow win an award?", "Because he was outstanding in his field!"),
    ("I told my wife she was drawing her eyebrows too high.", "She looked surprised."),
    ("Why don't eggs tell jokes?", "They'd crack each other up!"),
    ("What do you call a fake noodle?", "An impasta!"),
    ("Why did the bicycle fall over?", "Because it was two-tired!"),
    ("What do you call cheese that isn't yours?", "Nacho cheese!"),
    ("Why can't you give Elsa a balloon?", "Because she'll let it go!"),
    ("What do you call a sleeping dinosaur?", "A dino-snore!"),
    ("How do you organize a space party?", "You planet!"),
    ("Why did the math book look so sad?", "Because it had too many problems!"),
    ("What do you call a fish without eyes?", "A fsh!"),
    ("What did the ocean say to the beach?", "Nothing, it just waved!"),
    ("Why did the golfer bring extra pants?", "In case he got a hole in one!"),
    ("What do you call a bear with no teeth?", "A gummy bear!"),
    ("Why did the coffee file a police report?", "It got mugged!"),
    ("What do you call an alligator in a vest?", "An investigator!"),
    ("Why did the tomato turn red?", "Because it saw the salad dressing!"),
    ("What do you call a lazy kangaroo?", "A pouch potato!"),
    ("Why did the stadium get hot after the game?", "All the fans left!"),
    ("What do you call a snowman with a six-pack?", "An abdominal snowman!"),
    ("Why do cows wear bells?", "Because their horns don't work!"),
    ("Why did the invisible man turn down the job?", "He couldn't see himself doing it!"),
    ("Why did the picture go to jail?", "Because it was framed!"),
    ("What do you call a sad cup of coffee?", "Depresso!"),
    ("Why don't skeletons fight each other?", "They don't have the guts!"),
    ("What do you call a dog magician?", "A labracadabrador!"),
    ("Why did the computer go to the doctor?", "It had a virus!"),
    ("What do you get when you cross a snowman and a vampire?", "Frostbite!"),
    ("Why did the banana go to the doctor?", "Because it wasn't peeling well!"),
    ("What do you call a factory that makes okay products?", "A satisfactory!"),
    ("What do you call an elephant that doesn't matter?", "An irrelephant!"),
    ("Why did the cookie go to the doctor?", "Because it was feeling crumby!"),
    ("What do you call a pig that does karate?", "A pork chop!"),
    ("Why did the clock get kicked out of school?", "It tocked too much!"),
    ("Why did the teddy bear say no to dessert?", "Because she was already stuffed!"),
    ("What do you call a fish wearing a bowtie?", "Sofishticated!"),
    ("What do you call a can opener that doesn't work?", "A can't opener!"),
    ("What do you call a dinosaur that crashes their car?", "Tyrannosaurus wrecks!"),
    ("Why did the burglar take a shower?", "He wanted to make a clean getaway!"),
    ("What do you call a nervous javelin thrower?", "Shakespeare!"),
    ("What do you call a lazy pebble?", "A little boulder!"),
    ("Why did the teacher wear sunglasses?", "Because her students were so bright!"),
    ("What do you call a very small valentine?", "A valen-tiny!"),
    ("Why did the hipster burn his tongue?", "He drank his coffee before it was cool!"),
    ("What do you call a vampire's dog?", "A bloodhound!"),
    ("What do you call a cow with no legs?", "Ground beef!"),
    ("Why did the belt go to jail?", "It held up a pair of pants!"),
    ("What do you call a pile of cats?", "A meowtain!"),
    ("Why did the frog take the bus?", "His car got toad!"),
    ("Why did the calendar go to therapy?", "It had too many dates!"),
    ("What do you call a snail on a ship?", "A snailor!"),
    ("What do you call a hen who counts her eggs?", "A mathemachicken!"),
    ("What do you call a knight who is afraid of everything?", "Sir Render!"),
    ("Why did the kid throw his clock out the window?", "He wanted to see time fly!"),
    ("Why did the broom get promoted?", "It swept the competition!"),
    ("What do you call a group of musical whales?", "An orca-stra!"),
    ("Why did the music teacher need a ladder?", "To reach the high notes!"),
    ("What do you call a spider who is great at computers?", "A web developer!"),
    ("What do you call a bear with no ears?", "B!"),
    ("Why did the student eat his homework?", "The teacher told him it was a piece of cake!"),
    ("What do you call a duck that gets all A's?", "A wise quacker!"),
    ("Why did the tree go to the dentist?", "To get a root canal!"),
    ("What do you call a cold dog?", "A chili dog!"),
    ("What do you call a flying skunk?", "A smelly-copter!"),
    ("What do you call a frog that's illegally parked?", "Toad!"),
    ("Why did the boy bring a ladder to school?", "He wanted to go to high school!"),
    ("What do you call a penguin in the desert?", "Lost!"),
    ("Why did the police officer go to the baseball game?", "He heard someone was stealing bases!"),
    ("Why did the melon have a big wedding?", "Because it cantaloupe!"),
    ("What do you call a line of rabbits walking backwards?", "A receding hare-line!"),
    ("What do you call a grumpy chef?", "Gordon Ramsalt and pepper!"),
    ("Why did the mushroom get invited to every party?", "Because he was a fun-gi!"),
    ("What do you call a fake stone in Ireland?", "A sham rock!"),
    ("Why do fish swim in saltwater?", "Because pepper makes them sneeze!"),
    ("What do you call a boomerang that doesn't come back?", "A stick!"),
    ("Why do seagulls fly over the sea?", "Because if they flew over the bay, they'd be bagels!"),
    ("Why did the math teacher open a bakery?", "Because he kneaded the dough!"),
    ("What do you call a snowman tantrum?", "A meltdown!"),
    ("Why did the cookie cry?", "Because his mom was a wafer so long!"),
    ("What do you call a man with a rubber toe?", "Roberto!"),
    ("What do you call a pudgy psychic?", "A four-chin teller!"),
    ("What do you call a crab who throws things?", "A lob-ster!"),
    ("What do you call a hen who counts her own eggs?", "A mathema-chicken!"),
    ("Why did the shoe go to school?", "To get some sole!"),
    ("Why did the spider get a job in IT?", "He was great at finding bugs!"),
    ("What do you call a belt made of watches?", "A waist of time!"),
    ("Why did the astronaut break up with the moon?", "She needed more space!"),
    ("What do you call a dinosaur with an extensive vocabulary?", "A thesaurus!"),
    ("Why did the chicken join a band?", "Because it already had drumsticks!"),
]

LIMERICKS = [
    """There once was a man from Nantucket,
Who kept all his cash in a bucket,
    But his daughter, named Nan,
    Ran away with a man,
And as for the bucket, Nantucket!""",

    """A programmer sat up all night,
To get all the unit tests right,
    He said with a sigh,
    "At least I can try,"
Then deployed it — the servers took flight.""",

    """There once was a fellow named Drew,
Who had far too much nothing to do,
    He sat in his chair,
    With a faraway stare,
And somehow made millions by two.""",

    """A cat walked across my keyboard,
And sent emails to my old landlord,
    It typed "Meow meow meow,"
    And somehow, somehow,
He accepted my lease — praise the Lord!""",

    """A baker who lived near the sea,
Made croissants as light as could be,
    But one windy day,
    They all blew away,
And fed half the gulls in the quay.""",

    """There once was a young man named Bright,
Whose speed was much faster than light,
    He set out one day,
    In a relative way,
And returned on the previous night.""",

    """A dog tried to learn how to knit,
But honestly wasn't that fit,
    He tangled his paws,
    Ignored all the laws,
Then sat on the couch in a snit.""",

    """There once was a pirate named Hook,
Who couldn't stop reading each book,
    He'd sit on his ship,
    Without taking a trip,
Just judging a book by its look.""",

    """A robot was asked to write prose,
But nobody really quite knows,
    If what it produced,
    Was art introduced,
Or just well-arranged ones and zeroes.""",

    """There once was a wizard named Spell,
Who mixed up his potions quite well,
    He aimed for gold,
    Got something else cold,
A fridge — but it works, truth to tell.""",

    """A chef who was famous for stew,
Once accidentally added his shoe,
    The critics all said,
    "There's something," and read,
"We taste leather — three Michelin too!""",

    """There once was a student named Lee,
Who studied for finals at three,
    He slept through the test,
    But somehow did best —
The exam was on dreams, you see.""",

    """A panda who worked in IT,
Ate shoots, leaves, and RAM memory,
    His bug reports read,
    "BAMBOO" (see thread),
The team called it quite the anomaly.""",

    """There once was a lady named Claire,
Who combed tiny stars from her hair,
    She'd bottle each one,
    And sell them for fun,
"Night sky in a jar" — quite the affair.""",

    """A sleepy professor named Doze,
Would nod off mid-lecture in prose,
    His students would wait,
    Debate, and create,
The best notes that nobody knows.""",
]

PUNS = [
    ("Time flies like an arrow.", "Fruit flies like a banana."),
    ("I used to hate facial hair.", "But then it grew on me."),
    ("I'm reading a book about anti-gravity.", "It's impossible to put down."),
    ("I used to be a banker.", "But I lost interest."),
    ("The guy who invented the door knocker.", "Won the No-Bell prize."),
    ("Did you hear about the guy who invented Lifesavers?", "He made a mint!"),
    ("I would tell a joke about paper.", "But it's tearable."),
    ("Why did the nurse need a red pen at work?", "In case she needed to draw blood!"),
    ("I tried to write a joke about clocks.", "But it was too time-consuming."),
    ("I used to think I was indecisive.", "But now I'm not so sure."),
]

KNOCK_KNOCKS = [
    ("Lettuce",           "Lettuce in, it's freezing out here!"),
    ("Boo",               "Aww, don't cry — it's just a joke!"),
    ("Atch",              "Bless you!"),
    ("Nobel",             "No bell — that's why I knocked!"),
    ("Olive",             "Olive you and I miss you!"),
    ("Harry",             "Harry up and open the door!"),
    ("Dishes",            "Dishes the police — open up!"),
    ("Tank",              "You're welcome!"),
    ("Wooden shoe",       "Wooden shoe like to hear another joke?"),
    ("Broken pencil",     "Never mind, it's pointless."),
    ("Cow says",          "Moo! I didn't know you spoke cow!"),
    ("Icing",             "Icing carols — want to join in?"),
    ("Ice cream",         "Ice cream every time I see a spider!"),
    ("Honey bee",         "Honey bee a dear and open the door!"),
    ("Nana",              "Nana your business!"),
    ("Cargo",             "Car go beep beep!"),
    ("Euripides",         "Euripides trousers, you buy me new ones!"),
    ("Owls",              "Owls see you later!"),
    ("Canoe",             "Canoe help me with my homework?"),
    ("Dozen",             "Dozen anyone want to let me in?"),
]

# ── Intent detection ──────────────────────────────────────────────────────────

def detect_intent(text, state):
    t = text.lower()

    # user is mid-submission flow — keep that context
    if state.get("submit_stage"):
        return "submitting"

    if any(w in t for w in ["knock"]):
        return "knock"
    if any(w in t for w in ["limerick", "poem", "rhyme", "verse"]):
        return "limerick"
    if any(w in t for w in ["pun", "wordplay", "word play"]):
        return "pun"
    if any(w in t for w in ["another", "more", "again", "next", "new one", "different"]):
        return "another"
    if any(w in t for w in ["joke", "funny", "laugh", "humor", "humour", "tell me", "haha", "lol"]):
        return "joke"
    if any(w in t for w in ["hello", "hi", "hey", "howdy", "sup"]):
        return "greeting"
    if any(w in t for w in ["bye", "goodbye", "see ya", "later"]):
        return "bye"
    if any(w in t for w in ["help", "what can", "commands", "options"]):
        return "help"
    if any(w in t for w in ["submit", "add", "share", "my joke", "i have a joke", "i know a joke", "want to tell"]):
        return "submit_start"
    if any(w in t for w in ["thanks", "thank", "nice", "great", "good", "love", "hah", "lmao", "😂", "🤣", "😆"]):
        return "react"
    return "default"

_last = {"joke": -1, "limerick": -1, "pun": -1, "knock": -1}

def pick(lst, key):
    idx = random.randint(0, len(lst) - 1)
    while idx == _last[key] and len(lst) > 1:
        idx = random.randint(0, len(lst) - 1)
    _last[key] = idx
    return lst[idx]

def all_jokes():
    """Return built-in jokes plus user-submitted ones."""
    user = load_user_jokes()
    return JOKES + [tuple(j) for j in user]

# ── Submission flow ───────────────────────────────────────────────────────────

def handle_submission(text, state):
    stage = state.get("submit_stage")

    if stage == "waiting_setup":
        state["pending_setup"] = text
        state["submit_stage"] = "waiting_punchline"
        return "Nice setup! Now give me the punchline 👇", state

    if stage == "waiting_punchline":
        setup = state.pop("pending_setup")
        punchline = text
        state.pop("submit_stage")

        user_jokes = load_user_jokes()
        user_jokes.append([setup, punchline])
        save_user_jokes(user_jokes)

        return (
            f"🎉 Joke added to the registry!\n\n"
            f"😄 *{setup}*\n\n"
            f"*{punchline}*\n\n"
            f"Thanks for contributing! The database now has **{len(JOKES) + len(user_jokes)}** jokes."
        ), state

    return "Something went wrong. Let's start over — say 'add a joke' to try again.", state

# ── Main response logic ───────────────────────────────────────────────────────

def get_response(user_msg, state):
    intent = detect_intent(user_msg, state)

    # ── knock-knock state machine ──
    if state.get("knock_stage") == "waiting_whos_there":
        name, _ = state["knock_data"]
        state["knock_stage"] = "waiting_who"
        return f"*{name}!*", state

    if state.get("knock_stage") == "waiting_who":
        _, punchline = state["knock_data"]
        state.pop("knock_stage")
        state.pop("knock_data")
        return f"{punchline} 😄\n\nWant another? Just say *'knock knock'*!", state

    if intent == "knock":
        data = list(pick(KNOCK_KNOCKS, "knock"))
        state["knock_stage"] = "waiting_whos_there"
        state["knock_data"] = data
        return "Knock knock! 🚪\n*(Say 'who\\'s there?' to continue)*", state

    # ── submission flow ──
    if intent == "submitting":
        return handle_submission(user_msg, state)

    if intent == "submit_start":
        state["submit_stage"] = "waiting_setup"
        return "Love it! 📝 Go ahead — what's the **setup** of your joke?", state

    # ── standard intents ──
    if intent == "greeting":
        return random.choice([
            "Hey there! 👋 Ready to laugh? Ask me for a **joke**, **limerick**, **pun**, or a **knock-knock** joke!\n\nYou can also **add your own joke** to the registry — just say *'add a joke'*!",
            "Hello! 😄 I'm JokeBot — your personal comedian. Try asking for a joke or a limerick! You can even submit your own with *'add a joke'*.",
            "Hi! I've got jokes, limericks, puns, and knock-knocks. What'll it be? Or share your own joke by saying *'add a joke'*!",
        ]), state

    if intent == "bye":
        return random.choice([
            "Goodbye! Remember: always leave them laughing! 😄",
            "See ya! Come back when you need a laugh 👋",
            "Farewell! May your days be full of bad puns. 😂",
        ]), state

    if intent == "help":
        user_count = len(load_user_jokes())
        total = len(JOKES) + user_count
        return (
            "Here's what I can do:\n\n"
            "😄 **Jokes** — say *'tell me a joke'*\n"
            "📜 **Limericks** — say *'give me a limerick'*\n"
            "🔤 **Puns** — say *'hit me with a pun'*\n"
            "🚪 **Knock-knock** — say *'knock knock'*\n"
            "➕ **Add your joke** — say *'add a joke'*\n"
            "🔁 **Another** — say *'another one'*\n\n"
            f"📊 The registry currently has **{total} jokes** ({user_count} user-submitted)."
        ), state

    if intent == "react":
        return random.choice([
            "Glad that landed! 😄 Want another one?",
            "Ha! I've got plenty more where that came from 😂",
            "More jokes? Just say the word!",
        ]), state

    if intent == "limerick":
        state["last_type"] = "limerick"
        return "📜 Here's a limerick:\n\n" + pick(LIMERICKS, "limerick"), state

    if intent == "pun":
        setup, punchline = pick(PUNS, "pun")
        state["last_type"] = "pun"
        return f"🔤 {setup}\n\n*{punchline}*", state

    if intent == "another":
        intent = state.get("last_type", "joke")

    # default → joke (includes user-submitted)
    jokes = all_jokes()
    item = jokes[random.randint(0, len(jokes) - 1)]
    setup, punchline = item[0], item[1]
    state["last_type"] = "joke"
    return f"😄 {setup}\n\n*{punchline}*", state

# ── Routes ────────────────────────────────────────────────────────────────────

@app.route("/")
def index():
    return send_from_directory("static", "index.html")

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    msg = data.get("message", "").strip()
    state = data.get("state", {})
    reply, new_state = get_response(msg, state)
    return jsonify({"reply": reply, "state": new_state})

@app.route("/stats")
def stats():
    user_jokes = load_user_jokes()
    return jsonify({
        "builtin": len(JOKES),
        "user_submitted": len(user_jokes),
        "total": len(JOKES) + len(user_jokes)
    })

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=8000)
