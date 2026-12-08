from .. import build_q, dictation_q, grammar_q, reading_q, speaking_q, vocab_q
from .a1 import UNITS as A1
from .a2 import UNITS as A2
from .b1 import UNITS as B1

UNITS = A1 + A2 + B1

# Seviye tespit havuzu (üniteye bağlı değil).
PLACEMENT = {
    "A1": [
        grammar_q("I ___ from Turkey.", ["am", "is", "are"]),
        grammar_q("___ she like music?", ["Does", "Do", "Is"]),
        grammar_q("There ___ two chairs in the room.", ["are", "is", "am"]),
        vocab_q("You sleep in a ___.", ["bed", "fridge", "shower"]),
        vocab_q("The opposite of “big” is ___.", ["small", "tall", "old"]),
        vocab_q("My mother's sister is my ___.", ["aunt", "uncle", "niece"]),
        reading_q("“The shop opens at 9 and closes at 5. It is closed on Sunday.” When can you shop there?",
                  ["Monday at 10", "Sunday at 10", "Monday at 8"]),
        dictation_q("I have a brother and a sister."),
        speaking_q("Introduce yourself: your name, where you live and something you like.",
                   "Basit present simple cümleleriyle kendini tanıtır."),
    ],
    "A2": [
        grammar_q("We ___ to the cinema last night.", ["went", "go", "have gone"]),
        grammar_q("This bag is ___ than that one.", ["cheaper", "more cheap", "cheapest"]),
        grammar_q("I'm ___ my grandparents this weekend.", ["going to visit", "visit to", "will to visit"]),
        vocab_q("Can I ___ your pen for a minute?", ["borrow", "lend", "owe"]),
        vocab_q("You show your ___ before you get on the plane.", ["boarding pass", "receipt", "recipe"]),
        vocab_q("It's raining. Don't forget your ___.", ["umbrella", "sunglasses", "towel"]),
        reading_q("“Sorry I missed your call. I was driving. I'll ring you after dinner.” What will happen?",
                  ["The writer will phone later.", "The writer wants to be phoned now.",
                   "They will have dinner together."]),
        dictation_q("We visited the museum yesterday afternoon."),
        speaking_q("What did you do last weekend?", "Past simple ile en az üç eylem anlatır."),
    ],
    "B1": [
        grammar_q("If it ___ tomorrow, we'll stay at home.", ["rains", "will rain", "rained"]),
        grammar_q("I've known him ___ we were children.", ["since", "for", "from"]),
        grammar_q("This bridge ___ in 1890.", ["was built", "built", "has built"]),
        grammar_q("She asked me where ___.", ["I lived", "did I live", "do I live"]),
        vocab_q("I can't ___ to buy a new car this year.", ["afford", "spend", "pay"]),
        vocab_q("The match was ___ because of the snow.", ["called off", "taken off", "put out"]),
        vocab_q("He was ___ for the job: he had all the right experience.", ["suitable", "sensible", "possible"]),
        reading_q("“Tickets are non-refundable, but you may change the date once at no cost.” What is allowed?",
                  ["Moving your visit to another day one time.", "Getting your money back.",
                   "Changing the date as often as you like."]),
        reading_q("“I wouldn't say the film was bad, but I kept checking my watch.” What did the speaker think?",
                  ["It was boring.", "It was exciting.", "It was too short."]),
        dictation_q("I have never been to a country where it snows."),
        speaking_q("Describe a skill you would like to learn and explain why.",
                   "Görüşünü because / so that gibi bağlaçlarla gerekçelendirir."),
    ],
    "B2": [
        grammar_q("If I ___ about the traffic, I would have left earlier.", ["had known", "knew", "have known"]),
        grammar_q("By this time next year, she ___ her degree.", ["will have finished", "will finish", "finishes"]),
        grammar_q("You ___ have told me! I waited for an hour.", ["should", "must", "can"]),
        vocab_q("The government plans to ___ the problem of housing.", ["tackle", "attach", "accuse"]),
        vocab_q("Her explanation was so ___ that everyone understood at once.", ["straightforward", "reluctant", "vague"]),
        vocab_q("Sales have fallen, ___ the advertising campaign.", ["despite", "although", "however"]),
        reading_q("“The new rule was welcomed in principle; in practice, few firms have changed anything.” "
                  "What is the writer's point?",
                  ["Support has not turned into action.", "Most firms rejected the rule.",
                   "The rule has changed the industry."]),
        dictation_q("The meeting was postponed until further notice."),
        speaking_q("Should city centres be closed to private cars? Argue your position.",
                   "Net bir tez, en az iki gerekçe ve bir karşı görüşe yanıt verir."),
    ],
    "C1": [
        grammar_q("Not until the results were published ___ how serious the error was.",
                  ["did we realise", "we realised", "we did realise"]),
        grammar_q("___ for her advice, I would have made a costly mistake.", ["Had it not been", "If it was not", "Should it not be"]),
        grammar_q("The committee insisted that he ___ present.", ["be", "being", "to be"]),
        vocab_q("The evidence is ___ at best and proves nothing.", ["tenuous", "tenacious", "candid"]),
        vocab_q("The minister's remarks only ___ the tension.", ["exacerbated", "alleviated", "exempted"]),
        vocab_q("She has a ___ for saying the right thing at the right moment.", ["knack", "grudge", "flaw"]),
        reading_q("“It would be churlish to deny the report's ambition, whatever one makes of its conclusions.” "
                  "What is the writer doing?",
                  ["Giving limited praise while holding back agreement.", "Fully endorsing the report.",
                   "Dismissing the report as unambitious."]),
        dictation_q("Few could have foreseen the consequences of such a seemingly trivial decision."),
        speaking_q("To what extent does technology shape the way we think? Discuss with examples.",
                   "Karmaşık yapılar ve nüanslı bir kelime dağarcığıyla tutarlı bir tartışma kurar."),
    ],
}
