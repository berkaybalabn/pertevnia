from . import (
    build_q,
    dictation_q,
    grammar,
    grammar_q,
    listening_q,
    reading_q,
    speaking_q,
    vocab_q,
    word,
)

A1 = {
    "level": "A1",
    "title": "İlk sabah, yeni ev",
    "theme_tag": "daily-routine",
    "story": """
Elif lives in a small flat in Leeds now. She [[usually]] [[gets up|get up]] at seven. The flat is quiet and the [[kitchen]] is cold, so she makes tea first.

At half past seven she has [[breakfast]]: bread, an egg and an apple. Then there is a knock at the door. It is Tom, her [[neighbour]].

“Good morning! You are up [[early]],” he says.

“I start work at nine,” says Elif. “I don't want to be [[late]].”

“Do you [[walk]] to work?”

“No, I [[catch]] the number 12 bus.”

“The bus stop is in front of the library. Come on, I'll show you.”

Elif is a little [[tired]], but she smiles. Her first week is starting well.
""",
    "grammar": [
        grammar(
            "Present simple: alışkanlıklar",
            "Her gün veya düzenli yapılan işler için kullanılır. He, she, it öznelerinde fiile -s eklenir.",
            "I/you/we/they + fiil · he/she/it + fiil-s",
            "I get up at seven.",
            "She catches the bus.",
        ),
        grammar(
            "Olumsuz ve soru: do / does",
            "Olumsuzda don't / doesn't, soruda do / does kullanılır; ana fiil yalın kalır.",
            "Do/Does + özne + fiil? · özne + don't/doesn't + fiil",
            "Do you walk to work?",
            "He doesn't have breakfast.",
        ),
        grammar(
            "Sıklık zarfları",
            "usually, often, always gibi zarflar ana fiilden önce, 'be' fiilinden sonra gelir.",
            "özne + zarf + fiil · özne + be + zarf",
            "She usually gets up at seven.",
            "I am never late.",
        ),
    ],
    "words": [
        word("get up", "phrasal verb", "yataktan kalkmak", "to leave your bed after sleeping",
             [("I get up at half past six.", "Altı buçukta kalkarım."),
              ("He never gets up before ten on Sundays.", "Pazar günleri ondan önce hiç kalkmaz.")],
             ["get up early", "get up late"],
             "“Wake up” uyanmak, “get up” yataktan çıkmaktır."),
        word("breakfast", "noun", "kahvaltı", "the first meal of the day",
             [("We have breakfast in the kitchen.", "Kahvaltıyı mutfakta yaparız."),
              ("What do you eat for breakfast?", "Kahvaltıda ne yersin?")],
             ["have breakfast", "make breakfast"],
             "Öğün adlarından önce “the” kullanılmaz: have breakfast."),
        word("usually", "adverb", "genellikle", "in the way that happens most of the time",
             [("I usually drink tea in the morning.", "Sabahları genellikle çay içerim."),
              ("The shop is usually open on Saturdays.", "Dükkân cumartesileri genellikle açıktır.")],
             ["usually go", "as usual"]),
        word("neighbour", "noun", "komşu", "a person who lives next to you or near you",
             [("Our new neighbour is very friendly.", "Yeni komşumuz çok cana yakın."),
              ("I know all my neighbours.", "Bütün komşularımı tanırım.")],
             ["next-door neighbour", "a noisy neighbour"],
             "Amerikan İngilizcesinde “neighbor” yazılır."),
        word("early", "adjective", "erken", "before the usual or expected time",
             [("It is too early to call her.", "Onu aramak için çok erken."),
              ("I like early mornings.", "Erken sabah saatlerini severim.")],
             ["early morning", "an early start"],
             "Zarf olarak da aynı biçimde kullanılır: get up early."),
        word("late", "adjective", "geç, geç kalmış", "after the usual or expected time",
             [("Sorry, I am late.", "Özür dilerim, geç kaldım."),
              ("The train is ten minutes late.", "Tren on dakika gecikmeli.")],
             ["be late for work", "a late night"],
             "“Lately” son zamanlarda demektir; “late” ile karıştırma."),
        word("kitchen", "noun", "mutfak", "the room where you cook food",
             [("The kitchen is small but bright.", "Mutfak küçük ama aydınlık."),
              ("Dad is cooking in the kitchen.", "Babam mutfakta yemek yapıyor.")],
             ["kitchen table", "kitchen window"]),
        word("walk", "verb", "yürümek, yürüyerek gitmek", "to move forward on your feet",
             [("I walk to school every day.", "Her gün okula yürürüm."),
              ("They walk in the park after dinner.", "Akşam yemeğinden sonra parkta yürürler.")],
             ["walk to work", "walk the dog"]),
        word("catch", "verb", "(otobüse, trene) yetişip binmek", "to get on a bus, train or plane",
             [("I catch the bus at eight.", "Sekizde otobüse binerim."),
              ("Hurry up or we won't catch the train.", "Acele et, yoksa trene yetişemeyiz.")],
             ["catch a bus", "catch a train"],
             "Aracı kaçırmak için “miss” kullanılır."),
        word("tired", "adjective", "yorgun", "needing to rest or sleep",
             [("I am very tired today.", "Bugün çok yorgunum."),
              ("The children look tired.", "Çocuklar yorgun görünüyor.")],
             ["feel tired", "tired of waiting"],
             "“Tired of” bıkmış demektir."),
    ],
    "questions": [
        listening_q("My name is Sam. I get up at six and I start work at eight.",
                    "When does Sam start work?", ["At eight", "At six", "At nine"]),
        listening_q("I don't walk to school. I usually catch the bus with my sister.",
                    "How does the speaker go to school?", ["By bus", "On foot", "By car"]),
        dictation_q("She has breakfast in the kitchen."),
        vocab_q("I always ___ the 8 o'clock bus.", ["catch", "walk", "get up"], "Otobüse binmek: catch a bus."),
        vocab_q("It's midnight and I am very ___.", ["tired", "early", "usual"]),
        vocab_q("Mr Green is my ___. He lives in the flat next to mine.", ["neighbour", "kitchen", "breakfast"]),
        vocab_q("Hurry! We are ___ for the film.", ["late", "lately", "early"]),
        grammar_q("My brother ___ coffee.", ["doesn't drink", "don't drink", "not drinks"], "He → doesn't + yalın fiil."),
        build_q("Cümleyi sıraya diz: gets up / usually / she / at seven",
                "She usually gets up at seven.", "Sıklık zarfı ana fiilden önce gelir."),
        build_q("Soru kur: you / do / to work / walk", "Do you walk to work?"),
        speaking_q("Tell me about your morning. When do you get up? What do you have for breakfast?",
                   "Present simple ile sabah rutinini en az iki cümleyle anlatır."),
    ],
    "reading": {
        "title": "Ben's busy Monday",
        "minutes": 2,
        "content": """
Ben is a nurse. On Mondays he gets up at five o'clock. It is still dark outside. He does not have breakfast at home because he is not hungry so early. He takes a banana and a bottle of water with him.

The hospital is not far, so Ben usually walks. The walk takes twenty minutes. When it rains, he catches the bus.

He finishes work at three. Then he is very tired, so he sleeps for an hour. In the evening his neighbour, Mrs Ali, sometimes brings him soup. Ben says it is the best part of his Monday.
""",
        "questions": [
            reading_q("Why doesn't Ben eat at home in the morning?",
                      ["He isn't hungry that early.", "He has no food.", "He is late for the bus."]),
            reading_q("What is the weather probably like when Ben walks to work?",
                      ["It is not raining.", "It is raining.", "It is snowing."],
                      "Yağmurda otobüse biniyor; yürüdüğü gün yağmur yok demektir."),
            reading_q("How does Ben feel about the soup?",
                      ["He likes it very much.", "He doesn't like it.", "He prefers a banana."]),
            reading_q("“It is still dark outside.” What does “dark” mean here?",
                      ["there is no daylight", "it is very cold", "it is very noisy"]),
        ],
    },
}

