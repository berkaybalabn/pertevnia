from .. import (
    F,
    M,
    N,
    PL,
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

U1 = {
    "order": 1,
    "level": "B1",
    "title": "Mutfak masasından çalışmak",
    "theme_tag": "work-life",
    "story": """
Can Aydın is a software tester at a mid-sized company in Bristol. He has worked [[remotely]] for eight months now. At first it felt like a gift. He no longer had to [[commute]] for an hour each way, his hours were [[flexible]], and for the first time in years he could cook a [[proper]] lunch.

He [[set up]] his laptop at the end of the kitchen table, telling himself it was only temporary. That turned out to be a mistake. The laptop was the first thing he saw at breakfast and the last thing he saw before bed. Every [[notification]] pulled him back in: a quick question here, a small bug there. Without the [[routine]] of the office, his working day had no clear beginning and no clear end.

At first the extra hours didn't seem like a problem. His [[workload]] had grown since the spring, and his manager often praised how [[productive]] he was. But he found it harder and harder to [[concentrate]] during the day. The washing machine, the neighbour's dog and his own phone were constant [[distractions|distraction]], so he made up for it at night.

One Thursday, at nine in the evening, a message arrived from his [[colleague]] Priya.

“Have you finished the test report?”

“Almost. The [[deadline]] is tomorrow, isn't it?”

“It is. So why are you still online? You were online at seven this morning too.”

Can didn't have a good answer. When he thought about it, he [[realised|realise]] that he hadn't met a friend for almost a month. He had stopped going to his Saturday football match, and by the middle of each week he felt [[isolated]] and [[exhausted]].

The next morning they talked on a video call. Priya [[admitted|admit]] that she had had the same problem during her first year at home. “You don't need a better desk,” she said. “You need a [[boundary]].” She [[suggested|suggest]] a simple rule: at six o'clock, close the laptop, [[switch off]] all work notifications and put the laptop in a drawer.

“What if something urgent comes up?” Can asked.

“Then someone will phone you. You won't [[miss out on]] anything important. The work will still be there tomorrow.”

He has followed the rule for three weeks now. It hasn't been easy to break an old [[habit]], and on two evenings he has opened the drawer. But he has gone back to football, he sleeps better, and his [[work-life balance]] is slowly improving. For the first time in months, he has started to [[look forward to]] his evenings again.
""",
    "grammar": [
        grammar(
            "Present perfect",
            "Geçmişte başlayıp şu anla bağı süren durumlar için kullanılır. Süre için for, başlangıç noktası için since gelir.",
            "have/has + fiilin 3. hâli",
            "He has worked from home for eight months.",
            "I have lived here since 2022.",
            practice=[
                ("I have lived here ___ 2020.", ["since", "for", "from"], "Başlangıç noktası: since."),
                ("She ___ here for ten years.", ["has worked", "worked", "is working"]),
            ],
        ),
        grammar(
            "Present perfect mi, past simple mı?",
            "Zamanı belli, bitmiş bir olay (yesterday, in May) past simple ister.",
            "have + V3 (zaman belirsiz) · V2 (zaman belli)",
            "Have you finished the report?",
            "I finished it yesterday.",
            practice=[
                ("I ___ the report yesterday.", ["finished", "have finished", "have finish"], "yesterday belli bir zamandır: past simple."),
                ("___ you ever been to Spain?", ["Have", "Did", "Were"]),
            ],
        ),
        grammar(
            "have to / no longer have to",
            "Zorunluluk have to ile anlatılır; no longer artık geçerli olmadığını belirtir.",
            "özne + (no longer) have to + fiil",
            "I have to leave now.",
            "He no longer had to commute.",
            practice=[
                ("You don't ___ come if you're busy.", ['have to', 'has to', 'must to']),
                ("He no longer ___ to commute.", ["has", "have", "is"]),
            ],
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
        word("remotely", "adverb", "uzaktan", "from a place that is not your office, usually using the internet",
             [("Half of the team works remotely.", "Ekibin yarısı uzaktan çalışıyor."),
              ("Can you access the files remotely?", "Dosyalara uzaktan erişebiliyor musun?")],
             ["work remotely"],
             "“Not remotely” hiç de değil demektir: not remotely interested."),
        word("proper", "adjective", "doğru dürüst, gerçek", "real, correct or suitable",
             [("I haven't had a proper meal all day.", "Bütün gün doğru dürüst yemek yemedim."),
              ("Put it back in its proper place.", "Onu kendi yerine koy.")],
             ["a proper meal", "proper training"],
             "İngiliz İngilizcesinde günlük dilde çok yaygındır."),
        word("notification", "noun", "bildirim", "a message on a phone or computer that tells you something new has happened",
             [("I turn off notifications at night.", "Geceleri bildirimleri kapatırım."),
              ("You'll get a notification when it's ready.", "Hazır olduğunda bildirim alacaksın.")],
             ["get a notification", "turn off notifications"]),
        word("routine", "noun", "rutin, günlük düzen", "the usual order in which you do things",
             [("Exercise is part of my morning routine.", "Spor sabah rutinimin bir parçası."),
              ("Children need a routine.", "Çocukların bir düzene ihtiyacı var.")],
             ["a daily routine", "break the routine"]),
        word("workload", "noun", "iş yükü", "the amount of work a person has to do",
             [("My workload has doubled this year.", "Bu yıl iş yüküm iki katına çıktı."),
              ("We need more staff to share the workload.", "İş yükünü paylaşmak için daha fazla personel gerekiyor.")],
             ["a heavy workload", "reduce the workload"]),
        word("distraction", "noun", "dikkat dağıtan şey", "something that takes your attention away from what you are doing",
             [("Phones are a big distraction in class.", "Telefonlar derste dikkati çok dağıtır."),
              ("I need to work without distractions.", "Dikkatim dağılmadan çalışmam lazım.")],
             ["a constant distraction", "free from distractions"]),
        word("realise", "verb", "fark etmek, anlamak", "to understand a fact that you did not understand before",
             [("I didn't realise it was so late.", "Bu kadar geç olduğunu fark etmemişim."),
              ("She realised she had left her keys at home.", "Anahtarlarını evde unuttuğunu fark etti.")],
             ["suddenly realise", "realise a mistake"],
             "Amerikan İngilizcesinde “realize” yazılır."),
        word("isolated", "adjective", "yalnız, dünyadan kopuk", "feeling alone and without contact with other people",
             [("Many older people feel isolated.", "Pek çok yaşlı insan kendini yalnız hissediyor."),
              ("The village is very isolated in winter.", "Köy kışın dünyadan kopuk kalıyor.")],
             ["feel isolated", "socially isolated"]),
        word("exhausted", "adjective", "bitkin", "extremely tired",
             [("I was exhausted after the run.", "Koşudan sonra bitkindim."),
              ("You look exhausted. Go to bed.", "Çok yorgun görünüyorsun. Git yat.")],
             ["completely exhausted", "feel exhausted"],
             "Anlamı zaten güçlüdür; “very exhausted” yerine “completely exhausted” denir."),
        word("admit", "verb", "kabul etmek, itiraf etmek", "to agree, often unwillingly, that something is true",
             [("He admitted that he was wrong.", "Haksız olduğunu kabul etti."),
              ("I must admit I was nervous.", "İtiraf etmeliyim, gergindim.")],
             ["admit a mistake", "I have to admit"],
             "Ardından -ing gelebilir: admit making a mistake."),
        word("suggest", "verb", "önermek", "to give an idea for other people to think about",
             [("I suggest we leave early.", "Erken çıkmamızı öneririm."),
              ("She suggested taking a break.", "Mola vermeyi önerdi.")],
             ["suggest an idea", "strongly suggest"],
             "“Suggest to do” yanlıştır; “suggest doing” ya da “suggest that …” denir."),
        word("switch off", "phrasal verb", "kapatmak; kafasını işten uzaklaştırmak",
             "to turn off a machine; to stop thinking about work and relax",
             [("Switch off the lights when you leave.", "Çıkarken ışıkları kapat."),
              ("I find it hard to switch off at weekends.", "Hafta sonları işi kafamdan atmakta zorlanıyorum.")],
             ["switch off your phone", "switch off from work"]),
        word("habit", "noun", "alışkanlık", "something that you do often and regularly, often without thinking",
             [("Smoking is a bad habit.", "Sigara içmek kötü bir alışkanlıktır."),
              ("I'm trying to break the habit.", "Bu alışkanlığı bırakmaya çalışıyorum.")],
             ["break a habit", "get into the habit of"]),
        word("work-life balance", "noun", "iş-özel hayat dengesi",
             "the amount of time you spend working compared with the time you spend on your private life",
             [("This job offers a good work-life balance.", "Bu iş iyi bir iş-özel hayat dengesi sunuyor."),
              ("Long hours are bad for your work-life balance.", "Uzun mesailer iş-özel hayat dengesine zarar verir.")],
             ["a healthy work-life balance", "improve your work-life balance"]),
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
        vocab_q("Turn off your phone. It's a big ___ when you're studying.", ["distraction", "boundary", "deadline"]),
        vocab_q("She ___ that she had made a mistake and apologised.", ["admitted", "suggested", "concentrated"]),
        vocab_q("Living alone in a small village, he sometimes feels ___.", ["isolated", "flexible", "productive"]),
        grammar_q("My manager suggested ___ the meeting to Monday.", ["moving", "to move", "move"],
                  "suggest + -ing."),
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


U2 = {
    "order": 2,
    "level": "B1",
    "title": "Kariyer değişikliği",
    "theme_tag": "career-change",
    "story": """
Can's colleague Priya had been at the company longer than anyone else on the team. So it came as a [[shock]] when she announced in a team meeting that she was leaving — not for another tech company, but to train as a primary school teacher.

Over coffee the next day, Can asked her the obvious question. “How long have you been thinking about this?”

“Honestly? For about three years,” she said. “I've been [[volunteering|volunteer]] at a reading club for kids on Saturday mornings since 2021. At first it was just a way to get away from screens. But I've been looking forward to Saturdays more than to any day at work, and at some point I couldn't [[ignore]] that any more.”

“But you're good at this job. You've been [[promoted|promote]] twice.”

“Being good at something isn't the same as wanting to do it for another thirty years. I've been feeling [[restless]] for a long time. I've been doing the same kind of testing since I was twenty-four.”

Can nodded slowly. He had never thought of Priya as someone who might be unhappy at work.

“What about the money?” he asked. “Teachers don't earn as much.”

“That's the scary part,” she admitted. “I'll take a big [[pay cut]], at least at first. I've been [[saving|save]] for two years to prepare for it, and I've been [[cutting back on|cut back on]] things I don't need. We've sold the second car, for example.”

“And the training?”

“It's a one-year [[postgraduate]] course at the university, with [[placements|placement]] in local schools. I've already been to the [[assessment]] day, and they've [[accepted|accept]] me. I start in September.”

Can thought about his own career. He had been working at the company for six years. He was comfortable — maybe too comfortable. “Weren't you [[afraid]] of making the wrong decision?”

“Of course. I've been [[going back and forth|go back and forth]] for months. But in the end I asked myself: in ten years, which will I [[regret]] more — trying and [[failing|fail]], or never trying at all?”

“And?”

She smiled. “And I'm handing in my notice on Friday.”

That evening, Can stayed online a little longer than usual. Not to finish work this time, but to read about part-time courses in [[user experience]] design — something he'd been quietly [[curious]] about for years. He didn't sign up for anything. But he [[bookmarked|bookmark]] three pages, and that, he thought, was a [[beginning]].
""",
    "grammar": [
        grammar(
            "Present perfect continuous",
            "Geçmişte başlayıp hâlâ süren ya da az önce biten eylemlerin süresini vurgular. have/has been + fiil-ing ile yapılır.",
            "I've been + -ing · How long have you been …? · for / since",
            "How long have you been thinking about this?",
            "I've been volunteering at a reading club since 2021.",
            practice=[
                ("She ___ for two hours.", ["has been studying", "has studied since", "is studying"]),
                ("How long ___ you been waiting?", ["have", "has", "did"]),
            ],
        ),
        grammar(
            "for / since",
            "for bir süre (iki yıl, üç ay), since bir başlangıç noktası (2021, Monday, I was a child) bildirir.",
            "for + süre · since + başlangıç anı",
            "I've been saving for two years.",
            "I've been doing the same job since I was twenty-four.",
            practice=[
                ("I've lived here ___ 2019.", ["since", "for", "from"]),
                ("We've been talking ___ an hour.", ["for", "since", "during"]),
            ],
        ),
        grammar(
            "Present perfect simple mi, continuous mu?",
            "Sonuç ya da sayı vurgulanıyorsa simple (I've been promoted twice), süre ve devamlılık vurgulanıyorsa continuous (I've been feeling restless) kullanılır. know, like, want gibi durum fiilleri continuous olmaz.",
            "have + 3. hâl (sonuç, kaç kez) · have been + -ing (süre)",
            "You've been promoted twice.",
            "I've been feeling restless for a long time.",
            practice=[
                ("I ___ three emails this morning.", ["'ve written", "'ve been writing", "'m writing"], "Sayı belirtildiği için simple."),
                ("I ___ him for ten years.", ["'ve known", "'ve been knowing", "know"], "know durum fiilidir."),
            ],
        ),
    ],
    "words": [
        word("shock", "noun", "şok, büyük şaşkınlık", "a big, unpleasant surprise",
             [("Her decision came as a shock.", "Kararı şok etkisi yarattı."),
              ("I'm still in shock.", "Hâlâ şoktayım.")],
             ["come as a shock", "in shock"]),
        word("volunteer", "verb", "gönüllü çalışmak", "to work without being paid, usually to help others",
             [("She volunteers at a hospital.", "Bir hastanede gönüllü çalışıyor."),
              ("He volunteered to organise the event.", "Etkinliği düzenlemeye gönüllü oldu.")],
             ["volunteer at", "volunteer to do something"]),
        word("ignore", "verb", "görmezden gelmek", "to pay no attention to something",
             [("You can't ignore the problem.", "Sorunu görmezden gelemezsin."),
              ("He ignored my advice.", "Tavsiyemi kulak ardı etti.")],
             []),
        word("promote", "verb", "terfi ettirmek", "to give someone a more important job",
             [("She was promoted to manager.", "Müdürlüğe terfi etti."),
              ("He hopes to be promoted next year.", "Gelecek yıl terfi etmeyi umuyor.")],
             ["be promoted to"]),
        word("restless", "adjective", "huzursuz, yerinde duramayan", "unable to relax because you are bored or want change",
             [("I've been feeling restless at work.", "İşte huzursuz hissediyorum."),
              ("The children got restless on the long journey.", "Uzun yolculukta çocuklar huzursuzlandı.")],
             ["feel restless"]),
        word("pay cut", "noun", "maaş indirimi", "a reduction in the money you earn",
             [("She took a pay cut to work part-time.", "Yarı zamanlı çalışmak için maaşından feragat etti."),
              ("Staff were asked to accept a pay cut.", "Çalışanlardan maaş indirimini kabul etmeleri istendi.")],
             ["take a pay cut"]),
        word("save", "verb", "biriktirmek", "to keep money so you can use it later",
             [("I'm saving for a new car.", "Yeni bir araba için para biriktiriyorum."),
              ("They've saved enough for a deposit.", "Peşinat için yeterli para biriktirdiler.")],
             ["save money", "save up for"]),
        word("cut back on", "phrasal verb", "kısmak, azaltmak", "to reduce the amount of something you use or spend",
             [("We're cutting back on eating out.", "Dışarıda yemeyi azaltıyoruz."),
              ("The company cut back on travel costs.", "Şirket seyahat masraflarını kıstı.")],
             []),
        word("postgraduate", "adjective", "lisansüstü", "relating to study after a first university degree",
             [("She's doing a postgraduate course in teaching.", "Öğretmenlik alanında lisansüstü bir program okuyor."),
              ("Postgraduate students pay higher fees.", "Lisansüstü öğrenciler daha yüksek ücret öder.")],
             ["postgraduate degree"]),
        word("placement", "noun", "staj, uygulama", "a period of work in a company or school as part of a course",
             [("Students do two placements in schools.", "Öğrenciler okullarda iki staj yapıyor."),
              ("My placement starts in January.", "Stajım ocakta başlıyor.")],
             ["work placement"]),
        word("assessment", "noun", "değerlendirme", "the process of judging someone's ability or quality",
             [("The assessment day includes an interview and a test.", "Değerlendirme günü bir mülakat ve bir sınav içeriyor."),
              ("Teachers make regular assessments of each child.", "Öğretmenler her çocuğu düzenli olarak değerlendirir.")],
             ["assessment day"]),
        word("accept", "verb", "kabul etmek", "to agree to take someone or something",
             [("The university has accepted me.", "Üniversite beni kabul etti."),
              ("She accepted the job offer.", "İş teklifini kabul etti.")],
             ["accept an offer"]),
        word("afraid", "adjective", "korkmuş, endişeli", "feeling fear or worry about something",
             [("Are you afraid of failing?", "Başarısız olmaktan korkuyor musun?"),
              ("I'm afraid of spiders.", "Örümceklerden korkarım.")],
             ["afraid of something"],
             "“I'm afraid…” kibar bir kötü haber girişidir: I'm afraid we're closed."),
        word("go back and forth", "phrase", "bir o yana bir bu yana gitmek, kararsız kalmak", "to keep changing your mind about something",
             [("I've been going back and forth about the job.", "İş konusunda sürekli kararsız kalıyorum."),
              ("They went back and forth for weeks.", "Haftalarca karar veremediler.")],
             []),
        word("regret", "verb", "pişman olmak", "to feel sorry about something you did or didn't do",
             [("I regret not studying harder.", "Daha çok çalışmadığım için pişmanım."),
              ("You won't regret it.", "Pişman olmayacaksın.")],
             ["regret doing something"]),
        word("fail", "verb", "başarısız olmak", "to not succeed in doing something",
             [("He failed his driving test.", "Ehliyet sınavından kaldı."),
              ("Many new businesses fail in the first year.", "Yeni işletmelerin çoğu ilk yılda batar.")],
             ["fail an exam"]),
        word("user experience", "noun", "kullanıcı deneyimi", "how easy and pleasant a product or website is to use",
             [("She works in user experience design.", "Kullanıcı deneyimi tasarımında çalışıyor."),
              ("The new app has a better user experience.", "Yeni uygulamanın kullanıcı deneyimi daha iyi.")],
             ["UX"]),
        word("curious", "adjective", "meraklı", "wanting to know or learn about something",
             [("I've always been curious about design.", "Tasarıma hep merak duymuşumdur."),
              ("Children are naturally curious.", "Çocuklar doğal olarak meraklıdır.")],
             ["curious about"]),
        word("bookmark", "verb", "yer imlerine eklemek", "to save the address of a web page so you can find it again",
             [("I bookmarked the article to read later.", "Makaleyi sonra okumak için yer imlerine ekledim."),
              ("Bookmark this page.", "Bu sayfayı yer imlerine ekle.")],
             []),
        word("beginning", "noun", "başlangıç", "the first part or start of something",
             [("It's only the beginning.", "Bu daha başlangıç."),
              ("at the beginning of the year", "yılın başında")],
             ["at the beginning of"]),
    ],
    "questions": [
        listening_q("I've been learning Spanish for two years, but I've only been to Spain once.",
                    "How long has the speaker been learning Spanish?", ["Two years", "One year", "Since he went to Spain"]),
        listening_q("She's been working as a nurse since 2015, but now she wants to retrain as a doctor.",
                    "What does she want to do?", ["Retrain as a doctor", "Stop working", "Become a nurse"]),
        dictation_q("I've been thinking about changing my job for a long time."),
        vocab_q("He earns less now. He took a ___ to work fewer hours.", ["pay cut", "placement", "shock"]),
        vocab_q("If you don't try, you might ___ it later.", ["regret", "ignore", "volunteer"]),
        vocab_q("She was ___ to senior manager last month.", ["promoted", "accepted", "failed"]),
        vocab_q("I've been ___ about this job for weeks. I just can't decide.", ["going back and forth", "cutting back on", "bookmarking"]),
        vocab_q("We need to ___ spending. Money is tight.", ["cut back on", "go back and forth", "volunteer"]),
        vocab_q("He works for free at the animal shelter. He's been ___ there for years.", ["volunteering", "promoting", "regretting"]),
        grammar_q("I ___ here since I left university.", ["'ve been working", "'m working", "worked"]),
        grammar_q("They've known each other ___ they were children.", ["since", "for", "from"]),
        grammar_q("I've ___ this book three times.", ["read", "been reading", "reading"]),
        build_q("Soru kur: how long / you / learning English / been / have", "How long have you been learning English?"),
        build_q("for/since ile yaz: I started working here in 2020. (Present perfect continuous)",
                "I've been working here since 2020. | I have been working here since 2020."),
        speaking_q("Is there anything you've been thinking about changing in your life? How long have you been considering it?",
                   "Present perfect continuous ve for/since ile süren bir durumu anlatır."),
    ],
}

U3 = {
    "order": 3,
    "level": "B1",
    "title": "Unutulmaz bir yolculuk",
    "theme_tag": "travel-story",
    "story": """
In April, Can took his first real holiday in two years: a week in Lisbon with his old university friend Emre. By the time their plane landed, Emre had already planned every day. Can had planned nothing, which was exactly the point.

The trouble started at the airport. When they reached the [[baggage reclaim]], everyone else had [[collected|collect]] their bags. The belt had stopped, and Can's suitcase was nowhere to be seen. At the [[lost luggage]] desk, a tired woman explained that it had been put on a flight to Lima instead of Lisbon. “It's an easy mistake,” she said. “Only two letters are different.”

So Can spent his first evening in Lisbon buying a toothbrush, two T-shirts and a pair of shorts. Emre found the whole thing [[hilarious]].

The next day they took the famous yellow [[tram]] up the hill to the castle. It was so crowded that Can spent the whole [[ride]] with his face against a German tourist's backpack. At the top, though, the view over the red roofs and the river was [[breathtaking]], and Can began to relax.

On the third day, Emre had planned a day trip to Sintra, a town of [[palaces|palace]] in the hills. They had bought train tickets online the night before. But when they arrived at the station, they realised they had booked tickets for the wrong day. The next train with free seats left in three hours.

“I can't believe I did that,” said Emre, who had organised everything perfectly until then.

They sat in a small café near the station, annoyed at first. But the owner, an [[elderly]] man who had lived in London in the 1970s, heard them speaking English and came over to chat. He told them about the [[earthquake]] that had [[destroyed|destroy]] much of Lisbon in 1755, about his years as a waiter in Soho, and about a tiny [[restaurant]] in his old [[district]] that “no tourist has ever found”. He drew them a map on a [[napkin]].

They never made it to Sintra. Instead, they [[wandered|wander]] through narrow streets for the rest of the afternoon and found the restaurant just as it opened. There was no menu; the cook's wife simply brought whatever she had made that day — grilled [[sardines|sardine]], bread, salad and a [[jug]] of cold wine. It was the best meal of the trip.

Can's suitcase finally arrived on the last morning, an hour before they left for the airport. It had travelled further than he had, and it looked as if it had had a much more exciting holiday.

On the plane home, Emre looked at the [[itinerary]] he had printed before the trip. Almost nothing on it had happened. “Worst-planned holiday ever,” he said.

Can laughed. “Best holiday I've had in years.” It was true. He'd forgotten what it felt like to have nothing to do, nowhere to be, and no emails to check. Some things are [[worth]] getting lost for — even a [[suitcase]].
""",
    "grammar": [
        grammar(
            "Past perfect",
            "Geçmişteki bir olaydan daha önce olmuş başka bir olayı anlatır. had + 3. hâl ile yapılır.",
            "had + 3. hâl · By the time …, … had … · When we arrived, the train had left.",
            "When they reached the baggage reclaim, everyone else had collected their bags.",
            "By the time their plane landed, Emre had already planned every day.",
            practice=[
                ("When we got to the cinema, the film ___.", ["had started", "has started", "was start"]),
                ("She was tired because she ___ well.", ["hadn't slept", "didn't slept", "hasn't slept"]),
            ],
        ),
        grammar(
            "Anlatı zamanları",
            "Hikâyede ana olaylar past simple, arka plan past continuous, daha önce olanlar past perfect ile anlatılır.",
            "past simple (olaylar) · past continuous (arka plan) · past perfect (önceki olaylar)",
            "They sat in a café near the station.",
            "They realised they had booked tickets for the wrong day.",
            practice=[
                ("I ___ the email when the power went off.", ["was writing", "had written", "wrote"]),
                ("He couldn't pay because he ___ his wallet at home.", ["had left", "was leaving", "leaves"]),
            ],
        ),
        grammar(
            "by the time / as soon as / after + past perfect",
            "İki geçmiş olayın sırasını vurgulamak için bu bağlaçlar past perfect ile sık kullanılır.",
            "By the time X happened, Y had happened. · After she had …, she …",
            "By the time their plane landed, Emre had planned every day.",
            "After they had eaten, they walked down to the river.",
            practice=[
                ("By the time I arrived, everyone ___.", ["had left", "left", "has left"]),
                ("After he ___ the letter, he cried.", ["had read", "has read", "was reading"]),
            ],
        ),
    ],
    "words": [
        word("baggage reclaim", "noun", "bagaj teslim alanı", "the place at an airport where you collect your bags after a flight",
             [("Meet me at baggage reclaim.", "Benimle bagaj teslim alanında buluş."),
              ("We waited at baggage reclaim for an hour.", "Bagaj alanında bir saat bekledik.")],
             []),
        word("lost luggage", "noun", "kayıp bagaj", "bags that an airline has lost",
             [("Report it at the lost luggage desk.", "Kayıp bagaj masasına bildir."),
              ("Lost luggage is usually found within a few days.", "Kayıp bagajlar çoğunlukla birkaç gün içinde bulunur.")],
             ["lost luggage desk"]),
        word("hilarious", "adjective", "çok komik", "extremely funny",
             [("The film was hilarious.", "Film çok komikti."),
              ("He told a hilarious story.", "Çok komik bir hikâye anlattı.")],
             []),
        word("tram", "noun", "tramvay", "an electric vehicle for passengers that runs on rails in the street",
             [("Take the tram to the city centre.", "Şehir merkezine tramvayla git."),
              ("Lisbon's trams are famous.", "Lizbon'un tramvayları ünlüdür.")],
             ["by tram", "tram stop"]),
        word("ride", "noun", "yolculuk, sürüş", "a journey in a vehicle or on a horse or bicycle",
             [("It's a short bus ride to the beach.", "Plaja kısa bir otobüs yolculuğu."),
              ("Thanks for the ride!", "Bıraktığın için teşekkürler!")],
             ["a bus ride", "give someone a ride"]),
        word("breathtaking", "adjective", "nefes kesici", "extremely beautiful or surprising",
             [("The view from the top was breathtaking.", "Tepeden manzara nefes kesiciydi."),
              ("She has breathtaking talent.", "Nefes kesici bir yeteneği var.")],
             []),
        word("earthquake", "noun", "deprem", "a sudden shaking of the ground",
             [("The earthquake destroyed hundreds of buildings.", "Deprem yüzlerce binayı yıktı."),
              ("Turkey has many earthquakes.", "Türkiye'de çok deprem olur.")],
             ["a strong earthquake"]),
        word("destroy", "verb", "yıkmak, yok etmek", "to damage something so badly that it cannot be used",
             [("The fire destroyed the old library.", "Yangın eski kütüphaneyi yok etti."),
              ("Plastic is destroying the oceans.", "Plastik okyanusları yok ediyor.")],
             []),
        word("restaurant", "noun", "restoran, lokanta", "a place where you pay to sit and eat a meal",
             [("Let's try that new restaurant.", "Şu yeni restoranı deneyelim."),
              ("The restaurant was full.", "Restoran doluydu.")],
             ["book a restaurant"]),
        word("district", "noun", "semt, bölge", "an area of a town or country",
             [("Alfama is the oldest district of Lisbon.", "Alfama Lizbon'un en eski semti."),
              ("She lives in a quiet district.", "Sakin bir semtte oturuyor.")],
             ["business district"]),
        word("napkin", "noun", "peçete", "a piece of paper or cloth used at meals to clean your mouth and hands",
             [("He wrote his number on a napkin.", "Numarasını bir peçeteye yazdı."),
              ("Could we have some napkins, please?", "Biraz peçete alabilir miyiz?")],
             ["paper napkin"]),
        word("wander", "verb", "dolaşmak, aylak aylak gezmek", "to walk slowly with no particular aim",
             [("We wandered around the old town.", "Eski şehirde dolaştık."),
              ("Don't wander off!", "Uzaklaşma!")],
             ["wander around", "wander off"]),
        word("sardine", "noun", "sardalya", "a small sea fish, often eaten grilled or from a tin",
             [("Grilled sardines are popular in Portugal.", "Izgara sardalya Portekiz'de çok sevilir."),
              ("a tin of sardines", "bir kutu sardalya")],
             ["grilled sardines"]),
        word("jug", "noun", "sürahi", "a container with a handle for pouring liquids",
             [("Can we have a jug of water?", "Bir sürahi su alabilir miyiz?"),
              ("She filled the jug with milk.", "Sürahiyi sütle doldurdu.")],
             ["a jug of water"]),
        word("itinerary", "noun", "gezi planı", "a detailed plan of a journey",
             [("Our itinerary includes three cities.", "Gezi planımızda üç şehir var."),
              ("I've emailed you the itinerary.", "Gezi programını sana e-postayla gönderdim.")],
             []),
        word("collect", "verb", "almak, toplamak", "to go and get something from a place",
             [("You can collect your tickets at the station.", "Biletlerinizi istasyondan alabilirsiniz."),
              ("I'll collect you at six.", "Seni altıda alırım.")],
             ["collect your bags"]),
        word("suitcase", "noun", "valiz, bavul", "a large case for carrying clothes when you travel",
             [("My suitcase was too heavy.", "Valizim çok ağırdı."),
              ("Have you packed your suitcase?", "Valizini hazırladın mı?")],
             ["pack a suitcase"]),
        word("palace", "noun", "saray", "a very large, grand house for a king, queen or important person",
             [("Topkapı Palace is in Istanbul.", "Topkapı Sarayı İstanbul'da."),
              ("We visited three palaces in one day.", "Bir günde üç saray gezdik.")],
             []),
        word("elderly", "adjective", "yaşlı", "a polite word for old",
             [("An elderly man helped us.", "Yaşlı bir adam bize yardım etti."),
              ("She looks after her elderly parents.", "Yaşlı anne babasına bakıyor.")],
             [],
             "“Old” kelimesinden daha kibar bir kullanımdır."),
        word("worth", "adjective", "değer", "good or useful enough to do",
             [("The museum is worth visiting.", "Müze görülmeye değer."),
              ("It's not worth the money.", "Paraya değmez.")],
             ["worth doing something", "be worth it"],
             "Ardından fiil gelirse -ing alır: worth seeing."),
    ],
    "questions": [
        listening_q("When I got to the station, the last train had already left, so I took a taxi.",
                    "Why did the speaker take a taxi?", ["The last train had left", "The train was late", "It was raining"]),
        listening_q("We had never eaten sardines before we went to Lisbon. Now we love them.",
                    "When did they first eat sardines?", ["In Lisbon", "At home", "On the plane"]),
        dictation_q("By the time we arrived, the restaurant had closed."),
        vocab_q("Your bags come out at ___ after the flight.", ["baggage reclaim", "the itinerary", "the district"]),
        vocab_q("The comedian was ___. We couldn't stop laughing.", ["hilarious", "elderly", "breathtaking"]),
        vocab_q("A detailed plan for a trip is an ___.", ["itinerary", "earthquake", "ride"]),
        vocab_q("We didn't have a plan. We just ___ around the old town.", ["wandered", "destroyed", "bookmarked"]),
        vocab_q("The castle is definitely ___ seeing.", ["worth", "worthy", "value"]),
        vocab_q("The ___ destroyed many buildings in the city.", ["earthquake", "palace", "tram"]),
        grammar_q("When I woke up, my brother ___ to work.", ["had already gone", "already went", "has already gone"]),
        grammar_q("She ___ dinner when we called her.", ["was cooking", "had cooked", "cooks"]),
        grammar_q("By the time the police arrived, the thief ___.", ["had escaped", "escaped", "has escaped"]),
        build_q("Past perfect ile birleştir: The film started. Then we arrived. (When we arrived, …)",
                "When we arrived, the film had started. | When we arrived, the film had already started. | The film had started when we arrived. | The film had already started when we arrived."),
        build_q("Olumsuz yap: I had seen the sea before.", "I hadn't seen the sea before. | I had not seen the sea before."),
        speaking_q("Tell the story of a trip where something went wrong. What had happened before, and how did it end?",
                   "Anlatı zamanlarını (past simple, continuous, perfect) doğru sırayla kullanır."),
    ],
}

U4 = {
    "order": 4,
    "level": "B1",
    "title": "Şehrimizi biz planlasaydık",
    "theme_tag": "city-planning",
    "story": """
One evening in May, a [[leaflet]] came through Can's door. The city [[council]] was holding a public [[consultation]] about the future of Harbour Street, the busy road at the end of his own street. There would be a meeting at the library on Thursday, and [[residents|resident]] were invited to share their ideas.

Can had never been to anything like that. But he'd been working from home for a year now, and he'd started to notice his [[surroundings]] more: the [[traffic jams|traffic jam]] every morning, the narrow pavements, the empty shop that had been closed since the pandemic. So on Thursday he went.

About forty people sat on plastic chairs between the bookshelves. A young [[planner]] from the council, Ms Achebe, showed slides of the street as it looked now and asked a simple question: “If you could change one thing about Harbour Street, what would it be?”

A retired bus driver spoke first. “If there were more buses in the evening, fewer people would drive. At the moment the last bus leaves at ten.”

A mother with a [[pram]] said, “If the pavements were wider, I wouldn't have to walk in the road with my baby.”

A café owner was worried. “If you closed the street to cars, my customers couldn't park, and I'd lose half my business.”

“Not necessarily,” said a young man in a cycling jacket. “In other cities, when streets became [[pedestrian]] zones, local shops actually made more money. People who walk or cycle stop more often.”

The discussion became quite [[heated]]. Then Ms Achebe turned to Can, who hadn't said anything. “What about you?”

He [[hesitated|hesitate]]. “I work from home, so I'm here all day. What I'd really like is somewhere to sit outside that isn't a café. If there were a few [[benches|bench]] and some trees, people would actually stay in the street instead of just passing through. And if that empty shop were turned into a [[community]] space — a place for clubs, or for people like me to work — it would bring life back.”

To his surprise, several people nodded. The café owner even said, “That's not a bad idea. People sitting outside are good for business.”

After the meeting, Ms Achebe [[thanked|thank]] him. “We hear a lot about cars and parking,” she said. “We don't hear much about the [[atmosphere]] of a street. That's important.”

Six months later, the council published its plan. The street would stay open to cars but with a lower [[speed limit]]. The pavements would be widened on one side, and there would be ten new trees, three benches and more frequent evening buses. The empty shop was being [[renovated|renovate]] as a small community centre, with a [[shared]] workspace upstairs.

It wasn't a [[revolution]]. Some people complained that it went too far, others that it didn't go far enough. But when Can walked past the [[construction]] site in winter, he felt something he hadn't felt in a long time about the place he lived: that it was partly his. If someone had told him a year earlier that he'd spend a Thursday evening at a council meeting, he would have laughed. Now he was already planning to go to the next one.
""",
    "grammar": [
        grammar(
            "Second conditional",
            "Şu an ya da gelecekte gerçek dışı ya da pek olası olmayan durumları anlatır. if + past simple, would + yalın fiil.",
            "If + past simple, … would / could + fiil",
            "If there were more buses, fewer people would drive.",
            "If the pavements were wider, I wouldn't have to walk in the road.",
            practice=[
                ("If I ___ rich, I would buy a house by the sea.", ["were", "am", "would be"]),
                ("If they closed the road, the shops ___ lose customers.", ["would", "will", "are"]),
            ],
        ),
        grammar(
            "First mi, second mı?",
            "Gerçekten olası bir durum için first conditional (if + present, will), hayalî ya da pek olası olmayan bir durum için second conditional (if + past, would) kullanılır.",
            "If it rains, we'll … (olası) · If I won the lottery, I'd … (hayal)",
            "If you closed the street, I'd lose half my business.",
            "If we finish early, we'll go to the meeting.",
            practice=[
                ("If I ___ the lottery, I'd travel the world.", ["won", "win", "will win"]),
                ("If it ___ tomorrow, we'll stay inside.", ["rains", "rained", "would rain"]),
            ],
        ),
        grammar(
            "If I were you … ile tavsiye",
            "Tavsiye vermek için If I were you, I'd … kalıbı kullanılır. Resmî dilde tüm kişilerle were tercih edilir.",
            "If I were you, I'd + fiil",
            "If I were you, I'd go to the meeting.",
            "If I were you, I wouldn't park there.",
            practice=[
                ("If I ___ you, I'd talk to the council.", ["were", "am", "would be"]),
                ("If I were you, I ___ sign that contract.", ["wouldn't", "won't", "don't"]),
            ],
        ),
    ],
    "words": [
        word("council", "noun", "belediye, meclis", "the group of people elected to govern a town or city",
             [("The council wants to build a new library.", "Belediye yeni bir kütüphane yapmak istiyor."),
              ("She works for the city council.", "Belediyede çalışıyor.")],
             ["city council", "local council"]),
        word("consultation", "noun", "danışma, kamuoyu görüşü", "a process of asking people for their opinions before deciding",
             [("There will be a public consultation on the plans.", "Planlar için kamuoyu görüşü alınacak."),
              ("The decision was made without consultation.", "Karar danışılmadan verildi.")],
             ["public consultation"]),
        word("surroundings", "noun", "çevre", "the place and things around you",
             [("I got used to my new surroundings.", "Yeni çevreme alıştım."),
              ("The hotel has beautiful surroundings.", "Otelin çevresi çok güzel.")],
             [],
             "Her zaman çoğul kullanılır."),
        word("traffic jam", "noun", "trafik sıkışıklığı", "a long line of vehicles that cannot move or move slowly",
             [("We were stuck in a traffic jam for an hour.", "Bir saat trafikte sıkıştık."),
              ("There are traffic jams every morning.", "Her sabah trafik sıkışıklığı oluyor.")],
             ["be stuck in a traffic jam"]),
        word("planner", "noun", "planlamacı, şehir plancısı", "a person whose job is to plan the development of towns",
             [("Planners want to reduce traffic.", "Plancılar trafiği azaltmak istiyor."),
              ("She's a town planner.", "Şehir plancısı.")],
             ["town planner"]),
        word("pram", "noun", "bebek arabası", "a small vehicle for pushing a baby around in",
             [("She pushed the pram along the pavement.", "Bebek arabasını kaldırım boyunca itti."),
              ("There isn't room for a pram on the bus.", "Otobüste bebek arabası için yer yok.")],
             [],
             "Amerikan İngilizcesinde “stroller” denir."),
        word("pedestrian", "adjective", "yaya", "for people who are walking, not vehicles",
             [("The old town is a pedestrian zone.", "Eski şehir yaya bölgesidir."),
              ("Use the pedestrian crossing.", "Yaya geçidini kullan.")],
             ["pedestrian zone", "pedestrian crossing"],
             "İsim olarak “yaya” anlamına da gelir."),
        word("heated", "adjective", "hararetli", "full of strong feeling and anger",
             [("There was a heated discussion.", "Hararetli bir tartışma yaşandı."),
              ("The debate became heated.", "Tartışma kızıştı.")],
             ["heated argument", "heated debate"]),
        word("community", "noun", "topluluk", "the people who live in an area, or a group with shared interests",
             [("The library is the heart of the community.", "Kütüphane topluluğun kalbidir."),
              ("They're raising money for a community centre.", "Bir toplum merkezi için para topluyorlar.")],
             ["community centre", "local community"]),
        word("thank", "verb", "teşekkür etmek", "to tell someone you are grateful",
             [("She thanked him for his idea.", "Fikri için ona teşekkür etti."),
              ("I can't thank you enough.", "Sana ne kadar teşekkür etsem az.")],
             ["thank someone for something"]),
        word("atmosphere", "noun", "atmosfer, hava", "the feeling or mood in a place",
             [("The café has a relaxed atmosphere.", "Kafenin rahat bir havası var."),
              ("There was a great atmosphere at the concert.", "Konserde harika bir atmosfer vardı.")],
             ["a friendly atmosphere"]),
        word("speed limit", "noun", "hız sınırı", "the fastest speed that you are allowed to drive on a road",
             [("The speed limit here is 20 miles per hour.", "Burada hız sınırı saatte 20 mil."),
              ("He was driving above the speed limit.", "Hız sınırının üstünde sürüyordu.")],
             ["break the speed limit"]),
        word("renovate", "verb", "yenilemek, restore etmek", "to repair and improve an old building",
             [("They renovated the old factory.", "Eski fabrikayı yenilediler."),
              ("The house is being renovated.", "Ev yenileniyor.")],
             []),
        word("shared", "adjective", "ortak, paylaşımlı", "used by more than one person",
             [("We have a shared kitchen.", "Ortak bir mutfağımız var."),
              ("It's a shared office space.", "Paylaşımlı bir ofis alanı.")],
             ["shared space"]),
        word("revolution", "noun", "devrim", "a very big change in the way something is done",
             [("The internet caused a revolution in shopping.", "İnternet alışverişte bir devrim yarattı."),
              ("It's not a revolution, but it's a start.", "Devrim değil ama bir başlangıç.")],
             []),
        word("construction", "noun", "inşaat", "the work of building houses, roads, etc.",
             [("The road is closed for construction.", "Yol inşaat nedeniyle kapalı."),
              ("There's a construction site next to my office.", "Ofisimin yanında bir şantiye var.")],
             ["construction site", "under construction"]),
        word("resident", "noun", "sakin, oturan", "a person who lives in a particular place",
             [("Residents complained about the noise.", "Sakinler gürültüden şikâyet etti."),
              ("Parking is for residents only.", "Otopark yalnızca site sakinleri için.")],
             ["local residents"]),
        word("leaflet", "noun", "broşür, el ilanı", "a printed sheet of paper with information",
             [("A leaflet came through the door.", "Kapıdan bir broşür atıldı."),
              ("They handed out leaflets in the street.", "Sokakta el ilanı dağıttılar.")],
             ["hand out leaflets"]),
        word("hesitate", "verb", "tereddüt etmek", "to pause before you do or say something because you are not sure",
             [("He hesitated before answering.", "Cevap vermeden önce tereddüt etti."),
              ("Don't hesitate to call me.", "Beni aramaktan çekinme.")],
             ["don't hesitate to"]),
        word("bench", "noun", "bank", "a long seat for two or more people, often outside",
             [("We sat on a bench in the park.", "Parkta bir bankta oturduk."),
              ("There are no benches in this street.", "Bu sokakta hiç bank yok.")],
             ["park bench"]),
    ],
    "questions": [
        listening_q("If the council built a new bridge, it would take only ten minutes to get to the city centre.",
                    "How long would the journey take with a new bridge?", ["Ten minutes", "Thirty minutes", "An hour"]),
        listening_q("If I were you, I'd go to the meeting. They want to hear from local residents.",
                    "What is the speaker's advice?", ["Go to the meeting", "Write to the council", "Move house"]),
        dictation_q("If there were more trees, the street would be much nicer."),
        vocab_q("The people who live in a town are its ___.", ["residents", "planners", "councils"]),
        vocab_q("You can't drive faster than the ___.", ["speed limit", "traffic jam", "construction"]),
        vocab_q("The discussion became ___ and people started shouting.", ["heated", "shared", "pedestrian"]),
        vocab_q("The old cinema is being ___ and will open again next year.", ["renovated", "hesitated", "thanked"]),
        vocab_q("Cars are not allowed in the ___ zone.", ["pedestrian", "heated", "shared"]),
        vocab_q("There was a lovely ___ at the street party.", ["atmosphere", "leaflet", "pram"]),
        grammar_q("If I ___ more time, I'd learn the piano.", ["had", "have", "would have"]),
        grammar_q("What ___ you do if you lost your job?", ["would", "will", "did"]),
        grammar_q("If I were you, I ___ buy that car.", ["wouldn't", "won't", "didn't"]),
        build_q("Second conditional ile yaz: I don't have a car, so I can't drive to work. (If I had …)",
                "If I had a car, I could drive to work. | If I had a car, I would drive to work. | I could drive to work if I had a car. | I would drive to work if I had a car."),
        build_q("Tavsiye ver: (talk to your manager) If I were you, …",
                "If I were you, I'd talk to your manager. | If I were you, I would talk to your manager."),
        speaking_q("If you could change three things about the town or city where you live, what would you change and why?",
                   "Second conditional ile hayalî değişiklikleri ve sonuçlarını açıklar."),
    ],
}

U5 = {
    "order": 5,
    "level": "B1",
    "title": "Haberlerin arkasında",
    "theme_tag": "news-and-media",
    "story": """
A week after the plans for Harbour Street were published, Can's phone buzzed with a news [[alert]]: “Council to [[ban]] cars from city centre street — local businesses furious.” It had been shared over two thousand times.

Can [[frowned|frown]]. That wasn't what the plan said at all.

He clicked on the link. The article had been published by a website he'd never heard of. It was full of photos of empty shops, and a quote from an [[anonymous]] [[source]] [[claimed|claim]] that “dozens of businesses will be forced to close”. There was no mention of the benches, the trees or the community centre. The word “ban” appeared seven times.

In the comments, people were [[outraged|outrage]]. “Typical council,” wrote one. “They never listen to residents.” Can had sat in that library and listened to residents for two hours.

The next morning he called his cousin Selin, a [[journalist]] at a regional newspaper in Manchester. He read her the [[headline]].

“Classic [[clickbait]],” she said. “A headline like that is designed to make you angry, because angry people click and share. Was the plan actually [[misreported|misreport]], or just [[exaggerated|exaggerate]]?”

“Both, I think. The street isn't being closed. The speed limit is being reduced.”

“Then check three things,” Selin said. “First, who wrote it? Is there a name, and is the website [[reliable]]? Second, where does the information come from? Are the sources named? Third, can you find the original — the council's own document?”

Can found the plan on the council website in two minutes. It was forty pages long, but the summary on page one was clear. Nothing was being banned.

“So what should I do?” he asked. “Write a long comment?”

Selin laughed. “Nobody reads long comments. Share the original document with a short, calm explanation. And don't [[attack]] anyone. People don't change their minds when they're being [[insulted|insult]].”

That evening, Can posted a link to the council's plan in the local residents' group with a few lines: “I was at the consultation. The street is NOT being closed to cars. The speed limit is being lowered and the pavements are being widened. Here's the full plan.”

Most people ignored it. A few argued with him. But the café owner from the meeting replied, “He's right. I was there too.” And the next day, the local newspaper published a short [[correction]] to a story that had repeated the claim.

Later, Selin sent him a message: “Welcome to the world of [[fact-checking]]. Most of it is boring, and you'll never get as many likes as the people who [[make things up|make up]]. But it matters.”

Can thought about how often he had shared headlines without reading the article. He didn't feel [[superior]] to the people in the comments. He felt a bit [[guilty]]. From then on, he made himself a simple rule: if a headline made him very angry, he waited ten minutes and read the whole thing before sharing it. Usually, by then, he didn't want to share it at all.
""",
    "grammar": [
        grammar(
            "Passive: present ve past simple",
            "Eylemi kimin yaptığı önemli değilse ya da bilinmiyorsa edilgen yapı kullanılır. be + 3. hâl.",
            "is/are + 3. hâl · was/were + 3. hâl · by + yapan (gerekirse)",
            "The article was published by a website he'd never heard of.",
            "It had been shared over two thousand times.",
            practice=[
                ("The newspaper ___ every morning.", ["is printed", "prints", "is print"]),
                ("The story ___ by a local journalist.", ["was written", "wrote", "is writing"]),
            ],
        ),
        grammar(
            "Passive: continuous ve perfect",
            "Süren ya da tamamlanmış edilgen eylemler için be being + 3. hâl ve have been + 3. hâl kullanılır.",
            "is being + 3. hâl · has been + 3. hâl",
            "The speed limit is being reduced.",
            "The plan has been published on the council website.",
            practice=[
                ("The road ___ repaired at the moment.", ["is being", "is been", "has being"]),
                ("Two thousand copies ___ sold so far.", ["have been", "have being", "are been"]),
            ],
        ),
        grammar(
            "Haber dili: is said to / it is reported that",
            "Haberlerde kaynağı belirtmeden bilgi aktarmak için edilgen bildirme kalıpları kullanılır.",
            "It is said/reported that … · He is said to be …",
            "It is reported that several shops will close.",
            "The mayor is said to be unhappy with the plan.",
            practice=[
                ("It ___ that the minister will resign.", ["is reported", "reports", "is reporting"]),
                ("The actor is said ___ in London.", ["to live", "living", "that he lives"]),
            ],
        ),
    ],
    "words": [
        word("alert", "noun", "uyarı, bildirim", "a warning or message about something important",
             [("I got a news alert on my phone.", "Telefonuma bir haber uyarısı geldi."),
              ("The weather service issued a flood alert.", "Meteoroloji sel uyarısı yayımladı.")],
             ["news alert"]),
        word("source", "noun", "kaynak", "a person, book or document that gives information",
             [("The journalist didn't name her sources.", "Gazeteci kaynaklarını açıklamadı."),
              ("Always check your sources.", "Kaynaklarını her zaman kontrol et.")],
             ["a reliable source", "anonymous source"]),
        word("outrage", "verb", "öfkelendirmek", "to make someone very angry and shocked",
             [("People were outraged by the decision.", "İnsanlar karar karşısında öfkelendi."),
              ("The news outraged local residents.", "Haber yerel halkı öfkelendirdi.")],
             [],
             "Çoğunlukla edilgen kullanılır: be outraged."),
        word("journalist", "noun", "gazeteci", "a person who writes news stories for newspapers, websites, TV, etc.",
             [("She's a journalist for the BBC.", "BBC'de gazeteci."),
              ("Journalists must check their facts.", "Gazeteciler bilgilerini doğrulamalıdır.")],
             []),
        word("headline", "noun", "manşet, başlık", "the title of a newspaper article in large letters",
             [("The headline was misleading.", "Başlık yanıltıcıydı."),
              ("The story made headlines around the world.", "Haber dünya çapında manşet oldu.")],
             ["make headlines"]),
        word("clickbait", "noun", "tık tuzağı", "online content designed to make people click, often with a misleading title",
             [("That headline is pure clickbait.", "O başlık tamamen tık tuzağı."),
              ("I don't click on clickbait.", "Tık tuzaklarına tıklamam.")],
             []),
        word("misreport", "verb", "yanlış aktarmak", "to give a false or inaccurate account of something in the news",
             [("Her words were misreported.", "Sözleri yanlış aktarıldı."),
              ("The numbers were misreported in the press.", "Rakamlar basında yanlış verildi.")],
             []),
        word("exaggerate", "verb", "abartmak", "to make something seem bigger or worse than it really is",
             [("The article exaggerated the problem.", "Makale sorunu abarttı."),
              ("Don't exaggerate!", "Abartma!")],
             []),
        word("reliable", "adjective", "güvenilir", "that you can trust",
             [("Is this website reliable?", "Bu site güvenilir mi?"),
              ("He's a reliable worker.", "Güvenilir bir çalışan.")],
             ["reliable information", "a reliable source"]),
        word("attack", "verb", "saldırmak", "to criticise someone strongly, or to use violence against them",
             [("Don't attack people — discuss the ideas.", "İnsanlara saldırma, fikirleri tartış."),
              ("The minister was attacked in the press.", "Bakan basında eleştiri yağmuruna tutuldu.")],
             []),
        word("correction", "noun", "düzeltme", "a statement that corrects a mistake in an earlier article",
             [("The newspaper published a correction.", "Gazete bir düzeltme yayımladı."),
              ("Please make these corrections.", "Lütfen bu düzeltmeleri yap.")],
             ["publish a correction"]),
        word("fact-checking", "noun", "doğruluk kontrolü", "checking that the facts in a report are correct",
             [("Fact-checking takes time.", "Doğruluk kontrolü zaman alır."),
              ("She works for a fact-checking website.", "Bir doğruluk kontrolü sitesinde çalışıyor.")],
             []),
        word("superior", "adjective", "üstün, kendini üstün gören", "thinking you are better than other people",
             [("He felt superior to everyone else.", "Kendini herkesten üstün görüyordu."),
              ("Don't be so superior.", "Bu kadar tepeden bakma.")],
             ["feel superior"]),
        word("guilty", "adjective", "suçlu (hisseden)", "feeling bad because you have done something wrong",
             [("I feel guilty about not calling my mum.", "Annemi aramadığım için suçlu hissediyorum."),
              ("He had a guilty look on his face.", "Yüzünde suçlu bir ifade vardı.")],
             ["feel guilty about"]),
        word("anonymous", "adjective", "isimsiz, anonim", "with a name that is not known or not given",
             [("The letter was anonymous.", "Mektup isimsizdi."),
              ("An anonymous source gave the information.", "Bilgiyi isimsiz bir kaynak verdi.")],
             []),
        word("claim", "verb", "iddia etmek", "to say that something is true without proof",
             [("He claims he saw a ghost.", "Hayalet gördüğünü iddia ediyor."),
              ("The article claimed that shops would close.", "Makale dükkânların kapanacağını iddia etti.")],
             []),
        word("ban", "verb", "yasaklamak", "to say officially that something is not allowed",
             [("Smoking is banned in restaurants.", "Restoranlarda sigara yasak."),
              ("They want to ban cars from the centre.", "Arabaları merkezden yasaklamak istiyorlar.")],
             []),
        word("frown", "verb", "kaşlarını çatmak", "to move your eyebrows together because you are confused or annoyed",
             [("She frowned at the message.", "Mesaja kaşlarını çatarak baktı."),
              ("Why are you frowning?", "Neden kaşlarını çatıyorsun?")],
             []),
        word("insult", "verb", "hakaret etmek", "to say or do something rude to someone",
             [("He insulted me in front of everyone.", "Herkesin önünde bana hakaret etti."),
              ("I didn't mean to insult you.", "Seni kırmak istemedim.")],
             []),
        word("make up", "phrasal verb", "uydurmak", "to invent a story or excuse that is not true",
             [("He made up a story about his dog.", "Köpeği hakkında bir hikâye uydurdu."),
              ("Some websites make up news.", "Bazı siteler haber uyduruyor.")],
             ["make up a story"]),
    ],
    "questions": [
        listening_q("The new bridge was opened by the mayor yesterday. It was built in just eighteen months.",
                    "Who opened the bridge?", ["The mayor", "The builders", "The journalist"]),
        listening_q("Before you share a story, check who wrote it and whether the sources are named.",
                    "What does the speaker advise?", ["Check the author and sources", "Share it quickly", "Read only the headline"]),
        dictation_q("The article was written by a local journalist."),
        vocab_q("A person who writes news stories is a ___.", ["journalist", "source", "headline"]),
        vocab_q("The title of a newspaper article is the ___.", ["headline", "correction", "alert"]),
        vocab_q("The story isn't true. The writer ___ it ___.", ["made / up", "cut / back", "gave / up"]),
        vocab_q("This website often publishes false stories. It isn't ___.", ["reliable", "guilty", "anonymous"]),
        vocab_q("He said he walked 50 km, but he's ___. It was only 15.", ["exaggerating", "insulting", "frowning"]),
        vocab_q("I forgot her birthday and now I feel ___.", ["guilty", "superior", "reliable"]),
        grammar_q("The bridge ___ in 1890.", ["was built", "built", "has built"]),
        grammar_q("The museum ___ at the moment, so it's closed.", ["is being renovated", "is renovating", "renovates"]),
        grammar_q("Over a million copies of the book ___ sold.", ["have been", "have", "are being"]),
        build_q("Edilgen yap: Someone stole my bike yesterday.", "My bike was stolen yesterday."),
        build_q("Edilgen yap: They are repairing the road.", "The road is being repaired."),
        speaking_q("How do you decide whether a news story is true? Talk about a time you saw false or exaggerated news.",
                   "Edilgen yapıları ve haber dilini kullanarak bilgi doğrulamayı anlatır."),
    ],
}

U6 = {
    "order": 6,
    "level": "B1",
    "title": "Üst kattaki komşu",
    "theme_tag": "neighbours",
    "story": """
For two years, the flat above Can's had belonged to a quiet elderly couple. In September they moved to be near their grandchildren, and a young man called Jamie moved in. Within a week, Can knew a lot about Jamie: that he played the [[drums]], that he had a lot of friends, and that his friends didn't go home until three in the morning.

At first Can tried to be patient. He bought [[earplugs]]. He told himself it was just a [[housewarming]] phase. But after the fourth late night in two weeks, he was exhausted and [[irritable]], and he [[snapped at|snap at]] Priya on a video call for no reason.

“You need to talk to him,” she said. “Calmly. Before it gets worse.”

So on Saturday afternoon Can knocked on Jamie's door. Jamie opened it, looking half asleep. Can had prepared what he was going to say.

Later that evening, he told his friend Emre about it on the phone.

“So what did you say?”

“I said I didn't want to cause any trouble, but that the noise had been keeping me awake. I explained that I worked from home and started at eight, and I asked him if he could [[keep it down]] after eleven on weeknights.”

“And how did he [[react]]?”

“That was the funny thing. He was really [[apologetic]]. He said he had no idea the floors were so thin. He told me he'd only moved from a house in the countryside, where his nearest neighbour was half a mile away. He said he would put a [[rug]] down and move the drums into the back room.”

“That sounds [[promising]].”

“It was. He even asked whether I wanted to come to his next party.”

For a week everything was quiet. Then, on Friday night, at 1 a.m., the music started again.

The next morning Can found a note under his door. Jamie had written that he was really sorry, that it had been his birthday, and that he had told his friends to leave at midnight but they hadn't listened. He promised it wouldn't happen again. He had also left a small box of chocolates.

Can didn't know whether to be annoyed or [[touched]]. In the end, he wrote a short reply: he thanked Jamie for the chocolates, wished him a happy birthday, and suggested that next time he could [[warn]] the neighbours in advance.

Since then, the two of them have reached a kind of [[agreement]]. Jamie sends a text before a party, and Can goes to Emre's on those nights. The drums are only played in the afternoon. Once, when Can's [[boiler]] broke in January, Jamie [[lent|lend]] him a heater and [[insisted|insist]] he keep it for the whole week.

“So you're friends now?” Emre asked a few months later.

“I wouldn't go that far,” said Can. “But we're good neighbours. And to be honest, that's [[rarer|rare]] than friends.”

He'd learned something, too. If he had sent an angry note in the first week, as he'd [[been tempted to|be tempted to]], things might have gone very differently. Most problems between neighbours, he decided, are really problems of [[communication]]. People usually don't know they're the problem — until someone tells them [[politely]].
""",
    "grammar": [
        grammar(
            "Reported speech: zaman kayması",
            "Birinin söylediğini aktarırken fiil genellikle bir adım geçmişe kayar. Zamir ve zaman ifadeleri de değişir.",
            "am/is → was · will → would · can → could · present perfect → past perfect",
            "He said he had no idea the floors were so thin.",
            "He said he would put a rug down.",
            practice=[
                ("“I'm tired.” → She said she ___ tired.", ["was", "is", "has been"]),
                ("“I'll call you.” → He said he ___ call me.", ["would", "will", "can"]),
            ],
        ),
        grammar(
            "Soruları aktarmak: if / whether ve soru kelimeleri",
            "Aktarılan sorularda soru düzeni kaybolur, cümle düz sırayla yazılır. Evet/hayır soruları için if ya da whether kullanılır.",
            "He asked if / whether … · She asked where I lived.",
            "I asked him if he could keep it down after eleven.",
            "He asked whether I wanted to come to his next party.",
            practice=[
                ("“Do you live here?” → She asked me ___ there.", ["if I lived", "do I live", "if did I live"]),
                ("“Where is the station?” → He asked where the station ___.", ["was", "is it", "was it"]),
            ],
        ),
        grammar(
            "say / tell / ask ve rica-emir aktarımı",
            "say'den sonra kişi gelmez (say to sb), tell'den sonra kişi gelir. Rica ve emirler ask/tell + kişi + (not) to + fiil ile aktarılır.",
            "He said (that) … · He told me (that) … · She asked me to … · He told them not to …",
            "He told me he'd moved from a house in the countryside.",
            "He had told his friends to leave at midnight.",
            practice=[
                ("She ___ me that she was busy.", ["told", "said", "asked"]),
                ("“Don't be late.” → He told us ___ late.", ["not to be", "don't be", "to not being"]),
            ],
        ),
    ],
    "words": [
        word("earplugs", "noun", "kulak tıkacı", "small pieces of soft material you put in your ears to block noise",
             [("I can't sleep without earplugs.", "Kulak tıkacı olmadan uyuyamıyorum."),
              ("Take earplugs on the plane.", "Uçağa kulak tıkacı al.")],
             ["a pair of earplugs"]),
        word("housewarming", "noun", "ev hayırlaması partisi", "a party for friends when you move into a new home",
             [("We're having a housewarming on Saturday.", "Cumartesi ev hayırlaması partisi veriyoruz."),
              ("They gave us a plant as a housewarming present.", "Ev hayırlaması hediyesi olarak bize bir bitki verdiler.")],
             ["housewarming party"]),
        word("irritable", "adjective", "sinirli, huysuz", "becoming annoyed very easily",
             [("I get irritable when I'm tired.", "Yorgunken huysuzlaşırım."),
              ("He's been irritable all week.", "Bütün hafta sinirliydi.")],
             []),
        word("apologetic", "adjective", "özür diler bir tavırla", "showing that you are sorry about something",
             [("She was very apologetic about the mistake.", "Hata için çok özür diledi."),
              ("He gave me an apologetic smile.", "Bana özür dilercesine gülümsedi.")],
             []),
        word("rug", "noun", "kilim, küçük halı", "a piece of thick material that covers part of a floor",
             [("Put a rug down to reduce the noise.", "Gürültüyü azaltmak için yere bir halı ser."),
              ("The cat is sleeping on the rug.", "Kedi halının üstünde uyuyor.")],
             []),
        word("promising", "adjective", "umut verici", "showing signs that it will be good or successful",
             [("That sounds promising.", "Kulağa umut verici geliyor."),
              ("She's a promising young writer.", "Gelecek vaat eden genç bir yazar.")],
             []),
        word("touched", "adjective", "duygulanmış", "feeling grateful and emotional because of someone's kindness",
             [("I was touched by his letter.", "Mektubundan çok duygulandım."),
              ("She was touched that they remembered.", "Hatırlamalarına duygulandı.")],
             []),
        word("warn", "verb", "uyarmak", "to tell someone about a possible problem or danger",
             [("Please warn us before the party.", "Lütfen partiden önce bizi uyar."),
              ("I warned you it would rain!", "Yağmur yağacak diye seni uyarmıştım!")],
             ["warn someone about something"]),
        word("agreement", "noun", "anlaşma, uzlaşma", "an arrangement that two or more people accept",
             [("We reached an agreement.", "Bir anlaşmaya vardık."),
              ("They signed an agreement.", "Bir anlaşma imzaladılar.")],
             ["reach an agreement"]),
        word("boiler", "noun", "kombi, kazan", "a machine that heats water for a house",
             [("Our boiler broke in the middle of winter.", "Kombimiz kışın ortasında bozuldu."),
              ("The boiler needs a service.", "Kombinin bakımı gerekiyor.")],
             []),
        word("insist", "verb", "ısrar etmek", "to say firmly that something must happen",
             [("He insisted on paying.", "Ödemekte ısrar etti."),
              ("She insisted that I keep it.", "Onu bende tutmam için ısrar etti.")],
             ["insist on doing something"]),
        word("rare", "adjective", "nadir", "not common; not happening often",
             [("Good neighbours are rarer than you think.", "İyi komşular sandığından daha nadir."),
              ("It's a rare bird.", "Nadir bir kuş.")],
             []),
        word("be tempted to", "phrase", "… yapmaya hevesli olmak, yapası gelmek", "to want to do something, especially something you should not do",
             [("I was tempted to send an angry email.", "Öfkeli bir e-posta göndermek istedim."),
              ("Don't be tempted to skip breakfast.", "Kahvaltıyı atlamaya kalkma.")],
             []),
        word("communication", "noun", "iletişim", "the act of sharing information with other people",
             [("Good communication is important in a team.", "Ekipte iyi iletişim önemlidir."),
              ("There was a lack of communication.", "İletişim eksikliği vardı.")],
             ["communication skills"]),
        word("politely", "adverb", "kibarca", "in a way that shows good manners",
             [("Ask politely.", "Kibarca sor."),
              ("She politely refused.", "Kibarca reddetti.")],
             []),
        word("drums", "noun", "davul, bateri", "a musical instrument that you hit with sticks",
             [("He plays the drums in a band.", "Bir grupta bateri çalıyor."),
              ("The drums were very loud.", "Davullar çok gürültülüydü.")],
             ["play the drums"]),
        word("snap at", "phrasal verb", "terslemek", "to speak to someone suddenly in an angry way",
             [("Sorry, I didn't mean to snap at you.", "Pardon, seni terslemek istemedim."),
              ("She snapped at the children.", "Çocukları tersledi.")],
             []),
        word("keep it down", "phrase", "sesini kısmak, gürültü yapmamak", "to be quieter",
             [("Could you keep it down, please?", "Biraz sessiz olabilir misiniz lütfen?"),
              ("Keep it down — the baby's asleep.", "Sessiz ol, bebek uyuyor.")],
             []),
        word("react", "verb", "tepki vermek", "to behave in a particular way because of something that happens",
             [("How did he react to the news?", "Habere nasıl tepki verdi?"),
              ("She reacted calmly.", "Sakin tepki verdi.")],
             ["react to something"]),
        word("lend", "verb", "ödünç vermek", "to give something to someone for a short time",
             [("Can you lend me a pen?", "Bana bir kalem ödünç verebilir misin?"),
              ("He lent me his heater.", "Isıtıcısını bana ödünç verdi.")],
             ["lend someone something"],
             "Ödünç almak “borrow”dur. Geçmiş zaman: lent."),
    ],
    "questions": [
        listening_q("My neighbour said she would turn the music down after ten, but she didn't.",
                    "What did the neighbour promise?", ["To turn the music down after ten", "To move house", "To stop having parties"]),
        listening_q("He asked me if I could feed his cat while he was away.",
                    "What did the neighbour ask?", ["To feed his cat", "To water his plants", "To lend him money"]),
        dictation_q("She told me that the noise had kept her awake."),
        vocab_q("I couldn't sleep, so I bought some ___.", ["earplugs", "rugs", "drums"]),
        vocab_q("He said sorry many times. He was very ___.", ["apologetic", "irritable", "rare"]),
        vocab_q("Could you ___ me your umbrella? I'll bring it back tomorrow.", ["lend", "borrow", "warn"]),
        vocab_q("I was very ___ when they remembered my birthday.", ["touched", "promising", "tempted"]),
        vocab_q("We finally reached an ___ about the noise.", ["agreement", "communication", "boiler"]),
        vocab_q("I'm sorry I ___ you. I was just tired.", ["snapped at", "kept it down", "insisted"]),
        grammar_q("“I live in Bristol.” → He said he ___ in Bristol.", ["lived", "lives", "has lived"]),
        grammar_q("She asked me ___ I wanted tea or coffee.", ["whether", "that", "what"]),
        grammar_q("He ___ me that the party was cancelled.", ["told", "said", "asked"]),
        build_q("Aktar: “Can you help me?” → She asked me …", "She asked me if I could help her. | She asked me whether I could help her."),
        build_q("Aktar: “Please don't park here.” → He asked us …", "He asked us not to park there. | He asked us not to park here."),
        speaking_q("Tell me about a problem you had with a neighbour, flatmate or colleague. What did each person say?",
                   "Reported speech (said, told, asked) ile bir konuşmayı aktarır."),
    ],
}

U7 = {
    "order": 7,
    "level": "B1",
    "title": "Gönüllülük",
    "theme_tag": "volunteering",
    "story": """
Since Priya started her teacher training, she and Can had kept in touch with a long phone call every other Sunday. In February she mentioned something that stayed in his head for days.

“The school where I'm doing my placement runs a homework club after school,” she said. “It's for kids whose parents work late or can't help them with English. They're [[desperate]] for [[volunteers|volunteer]] who are good at maths.”

“I'm not a teacher.”

“You don't need to be. You need to be patient and [[turn up]] on time. That's it.”

So in March Can went to an [[induction]] session at Westbrook Primary, a school which serves one of the poorest areas of Bristol. He had to have a [[background check]], which took three weeks, and then he started on Wednesday afternoons.

The children who came to the club were between eight and eleven. Some of them had arrived in Britain only recently and were still learning English. Others had been born round the corner but had nobody at home who could help with their homework. The room where they met was a small [[library]] with beanbags, two old computers and a [[whiteboard]] that didn't quite wipe clean.

At first Can felt [[useless]]. He explained fractions the way he had learned them in Turkey, and the children looked at him in [[confusion]]. A girl called Amira, who was ten and [[remarkably]] [[direct]], told him, “That's not how Miss Collins does it.”

He went home and watched videos about how maths was taught in British schools. The next week he tried again, using pizzas drawn on the whiteboard. This time Amira nodded. “That makes sense,” she said, which, from her, was the [[highest|high]] possible praise.

Over the next few months, Can noticed changes — not only in the children, but in himself. On Wednesdays he closed his laptop at three without feeling guilty. He became better at explaining things simply, a skill which turned out to be very useful in his own job. And he began to understand his city differently. He had lived in Bristol for eight years, but he had never really known the [[estate]] that was only two miles from his flat.

The person who [[impressed|impress]] him most was Mr Hassan, the club's [[organiser]], a retired engineer who had run it [[voluntarily]] for twelve years. “Why do you do it?” Can asked him once.

Mr Hassan thought about it. “When I came to this country in 1979, a teacher whose name I never learned stayed after school every day to help me with English. She didn't get paid for it. I'm just [[paying it back|pay it back]].”

In June, the club held a small [[ceremony]] at the end of the school year. The children read out what they'd learned. Amira, whose maths [[grades|grade]] had gone up from “below expected” to “expected”, gave Can a card she had made herself. On the front was a pizza cut into eight slices. Inside, she had written: “Thank you for explaining fractions the [[weird]] way. It worked.”

Can put the card on his desk, next to his laptop, where he could see it every day.
""",
    "grammar": [
        grammar(
            "Tanımlayıcı relative clauses: who / which / that / where / whose",
            "Bir ismi tanımlamak için kullanılır: kişiler için who, şeyler için which, ikisi için that, yerler için where, sahiplik için whose.",
            "the man who … · the club which/that … · the room where … · kids whose parents …",
            "It's for kids whose parents work late.",
            "The room where they met was a small library.",
            practice=[
                ("That's the teacher ___ helped me.", ["who", "which", "whose"]),
                ("This is the school ___ I studied.", ["where", "which", "who"]),
            ],
        ),
        grammar(
            "Tanımlamayan relative clauses",
            "İsim hakkında ek bilgi verir; virgülle ayrılır. Bu tür cümlelerde that kullanılmaz.",
            "X, who …, … · X, which …, …",
            "Amira, who was ten, told him it was wrong.",
            "Westbrook Primary, which serves a poor area, runs a homework club.",
            practice=[
                ("My brother, ___ lives in Leeds, is a nurse.", ["who", "that", "which"]),
                ("Bristol, ___ is in the west of England, is a lively city.", ["which", "that", "where"]),
            ],
        ),
        grammar(
            "Relative zamirin düşmesi",
            "Relative zamir fiilin nesnesiyse (öznesi değilse) tanımlayıcı cümlelerde düşürülebilir.",
            "the card (that) she made · the book (which) I'm reading",
            "Amira gave Can a card she had made herself.",
            "The skills I learned there were very useful.",
            practice=[
                ("Hangisinde who düşürülebilir?", ["The woman who I met was kind.", "The woman who lives here is kind.", "The woman who helped me is kind."], "who nesne konumundaysa düşebilir."),
                ("Hangisi doğru?", ["The film we saw was great.", "The film we saw it was great.", "The film saw we was great."]),
            ],
        ),
    ],
    "words": [
        word("volunteer", "noun", "gönüllü", "a person who does work without being paid",
             [("The festival needs fifty volunteers.", "Festivalin elli gönüllüye ihtiyacı var."),
              ("She works as a volunteer at the hospital.", "Hastanede gönüllü olarak çalışıyor.")],
             []),
        word("induction", "noun", "oryantasyon, uyum eğitimi", "an introduction to a new job or organisation",
             [("All new staff have a two-day induction.", "Tüm yeni çalışanlar iki günlük oryantasyondan geçiyor."),
              ("The induction session was very useful.", "Uyum eğitimi çok faydalıydı.")],
             ["induction day"]),
        word("library", "noun", "kütüphane", "a room or building with books that you can read or borrow",
             [("The school library is small but cosy.", "Okul kütüphanesi küçük ama sıcak."),
              ("I borrowed this book from the library.", "Bu kitabı kütüphaneden ödünç aldım.")],
             ["public library"],
             "Kitap satılan yer “bookshop”tur."),
        word("whiteboard", "noun", "beyaz tahta", "a white board that you write on with special pens",
             [("He drew a diagram on the whiteboard.", "Beyaz tahtaya bir şema çizdi."),
              ("Clean the whiteboard after the lesson.", "Dersten sonra tahtayı sil.")],
             []),
        word("useless", "adjective", "işe yaramaz", "not helpful or effective",
             [("I felt completely useless.", "Kendimi tamamen işe yaramaz hissettim."),
              ("This map is useless.", "Bu harita hiçbir işe yaramıyor.")],
             []),
        word("remarkably", "adverb", "dikkat çekici derecede", "in an unusual or surprising way",
             [("She was remarkably calm.", "Şaşırtıcı derecede sakindi."),
              ("The weather was remarkably warm for March.", "Hava mart için şaşırtıcı derecede ılıktı.")],
             []),
        word("direct", "adjective", "dolaysız, açık sözlü", "saying exactly what you think",
             [("She's very direct — she says what she thinks.", "Çok açık sözlü, ne düşünüyorsa söylüyor."),
              ("Can I be direct with you?", "Sana açık konuşabilir miyim?")],
             []),
        word("high", "adjective", "yüksek", "great in amount or level",
             [("That was the highest praise.", "Bu en büyük övgüydü."),
              ("Prices are very high.", "Fiyatlar çok yüksek.")],
             []),
        word("estate", "noun", "site, toplu konut bölgesi", "a large area with many houses built at the same time",
             [("She grew up on a housing estate.", "Bir toplu konut bölgesinde büyüdü."),
              ("The estate has a park and a school.", "Sitede bir park ve bir okul var.")],
             ["housing estate"]),
        word("organiser", "noun", "düzenleyici, organizatör", "a person who arranges an event or activity",
             [("The organisers expect a big crowd.", "Organizatörler kalabalık bir kitle bekliyor."),
              ("She's the organiser of the book club.", "Kitap kulübünün düzenleyicisi.")],
             []),
        word("voluntarily", "adverb", "gönüllü olarak", "without being forced or paid",
             [("He has done the job voluntarily for years.", "Yıllardır bu işi gönüllü olarak yapıyor."),
              ("She left the company voluntarily.", "Şirketten kendi isteğiyle ayrıldı.")],
             []),
        word("pay it back", "phrase", "karşılığını vermek", "to repay help you received, often by helping someone else",
             [("Someone helped me, so I'm paying it back.", "Biri bana yardım etti, şimdi karşılığını veriyorum."),
              ("I'll pay you back next week.", "Sana gelecek hafta öderim.")],
             ["pay it forward"]),
        word("ceremony", "noun", "tören", "a formal public event",
             [("The graduation ceremony was on Friday.", "Mezuniyet töreni cumaydı."),
              ("There was a small ceremony at the end of the year.", "Yıl sonunda küçük bir tören vardı.")],
             ["awards ceremony"]),
        word("grade", "noun", "not", "a mark given for a piece of work or an exam",
             [("She got good grades this year.", "Bu yıl iyi notlar aldı."),
              ("What grade did you get?", "Kaç aldın?")],
             ["get good grades"]),
        word("weird", "adjective", "tuhaf", "very strange and unusual",
             [("That's a weird way to do it.", "Bunu yapmanın tuhaf bir yolu."),
              ("I had a weird dream.", "Tuhaf bir rüya gördüm.")],
             []),
        word("desperate", "adjective", "çaresiz, çok ihtiyaç duyan", "needing something very much",
             [("They're desperate for volunteers.", "Gönüllülere çok ihtiyaçları var."),
              ("I was desperate for a coffee.", "Bir kahveye can atıyordum.")],
             ["desperate for something"]),
        word("turn up", "phrasal verb", "gelmek, ortaya çıkmak", "to arrive somewhere",
             [("Only five people turned up.", "Sadece beş kişi geldi."),
              ("Just turn up on time.", "Sadece zamanında gel.")],
             []),
        word("background check", "noun", "geçmiş kontrolü", "an official check of someone's history, e.g. criminal records",
             [("Everyone working with children needs a background check.", "Çocuklarla çalışan herkesin geçmiş kontrolünden geçmesi gerekir."),
              ("The background check took three weeks.", "Geçmiş kontrolü üç hafta sürdü.")],
             []),
        word("confusion", "noun", "kafa karışıklığı", "a state of not understanding something",
             [("They looked at me in confusion.", "Bana şaşkınlıkla baktılar."),
              ("There was some confusion about the date.", "Tarih konusunda bir karışıklık vardı.")],
             ["in confusion"]),
        word("impress", "verb", "etkilemek", "to make someone admire you",
             [("His patience impressed me.", "Sabrı beni etkiledi."),
              ("She was impressed by the school.", "Okuldan etkilendi.")],
             ["be impressed by"]),
    ],
    "questions": [
        listening_q("The club, which meets on Wednesdays, is for children whose parents work late.",
                    "Who is the club for?", ["Children whose parents work late", "Retired teachers", "Parents"]),
        listening_q("The volunteer who helped me most was a retired engineer called Mr Hassan.",
                    "What was Mr Hassan's job before?", ["Engineer", "Teacher", "Doctor"]),
        dictation_q("The woman who runs the club is a retired teacher."),
        vocab_q("A person who works without pay is a ___.", ["volunteer", "organiser", "resident"]),
        vocab_q("New staff have an ___ on their first day.", ["induction", "ceremony", "agreement"]),
        vocab_q("We waited for an hour, but nobody ___.", ["turned up", "paid it back", "snapped at"]),
        vocab_q("The hospital is ___ for nurses. They need fifty more.", ["desperate", "remarkably", "weird"]),
        vocab_q("Her kindness really ___ me.", ["impressed", "confused", "graded"]),
        vocab_q("She says exactly what she thinks. She's very ___.", ["direct", "useless", "weird"]),
        grammar_q("That's the man ___ car was stolen.", ["whose", "who", "which"]),
        grammar_q("The café ___ we met has closed.", ["where", "which", "who"]),
        grammar_q("My sister, ___ is a doctor, lives in Leeds.", ["who", "that", "which"]),
        build_q("Birleştir (who): I met a woman. She speaks five languages.", "I met a woman who speaks five languages. | I met a woman that speaks five languages."),
        build_q("Birleştir (where): This is the school. I studied here.", "This is the school where I studied."),
        speaking_q("Describe a person who has helped you or a place where you have helped others.",
                   "Relative clauses (who, which, where, whose) ile kişi ve yerleri tanımlar."),
    ],
}

U8 = {
    "order": 8,
    "level": "B1",
    "title": "Eski mahalle",
    "theme_tag": "memories-and-change",
    "story": """
In August, Can flew to Izmir for his grandmother's eighty-fifth birthday. He hadn't been back for three years, and the city had changed more than he expected. Where there used to be a row of small shops near the [[harbour]], there was now a shiny shopping centre. The cinema where he used to watch films with his cousins had become a [[gym]].

On his second day, his grandmother asked him to take her for a walk around Alsancak, the neighbourhood where she had lived for sixty years. She walked slowly, with a [[stick]], but she knew every street.

“When I was young,” she said, “this street was full of [[carts|cart]]. Every morning a man would come round selling [[simit]], and another would come with fresh milk. You didn't need a supermarket. Everything came to your door.”

“Did you use to go to the [[seaside]] a lot?”

“Every evening in summer. There was no air conditioning, so after dinner everyone would walk along the [[promenade]] to get some air. Your grandfather used to buy me ice cream from a little [[kiosk]] by the clock tower. It cost almost nothing.”

They passed an old building with blue [[shutters]]. His grandmother stopped. “This used to be my school. I didn't use to like it very much — the teachers were very [[strict]]. But I had a best friend called Rana, and we would sit at the back and write [[notes|note]] to each other.”

“What happened to her?”

“She moved to Germany in 1968. We used to write letters every month. Then every year. Then…” She [[shrugged|shrug]]. “Life.”

They sat down in a small tea garden under a [[plane tree]]. The waiter, a young man with headphones round his neck, brought them two glasses of tea. Can's grandmother looked around at the young people on their phones and smiled.

“You probably think everything was better in the old days,” Can said.

“No,” she said. “Some things were better. People used to know their neighbours. We would leave our doors open. But women couldn't do many things that you [[take for granted]] now. I wanted to study, but my father said it wasn't [[necessary]] for a girl. Your mother went to university. Your cousin is a [[surgeon]]. That didn't use to be possible.”

Can thought about his own life: the flat in Bristol, the laptop, the Wednesday homework club. His grandmother had never [[owned|own]] a computer or lived abroad. But she had known everyone on her street for sixty years.

“Do you ever feel [[nostalgic]]?” he asked.

“For the ice cream, yes,” she laughed. “For everything else… I'm too old to waste time missing things. Tell me about your life instead.”

So he did. He told her about the noisy neighbour who had become a friend, about Amira and the fractions, about Priya's new career and the street with the new benches. She listened carefully, asking questions, holding her tea glass in both hands.

When they got up to leave, she took his arm. “You know,” she said, “you sound like someone who has found a sense of [[belonging]] again. Even if it's in England.”

On the flight home, Can wrote down everything she had told him, so he wouldn't forget. He had a feeling that one day he would want to tell these stories to someone else — the way his grandmother had told them to him, in a tea garden, under a tree that had been there [[longer|long]] than either of them.
""",
    "grammar": [
        grammar(
            "used to",
            "Geçmişte düzenli olarak yapılan ama artık yapılmayan alışkanlıklar ve artık geçerli olmayan durumlar için used to + yalın fiil kullanılır.",
            "used to + fiil · didn't use to · Did you use to …?",
            "Your grandfather used to buy me ice cream.",
            "I didn't use to like school very much.",
            practice=[
                ("I ___ play football every day when I was a child.", ["used to", "use to", "was used to"]),
                ("___ you use to live near the sea?", ["Did", "Were", "Used"]),
            ],
        ),
        grammar(
            "would ile geçmiş alışkanlıklar",
            "Geçmişte tekrarlanan eylemler için would de kullanılabilir. Ancak durum fiilleriyle (be, have, live, like) yalnızca used to kullanılır.",
            "would + fiil (yalnızca tekrarlanan eylemler)",
            "Every morning a man would come round selling simit.",
            "We would sit at the back and write notes.",
            practice=[
                ("Hangisi doğru?", ["I used to have a dog.", "I would have a dog.", "I was used to have a dog."], "have (sahip olmak) durum fiilidir."),
                ("Every summer we ___ swim in the sea.", ["would", "were", "use"]),
            ],
        ),
        grammar(
            "used to mu, be/get used to mu?",
            "used to + fiil geçmiş alışkanlıktır. be used to + isim/-ing bir şeye alışkın olmak, get used to ise alışmaktır.",
            "used to do · be used to doing · get used to doing",
            "She used to live in Alsancak.",
            "Can is used to working from home now.",
            practice=[
                ("I'm not ___ getting up so early.", ["used to", "use to", "using to"]),
                ("It took me a year to get used to ___ on the left.", ["driving", "drive", "drove"]),
            ],
        ),
    ],
    "words": [
        word("gym", "noun", "spor salonu", "a room or building with equipment for doing exercise",
             [("I go to the gym three times a week.", "Haftada üç kez spor salonuna gidiyorum."),
              ("The old cinema has become a gym.", "Eski sinema spor salonu olmuş.")],
             ["go to the gym"]),
        word("cart", "noun", "el arabası, seyyar araba", "a small vehicle that you push, used for selling things in the street",
             [("He sold fruit from a cart.", "Seyyar arabadan meyve satıyordu."),
              ("The street was full of carts.", "Sokak seyyar arabalarla doluydu.")],
             []),
        word("simit", "noun", "simit", "a ring of bread covered in sesame seeds, popular in Turkey",
             [("A man used to sell simit in our street.", "Sokağımızda bir adam simit satardı."),
              ("We had simit and tea for breakfast.", "Kahvaltıda simit ve çay vardı.")],
             []),
        word("seaside", "noun", "deniz kenarı, sahil", "an area next to the sea where people go on holiday",
             [("We used to spend summers at the seaside.", "Yazları deniz kenarında geçirirdik."),
              ("a seaside town", "bir sahil kasabası")],
             ["at the seaside", "seaside town"]),
        word("promenade", "noun", "sahil yolu, kordon", "a wide path next to the sea where people walk",
             [("They walked along the promenade.", "Kordon boyunca yürüdüler."),
              ("The promenade is busy in the evenings.", "Kordon akşamları kalabalık olur.")],
             []),
        word("kiosk", "noun", "büfe, kulübe", "a small shop with an open window where you buy newspapers, drinks, etc.",
             [("He bought ice cream from a kiosk.", "Bir büfeden dondurma aldı."),
              ("The kiosk sells tickets.", "Büfe bilet satıyor.")],
             []),
        word("shutters", "noun", "panjur", "wooden or metal covers on the outside of a window",
             [("The house has blue shutters.", "Evin mavi panjurları var."),
              ("Close the shutters when it's hot.", "Hava sıcakken panjurları kapat.")],
             []),
        word("strict", "adjective", "katı, sert", "making people obey rules",
             [("My teachers were very strict.", "Öğretmenlerim çok katıydı."),
              ("There are strict rules about noise.", "Gürültüyle ilgili katı kurallar var.")],
             ["strict rules"]),
        word("note", "noun", "not, pusula", "a short written message",
             [("She left a note on the table.", "Masaya bir not bıraktı."),
              ("We used to pass notes in class.", "Derste birbirimize pusula verirdik.")],
             ["leave a note", "write a note"]),
        word("plane tree", "noun", "çınar ağacı", "a large tree with broad leaves, common in parks and streets",
             [("We sat under an old plane tree.", "Yaşlı bir çınarın altında oturduk."),
              ("The square is shaded by plane trees.", "Meydanı çınarlar gölgeliyor.")],
             []),
        word("surgeon", "noun", "cerrah", "a doctor who does operations",
             [("My cousin is a surgeon.", "Kuzenim cerrah."),
              ("The surgeon operated for six hours.", "Cerrah altı saat ameliyat yaptı.")],
             []),
        word("own", "verb", "sahip olmak", "to have something that belongs to you",
             [("She has never owned a computer.", "Hiç bilgisayarı olmadı."),
              ("Who owns this building?", "Bu bina kimin?")],
             []),
        word("nostalgic", "adjective", "nostaljik, özlem dolu", "feeling happy and a little sad when thinking about the past",
             [("Old photos make me nostalgic.", "Eski fotoğraflar beni nostaljik yapar."),
              ("Do you ever feel nostalgic about school?", "Hiç okul günlerini özlediğin olur mu?")],
             ["feel nostalgic"]),
        word("belonging", "noun", "aidiyet", "a feeling of being comfortable and accepted in a place or group",
             [("Volunteering gave him a sense of belonging.", "Gönüllülük ona bir aidiyet duygusu verdi."),
              ("Many people move abroad and lose their sense of belonging.", "Pek çok insan yurt dışına gidip aidiyet duygusunu yitirir.")],
             ["a sense of belonging"]),
        word("long", "adjective", "uzun", "lasting a great amount of time",
             [("The tree had been there longer than both of them.", "Ağaç ikisinden de uzun süredir oradaydı."),
              ("It was a long journey.", "Uzun bir yolculuktu.")],
             []),
        word("harbour", "noun", "liman", "an area of water near the coast where ships can stay safely",
             [("Fishing boats were in the harbour.", "Balıkçı tekneleri limandaydı."),
              ("We walked down to the harbour.", "Limana kadar yürüdük.")],
             []),
        word("stick", "noun", "baston", "a long thin piece of wood used to help you walk",
             [("She walks with a stick.", "Bastonla yürüyor."),
              ("He leaned on his stick.", "Bastonuna dayandı.")],
             ["walking stick"]),
        word("shrug", "verb", "omuz silkmek", "to raise your shoulders to show you do not know or care",
             [("She shrugged and said nothing.", "Omuz silkti ve bir şey demedi."),
              ("He just shrugged.", "Sadece omuz silkti.")],
             []),
        word("take for granted", "phrase", "olağan saymak, kıymetini bilmemek", "to expect something always to be there and not appreciate it",
             [("We take clean water for granted.", "Temiz suyu olağan sayıyoruz."),
              ("Don't take your friends for granted.", "Arkadaşlarının kıymetini bil.")],
             []),
        word("necessary", "adjective", "gerekli", "needed in order to do something",
             [("Is it necessary to book?", "Rezervasyon gerekli mi?"),
              ("He said it wasn't necessary for a girl to study.", "Bir kızın okumasının gerekli olmadığını söyledi.")],
             []),
    ],
    "questions": [
        listening_q("When I was a child, we used to spend every summer at my aunt's house by the sea.",
                    "Where did the speaker use to spend the summers?", ["At an aunt's house by the sea", "In the city", "Abroad"]),
        listening_q("There used to be a cinema here, but now it's a gym.",
                    "What is the building now?", ["A gym", "A cinema", "A shopping centre"]),
        dictation_q("My grandmother used to live near the harbour."),
        vocab_q("A doctor who does operations is a ___.", ["surgeon", "planner", "volunteer"]),
        vocab_q("Old songs make me feel ___.", ["nostalgic", "strict", "necessary"]),
        vocab_q("My grandfather walks with a ___.", ["stick", "kiosk", "cart"]),
        vocab_q("Our teachers were very ___. We couldn't talk in class.", ["strict", "nostalgic", "weird"]),
        vocab_q("We often ___ our health ___ until we get ill.", ["take / for granted", "pay / back", "keep / down"]),
        vocab_q("She didn't know the answer, so she just ___.", ["shrugged", "owned", "frowned at"]),
        grammar_q("I ___ like vegetables, but now I love them.", ["didn't use to", "didn't used to", "wasn't used to"]),
        grammar_q("Every Sunday my dad ___ make pancakes.", ["would", "was", "use to"]),
        grammar_q("After a few months, I got used to ___ in a big city.", ["living", "live", "lived"]),
        build_q("used to ile yaz: When I was a child, I played in the street every day. (I used to …)",
                "I used to play in the street every day. | When I was a child, I used to play in the street every day. | I used to play in the street every day when I was a child."),
        build_q("Soru kur: you / did / use to / have / long hair", "Did you use to have long hair?"),
        speaking_q("How was life different when your parents or grandparents were young? What did people use to do?",
                   "used to ve would ile geçmişteki alışkanlıkları ve değişimleri anlatır."),
    ],
}

UNITS = [U1, U2, U3, U4, U5, U6, U7, U8]