A2 = {
    "level": "A2",
    "title": "Plana uymayan hafta sonu",
    "theme_tag": "travel",
    "story": """
Last Saturday Deniz wanted to visit an old friend in York. She [[booked|book]] her ticket online and arrived at the station with plenty of time.

Then the screen changed. There was a [[delay]] of ninety minutes. The [[platform]] was [[crowded]], and people sat on their [[luggage]] and complained.

Deniz thought about going home. [[Instead|instead]], she [[decided|decide]] to wait in a small café next to the station. A [[kind]] old man shared his table with her. He told her about the days when he drove trains on that line.

When the next train finally came, she almost [[missed|miss]] it because she was listening to his stories. She did not see much of York that day, but she did not feel it was a [[waste]] of time.
""",
    "grammar": [
        grammar(
            "Past simple",
            "Geçmişte başlayıp bitmiş olaylar için kullanılır. Düzenli fiillere -ed eklenir; düzensizlerin ayrı biçimi vardır.",
            "özne + fiil-ed / 2. hâl",
            "She booked a ticket.",
            "He drove trains.",
        ),
        grammar(
            "Past simple olumsuz ve soru",
            "did / didn't kullanıldığında ana fiil yalın hâle döner.",
            "Did + özne + fiil? · özne + didn't + fiil",
            "Did you catch the train?",
            "She didn't see much.",
        ),
        grammar(
            "because ve so",
            "because sebebi, so sonucu bağlar.",
            "sonuç + because + sebep · sebep + so + sonuç",
            "I waited because the train was late.",
            "The train was late, so I waited.",
        ),
    ],
    "words": [
        word("book", "verb", "yer ayırtmak, bilet almak", "to arrange to have a seat, room or ticket in the future",
             [("We booked a table for two.", "İki kişilik masa ayırttık."),
              ("Have you booked your flight?", "Uçuşunu ayırttın mı?")],
             ["book a ticket", "book in advance"],
             "İsim olarak “kitap”, fiil olarak “rezervasyon yapmak”."),
        word("delay", "noun", "gecikme", "extra time that you have to wait because something is late",
             [("There is a short delay on this line.", "Bu hatta kısa bir gecikme var."),
              ("We are sorry for the delay.", "Gecikme için özür dileriz.")],
             ["a long delay", "without delay"]),
        word("platform", "noun", "peron", "the place in a station where you get on and off trains",
             [("The train leaves from platform four.", "Tren dört numaralı perondan kalkıyor."),
              ("She waited on the platform.", "Peronda bekledi.")],
             ["platform number", "on the platform"]),
        word("crowded", "adjective", "kalabalık", "full of people",
             [("The bus was very crowded this morning.", "Otobüs bu sabah çok kalabalıktı."),
              ("I don't like crowded beaches.", "Kalabalık plajları sevmem.")],
             ["a crowded street", "get crowded"]),
        word("luggage", "noun", "bagaj, valizler", "the bags and cases that you take when you travel",
             [("You can leave your luggage here.", "Bagajınızı burada bırakabilirsiniz."),
              ("How much luggage do you have?", "Ne kadar bagajın var?")],
             ["a piece of luggage", "hand luggage"],
             "Sayılamaz: “a luggage” veya “luggages” denmez."),
        word("instead", "adverb", "onun yerine", "in place of someone or something else",
             [("It rained, so we stayed in and cooked instead.", "Yağmur yağdı, onun yerine evde kalıp yemek yaptık."),
              ("Take the stairs instead of the lift.", "Asansör yerine merdiveni kullan.")],
             ["instead of waiting", "choose tea instead"],
             "“Instead of” ardından isim veya -ing gelir."),
        word("decide", "verb", "karar vermek", "to choose something after thinking about it",
             [("We decided to leave early.", "Erken ayrılmaya karar verdik."),
              ("I can't decide which one to buy.", "Hangisini alacağıma karar veremiyorum.")],
             ["decide to do something", "hard to decide"],
             "“Decide to go” denir; “decide going” yanlıştır."),
        word("miss", "verb", "kaçırmak", "to arrive too late for a bus, train or event",
             [("I missed the last bus.", "Son otobüsü kaçırdım."),
              ("Don't miss the start of the show.", "Gösterinin başını kaçırma.")],
             ["miss a train", "miss a chance"],
             "Aynı fiil “özlemek” anlamına da gelir."),
        word("kind", "adjective", "nazik, iyi kalpli", "friendly and wanting to help other people",
             [("It was kind of you to help.", "Yardım etmen büyük nezaket."),
              ("She is kind to animals.", "Hayvanlara iyi davranır.")],
             ["a kind person", "kind of you"],
             "İsim olarak “tür, çeşit” demektir."),
        word("waste", "noun", "boşa harcama", "the use of time or money in a way that brings nothing useful",
             [("The meeting was a waste of time.", "Toplantı zaman kaybıydı."),
              ("Throwing away good food is a waste.", "İyi yiyeceği atmak israftır.")],
             ["a waste of time", "a waste of money"]),
    ],
    "questions": [
        listening_q("The 10:15 train to York will now leave from platform six, not platform two.",
                    "Where does the train leave from now?", ["Platform six", "Platform two", "Platform ten"]),
        listening_q("I wanted to fly, but the tickets were expensive, so I took the bus instead.",
                    "How did the speaker travel?", ["By bus", "By plane", "By train"]),
        dictation_q("There was a long delay at the station."),
        vocab_q("We should ___ the hotel before summer.", ["book", "decide", "miss"]),
        vocab_q("I couldn't sit down because the train was so ___.", ["crowded", "kind", "instead"]),
        vocab_q("I have only one small bag of hand ___.", ["luggage", "platform", "waste"]),
        vocab_q("Run, or you will ___ the bus!", ["miss", "lose", "waste"], "Aracı kaçırmak: miss."),
        grammar_q("Why ___ you go home early yesterday?", ["did", "do", "were"]),
        build_q("Past simple ile yaz: She / decide / to wait", "She decided to wait."),
        build_q("Olumsuz yap: He caught the train.", "He didn't catch the train. | He did not catch the train."),
        speaking_q("Tell me about a trip that did not go as you planned. What happened and what did you do?",
                   "Past simple ile bir yolculuk olayını en az üç cümleyle anlatır."),
    ],
    "reading": {
        "title": "The wrong bus",
        "minutes": 3,
        "content": """
On her second day in Bristol, Mina got on the number 8 bus. She wanted to go to the city museum. She was reading a message on her phone, so she did not look out of the window.

After half an hour the bus stopped and the driver turned off the engine. “Last stop,” he said. Mina was in a quiet village with one shop and a lot of sheep. She had got on the right number, but in the wrong direction.

The next bus back was in fifty minutes. Mina bought an ice cream and asked the woman in the shop about the village. The woman showed her a very old bridge behind the church. Mina took so many photos that she nearly missed the bus again. She never got to the museum that day.
""",
        "questions": [
            reading_q("Why did Mina end up in the village?",
                      ["She took the bus going the other way.", "She took a bus with the wrong number.",
                       "The driver changed the route."]),
            reading_q("How did Mina probably feel about the bridge?",
                      ["She found it interesting.", "She found it boring.", "She was afraid of it."],
                      "Otobüsü neredeyse kaçıracak kadar çok fotoğraf çekmiş."),
            reading_q("What did Mina do about the museum?",
                      ["She did not visit it that day.", "She went there after the bridge.",
                       "She walked there."]),
            reading_q("“The driver turned off the engine.” What does this mean?",
                      ["He stopped the motor.", "He drove faster.", "He opened the windows."]),
        ],
    },
}

B1 = {
    "level": "B1",
    "title": "Mutfak masasından çalışmak",
    "theme_tag": "work-life",
    "story": """
Can has worked from home for eight months. At first it felt like a gift. He no longer had to [[commute]], his hours were [[flexible]], and he could make a proper lunch.

He [[set up]] a desk at the end of the kitchen table. That turned out to be a mistake. His laptop was the first thing he saw at breakfast and the last thing he saw at night.

“Have you finished the report?” his [[colleague]] Priya asked at nine one evening.

“Almost. The [[deadline]] is Friday, isn't it?”

“It is. So why are you still online?”

Can did not have a good answer. He had been [[productive]], but he had also stopped going out. He found it hard to [[concentrate]] during the day, so he made up for it at night.

Priya suggested a simple [[boundary]]: close the laptop at six and put it in a drawer. “You'll [[miss out on]] nothing,” she said. “The work will still be there tomorrow.”

He has tried it for a week now. It isn't perfect, but he has started to [[look forward to]] his evenings again.
""",
    "grammar": [
        grammar(
            "Present perfect",
            "Geçmişte başlayıp şu anla bağı süren durumlar için kullanılır. Süre için for, başlangıç noktası için since gelir.",
            "have/has + fiilin 3. hâli",
            "He has worked from home for eight months.",
            "I have lived here since 2022.",
        ),
        grammar(
            "Present perfect mi, past simple mı?",
            "Zamanı belli, bitmiş bir olay (yesterday, in May) past simple ister.",
            "have + V3 (zaman belirsiz) · V2 (zaman belli)",
            "Have you finished the report?",
            "I finished it yesterday.",
        ),
        grammar(
            "have to / no longer have to",
            "Zorunluluk have to ile anlatılır; no longer artık geçerli olmadığını belirtir.",
            "özne + (no longer) have to + fiil",
            "I have to leave now.",
            "He no longer had to commute.",
        ),
    ],
    "words": [
        word("commute", "verb", "işe gidip gelmek", "to travel regularly between your home and your work",
             [("She commutes from Brighton to London.", "Brighton'dan Londra'ya gidip geliyor."),
              ("I don't want to commute for two hours a day.", "Günde iki saat yolda olmak istemiyorum.")],
             ["commute to work", "a long commute"],
             "İsim olarak da kullanılır: my daily commute."),
        word("flexible", "adjective", "esnek", "able to change easily to suit new situations",
             [("We offer flexible working hours.", "Esnek çalışma saatleri sunuyoruz."),
              ("My plans are flexible, so choose any day.", "Planlarım esnek, istediğin günü seç.")],
             ["flexible hours", "a flexible approach"]),
        word("set up", "phrasal verb", "kurmak, hazırlamak", "to prepare something so that it is ready to use",
             [("It took an hour to set up the printer.", "Yazıcıyı kurmak bir saat sürdü."),
              ("They have set up a small studio.", "Küçük bir stüdyo kurdular.")],
             ["set up a desk", "set up an account"]),
        word("colleague", "noun", "iş arkadaşı", "a person you work with",
             [("A colleague of mine speaks Japanese.", "Bir iş arkadaşım Japonca biliyor."),
              ("I had lunch with my colleagues.", "İş arkadaşlarımla öğle yemeği yedim.")],
             ["a former colleague", "a close colleague"]),
        word("deadline", "noun", "son teslim tarihi", "the time or date by which something must be finished",
             [("The deadline for applications is Monday.", "Başvuruların son tarihi pazartesi."),
              ("We managed to meet the deadline.", "Teslim tarihine yetişmeyi başardık.")],
             ["meet a deadline", "a tight deadline"],
             "“Meet” yetişmek, “miss” kaçırmak anlamında kullanılır."),
        word("productive", "adjective", "verimli", "producing a lot of useful work or results",
             [("I am most productive in the morning.", "En verimli olduğum zaman sabahtır."),
              ("We had a productive meeting.", "Verimli bir toplantı yaptık.")],
             ["a productive day", "highly productive"]),
        word("concentrate", "verb", "dikkatini toplamak", "to give all your attention to one thing",
             [("I can't concentrate with the TV on.", "Televizyon açıkken dikkatimi toplayamıyorum."),
              ("Concentrate on the road.", "Yola odaklan.")],
             ["concentrate on", "hard to concentrate"],
             "“Concentrate on” denir; “concentrate to” yanlıştır."),
        word("boundary", "noun", "sınır", "a limit that separates one thing or activity from another",
             [("It is healthy to set boundaries at work.", "İşte sınır koymak sağlıklıdır."),
              ("The river forms the boundary between the two towns.", "Nehir iki kasaba arasındaki sınırı oluşturur.")],
             ["set a boundary", "cross a boundary"],
             "Ülke sınırı için genellikle “border” kullanılır."),
        word("miss out on", "phrasal verb", "(bir fırsatı) kaçırmak", "to lose the chance to enjoy or benefit from something",
             [("Come with us or you'll miss out on the fun.", "Bizimle gel, yoksa eğlenceyi kaçırırsın."),
              ("He missed out on a promotion.", "Terfi fırsatını kaçırdı.")],
             ["miss out on a chance", "feel you are missing out"]),
        word("look forward to", "phrasal verb", "dört gözle beklemek", "to feel happy about something that is going to happen",
             [("I look forward to hearing from you.", "Sizden haber almayı dört gözle bekliyorum."),
              ("The kids are looking forward to the holiday.", "Çocuklar tatili iple çekiyor.")],
             ["look forward to seeing you"],
             "“to” burada edattır; ardından -ing gelir: look forward to meeting."),
    ],
    "questions": [
        listening_q("I've been at this company since March, but I only started working from home last week.",
                    "How long has the speaker worked from home?",
                    ["About a week", "Since March", "For a year"]),
        listening_q("The report was due on Friday, but they've given us until Monday, so we can relax a bit.",
                    "What happened to the deadline?", ["It was moved later.", "It was moved earlier.", "It was cancelled."]),
        dictation_q("I find it hard to concentrate at home."),
        vocab_q("We worked all weekend to meet the ___.", ["deadline", "boundary", "commute"]),
        vocab_q("My hours are ___, so I can start at seven or at ten.", ["flexible", "productive", "crowded"]),
        vocab_q("I'm really looking forward to ___ you.", ["seeing", "see", "saw"], "look forward to + -ing."),
        vocab_q("Please don't talk. I need to concentrate ___ this.", ["on", "to", "in"]),
        grammar_q("I ___ this laptop since 2021.", ["have had", "had", "am having"]),
        build_q("Present perfect ile yaz: She / not / finish / the report / yet",
                "She hasn't finished the report yet. | She has not finished the report yet."),
        build_q("Soru kur: you / ever / work / from home", "Have you ever worked from home?"),
        speaking_q("What are the advantages and disadvantages of working from home? Give your own opinion.",
                   "En az bir artı ve bir eksi belirtir, görüşünü gerekçesiyle söyler."),
    ],
    "reading": {
        "title": "The office that gave back Fridays",
        "minutes": 4,
        "content": """
A small design company in Manchester tried an experiment last year. Its twelve employees would work four days a week instead of five, for the same salary. Nobody expected it to last.

The first month was difficult. People tried to squeeze five days of work into four and went home exhausted. So the team looked at how they actually spent their time. They found that meetings took almost a whole day every week, and that many of them ended without a decision.

They cut most meetings to twenty minutes and agreed that mornings would be quiet. By the summer, projects were being finished on time more often than before.

Not everyone is satisfied. One designer says she misses the slow conversations over coffee, where her best ideas used to appear. The director admits this is a real loss. Still, when the team voted in December, eleven out of twelve wanted to continue.
""",
        "questions": [
            reading_q("Why was the first month hard?",
                      ["People tried to do the same work in the same way in less time.",
                       "Salaries were reduced.", "Several employees left."]),
            reading_q("What can we infer about the old meetings?",
                      ["Many of them were not a good use of time.", "They were too short.",
                       "Only the director attended."]),
            reading_q("What does the designer feel was lost?",
                      ["Relaxed talk that led to ideas.", "Her Friday salary.", "Quiet mornings."]),
            reading_q("“People tried to squeeze five days of work into four.” What does “squeeze” suggest?",
                      ["fitting something into too small a space", "doing something slowly",
                       "sharing work with others"]),
        ],
    },
}

UNITS = [A1, A2, B1]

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
