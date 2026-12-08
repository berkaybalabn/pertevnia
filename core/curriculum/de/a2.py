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
    "level": "A2",
    "title": "Taşınma günü",
    "theme_tag": "housing",
    "story": """
Letzten Samstag ist Ayla [[umgezogen|umziehen]]. Ihre alte [[Wohnung]] in Köln-Kalk war dunkel und zu klein. Die neue Wohnung liegt in Ehrenfeld, hat einen Balkon und ist schön [[hell]].

Um acht Uhr hat es an der Tür [[geklingelt|klingeln]]. Ihr Bruder Emre stand mit zwei Freunden vor der Tür. „Wir sind da, um zu [[helfen]]!“, hat er gesagt.

Leider hat der [[Aufzug]] im alten Haus nicht funktioniert. Er war schon seit einer Woche [[kaputt]]. Also mussten sie jede [[Kiste]] über die [[Treppe]] aus dem vierten Stock nach unten [[tragen]]. Die Bücherkisten waren besonders [[schwer]]. Den großen [[Schrank]] haben die drei Männer zusammen nach unten [[geschleppt|schleppen]]. Das war sehr [[anstrengend]], und um elf Uhr haben alle eine lange [[Pause]] gemacht.

Am Mittag waren alle [[Möbel]] im Transporter, und sie sind nach Ehrenfeld gefahren. Vor dem neuen Haus hat schon eine [[Nachbarin]] gewartet: Frau Schulz aus dem Erdgeschoss. Sie hat Ayla die [[Schlüssel]] für den Keller gegeben und Tee und Brötchen gebracht. „Willkommen im Haus!“, hat sie gesagt. „[[Brauchen|brauchen]] Sie noch [[Werkzeug]]? Mein Mann hat alles.“

Das war eine große Hilfe, denn Emre musste noch das Bett und den Schrank aufbauen.

Am Abend war der [[Umzug]] vorbei. Emre und seine Freunde sind nach Hause gefahren, und überall standen Kisten. Ayla hat nur eine Kiste [[ausgepackt|auspacken]]: die mit der Bettwäsche. Dann ist sie [[endlich]] ins Bett gefallen.

Am nächsten Morgen hat sie auf dem Balkon einen Kaffee getrunken und gedacht: Jetzt bin ich wirklich [[eingezogen|einziehen]].
""",
    "grammar": [
        grammar(
            "Perfekt",
            "Konuşma dilinde geçmiş zaman. Yardımcı fiil ikinci sırada, Partizip II sondadır.",
            "haben/sein + … + Partizip II",
            "Sie hat eine Kiste ausgepackt.",
            "Er ist spät gekommen.",
            practice=[
                ("Wir haben die Kisten ___.", ["getragen", "tragen", "trugen"]),
                ("Er hat mir ___.", ["geholfen", "helfen", "gehelft"]),
            ],
        ),
        grammar(
            "sein mi, haben mi?",
            "Yer veya durum değiştirme bildiren fiiller (gehen, kommen, umziehen, fallen) çoğunlukla sein alır.",
            "hareket / değişim → sein",
            "Ayla ist umgezogen.",
            "Wir haben Kisten getragen.",
            practice=[
                ("Ayla ___ nach Köln gefahren.", ["ist", "hat", "wird"], "Yer değiştirme: sein."),
                ("Wir ___ eine Pause gemacht.", ["haben", "sind", "werden"]),
            ],
        ),
        grammar(
            "Ayrılabilen fiiller",
            "Partizip II'de „ge“, ön ek ile kök arasına girer.",
            "ön ek + ge + kök",
            "auspacken → ausgepackt",
            "umziehen → umgezogen",
            practice=[
                ("auspacken → Ich habe die Kiste ___.", ["ausgepackt", "geauspackt", "auspackt"]),
                ("einziehen → Sie ist gestern ___.", ["eingezogen", "geeinzogen", "einzogen"]),
            ],
        ),
    ],
    "words": [
        word("umziehen", "Verb", "taşınmak", "in eine andere Wohnung oder Stadt gehen, um dort zu wohnen",
             [("Wir ziehen im Mai um.", "Mayısta taşınıyoruz."),
              ("Er ist nach Köln umgezogen.", "Köln'e taşındı.")],
             ["nach Berlin umziehen", "in eine neue Wohnung umziehen"],
             "„sich umziehen“ üstünü değiştirmek demektir ve haben alır.",
             auxiliary="ist", past_participle="umgezogen"),
        word("helfen", "Verb", "yardım etmek", "etwas tun, damit eine andere Person es leichter hat",
             [("Kannst du mir helfen?", "Bana yardım edebilir misin?"),
              ("Sie hat ihrem Vater geholfen.", "Babasına yardım etti.")],
             ["beim Umzug helfen", "jemandem helfen"],
             "Dativ ister: „Ich helfe dir“, „dich“ değil.",
             auxiliary="hat", past_participle="geholfen"),
        word("Aufzug", M, "asansör", "eine Kabine, die Menschen in einem Haus nach oben und unten bringt",
             [("Der Aufzug ist kaputt.", "Asansör bozuk."),
              ("Nehmen wir den Aufzug?", "Asansöre binelim mi?")],
             ["den Aufzug nehmen", "auf den Aufzug warten"],
             "„Fahrstuhl“ ve „Lift“ aynı anlamdadır.",
             article="der", plural="die Aufzüge"),
        word("Kiste", F, "kutu, sandık", "ein fester Behälter, in dem man Dinge transportiert",
             [("Die Kiste ist sehr schwer.", "Kutu çok ağır."),
              ("Wir brauchen noch drei Kisten.", "Üç kutuya daha ihtiyacımız var.")],
             ["eine Kiste packen", "eine Kiste tragen"],
             article="die", plural="die Kisten"),
        word("schleppen", "Verb", "(ağır bir şeyi) güçlükle taşımak", "etwas Schweres mit viel Mühe tragen",
             [("Er schleppt zwei volle Taschen.", "İki dolu çantayı güçlükle taşıyor."),
              ("Wir haben das Sofa nach oben geschleppt.", "Kanepeyi yukarı sürükleyerek çıkardık.")],
             ["Möbel schleppen"],
             "„tragen“ nötrdür; „schleppen“ zorlanmayı vurgular.",
             auxiliary="hat", past_participle="geschleppt"),
        word("anstrengend", "Adjektiv", "yorucu", "so, dass man dafür viel Kraft braucht",
             [("Der Tag war anstrengend.", "Gün yorucuydu."),
              ("Treppensteigen ist anstrengend.", "Merdiven çıkmak yorucudur.")],
             ["ein anstrengender Job", "körperlich anstrengend"]),
        word("Nachbarin", F, "(kadın) komşu", "eine Frau, die nebenan oder in der Nähe wohnt",
             [("Meine Nachbarin hat eine Katze.", "Komşumun bir kedisi var."),
              ("Die neue Nachbarin ist sehr nett.", "Yeni komşu çok hoş.")],
             ["die Nachbarin von nebenan"],
             "Erkek komşu „der Nachbar“.",
             article="die", plural="die Nachbarinnen"),
        word("Werkzeug", N, "alet, takım", "Dinge wie Hammer oder Zange, mit denen man etwas repariert",
             [("Hast du Werkzeug dabei?", "Yanında alet var mı?"),
              ("Das Werkzeug liegt im Keller.", "Aletler bodrumda.")],
             ["Werkzeug leihen"],
             "Toplu anlamda çoğunlukla tekil kullanılır.",
             article="das", plural="die Werkzeuge"),
        word("auspacken", "Verb", "(kutudan, bavuldan) çıkarmak", "Dinge aus einer Kiste, Tasche oder Verpackung nehmen",
             [("Ich packe morgen die Koffer aus.", "Bavulları yarın boşaltacağım."),
              ("Das Kind hat das Geschenk ausgepackt.", "Çocuk hediyeyi açtı.")],
             ["Kisten auspacken", "ein Geschenk auspacken"],
             auxiliary="hat", past_participle="ausgepackt"),
        word("endlich", "Adverb", "nihayet", "nach langem Warten",
             [("Endlich ist Freitag!", "Nihayet cuma!"),
              ("Er hat endlich angerufen.", "Sonunda aradı.")],
             ["endlich fertig"],
             "„schließlich“ sıralamada sonuncuyu, „endlich“ beklemenin bittiğini anlatır."),
        word("Wohnung", F, "daire, ev", "mehrere Räume in einem Haus, in denen man wohnt",
             [("Unsere Wohnung hat drei Zimmer.", "Dairemiz üç odalı."),
              ("Sie sucht eine neue Wohnung.", "Yeni bir ev arıyor.")],
             ["eine Wohnung mieten", "eine Wohnung suchen"],
             "Müstakil ev „das Haus“dur.",
             article="die", plural="die Wohnungen"),
        word("hell", "Adjektiv", "aydınlık", "mit viel Licht",
             [("Das Zimmer ist schön hell.", "Oda güzel aydınlık."),
              ("Im Sommer ist es lange hell.", "Yazın hava uzun süre aydınlık kalır.")],
             ["eine helle Wohnung", "hell werden"],
             "Renkler için „açık“ demektir: hellblau."),
        word("klingeln", "Verb", "(zil) çalmak", "mit einer Klingel einen Ton machen",
             [("Es hat an der Tür geklingelt.", "Kapı çaldı."),
              ("Mein Handy klingelt.", "Telefonum çalıyor.")],
             ["an der Tür klingeln"],
             auxiliary="hat", past_participle="geklingelt"),
        word("kaputt", "Adjektiv", "bozuk, kırık", "so, dass etwas nicht mehr funktioniert",
             [("Mein Handy ist kaputt.", "Telefonum bozuk."),
              ("Die Tasse ist kaputt.", "Fincan kırık.")],
             ["kaputt gehen", "kaputt machen"],
             "Günlük dilde „bitkin“ anlamında da kullanılır: Ich bin kaputt."),
        word("Treppe", F, "merdiven", "Stufen, auf denen man in einem Haus nach oben und unten geht",
             [("Wir nehmen die Treppe.", "Merdivenden gidiyoruz."),
              ("Die Treppe ist sehr steil.", "Merdiven çok dik.")],
             ["die Treppe nehmen", "die Treppe hinaufgehen"],
             article="die", plural="die Treppen"),
        word("tragen", "Verb", "taşımak; giymek", "etwas in den Händen halten und mitnehmen; Kleidung anhaben",
             [("Kannst du die Tasche tragen?", "Çantayı taşıyabilir misin?"),
              ("Sie trägt eine rote Jacke.", "Kırmızı bir ceket giyiyor.")],
             ["eine Kiste tragen", "eine Brille tragen"],
             "Düzensizdir: du trägst, er trägt.",
             auxiliary="hat", past_participle="getragen"),
        word("schwer", "Adjektiv", "ağır; zor", "mit viel Gewicht; nicht leicht",
             [("Der Koffer ist sehr schwer.", "Bavul çok ağır."),
              ("Die Prüfung war schwer.", "Sınav zordu.")],
             ["eine schwere Kiste", "schwer arbeiten"],
             "Hem „ağır“ hem „zor“ anlamına gelir."),
        word("Schrank", M, "dolap", "ein großes Möbelstück mit Türen für Kleidung oder Geschirr",
             [("Die Teller sind im Schrank.", "Tabaklar dolapta."),
              ("Wir brauchen einen neuen Kleiderschrank.", "Yeni bir elbise dolabına ihtiyacımız var.")],
             ["den Schrank aufbauen"],
             article="der", plural="die Schränke"),
        word("Pause", F, "mola", "eine kurze Zeit, in der man nicht arbeitet",
             [("Lass uns eine Pause machen.", "Hadi mola verelim."),
              ("Die Pause dauert zwanzig Minuten.", "Mola yirmi dakika sürüyor.")],
             ["eine Pause machen", "die Mittagspause"],
             article="die", plural="die Pausen"),
        word("Möbel", PL, "mobilya", "Dinge wie Tisch, Stuhl, Bett und Schrank in einer Wohnung",
             [("Die Möbel sind schon im Wagen.", "Mobilyalar çoktan arabada."),
              ("Wir haben neue Möbel gekauft.", "Yeni mobilya aldık.")],
             ["Möbel aufbauen", "Möbel rücken"],
             "Neredeyse yalnızca çoğul kullanılır; tek parça için „das Möbelstück“.",
             article="die", plural="die Möbel"),
        word("Schlüssel", M, "anahtar", "ein kleines Stück Metall, mit dem man eine Tür öffnet",
             [("Wo ist mein Schlüssel?", "Anahtarım nerede?"),
              ("Ich habe die Schlüssel vergessen.", "Anahtarları unuttum.")],
             ["den Schlüssel umdrehen", "einen Schlüssel nachmachen lassen"],
             article="der", plural="die Schlüssel"),
        word("brauchen", "Verb", "ihtiyacı olmak", "etwas haben müssen, weil es nötig ist",
             [("Ich brauche einen Stift.", "Bir kaleme ihtiyacım var."),
              ("Brauchst du Hilfe?", "Yardıma ihtiyacın var mı?")],
             ["Hilfe brauchen", "Zeit brauchen"],
             "Akkusativ alır: Ich brauche einen Hammer.",
             auxiliary="hat", past_participle="gebraucht"),
        word("Umzug", M, "taşınma", "das Umziehen in eine neue Wohnung",
             [("Der Umzug war anstrengend.", "Taşınma yorucuydu."),
              ("Hilfst du mir beim Umzug?", "Taşınırken bana yardım eder misin?")],
             ["beim Umzug helfen", "einen Umzug planen"],
             article="der", plural="die Umzüge"),
        word("einziehen", "Verb", "(yeni eve) taşınmak, yerleşmek", "in eine neue Wohnung gehen und dort anfangen zu wohnen",
             [("Wir ziehen am Ersten ein.", "Ayın birinde taşınıyoruz."),
              ("Sie ist letzte Woche eingezogen.", "Geçen hafta taşındı.")],
             ["in eine Wohnung einziehen"],
             "Tersi „ausziehen“: evden çıkmak.",
             auxiliary="ist", past_participle="eingezogen"),
    ],
    "questions": [
        listening_q("Wir sind im Juni umgezogen. Die neue Wohnung ist im ersten Stock.",
                    "Wann sind sie umgezogen?", ["im Juni", "im Juli", "im Januar"]),
        listening_q("Der Aufzug ist leider kaputt. Du musst die Treppe nehmen.",
                    "Was soll die Person tun?", ["die Treppe nehmen", "den Aufzug nehmen", "unten warten"]),
        dictation_q("Kannst du mir beim Umzug helfen?"),
        vocab_q("Die Bücher sind in der ___.", ["Kiste", "Aufzug", "Nachbarin"]),
        vocab_q("Zehn Stunden Arbeit sind sehr ___.", ["anstrengend", "endlich", "ausgepackt"]),
        vocab_q("Ich helfe ___ gern.", ["dir", "dich", "du"], "helfen + Dativ."),
        vocab_q("Nach zwei Stunden ist der Bus ___ gekommen.", ["endlich", "anstrengend", "zusammen"]),
        grammar_q("Ayla ___ nach Hamburg umgezogen.", ["ist", "hat", "wird"]),
        build_q("Perfekt yap: Ich packe die Kiste aus.", "Ich habe die Kiste ausgepackt."),
        build_q("Perfekt yap: Er hilft mir.", "Er hat mir geholfen."),
        vocab_q("Der Aufzug funktioniert nicht. Er ist ___.", ["kaputt", "hell", "schwer"]),
        vocab_q("Ohne ___ kann ich die Tür nicht öffnen.", ["Schlüssel", "Möbel", "Pause"]),
        vocab_q("Die Wohnung hat große Fenster. Sie ist sehr ___.", ["hell", "schwer", "anstrengend"]),
        grammar_q("Wir ___ den Schrank zusammen getragen.", ["haben", "sind", "werden"],
                  "tragen bir nesne alır ve haben ile Perfekt kurar."),
        speaking_q("Erzähl: Was hast du am letzten Wochenende gemacht?",
                   "Perfekt ile en az üç eylem anlatır."),
    ],
    "reading": {
        "title": "Das verlorene Paket",
        "minutes": 3,
        "content": """
Am Dienstag hat Jonas auf ein Paket gewartet. In dem Paket war ein Geschenk für seine Schwester. Er ist den ganzen Vormittag zu Hause geblieben.

Um zwei Uhr hat er auf sein Handy geschaut. Dort stand: „Ihr Paket wurde zugestellt.“ Aber vor der Tür war nichts. Jonas war ärgerlich und hat bei der Post angerufen. Er hat zwanzig Minuten gewartet, aber niemand hat geantwortet.

Am Abend hat es geklingelt. Es war Herr Braun aus dem dritten Stock, mit dem Paket in der Hand. „Der Bote hat bei mir geklingelt“, hat er gesagt. „Ihre Klingel funktioniert nicht.“ Jonas hat sich bedankt und noch am selben Abend die Klingel repariert.
""",
        "questions": [
            reading_q("Warum hat der Bote das Paket nicht bei Jonas abgegeben?",
                      ["Die Klingel war kaputt.", "Jonas war nicht zu Hause.", "Die Adresse war falsch."]),
            reading_q("Wie hat sich Jonas um zwei Uhr gefühlt?", ["ärgerlich", "zufrieden", "müde"]),
            reading_q("Wer ist Herr Braun?",
                      ["ein Nachbar von Jonas", "der Paketbote", "der Bruder von Jonas"],
                      "Aynı binanın üçüncü katında oturuyor."),
            reading_q("Was bedeutet „zugestellt“?", ["geliefert", "verloren", "bezahlt"]),
        ],
    },
}


U2 = {
    "order": 2,
    "level": "A2",
    "title": "Düğün için kıyafet",
    "theme_tag": "clothes-and-shopping",
    "story": """
Im Juni heiratet Aylas Kollegin Sarah, und Ayla ist zur [[Hochzeit]] eingeladen. Sie öffnet ihren Kleiderschrank und seufzt: Sie hat nur Jeans, T-Shirts und einen alten schwarzen [[Rock]]. Am Samstag geht sie mit ihrer Nachbarin Frau Schulz, die früher Schneiderin war, in die Stadt.

Im ersten [[Geschäft]] ist alles sehr modern. Ayla probiert ein kurzes, rotes [[Kleid]] an. „Hm“, sagt Frau Schulz. „Die [[Farbe]] steht Ihnen gut, aber für eine Hochzeit ist es ein bisschen zu kurz.“

Im zweiten Geschäft findet Ayla ein langes, blaues Kleid aus [[Seide]]. Es ist wunderschön, aber es kostet 280 Euro. „Das ist mir zu teuer“, sagt sie leise. Die Verkäuferin lächelt [[höflich]] und hängt das Kleid zurück.

Im dritten Geschäft gibt es gerade einen [[Ausverkauf]]: Alles ist 40 Prozent [[reduziert|reduzieren]]. Ayla sieht ein grünes Kleid mit kleinen weißen Blumen.

„Welches Kleid gefällt Ihnen besser — dieses grüne oder das gelbe da drüben?“, fragt sie Frau Schulz.

„Dieses grüne Kleid. Grün [[passt|passen]] zu Ihren dunklen Haaren. Probieren Sie es an!“

Ayla geht in die [[Umkleidekabine]]. Das Kleid [[passt|passen]] [[fast]] perfekt, nur die [[Ärmel]] sind ein bisschen zu lang.

„Kein Problem“, sagt Frau Schulz. „Das kann ich [[kürzen]]. Das dauert zehn Minuten.“

Das Kleid kostet nur 69 Euro. Dazu kauft Ayla noch eine kleine weiße [[Handtasche]] und ein Paar bequeme [[Schuhe|Schuh]] mit [[flachen|flach]] [[Absätzen|Absatz]] — sie will auf der Hochzeit tanzen.

An der Kasse fragt die Verkäuferin: „Möchten Sie die [[Quittung]] in die Tüte?“

„Ja, bitte. Falls ich es [[umtauschen]] muss.“

Aber sie muss nichts umtauschen. Auf der Hochzeit sagen drei Leute, dass ihr Kleid wunderschön ist. Und Ayla tanzt bis Mitternacht — in sehr bequemen Schuhen.
""",
    "grammar": [
        grammar(
            "Sıfat çekimi: belirli artikelden sonra",
            "Belirli artikelden (der, die, das) sonra sıfat Nominativ'de -e, Akkusativ eril ve çoğulda -en alır.",
            "der blaue Rock · die grüne Farbe · das rote Kleid · den blauen Rock · die neuen Schuhe",
            "Dieses grüne Kleid gefällt mir.",
            "Ayla kauft die weiße Handtasche.",
            practice=[
                ("Das ___ Kleid ist zu kurz.", ["rote", "roten", "roter"]),
                ("Ich nehme den ___ Rock.", ["schwarzen", "schwarze", "schwarzer"], "Akkusativ eril → -en."),
            ],
        ),
        grammar(
            "Sıfat çekimi: belirsiz artikelden sonra",
            "Belirsiz artikelden sonra sıfat, artikelin göstermediği cinsiyeti kendisi gösterir: ein blauer Rock, ein rotes Kleid.",
            "ein blauer Rock · eine grüne Bluse · ein rotes Kleid · einen blauen Rock",
            "Ayla probiert ein kurzes, rotes Kleid an.",
            "Sie hat einen alten schwarzen Rock.",
            practice=[
                ("Sie trägt ein ___ Kleid.", ["grünes", "grüne", "grünen"]),
                ("Ich suche einen ___ Mantel.", ["warmen", "warmer", "warme"]),
            ],
        ),
        grammar(
            "welcher? – dieser",
            "Seçim sorusu welcher ile sorulur, cevap dieser ile verilir. İkisi de der gibi çekimlenir.",
            "welcher/welche/welches · dieser/diese/dieses · welchen/diesen (Akk. eril)",
            "Welches Kleid gefällt Ihnen besser?",
            "Dieses grüne Kleid.",
            practice=[
                ("___ Schuhe möchtest du?", ["Welche", "Welcher", "Welches"]),
                ("Ich nehme ___ Rock.", ["diesen", "dieser", "dieses"]),
            ],
        ),
    ],
    "words": [
        word("Hochzeit", F, "düğün", "das Fest, wenn zwei Menschen heiraten",
             [("Wir sind zur Hochzeit eingeladen.", "Düğüne davetliyiz."),
              ("Die Hochzeit ist im Juni.", "Düğün haziranda.")],
             ["zur Hochzeit gehen"],
             "„Hoch“ + „Zeit“ ama „yüksek zaman“ değil, düğün demektir.",
             article="die", plural="die Hochzeiten"),
        word("Rock", M, "etek", "ein Kleidungsstück für Frauen, das von der Hüfte nach unten hängt",
             [("Sie trägt einen langen Rock.", "Uzun bir etek giyiyor."),
              ("Der Rock ist zu eng.", "Etek çok dar.")],
             [],
             "Müzik türü olarak da kullanılır.",
             article="der", plural="die Röcke"),
        word("Geschäft", N, "dükkân, mağaza", "ein Ort, wo man Dinge kaufen kann",
             [("Das Geschäft öffnet um zehn.", "Mağaza onda açılıyor."),
              ("In diesem Geschäft gibt es schöne Kleider.", "Bu mağazada güzel elbiseler var.")],
             [],
             "„İş, ticaret“ anlamına da gelir.",
             article="das", plural="die Geschäfte"),
        word("Kleid", N, "elbise", "ein Kleidungsstück für Frauen, das Oberteil und Rock verbindet",
             [("Das Kleid ist wunderschön.", "Elbise çok güzel."),
              ("Ich brauche ein Kleid für die Hochzeit.", "Düğün için bir elbiseye ihtiyacım var.")],
             [],
             "Çoğulu „Kleider“ genel olarak „giysiler“ anlamında da kullanılır.",
             article="das", plural="die Kleider"),
        word("Farbe", F, "renk; boya", "Rot, Blau, Grün usw.",
             [("Welche Farbe magst du?", "Hangi rengi seversin?"),
              ("Die Farbe steht dir gut.", "Bu renk sana yakışıyor.")],
             ["Die Farbe steht dir."],
             article="die", plural="die Farben"),
        word("Seide", F, "ipek", "ein feiner, glänzender Stoff",
             [("Das Kleid ist aus Seide.", "Elbise ipekten."),
              ("Seide ist teuer.", "İpek pahalıdır.")],
             ["aus Seide"],
             article="die", plural="die Seiden"),
        word("höflich", "Adjektiv", "kibar", "freundlich und mit guten Manieren",
             [("Die Verkäuferin ist sehr höflich.", "Satıcı çok kibar."),
              ("Bitte sei höflich!", "Lütfen kibar ol!")],
             [],
             "Tersi „unhöflich“tir."),
        word("Ausverkauf", M, "indirim, tasfiye satışı", "eine Zeit, in der ein Geschäft Waren billiger verkauft",
             [("Im Januar ist überall Ausverkauf.", "Ocakta her yerde indirim var."),
              ("Ich habe die Jacke im Ausverkauf gekauft.", "Ceketi indirimde aldım.")],
             [],
             "Günlük dilde „Sale“ de denir.",
             article="der", plural="die Ausverkäufe"),
        word("reduzieren", "Verb", "indirmek, azaltmak", "kleiner oder billiger machen",
             [("Alle Schuhe sind um 30 Prozent reduziert.", "Bütün ayakkabılarda yüzde 30 indirim var."),
              ("Wir müssen die Kosten reduzieren.", "Maliyetleri düşürmemiz gerek.")],
             [],
             auxiliary="hat", past_participle="reduziert"),
        word("passen", "Verb", "uymak, olmak (beden)", "die richtige Größe haben; gut zusammen aussehen",
             [("Die Hose passt mir nicht.", "Pantolon bana olmuyor."),
              ("Grün passt zu deinen Haaren.", "Yeşil saçlarına uyuyor.")],
             ["passen zu"],
             auxiliary="hat", past_participle="gepasst"),
        word("Umkleidekabine", F, "deneme kabini", "ein kleiner Raum im Geschäft, wo man Kleidung anprobiert",
             [("Die Umkleidekabinen sind hinten links.", "Deneme kabinleri arkada solda."),
              ("Kann ich das in der Umkleidekabine anprobieren?", "Bunu kabinde deneyebilir miyim?")],
             [],
             article="die", plural="die Umkleidekabinen"),
        word("fast", "Adverb", "neredeyse", "nicht ganz, aber beinahe",
             [("Das Kleid passt fast perfekt.", "Elbise neredeyse tam oluyor."),
              ("Es ist fast Mitternacht.", "Neredeyse gece yarısı.")],
             [],
             "İngilizcedeki „fast“ (hızlı) ile karıştırma."),
        word("Ärmel", M, "kol (giysi)", "der Teil eines Kleidungsstücks, der den Arm bedeckt",
             [("Die Ärmel sind zu lang.", "Kollar çok uzun."),
              ("ein T-Shirt mit kurzen Ärmeln", "kısa kollu bir tişört")],
             [],
             article="der", plural="die Ärmel"),
        word("kürzen", "Verb", "kısaltmak", "kürzer machen",
             [("Können Sie die Hose kürzen?", "Pantolonu kısaltabilir misiniz?"),
              ("Der Text ist zu lang, ich kürze ihn.", "Metin çok uzun, kısaltıyorum.")],
             [],
             auxiliary="hat", past_participle="gekürzt"),
        word("Handtasche", F, "el çantası", "eine kleine Tasche, die Frauen tragen",
             [("Meine Handtasche ist weiß.", "El çantam beyaz."),
              ("Das Handy ist in meiner Handtasche.", "Telefon el çantamda.")],
             [],
             article="die", plural="die Handtaschen"),
        word("Schuh", M, "ayakkabı", "etwas, das man an den Füßen trägt",
             [("Diese Schuhe sind sehr bequem.", "Bu ayakkabılar çok rahat."),
              ("Welche Schuhgröße haben Sie?", "Ayakkabı numaranız kaç?")],
             ["ein Paar Schuhe"],
             article="der", plural="die Schuhe"),
        word("flach", "Adjektiv", "düz, alçak", "ohne Höhe; nicht hoch",
             [("Ich trage lieber flache Schuhe.", "Düz ayakkabıyı tercih ederim."),
              ("Die Landschaft ist sehr flach.", "Arazi dümdüz.")],
             []),
        word("Absatz", M, "topuk", "der hintere, hohe Teil unter einem Schuh",
             [("Die Schuhe haben hohe Absätze.", "Ayakkabıların topukları yüksek."),
              ("Mit flachen Absätzen kann ich besser tanzen.", "Alçak topukla daha iyi dans ederim.")],
             [],
             "Metinde „paragraf“ anlamına da gelir.",
             article="der", plural="die Absätze"),
        word("Quittung", F, "fiş, makbuz", "ein Papier, das zeigt, dass man bezahlt hat",
             [("Bewahren Sie die Quittung auf.", "Fişi saklayın."),
              ("Ohne Quittung kann man nichts umtauschen.", "Fişsiz değişim yapılamaz.")],
             [],
             article="die", plural="die Quittungen"),
        word("umtauschen", "Verb", "değiştirmek (mağazada)", "etwas Gekauftes zurückbringen und etwas anderes bekommen",
             [("Kann ich die Schuhe umtauschen?", "Ayakkabıları değiştirebilir miyim?"),
              ("Ich habe das Kleid umgetauscht.", "Elbiseyi değiştirdim.")],
             [],
             "Ayrılabilen fiildir.",
             auxiliary="hat", past_participle="umgetauscht"),
    ],
    "questions": [
        listening_q("Ich suche eine Hose in Größe 38, am liebsten in Schwarz oder Dunkelblau.",
                    "Welche Farbe möchte die Kundin am liebsten?", ["Schwarz oder Dunkelblau", "Rot", "Weiß"]),
        listening_q("Das Kleid ist im Ausverkauf. Es kostet jetzt nur noch fünfzig Euro statt hundert.",
                    "Wie viel kostet das Kleid jetzt?", ["Fünfzig Euro", "Hundert Euro", "Fünfzehn Euro"]),
        dictation_q("Das grüne Kleid passt mir sehr gut."),
        vocab_q("Kleidung probiert man in der ___ an.", ["Umkleidekabine", "Quittung", "Hochzeit"]),
        vocab_q("Die Hose ist zu lang. Können Sie sie ___?", ["kürzen", "umtauschen", "reduzieren"]),
        vocab_q("Ohne ___ können Sie nichts umtauschen.", ["Quittung", "Ärmel", "Seide"]),
        vocab_q("Im ___ ist alles billiger.", ["Ausverkauf", "Geschäft", "Absatz"]),
        vocab_q("Die Schuhe haben keine hohen Absätze. Sie sind ___.", ["flach", "höflich", "fast"]),
        vocab_q("Das Kleid ist zu klein. Es ___ mir nicht.", ["passt", "gefällt", "steht"]),
        grammar_q("Ich nehme den ___ Mantel.", ["blauen", "blaue", "blauer"]),
        grammar_q("Sie trägt ein ___ Kleid.", ["schönes", "schöne", "schönen"]),
        grammar_q("___ Farbe gefällt dir?", ["Welche", "Welcher", "Welches"]),
        build_q("Tamamla: Ich kaufe (die rote Tasche → Akkusativ). Ich kaufe …", "Ich kaufe die rote Tasche."),
        build_q("Soru kur: Kleid / welches / gefällt / dir", "Welches Kleid gefällt dir?"),
        speaking_q("Was trägst du gern? Beschreib deine Lieblingskleidung und erzähl von einem Einkauf.",
                   "Sıfat çekimleri ve welcher/dieser ile giysileri tarif eder."),
    ],
}

U3 = {
    "order": 3,
    "level": "A2",
    "title": "Tatil planları",
    "theme_tag": "travel-plans",
    "story": """
Im Juli haben Ayla und ihr Bruder Emre zwei Wochen [[Urlaub]]. Sie wollen zusammen [[verreisen]], aber sie haben sehr unterschiedliche [[Vorstellungen|Vorstellung]].

„Ich will ans Meer“, sagt Emre. „Zwei Wochen am [[Strand]] liegen, schwimmen und nichts tun.“

„Zwei Wochen am Strand? Da [[langweile|langweilen]] ich mich [[nach|nach]] drei Tagen“, sagt Ayla. „Ich möchte lieber in die Berge. Wandern, frische Luft, kleine Dörfer.“

Sie sitzen am Küchentisch, und zwischen ihnen liegt eine große [[Landkarte]]. Emre zeigt auf Italien. „Wie wäre es mit dem Gardasee? Da gibt es beides: einen See zum Schwimmen und Berge zum Wandern.“

Ayla ist [[einverstanden]]. Am Abend suchen sie im Internet eine [[Unterkunft]]. Hotels am See sind sehr teuer, aber sie finden eine kleine [[Ferienwohnung]] in einem Dorf über dem See. Sie hat zwei Zimmer und eine [[Terrasse]] mit Blick auf das Wasser.

„Und wie fahren wir hin?“, fragt Emre. „Mit dem Auto?“

„Mit dem Zug ist es besser für die [[Umwelt]]. Wir fahren bis München, dann über die Alpen nach Verona, und von dort nehmen wir den Bus.“

Emre stöhnt. „Das dauert zehn Stunden!“

„Dafür kannst du im Zug schlafen. Im Auto musst du fahren.“

Das ist ein gutes [[Argument]]. Sie [[buchen]] die Zugtickets und die Wohnung.

Dann beginnt das Packen. Ayla legt ihre [[Wanderschuhe]] in den [[Koffer]], Emre seine Badehose. Den [[Reisepass]] steckt Ayla in die [[Seitentasche]] ihres Rucksacks — sie hat ihn letztes Jahr fast vergessen. Die [[Sonnencreme]] legt Emre auf den Tisch neben die Tür, damit er sie morgen nicht vergisst.

Am nächsten Morgen um sechs stehen sie am Bahnhof. Ayla hat alles dabei. Emre auch — fast alles. Die Sonnencreme liegt noch zu Hause auf dem Tisch neben der Tür.

„Kein Problem“, sagt er. „In Italien gibt es auch [[Drogerien|Drogerie]].“
""",
    "grammar": [
        grammar(
            "Wechselpräpositionen: wo? → Dativ",
            "in, an, auf, neben, über, unter, vor, hinter, zwischen bir konumu (wo?) bildiriyorsa Dativ alır.",
            "Wo? → in dem (im) Koffer · auf dem Tisch · an der Wand",
            "Die Sonnencreme liegt auf dem Tisch neben der Tür.",
            "Zwischen ihnen liegt eine große Landkarte.",
            practice=[
                ("Der Pass ist in ___ Tasche.", ["der", "die", "den"], "Wo? → Dativ."),
                ("Das Buch liegt auf ___ Tisch.", ["dem", "den", "der"]),
            ],
        ),
        grammar(
            "Wechselpräpositionen: wohin? → Akkusativ",
            "Aynı edatlar bir hareketin yönünü (wohin?) bildiriyorsa Akkusativ alır.",
            "Wohin? → in den Koffer · auf den Tisch · an die Wand · ans Meer",
            "Ayla legt die Wanderschuhe in den Koffer.",
            "Emre legt die Sonnencreme auf den Tisch.",
            practice=[
                ("Ich lege das Handy auf ___ Tisch.", ["den", "dem", "der"], "Wohin? → Akkusativ."),
                ("Wir fahren an ___ Meer.", ["das", "dem", "der"]),
            ],
        ),
        grammar(
            "liegen/legen, stehen/stellen, hängen",
            "Konum fiilleri (liegen, stehen, hängen) Dativ ile, yerleştirme fiilleri (legen, stellen, hängen) Akkusativ ile kullanılır.",
            "Der Pass liegt im Rucksack. · Ich lege den Pass in den Rucksack.",
            "Die Sonnencreme liegt noch auf dem Tisch.",
            "Emre legt die Sonnencreme auf den Tisch.",
            practice=[
                ("Ich ___ die Flasche in den Kühlschrank.", ["stelle", "stehe", "liege"]),
                ("Das Bild ___ an der Wand.", ["hängt", "hängst", "legt"]),
            ],
        ),
    ],
    "words": [
        word("Urlaub", M, "tatil, izin", "freie Tage, an denen man nicht arbeitet",
             [("Ich habe im Juli Urlaub.", "Temmuzda izindeyim."),
              ("Wo machst du Urlaub?", "Tatile nereye gidiyorsun?")],
             ["Urlaub machen", "in Urlaub fahren"],
             article="der", plural="die Urlaube"),
        word("verreisen", "Verb", "seyahate çıkmak", "eine Reise machen; für einige Zeit wegfahren",
             [("Wir verreisen im Sommer.", "Yazın seyahate çıkıyoruz."),
              ("Sie ist für zwei Wochen verreist.", "İki haftalığına seyahate gitti.")],
             [],
             auxiliary="ist", past_participle="verreist"),
        word("Vorstellung", F, "düşünce, tasavvur", "ein Bild oder eine Idee im Kopf, wie etwas sein soll",
             [("Wir haben unterschiedliche Vorstellungen.", "Farklı düşüncelerimiz var."),
              ("Das entspricht nicht meiner Vorstellung.", "Bu benim hayal ettiğim gibi değil.")],
             [],
             "„Gösteri“ ve „tanıştırma“ anlamları da vardır.",
             article="die", plural="die Vorstellungen"),
        word("Strand", M, "plaj, sahil", "der Sand am Meer oder See",
             [("Wir liegen am Strand.", "Plajda uzanıyoruz."),
              ("Der Strand ist sehr sauber.", "Plaj çok temiz.")],
             ["am Strand", "an den Strand"],
             article="der", plural="die Strände"),
        word("langweilen", "Verb", "sıkılmak (sich), sıkmak", "keine Lust haben, weil nichts Interessantes passiert",
             [("Ich langweile mich.", "Sıkılıyorum."),
              ("Der Film hat mich gelangweilt.", "Film beni sıktı.")],
             ["sich langweilen"],
             auxiliary="hat", past_participle="gelangweilt"),
        word("nach", "Präposition", "-den sonra; -e (yön)", "später als; in Richtung zu (Städte, Länder)",
             [("Nach drei Tagen langweile ich mich.", "Üç gün sonra sıkılırım."),
              ("Wir fahren nach Italien.", "İtalya'ya gidiyoruz.")],
             [],
             "Her zaman Dativ alır."),
        word("Landkarte", F, "harita", "ein Bild von einem Land mit Straßen, Städten und Bergen",
             [("Auf der Landkarte sieht man die Alpen.", "Haritada Alpler görünüyor."),
              ("Hast du eine Landkarte von Italien?", "İtalya haritan var mı?")],
             [],
             article="die", plural="die Landkarten"),
        word("einverstanden", "Adjektiv", "hemfikir, razı", "so, dass man mit etwas zufrieden ist und ja sagt",
             [("Bist du einverstanden?", "Kabul ediyor musun?"),
              ("Ich bin mit dem Plan einverstanden.", "Plana razıyım.")],
             ["einverstanden sein mit"]),
        word("Unterkunft", F, "kalacak yer", "ein Ort, wo man auf einer Reise schläft",
             [("Wir suchen eine günstige Unterkunft.", "Uygun fiyatlı bir kalacak yer arıyoruz."),
              ("Die Unterkunft war sehr sauber.", "Kaldığımız yer çok temizdi.")],
             [],
             article="die", plural="die Unterkünfte"),
        word("Ferienwohnung", F, "tatil evi, apart", "eine Wohnung, die man für den Urlaub mietet",
             [("Wir haben eine Ferienwohnung am See gemietet.", "Göl kenarında bir tatil evi kiraladık."),
              ("Die Ferienwohnung hat eine Küche.", "Tatil evinin mutfağı var.")],
             [],
             article="die", plural="die Ferienwohnungen"),
        word("Terrasse", F, "teras", "ein Platz draußen am Haus, wo man sitzen kann",
             [("Wir frühstücken auf der Terrasse.", "Terasta kahvaltı yapıyoruz."),
              ("Die Terrasse hat Blick auf den See.", "Terasın göl manzarası var.")],
             [],
             article="die", plural="die Terrassen"),
        word("Argument", N, "argüman, gerekçe", "ein Grund, der zeigt, dass etwas richtig ist",
             [("Das ist ein gutes Argument.", "Bu iyi bir argüman."),
              ("Er hat keine Argumente mehr.", "Artık argümanı kalmadı.")],
             [],
             article="das", plural="die Argumente"),
        word("Wanderschuhe", PL, "yürüyüş ayakkabısı", "feste Schuhe für das Wandern in den Bergen",
             [("Vergiss deine Wanderschuhe nicht!", "Yürüyüş ayakkabılarını unutma!"),
              ("Neue Wanderschuhe muss man einlaufen.", "Yeni yürüyüş ayakkabılarını önce giyip alıştırmak gerekir.")],
             [],
             article="die", plural="die Wanderschuhe"),
        word("Koffer", M, "bavul, valiz", "eine große Tasche mit Griff für Reisen",
             [("Mein Koffer ist zu schwer.", "Bavulum çok ağır."),
              ("Hast du den Koffer schon gepackt?", "Bavulu hazırladın mı?")],
             ["den Koffer packen"],
             article="der", plural="die Koffer"),
        word("Reisepass", M, "pasaport", "ein offizielles Dokument, das man für Reisen ins Ausland braucht",
             [("Vergiss deinen Reisepass nicht!", "Pasaportunu unutma!"),
              ("Mein Reisepass ist noch fünf Jahre gültig.", "Pasaportum beş yıl daha geçerli.")],
             [],
             article="der", plural="die Reisepässe"),
        word("Seitentasche", F, "yan cep", "eine kleine Tasche an der Seite von einem Rucksack oder einer Tasche",
             [("Der Pass ist in der Seitentasche.", "Pasaport yan cepte."),
              ("Die Flasche passt in die Seitentasche.", "Şişe yan cebe sığıyor.")],
             [],
             article="die", plural="die Seitentaschen"),
        word("Sonnencreme", F, "güneş kremi", "eine Creme, die die Haut vor der Sonne schützt",
             [("Hast du Sonnencreme dabei?", "Yanında güneş kremi var mı?"),
              ("Ohne Sonnencreme bekommt man einen Sonnenbrand.", "Güneş kremi olmadan güneş yanığı olur.")],
             [],
             article="die", plural="die Sonnencremes"),
        word("Drogerie", F, "kozmetik-temizlik mağazası", "ein Geschäft für Kosmetik, Seife, Sonnencreme usw.",
             [("Sonnencreme kaufe ich in der Drogerie.", "Güneş kremini kozmetik mağazasından alırım."),
              ("Die Drogerie ist neben dem Supermarkt.", "Drogerie süpermarketin yanında.")],
             [],
             "İlaç satmaz; ilaç için „Apotheke“ye gidilir.",
             article="die", plural="die Drogerien"),
        word("buchen", "Verb", "rezervasyon yapmak", "einen Platz, ein Zimmer oder ein Ticket reservieren und bezahlen",
             [("Wir haben ein Hotel gebucht.", "Bir otel rezervasyonu yaptık."),
              ("Hast du die Tickets schon gebucht?", "Biletleri aldın mı?")],
             ["einen Flug buchen"],
             auxiliary="hat", past_participle="gebucht"),
        word("Umwelt", F, "çevre", "die Natur: Luft, Wasser, Erde, Pflanzen und Tiere",
             [("Der Zug ist besser für die Umwelt.", "Tren çevre için daha iyi."),
              ("Wir müssen die Umwelt schützen.", "Çevreyi korumalıyız.")],
             ["die Umwelt schützen"],
             article="die", plural="—"),
    ],
    "questions": [
        listening_q("Ich habe den Pass in die Seitentasche gesteckt. Jetzt ist er nicht mehr da!",
                    "Wo war der Pass?", ["In der Seitentasche", "Im Koffer", "Auf dem Tisch"]),
        listening_q("Wir fahren dieses Jahr nicht ans Meer, sondern in die Berge.",
                    "Wohin fahren sie?", ["In die Berge", "Ans Meer", "In die Stadt"]),
        dictation_q("Ich lege die Wanderschuhe in den Koffer."),
        vocab_q("Für eine Reise ins Ausland braucht man einen ___.", ["Reisepass", "Strand", "Koffer"]),
        vocab_q("Wir mieten eine ___ mit Küche.", ["Ferienwohnung", "Landkarte", "Vorstellung"]),
        vocab_q("Ich habe frei. Ich habe ___.", ["Urlaub", "Unterkunft", "Argument"]),
        vocab_q("Gegen die Sonne hilft ___.", ["Sonnencreme", "Seitentasche", "Terrasse"]),
        vocab_q("Gute Idee! Ich bin ___.", ["einverstanden", "verreist", "gelangweilt"]),
        vocab_q("Am Meer liegen wir am ___.", ["Strand", "Koffer", "Pass"]),
        grammar_q("Der Pass liegt in ___ Rucksack.", ["dem", "den", "der"]),
        grammar_q("Ich lege den Pass in ___ Rucksack.", ["den", "dem", "der"]),
        grammar_q("Die Lampe ___ über dem Tisch.", ["hängt", "legt", "stellt"]),
        build_q("Wohin? ile cümle kur: ich / die Tasche / auf / der Stuhl / stellen", "Ich stelle die Tasche auf den Stuhl."),
        build_q("Wo? ile cümle kur: die Tasche / auf / der Stuhl / stehen", "Die Tasche steht auf dem Stuhl."),
        speaking_q("Wohin möchtest du im Urlaub fahren? Was packst du in deinen Koffer, und wo legst du deinen Pass hin?",
                   "Wechselpräpositionen'ı (Dativ/Akkusativ) ve legen/liegen fiillerini doğru kullanır."),
    ],
}

U4 = {
    "order": 4,
    "level": "A2",
    "title": "Stres ve sağlık",
    "theme_tag": "health-and-stress",
    "story": """
Seit dem Umzug arbeitet Ayla sehr viel. Sie ist Grafikerin in einer kleinen [[Agentur]], und im Herbst gibt es immer viele Projekte. Sie sitzt jeden Tag zehn Stunden am Computer, isst mittags am [[Schreibtisch]] und geht spät ins Bett. Seit zwei Wochen hat sie [[Rückenschmerzen]], und sie schläft schlecht.

Eines Abends klingelt Frau Schulz an der Tür. Sie bringt ein Stück Apfelkuchen. „Sie sehen aber [[blass]] aus, Ayla. Fühlen Sie sich nicht wohl?“

„Ich weiß nicht. Ich bin immer müde, aber ich kann nicht [[einschlafen]]. Und mein Rücken tut weh.“

„Das klingt nach [[Stress]]. Sie sollten zum Arzt gehen.“

Ein paar Tage später sitzt Ayla bei Dr. Brandt. Die Ärztin hört ihr zu und untersucht ihren Rücken. „Organisch ist alles in Ordnung“, sagt sie. „Aber Ihre Muskeln sind sehr [[verspannt]]. Das kommt vom vielen Sitzen. Bewegen Sie sich genug?“

Ayla wird rot. „Nicht wirklich. Ich habe keine Zeit.“

„Dann sollten Sie sich Zeit nehmen. Sie sollten jeden Tag [[mindestens]] dreißig Minuten spazieren gehen oder Fahrrad fahren. Und Sie sollten nicht mittags am Schreibtisch essen. Machen Sie eine richtige Pause.“

„Und was kann ich gegen die Schlafprobleme tun?“

„Sie sollten sich abends [[entspannen]]. Kein Handy im Bett, kein Kaffee nach drei Uhr. Und Sie könnten einen [[Yogakurs]] machen. Ich verschreibe Ihnen außerdem [[Krankengymnastik]] für Ihren Rücken.“

Ayla folgt dem [[Rat]] der Ärztin. Sie [[meldet|anmelden]] sich für einen Yogakurs [[an|anmelden]], der dienstags und donnerstags stattfindet. Mittags isst sie mit ihren Kollegen in einem kleinen Restaurant um die Ecke. Abends liest sie ein Buch statt aufs Handy zu schauen.

Am Anfang ist es schwer. Beim Yoga kann sie kaum ihre Füße [[erreichen]]. Aber nach vier Wochen merkt sie einen [[Unterschied]]: Der Rücken tut weniger weh, und sie schläft besser. Sie [[ärgert|ärgern]] sich nicht mehr so schnell über kleine Probleme bei der Arbeit.

„Sie sehen viel besser aus!“, sagt Frau Schulz, als sie sich im Treppenhaus treffen. „Haben Sie sich [[erholt|erholen]]?“

„Ja“, lacht Ayla. „Ich habe gelernt, dass man sich um sich selbst [[kümmern]] muss. Die Arbeit [[wartet|warten]] auch morgen noch.“

Frau Schulz nickt [[zufrieden]]. „Das hat meine Mutter auch immer gesagt.“
""",
    "grammar": [
        grammar(
            "Dönüşlü fiiller",
            "Bazı fiiller dönüşlü zamirle kullanılır. Zamir özneye göre değişir: mich, dich, sich, uns, euch, sich.",
            "ich fühle mich · du entspannst dich · sie ärgert sich · wir erholen uns",
            "Fühlen Sie sich nicht wohl?",
            "Sie sollten sich abends entspannen.",
            practice=[
                ("Ich fühle ___ heute nicht gut.", ["mich", "mir", "sich"]),
                ("Wir müssen ___ beeilen.", ["uns", "sich", "euch"]),
            ],
        ),
        grammar(
            "sollte ile tavsiye",
            "Tavsiye vermek için sollen fiilinin Konjunktiv II biçimi sollte kullanılır. Asıl fiil mastar hâlinde sona gider.",
            "ich/er sollte · du solltest · Sie/wir sollten",
            "Sie sollten zum Arzt gehen.",
            "Sie sollten nicht mittags am Schreibtisch essen.",
            practice=[
                ("Du ___ mehr Wasser trinken.", ["solltest", "sollte", "sollten"]),
                ("Sie ___ nicht so viel arbeiten.", ["sollten", "solltet", "sollst"]),
            ],
        ),
        grammar(
            "sich ärgern über / sich kümmern um",
            "Bazı dönüşlü fiiller sabit bir edatla kullanılır: sich ärgern über + Akk., sich kümmern um + Akk., sich freuen auf + Akk.",
            "Ich ärgere mich über den Stress. · Sie kümmert sich um ihre Gesundheit.",
            "Sie ärgert sich nicht mehr über kleine Probleme.",
            "Man muss sich um sich selbst kümmern.",
            practice=[
                ("Er ärgert sich ___ seinen Chef.", ["über", "auf", "um"]),
                ("Wer kümmert sich ___ die Kinder?", ["um", "über", "für"]),
            ],
        ),
    ],
    "words": [
        word("Agentur", F, "ajans", "eine Firma, die Dienstleistungen anbietet, z. B. Werbung oder Design",
             [("Sie arbeitet in einer Werbeagentur.", "Bir reklam ajansında çalışıyor."),
              ("Die Agentur hat zehn Mitarbeiter.", "Ajansın on çalışanı var.")],
             [],
             article="die", plural="die Agenturen"),
        word("Rückenschmerzen", PL, "sırt ağrısı", "Schmerzen im Rücken",
             [("Vom vielen Sitzen bekomme ich Rückenschmerzen.", "Çok oturmaktan sırtım ağrıyor."),
              ("Hast du oft Rückenschmerzen?", "Sık sık sırtın ağrır mı?")],
             [],
             article="die", plural="die Rückenschmerzen"),
        word("Schreibtisch", M, "çalışma masası", "ein Tisch, an dem man arbeitet oder schreibt",
             [("Ich sitze den ganzen Tag am Schreibtisch.", "Bütün gün masa başındayım."),
              ("Auf meinem Schreibtisch liegen viele Papiere.", "Masamda bir sürü kâğıt var.")],
             [],
             article="der", plural="die Schreibtische"),
        word("blass", "Adjektiv", "solgun", "mit wenig Farbe im Gesicht",
             [("Du siehst blass aus.", "Solgun görünüyorsun."),
              ("Er wurde blass vor Angst.", "Korkudan bembeyaz oldu.")],
             []),
        word("einschlafen", "Verb", "uykuya dalmak", "anfangen zu schlafen",
             [("Ich kann nicht einschlafen.", "Uyuyamıyorum."),
              ("Er ist vor dem Fernseher eingeschlafen.", "Televizyonun önünde uyuyakaldı.")],
             [],
             "Ayrılabilen fiildir.",
             auxiliary="ist", past_participle="eingeschlafen"),
        word("Stress", M, "stres", "großer Druck durch Arbeit oder Probleme",
             [("Ich habe viel Stress bei der Arbeit.", "İşte çok stresim var."),
              ("Stress macht krank.", "Stres hasta eder.")],
             ["Stress haben"],
             article="der", plural="—"),
        word("verspannt", "Adjektiv", "kasılmış, gergin", "so, dass die Muskeln hart und angespannt sind",
             [("Mein Nacken ist total verspannt.", "Ensem tamamen kasılmış."),
              ("Vom Sitzen bin ich ganz verspannt.", "Oturmaktan kaskatı oldum.")],
             []),
        word("mindestens", "Adverb", "en az", "nicht weniger als",
             [("Gehen Sie mindestens dreißig Minuten spazieren.", "En az otuz dakika yürüyün."),
              ("Das kostet mindestens hundert Euro.", "Bu en az yüz avro tutar.")],
             [],
             "Tersi „höchstens“tir."),
        word("entspannen", "Verb", "rahatlamak, gevşemek", "ruhig werden und sich erholen",
             [("Beim Lesen kann ich mich entspannen.", "Kitap okurken rahatlayabiliyorum."),
              ("Entspann dich!", "Rahatla!")],
             ["sich entspannen"],
             auxiliary="hat", past_participle="entspannt"),
        word("Yogakurs", M, "yoga kursu", "ein Kurs, in dem man Yoga lernt",
             [("Ich mache einen Yogakurs.", "Yoga kursuna gidiyorum."),
              ("Der Yogakurs ist dienstags.", "Yoga kursu salı günleri.")],
             [],
             article="der", plural="die Yogakurse"),
        word("Krankengymnastik", F, "fizik tedavi", "Übungen mit einem Therapeuten, damit der Körper wieder gesund wird",
             [("Der Arzt verschreibt mir Krankengymnastik.", "Doktor bana fizik tedavi yazıyor."),
              ("Nach der Operation braucht er Krankengymnastik.", "Ameliyattan sonra fizik tedaviye ihtiyacı var.")],
             [],
             "Resmî dilde „Physiotherapie“ de denir.",
             article="die", plural="—"),
        word("Rat", M, "tavsiye", "eine Idee von einer anderen Person, was man tun soll",
             [("Danke für den Rat!", "Tavsiye için teşekkürler!"),
              ("Ich folge dem Rat meiner Ärztin.", "Doktorumun tavsiyesine uyuyorum.")],
             ["einen Rat geben", "um Rat fragen"],
             "Çoğulu yerine „Ratschläge“ kullanılır.",
             article="der", plural="die Ratschläge"),
        word("anmelden", "Verb", "kaydolmak, kaydettirmek", "sich offiziell für einen Kurs oder Termin eintragen",
             [("Ich melde mich für den Kurs an.", "Kursa kaydoluyorum."),
              ("Hast du dich schon angemeldet?", "Kaydını yaptırdın mı?")],
             ["sich anmelden für"],
             "Ayrılabilen fiildir.",
             auxiliary="hat", past_participle="angemeldet"),
        word("erreichen", "Verb", "ulaşmak, yetişmek", "bis zu etwas kommen; jemanden kontaktieren können",
             [("Ich kann meine Füße kaum erreichen.", "Ayaklarıma zar zor uzanabiliyorum."),
              ("Ich erreiche ihn nicht am Telefon.", "Ona telefonla ulaşamıyorum.")],
             [],
             auxiliary="hat", past_participle="erreicht"),
        word("Unterschied", M, "fark", "das, was zwei Dinge verschieden macht",
             [("Ich merke einen großen Unterschied.", "Büyük bir fark hissediyorum."),
              ("Was ist der Unterschied?", "Fark ne?")],
             [],
             article="der", plural="die Unterschiede"),
        word("ärgern", "Verb", "kızmak (sich), kızdırmak", "böse oder unzufrieden werden",
             [("Ich ärgere mich über den Verkehr.", "Trafiğe sinir oluyorum."),
              ("Ärgere dich nicht!", "Kendini üzme!")],
             ["sich ärgern über"],
             auxiliary="hat", past_participle="geärgert"),
        word("erholen", "Verb", "dinlenip kendine gelmek (sich)", "wieder Kraft bekommen; wieder gesund werden",
             [("Im Urlaub habe ich mich gut erholt.", "Tatilde iyice dinlendim."),
              ("Er muss sich nach der Krankheit erholen.", "Hastalıktan sonra toparlanması gerekiyor.")],
             ["sich erholen"],
             auxiliary="hat", past_participle="erholt"),
        word("kümmern", "Verb", "ilgilenmek, bakmak (sich)", "für jemanden oder etwas sorgen",
             [("Sie kümmert sich um ihre Mutter.", "Annesiyle ilgileniyor."),
              ("Ich kümmere mich darum.", "Ben hallederim.")],
             ["sich kümmern um"],
             auxiliary="hat", past_participle="gekümmert"),
        word("warten", "Verb", "beklemek", "bleiben, bis etwas passiert oder jemand kommt",
             [("Die Arbeit wartet auch morgen noch.", "İş yarın da bekler."),
              ("Ich warte auf den Bus.", "Otobüsü bekliyorum.")],
             ["warten auf"],
             auxiliary="hat", past_participle="gewartet"),
        word("zufrieden", "Adjektiv", "memnun", "froh, weil alles so ist, wie man es möchte",
             [("Ich bin mit meiner Arbeit zufrieden.", "İşimden memnunum."),
              ("Sie lächelt zufrieden.", "Memnun bir şekilde gülümsüyor.")],
             ["zufrieden mit"]),
    ],
    "questions": [
        listening_q("Sie sollten weniger Kaffee trinken und sich jeden Tag eine halbe Stunde bewegen.",
                    "Was soll die Person jeden Tag tun?", ["Sich eine halbe Stunde bewegen", "Mehr Kaffee trinken", "Früher aufstehen"]),
        listening_q("Ich ärgere mich immer über meinen Chef, deshalb kann ich abends nicht einschlafen.",
                    "Warum kann die Person nicht einschlafen?", ["Sie ärgert sich über den Chef", "Sie trinkt zu viel Kaffee", "Sie hat Rückenschmerzen"]),
        dictation_q("Du solltest dich am Abend entspannen."),
        vocab_q("Vom vielen Sitzen bekomme ich ___.", ["Rückenschmerzen", "Stress", "Rat"]),
        vocab_q("Du bist so ___. Bist du krank?", ["blass", "zufrieden", "verspannt"]),
        vocab_q("Danke für deinen ___! Ich mache das.", ["Rat", "Unterschied", "Yogakurs"]),
        vocab_q("Ich liege im Bett, aber ich kann nicht ___.", ["einschlafen", "erreichen", "anmelden"]),
        vocab_q("Sie ___ sich um ihre kranke Mutter.", ["kümmert", "ärgert", "erholt"]),
        vocab_q("Ich bin mit dem Ergebnis sehr ___.", ["zufrieden", "blass", "verspannt"]),
        grammar_q("Ich muss ___ beeilen.", ["mich", "mir", "sich"]),
        grammar_q("Du ___ früher ins Bett gehen.", ["solltest", "sollte", "sollten"]),
        grammar_q("Ärgerst du dich ___ das Wetter?", ["über", "um", "auf"]),
        build_q("Tavsiye ver (sollte): du / mehr schlafen", "Du solltest mehr schlafen."),
        build_q("Dönüşlü yap: (sich entspannen) Wir … am Wochenende.", "Wir entspannen uns am Wochenende."),
        speaking_q("Was machst du gegen Stress? Gib einer Freundin, die viel arbeitet, drei Ratschläge.",
                   "Dönüşlü fiiller ve sollte ile sağlık tavsiyeleri verir."),
    ],
}

U5 = {
    "order": 5,
    "level": "A2",
    "title": "İş görüşmesi",
    "theme_tag": "work",
    "story": """
Im Frühling sieht Ayla eine [[Stellenanzeige]] im Internet: Ein großer Verlag in Köln sucht eine Grafikerin für Kinderbücher. Ayla liebt Kinderbücher. Als Kind hat sie stundenlang Bilder gemalt, und ihre Oma hat ihr jeden Abend Geschichten vorgelesen.

Sie schreibt eine [[Bewerbung]]: einen [[Lebenslauf]], ein [[Anschreiben]] und zehn Beispiele ihrer Arbeit. Im Anschreiben erklärt sie, dass sie seit fünf Jahren als Grafikerin arbeitet und dass Illustration ihre große Leidenschaft ist.

Zwei Wochen später bekommt sie eine [[Einladung]] zum [[Vorstellungsgespräch]]. Sie ist sehr [[aufgeregt]], weil es ihr erstes Gespräch seit Jahren ist. Ihr Bruder Emre hilft ihr bei der Vorbereitung. „Sie fragen bestimmt, warum du die Stelle wechseln willst“, sagt er.

Das Gespräch findet in einem hellen Büro mit vielen Bücherregalen statt. Frau Becker, die Leiterin der [[Abteilung]], und ein junger Kollege sitzen ihr gegenüber.

„Warum möchten Sie zu uns kommen, Frau Demir?“

„Weil ich schon lange Kinderbücher illustrieren möchte. In meiner jetzigen Agentur mache ich vor allem [[Werbung]]. Das macht mir Spaß, aber ich möchte etwas machen, das länger [[bleibt|bleiben]].“

„Was sind Ihre [[Stärken|Stärke]]?“

„Ich bin [[kreativ]] und [[pünktlich]]. Ich arbeite gern im Team, aber ich kann auch [[selbstständig]] arbeiten.“

„Und Ihre [[Schwächen|Schwäche]]?“

Ayla lacht [[nervös]]. „Ich bin manchmal zu [[ungeduldig]]. Wenn ein Projekt nicht schnell genug vorangeht, ärgere ich mich. Deshalb plane ich jetzt immer mehr Zeit ein.“

Frau Becker macht sich Notizen. Dann fragt sie nach dem [[Gehalt]]. Ayla nennt die Zahl, die sie mit Emre geübt hat. Frau Becker nickt nur.

Nach dem Gespräch ist Ayla unsicher. Habe ich zu viel gesagt? Zu wenig? Eine Woche lang hört sie nichts. Dann, an einem Freitagnachmittag, klingelt das Telefon.

„Frau Demir? Hier ist Becker. Wir möchten Ihnen die Stelle [[anbieten]]. Wir glauben, dass Sie sehr gut in unser Team passen.“

Ayla muss sich setzen. Am Abend feiert sie mit Emre und Frau Schulz — mit Kuchen, natürlich. „Ich wusste, dass du es schaffst“, sagt Emre. Ayla glaubt, dass er das [[ehrlich]] meint.
""",
    "grammar": [
        grammar(
            "weil ile sebep",
            "weil ile başlayan yan cümlede çekimli fiil cümlenin en sonuna gider. Yan cümle ana cümleden virgülle ayrılır.",
            "…, weil + özne + … + çekimli fiil",
            "Sie ist aufgeregt, weil es ihr erstes Gespräch seit Jahren ist.",
            "Weil ich schon lange Kinderbücher illustrieren möchte.",
            practice=[
                ("Ich bin müde, weil ich schlecht ___.", ["geschlafen habe", "habe geschlafen", "schlafe habe"]),
                ("Er kommt nicht, weil er krank ___.", ["ist", "sein", "ist er"]),
            ],
        ),
        grammar(
            "dass ile yan cümle",
            "Düşünce, bilgi ve söz aktarırken dass kullanılır; fiil yine sona gider.",
            "Ich glaube/weiß/denke, dass …",
            "Sie erklärt, dass sie seit fünf Jahren als Grafikerin arbeitet.",
            "Wir glauben, dass Sie sehr gut in unser Team passen.",
            practice=[
                ("Ich weiß, dass du recht ___.", ["hast", "hast du", "haben"]),
                ("Er sagt, ___ er morgen kommt.", ["dass", "weil", "denn"]),
            ],
        ),
        grammar(
            "deshalb ile sonuç",
            "deshalb (bu yüzden) bir sonucu bildirir ve ana cümle başında durur; ardından fiil gelir (devrik cümle).",
            "…. Deshalb + fiil + özne …",
            "Deshalb plane ich jetzt immer mehr Zeit ein.",
            "Ich ärgere mich schnell. Deshalb mache ich Yoga.",
            practice=[
                ("Es regnet. Deshalb ___ wir zu Hause.", ["bleiben", "wir bleiben", "bleiben wir zu"]),
                ("Hangisi doğru?", ["Ich bin krank, deshalb gehe ich zum Arzt.", "Ich bin krank, deshalb ich gehe zum Arzt.", "Ich bin krank, deshalb zum Arzt ich gehe."]),
            ],
        ),
    ],
    "words": [
        word("Stellenanzeige", F, "iş ilanı", "ein Text, in dem eine Firma eine neue Mitarbeiterin sucht",
             [("Ich habe eine interessante Stellenanzeige gelesen.", "İlginç bir iş ilanı okudum."),
              ("Die Stellenanzeige ist im Internet.", "İş ilanı internette.")],
             [],
             article="die", plural="die Stellenanzeigen"),
        word("Bewerbung", F, "iş başvurusu", "die Dokumente, die man schickt, wenn man eine Stelle möchte",
             [("Ich schicke meine Bewerbung per E-Mail.", "Başvurumu e-postayla gönderiyorum."),
              ("Vielen Dank für Ihre Bewerbung.", "Başvurunuz için teşekkür ederiz.")],
             ["eine Bewerbung schreiben"],
             article="die", plural="die Bewerbungen"),
        word("Lebenslauf", M, "özgeçmiş", "ein Text über die Ausbildung und die Arbeitserfahrung einer Person",
             [("Mein Lebenslauf ist zwei Seiten lang.", "Özgeçmişim iki sayfa."),
              ("Bitte schicken Sie uns Ihren Lebenslauf.", "Lütfen bize özgeçmişinizi gönderin.")],
             [],
             article="der", plural="die Lebensläufe"),
        word("Anschreiben", N, "ön yazı", "ein Brief, in dem man erklärt, warum man eine Stelle möchte",
             [("Das Anschreiben sollte kurz sein.", "Ön yazı kısa olmalı."),
              ("Im Anschreiben stellt man sich vor.", "Ön yazıda kendini tanıtırsın.")],
             [],
             article="das", plural="die Anschreiben"),
        word("Einladung", F, "davet", "eine Nachricht, dass man zu etwas kommen soll",
             [("Ich habe eine Einladung zum Gespräch bekommen.", "Görüşmeye davet aldım."),
              ("Danke für die Einladung!", "Davet için teşekkürler!")],
             [],
             article="die", plural="die Einladungen"),
        word("Vorstellungsgespräch", N, "iş görüşmesi, mülakat", "ein Gespräch, in dem eine Firma einen Bewerber kennenlernt",
             [("Morgen habe ich ein Vorstellungsgespräch.", "Yarın bir iş görüşmem var."),
              ("Das Vorstellungsgespräch hat eine Stunde gedauert.", "Görüşme bir saat sürdü.")],
             [],
             article="das", plural="die Vorstellungsgespräche"),
        word("aufgeregt", "Adjektiv", "heyecanlı", "nervös und voller Erwartung",
             [("Vor der Prüfung bin ich immer aufgeregt.", "Sınavdan önce hep heyecanlanırım."),
              ("Die Kinder sind aufgeregt.", "Çocuklar heyecanlı.")],
             []),
        word("Abteilung", F, "departman, bölüm", "ein Teil einer Firma mit eigenen Aufgaben",
             [("Sie leitet die Abteilung Design.", "Tasarım departmanını yönetiyor."),
              ("In welcher Abteilung arbeiten Sie?", "Hangi bölümde çalışıyorsunuz?")],
             [],
             article="die", plural="die Abteilungen"),
        word("Werbung", F, "reklam", "Texte, Bilder oder Filme, die für ein Produkt werben",
             [("Im Fernsehen gibt es zu viel Werbung.", "Televizyonda çok fazla reklam var."),
              ("Sie arbeitet in der Werbung.", "Reklamcılıkta çalışıyor.")],
             [],
             article="die", plural="—"),
        word("bleiben", "Verb", "kalmak", "an einem Ort oder in einem Zustand nicht verändert werden",
             [("Bücher bleiben lange.", "Kitaplar uzun süre kalır."),
              ("Ich bleibe heute zu Hause.", "Bugün evde kalıyorum.")],
             [],
             auxiliary="ist", past_participle="geblieben"),
        word("Stärke", F, "güçlü yön", "etwas, das eine Person besonders gut kann",
             [("Was sind Ihre Stärken?", "Güçlü yönleriniz neler?"),
              ("Geduld ist ihre größte Stärke.", "Sabır onun en büyük güçlü yanı.")],
             [],
             article="die", plural="die Stärken"),
        word("kreativ", "Adjektiv", "yaratıcı", "mit vielen neuen Ideen",
             [("Sie ist sehr kreativ.", "Çok yaratıcı."),
              ("Wir suchen eine kreative Person.", "Yaratıcı birini arıyoruz.")],
             []),
        word("pünktlich", "Adjektiv", "dakik, zamanında", "genau zur richtigen Zeit",
             [("Sie ist immer pünktlich.", "Her zaman dakiktir."),
              ("Der Zug kommt pünktlich an.", "Tren zamanında varıyor.")],
             [],
             "Tersi „unpünktlich“ ya da „zu spät“tır."),
        word("selbstständig", "Adjektiv", "bağımsız, kendi başına", "ohne Hilfe von anderen",
             [("Ich kann selbstständig arbeiten.", "Bağımsız çalışabilirim."),
              ("Sie ist seit zwei Jahren selbstständig.", "İki yıldır serbest çalışıyor.")],
             [],
             "„Serbest meslek sahibi“ anlamına da gelir."),
        word("Schwäche", F, "zayıf yön", "etwas, das eine Person nicht so gut kann",
             [("Jeder hat Schwächen.", "Herkesin zayıf yönleri vardır."),
              ("Schokolade ist meine Schwäche.", "Çikolata benim zaafım.")],
             [],
             article="die", plural="die Schwächen"),
        word("nervös", "Adjektiv", "gergin", "unruhig, weil man Angst hat oder aufgeregt ist",
             [("Vor dem Gespräch war ich nervös.", "Görüşmeden önce gergindim."),
              ("Mach mich nicht nervös!", "Beni germe!")],
             []),
        word("ungeduldig", "Adjektiv", "sabırsız", "so, dass man nicht gern wartet",
             [("Sei nicht so ungeduldig!", "Bu kadar sabırsız olma!"),
              ("Die Kunden werden ungeduldig.", "Müşteriler sabırsızlanıyor.")],
             [],
             "Tersi „geduldig“dir."),
        word("Gehalt", N, "maaş", "das Geld, das man jeden Monat für die Arbeit bekommt",
             [("Das Gehalt ist gut.", "Maaş iyi."),
              ("Wie hoch ist das Gehalt?", "Maaş ne kadar?")],
             [],
             "„der Gehalt“ (içerik) ile karıştırma.",
             article="das", plural="die Gehälter"),
        word("anbieten", "Verb", "teklif etmek, sunmak", "jemandem sagen, dass er etwas haben kann",
             [("Wir möchten Ihnen die Stelle anbieten.", "Size işi teklif etmek istiyoruz."),
              ("Darf ich Ihnen einen Kaffee anbieten?", "Size bir kahve ikram edebilir miyim?")],
             [],
             "Ayrılabilen fiildir.",
             auxiliary="hat", past_participle="angeboten"),
        word("ehrlich", "Adjektiv", "dürüst, içten", "so, dass man die Wahrheit sagt",
             [("Er meint das ehrlich.", "Bunu içtenlikle söylüyor."),
              ("Sei ehrlich: Gefällt es dir?", "Dürüst ol: Beğendin mi?")],
             []),
    ],
    "questions": [
        listening_q("Ich möchte die Stelle wechseln, weil ich mehr kreativ arbeiten möchte.",
                    "Warum möchte die Person die Stelle wechseln?", ["Sie möchte kreativer arbeiten", "Sie möchte mehr Geld", "Sie zieht um"]),
        listening_q("Wir haben Ihre Bewerbung bekommen und möchten Sie zu einem Gespräch am Dienstag einladen.",
                    "Wann ist das Gespräch?", ["Am Dienstag", "Am Donnerstag", "Morgen"]),
        dictation_q("Ich glaube, dass ich gut ins Team passe."),
        vocab_q("Mit der Bewerbung schickt man einen ___.", ["Lebenslauf", "Gehalt", "Werbung"]),
        vocab_q("Das Geld, das man jeden Monat bekommt, ist das ___.", ["Gehalt", "Anschreiben", "Vorstellungsgespräch"]),
        vocab_q("Morgen habe ich ein ___. Ich bin sehr aufgeregt.", ["Vorstellungsgespräch", "Lebenslauf", "Abteilung"]),
        vocab_q("Sie hat immer neue Ideen. Sie ist sehr ___.", ["kreativ", "ungeduldig", "nervös"]),
        vocab_q("Er kommt nie zu spät. Er ist immer ___.", ["pünktlich", "aufgeregt", "ehrlich"]),
        vocab_q("Ich warte nicht gern. Ich bin ___.", ["ungeduldig", "selbstständig", "zufrieden"]),
        grammar_q("Ich lerne Deutsch, weil ich in Deutschland ___.", ["arbeite", "arbeite ich", "arbeiten"]),
        grammar_q("Ich hoffe, ___ ich die Stelle bekomme.", ["dass", "weil", "deshalb"]),
        grammar_q("Ich habe viel Erfahrung. Deshalb ___ ich die Stelle.", ["bekomme", "ich bekomme", "bekommen"]),
        build_q("weil ile birleştir: Ich bin nervös. Ich habe ein Gespräch.", "Ich bin nervös, weil ich ein Gespräch habe."),
        build_q("dass ile birleştir: Ich glaube. Sie ist sehr kreativ.", "Ich glaube, dass sie sehr kreativ ist."),
        speaking_q("Stell dir vor, du hast ein Vorstellungsgespräch. Was sind deine Stärken und Schwächen, und warum möchtest du die Stelle?",
                   "weil/dass yan cümleleri ve deshalb ile kendini tanıtır."),
    ],
}

U6 = {
    "order": 6,
    "level": "A2",
    "title": "Bayramlar ve gelenekler",
    "theme_tag": "celebrations",
    "story": """
Im Dezember lädt Frau Schulz Ayla und Emre zu Kaffee und [[Plätzchen|Plätzchen]] ein. Das Wohnzimmer ist voller [[Kerzen|Kerze]], und am Fenster hängt ein [[Adventskranz]].

„Wie haben Sie als Kind [[Weihnachten]] gefeiert?“, fragt Ayla.

Frau Schulz lächelt. „Oh, das war ganz anders als heute. Wir waren sechs Kinder, und wir hatten nicht viel Geld. Aber Weihnachten war immer etwas Besonderes. Am [[Heiligabend]] durften wir Kinder nicht ins Wohnzimmer. Wir mussten in der Küche warten, und wir waren so [[gespannt]]! Dann hat ein kleines Glöckchen geklingelt, und wir konnten endlich hinein. Da stand der [[Weihnachtsbaum]] mit echten Kerzen.“

„Echte Kerzen? Im Baum?“, fragt Emre.

„Ja! Mein Vater stand immer mit einem Eimer Wasser daneben“, lacht sie. „Die [[Geschenke|Geschenk]] waren klein: ein Buch, Socken, eine Orange. Einmal hat mir meine Großmutter eine Puppe geschenkt. Sie hatte sie selbst genäht. Ich habe sie heute noch.“

„Bei uns ist das wichtigste Fest das [[Zuckerfest]]“, erzählt Ayla. „Als ich klein war, sind wir jedes Jahr zu meinen Großeltern nach Izmir geflogen. Am Morgen musste ich mein schönstes Kleid anziehen, und dann haben wir alle [[Verwandten|Verwandte]] besucht. Wir haben den Älteren die Hand geküsst, und sie haben uns Süßigkeiten und ein bisschen Geld gegeben.“

„Und meine Schwester hat mir jedes Jahr die Hälfte weggenommen“, sagt Emre.

„Das stimmt nicht!“, ruft Ayla. „Ich habe es nur für dich [[aufbewahrt|aufbewahren]].“

Alle lachen. Frau Schulz holt eine alte [[Dose]] aus dem Schrank. „Das ist das Rezept meiner Mutter für [[Zimtsterne|Zimtstern]]. Ich [[backe|backen]] sie jedes Jahr. Ich möchte es Ihnen schenken.“

Ayla ist [[gerührt]]. „Danke! Dann bringe ich Ihnen zum nächsten Zuckerfest [[Baklava]] von meiner Mutter. Sie macht die beste Baklava der Welt.“

„Das ist ein guter [[Tausch]]“, sagt Frau Schulz.

Später, auf dem Weg nach Hause, ist es kalt, und die Straßen sind [[geschmückt|schmücken]] mit Lichtern. „Weißt du“, sagt Emre, „Feste sind überall ein bisschen gleich. Es geht immer um Familie, Essen und [[Erinnerungen|Erinnerung]].“

Ayla nickt. Sie denkt an ihre Oma in Izmir, die sie vermisst, und [[beschließt|beschließen]], sie morgen anzurufen.
""",
    "grammar": [
        grammar(
            "Präteritum: sein, haben ve modal fiiller",
            "Konuşmada bile sein, haben ve modal fiillerin geçmişi çoğunlukla Präteritum ile söylenir.",
            "war · hatte · musste · konnte · durfte · wollte",
            "Wir waren sechs Kinder, und wir hatten nicht viel Geld.",
            "Wir mussten in der Küche warten.",
            practice=[
                ("Als Kind ___ ich keinen Computer.", ["hatte", "habe", "hat"]),
                ("Wir ___ nicht ins Wohnzimmer.", ["durften", "dürfen", "durfte"]),
            ],
        ),
        grammar(
            "Dativ ve Akkusativ birlikte",
            "geben, schenken, zeigen gibi fiillerde kişi Dativ, şey Akkusativ'dir. İkisi de isimse önce Dativ gelir.",
            "Ich schenke meiner Mutter (Dat.) ein Buch (Akk.).",
            "Sie haben uns Süßigkeiten gegeben.",
            "Ich möchte es Ihnen schenken.",
            practice=[
                ("Ich schenke ___ Bruder ein Buch.", ["meinem", "meinen", "mein"]),
                ("Sie gibt ___ Kindern Süßigkeiten.", ["den", "die", "der"]),
            ],
        ),
        grammar(
            "als ile geçmişte bir kez",
            "Geçmişte bir kez olan olay ya da bir dönem (çocukluk) için als kullanılır; fiil sona gider.",
            "Als ich klein war, … · Als ich nach Köln kam, …",
            "Als ich klein war, sind wir jedes Jahr nach Izmir geflogen.",
            "Als ich zehn war, hat mir meine Oma eine Puppe geschenkt.",
            practice=[
                ("___ ich Kind war, hatten wir keinen Fernseher.", ["Als", "Wenn", "Wann"]),
                ("Als er nach Deutschland ___, sprach er kein Deutsch.", ["kam", "kam er", "kommt"]),
            ],
        ),
    ],
    "words": [
        word("Plätzchen", N, "kurabiye (Noel)", "kleine, süße Kekse, besonders zu Weihnachten",
             [("Wir backen Plätzchen.", "Kurabiye pişiriyoruz."),
              ("Möchtest du ein Plätzchen?", "Bir kurabiye ister misin?")],
             [],
             article="das", plural="die Plätzchen"),
        word("Adventskranz", M, "advent çelengi", "ein Kranz aus Tannenzweigen mit vier Kerzen für die Wochen vor Weihnachten",
             [("Am Sonntag zünden wir die erste Kerze am Adventskranz an.", "Pazar günü çelengin ilk mumunu yakıyoruz."),
              ("Der Adventskranz steht auf dem Tisch.", "Advent çelengi masanın üstünde.")],
             [],
             article="der", plural="die Adventskränze"),
        word("Heiligabend", M, "Noel arifesi", "der Abend des 24. Dezember",
             [("Am Heiligabend gibt es Geschenke.", "Noel arifesinde hediyeler verilir."),
              ("Was esst ihr an Heiligabend?", "Noel arifesinde ne yiyorsunuz?")],
             [],
             article="der", plural="—"),
        word("gespannt", "Adjektiv", "merakla bekleyen", "neugierig darauf, was passieren wird",
             [("Ich bin gespannt auf das Ergebnis.", "Sonucu merakla bekliyorum."),
              ("Die Kinder waren sehr gespannt.", "Çocuklar meraktan çatlıyordu.")],
             ["gespannt sein auf"]),
        word("Weihnachtsbaum", M, "Noel ağacı", "ein Tannenbaum, den man zu Weihnachten schmückt",
             [("Wir schmücken den Weihnachtsbaum.", "Noel ağacını süslüyoruz."),
              ("Unter dem Weihnachtsbaum liegen Geschenke.", "Noel ağacının altında hediyeler var.")],
             [],
             article="der", plural="die Weihnachtsbäume"),
        word("Geschenk", N, "hediye", "etwas, das man jemandem gibt, ohne Geld dafür zu nehmen",
             [("Das ist ein Geschenk für dich.", "Bu senin için bir hediye."),
              ("Die Geschenke waren klein.", "Hediyeler küçüktü.")],
             [],
             article="das", plural="die Geschenke"),
        word("Zuckerfest", N, "Ramazan Bayramı, Şeker Bayramı", "das Fest am Ende des Fastenmonats Ramadan",
             [("Zum Zuckerfest besuchen wir die Familie.", "Şeker Bayramı'nda aileyi ziyaret ediyoruz."),
              ("Frohes Zuckerfest!", "İyi bayramlar!")],
             [],
             article="das", plural="die Zuckerfeste"),
        word("Verwandte", F, "akraba", "eine Person aus der Familie, z. B. Onkel, Tante, Cousine",
             [("Wir haben alle Verwandten besucht.", "Bütün akrabaları ziyaret ettik."),
              ("Er hat viele Verwandte in der Türkei.", "Türkiye'de çok akrabası var.")],
             [],
             "Sıfat gibi çekimlenir: ein Verwandter, eine Verwandte.",
             article="die", plural="die Verwandten"),
        word("aufbewahren", "Verb", "saklamak, muhafaza etmek", "etwas an einem sicheren Ort behalten",
             [("Ich habe das Geld für dich aufbewahrt.", "Parayı senin için sakladım."),
              ("Bewahren Sie die Quittung gut auf.", "Fişi iyi saklayın.")],
             [],
             auxiliary="hat", past_participle="aufbewahrt"),
        word("Dose", F, "kutu (teneke)", "ein kleiner Behälter aus Metall mit Deckel",
             [("Die Plätzchen sind in der Dose.", "Kurabiyeler kutuda."),
              ("eine Dose Tomaten", "bir kutu domates")],
             [],
             article="die", plural="die Dosen"),
        word("Zimtstern", M, "tarçınlı yıldız kurabiye", "ein Weihnachtsplätzchen in Sternform mit Zimt",
             [("Zimtsterne sind meine Lieblingsplätzchen.", "Tarçınlı yıldızlar en sevdiğim kurabiyeler."),
              ("Sie backt jedes Jahr Zimtsterne.", "Her yıl tarçınlı yıldız kurabiye yapıyor.")],
             [],
             article="der", plural="die Zimtsterne"),
        word("gerührt", "Adjektiv", "duygulanmış", "emotional, weil jemand sehr nett war",
             [("Ich war sehr gerührt.", "Çok duygulandım."),
              ("Sie war zu Tränen gerührt.", "Gözleri yaşaracak kadar duygulandı.")],
             []),
        word("Baklava", F, "baklava", "ein süßes Gebäck aus dünnem Teig, Nüssen und Sirup",
             [("Meine Mutter macht die beste Baklava.", "En iyi baklavayı annem yapar."),
              ("Baklava ist sehr süß.", "Baklava çok tatlıdır.")],
             [],
             "Almancada hem „die“ hem „das Baklava“ kullanılır.",
             article="die", plural="die Baklavas"),
        word("Tausch", M, "takas, değiş tokuş", "wenn man etwas gibt und dafür etwas anderes bekommt",
             [("Das ist ein guter Tausch.", "Bu iyi bir takas."),
              ("Wir machen einen Tausch.", "Değiş tokuş yapalım.")],
             [],
             article="der", plural="die Tausche"),
        word("schmücken", "Verb", "süslemek", "etwas schön machen mit Lichtern, Blumen usw.",
             [("Die Straßen sind mit Lichtern geschmückt.", "Sokaklar ışıklarla süslenmiş."),
              ("Wir schmücken den Baum.", "Ağacı süslüyoruz.")],
             [],
             auxiliary="hat", past_participle="geschmückt"),
        word("Erinnerung", F, "anı, hatıra", "etwas, an das man sich aus der Vergangenheit erinnert",
             [("Ich habe schöne Erinnerungen an meine Kindheit.", "Çocukluğuma dair güzel anılarım var."),
              ("Das Foto ist eine Erinnerung an den Urlaub.", "Fotoğraf tatilden bir hatıra.")],
             ["Erinnerungen an"],
             article="die", plural="die Erinnerungen"),
        word("backen", "Verb", "(fırında) pişirmek", "Kuchen, Brot oder Plätzchen im Ofen machen",
             [("Ich backe jedes Jahr Zimtsterne.", "Her yıl tarçınlı kurabiye yaparım."),
              ("Wir haben einen Kuchen gebacken.", "Bir kek yaptık.")],
             [], auxiliary="hat", past_participle="gebacken"),
        word("beschließen", "Verb", "karar vermek", "sich entscheiden, etwas zu tun",
             [("Sie beschließt, ihre Oma anzurufen.", "Büyükannesini aramaya karar veriyor."),
              ("Wir haben beschlossen umzuziehen.", "Taşınmaya karar verdik.")],
             [], auxiliary="hat", past_participle="beschlossen"),
        word("Kerze", F, "mum", "ein Stück Wachs mit einem Docht, das Licht gibt",
             [("Wir zünden eine Kerze an.", "Bir mum yakıyoruz."),
              ("Das Zimmer ist voller Kerzen.", "Oda mumlarla dolu.")],
             [], article="die", plural="die Kerzen"),
        word("Weihnachten", N, "Noel", "das christliche Fest am 24., 25. und 26. Dezember",
             [("Frohe Weihnachten!", "Mutlu Noeller!"),
              ("Wie habt ihr Weihnachten gefeiert?", "Noel'i nasıl kutladınız?")],
             [],
             "Genellikle artikelsiz kullanılır.",
             article="das", plural="die Weihnachten"),
    ],
    "questions": [
        listening_q("Als ich klein war, mussten wir an Heiligabend in der Küche warten, bis das Glöckchen klingelte.",
                    "Wo mussten die Kinder warten?", ["In der Küche", "Im Wohnzimmer", "Im Garten"]),
        listening_q("Zum Zuckerfest haben uns die Großeltern immer Süßigkeiten und ein bisschen Geld gegeben.",
                    "Was haben die Großeltern geschenkt?", ["Süßigkeiten und Geld", "Bücher", "Kleider"]),
        dictation_q("Als Kind hatte ich nicht viele Geschenke."),
        vocab_q("Zu Weihnachten schmückt man den ___.", ["Weihnachtsbaum", "Adventskranz", "Tausch"]),
        vocab_q("Onkel, Tanten und Cousins sind ___.", ["Verwandte", "Geschenke", "Erinnerungen"]),
        vocab_q("Ich bin sehr ___, was in dem Paket ist!", ["gespannt", "gerührt", "geschmückt"]),
        vocab_q("Die Plätzchen sind in einer alten ___.", ["Dose", "Erinnerung", "Baklava"]),
        vocab_q("Sie hat mir ihr Lieblingsbuch geschenkt. Ich war sehr ___.", ["gerührt", "gespannt", "zufrieden"]),
        vocab_q("Am Ende des Ramadan feiert man das ___.", ["Zuckerfest", "Weihnachten", "Heiligabend"]),
        grammar_q("Früher ___ wir jeden Sonntag in die Kirche gehen.", ["mussten", "müssen", "musste"]),
        grammar_q("Ich gebe ___ Freundin ein Geschenk.", ["meiner", "meine", "meinen"]),
        grammar_q("___ ich 2015 nach Köln kam, war alles neu.", ["Als", "Wenn", "Wann"]),
        build_q("Präteritum yap: Ich bin müde und habe keine Zeit.", "Ich war müde und hatte keine Zeit."),
        build_q("Cümle kur: ich / schenken / meine Mutter / Blumen", "Ich schenke meiner Mutter Blumen."),
        speaking_q("Welches Fest feierst du am liebsten? Wie hast du es als Kind gefeiert?",
                   "Präteritum (war, hatte, musste) ve als ile çocukluk anılarını anlatır."),
    ],
}

U7 = {
    "order": 7,
    "level": "A2",
    "title": "Medya ve teknoloji",
    "theme_tag": "media",
    "story": """
Ayla arbeitet jetzt seit drei Monaten im Verlag, und sie braucht einen neuen [[Laptop]]. Ihr alter ist sieben Jahre alt und so langsam, dass sie jeden Morgen erst einen Kaffee kocht, während er [[startet|starten]]. Am Samstag geht sie mit Emre in einen großen [[Elektronikmarkt]].

Emre kennt sich gut mit Technik aus. Er arbeitet als [[Programmierer]] und liest jeden Tag [[Testberichte|Testbericht]].

„Für deine Arbeit brauchst du einen guten [[Bildschirm]]“, sagt er. „Und viel [[Speicher]], weil deine Grafikdateien so groß sind.“

Ein Verkäufer zeigt ihnen drei Modelle. „Dieses hier ist das [[günstigste|günstig]]: 699 Euro. Das zweite ist [[leichter|leicht]] und schneller, aber auch teurer: 1.099 Euro. Und das dritte ist das beste Modell, das wir haben. Es hat den größten Bildschirm und den [[stärksten|stark]] [[Prozessor]]. Es kostet 1.899 Euro.“

Ayla schluckt. „Das ist mehr als ein Monatsgehalt!“

„Brauchst du wirklich das teuerste?“, fragt Emre. „Das zweite ist fast so gut wie das dritte. Der Bildschirm ist ein bisschen kleiner, aber die Farben sind genauso gut. Und es ist viel leichter. Das ist [[praktischer|praktisch]], wenn du es jeden Tag ins Büro trägst.“

Ayla probiert die [[Tastatur]] aus. Sie ist angenehm, leiser als bei ihrem alten Laptop. Sie öffnet ein Grafikprogramm, und es startet sofort.

„Und der Akku?“, fragt sie den Verkäufer.

„Der hält etwa zehn Stunden. Bei dem teureren Modell sind es nur acht, weil der Bildschirm mehr [[Strom]] braucht.“

Das entscheidet. Ayla nimmt das zweite Modell. Der Verkäufer bietet ihr noch eine [[Versicherung]] für 149 Euro an. „Brauche ich die?“, flüstert sie Emre zu.

„Nein. Du hast zwei Jahre [[Garantie]]. Das reicht.“

Zu Hause [[installiert|installieren]] Emre die wichtigsten Programme. Dann zeigt er ihr, wie sie ihre alten Dateien in die [[Cloud]] [[hochladen]] kann.

„Und was machst du jetzt mit dem alten Laptop?“, fragt er.

Ayla überlegt. „Frau Schulz möchte lernen, wie man [[Videoanrufe|Videoanruf]] macht. Ihre Enkel wohnen in Kanada. Für Videoanrufe ist er noch gut genug.“

Am nächsten Sonntag sitzt Frau Schulz zum ersten Mal vor einem Bildschirm und winkt ihren Enkeln in Toronto zu. Sie ist so glücklich, dass sie fast weint. Der alte, langsame Laptop hat vielleicht die wichtigste Aufgabe seines Lebens gefunden.
""",
    "grammar": [
        grammar(
            "Komparativ",
            "Karşılaştırmada sıfata -er eklenir ve als kullanılır. Kısa sıfatlarda a, o, u çoğunlukla umlaut alır.",
            "schnell → schneller · groß → größer · gut → besser · viel → mehr · … als …",
            "Das zweite ist leichter und schneller, aber auch teurer.",
            "Die Tastatur ist leiser als bei ihrem alten Laptop.",
            practice=[
                ("Mein Laptop ist ___ als deiner.", ["schneller", "schnellerer", "mehr schnell"]),
                ("Dieser Bildschirm ist ___ als der andere.", ["größer", "groser", "großer"]),
            ],
        ),
        grammar(
            "Superlativ",
            "En üstünlük am -sten ile ya da isimden önce der/die/das -ste ile yapılır.",
            "am schnellsten · der schnellste Laptop · gut → am besten · groß → am größten",
            "Das ist das beste Modell.",
            "Es hat den größten Bildschirm.",
            practice=[
                ("Dieses Modell ist am ___.", ["günstigsten", "günstigste", "günstiger"]),
                ("Das ist der ___ Laptop im Geschäft.", ["teuerste", "teuersten", "teurer"]),
            ],
        ),
        grammar(
            "so … wie / als",
            "Eşitlik so … wie (ya da genauso … wie) ile, farklılık Komparativ + als ile anlatılır.",
            "genauso gut wie · nicht so schnell wie · besser als",
            "Das zweite ist fast so gut wie das dritte.",
            "Die Farben sind genauso gut.",
            practice=[
                ("Der Laptop ist genauso teuer ___ das Handy.", ["wie", "als", "so"]),
                ("Mein Handy ist neuer ___ deins.", ["als", "wie", "so"]),
            ],
        ),
    ],
    "words": [
        word("Laptop", M, "dizüstü bilgisayar", "ein kleiner Computer, den man mitnehmen kann",
             [("Mein Laptop ist zu langsam.", "Dizüstü bilgisayarım çok yavaş."),
              ("Ich arbeite am Laptop.", "Dizüstünde çalışıyorum.")],
             [],
             article="der", plural="die Laptops"),
        word("Elektronikmarkt", M, "elektronik mağazası", "ein großes Geschäft für Computer, Handys und Fernseher",
             [("Wir gehen in den Elektronikmarkt.", "Elektronik mağazasına gidiyoruz."),
              ("Im Elektronikmarkt gibt es Angebote.", "Elektronik mağazasında kampanyalar var.")],
             [],
             article="der", plural="die Elektronikmärkte"),
        word("Programmierer", M, "programcı", "eine Person, die Computerprogramme schreibt",
             [("Mein Bruder ist Programmierer.", "Kardeşim programcı."),
              ("Die Firma sucht Programmierer.", "Şirket programcı arıyor.")],
             [],
             "Kadın: die Programmiererin.",
             article="der", plural="die Programmierer"),
        word("Testbericht", M, "test raporu, inceleme", "ein Text, der zeigt, wie gut ein Produkt ist",
             [("Ich lese immer Testberichte vor dem Kauf.", "Almadan önce hep incelemeleri okurum."),
              ("Der Testbericht ist sehr positiv.", "İnceleme çok olumlu.")],
             [],
             article="der", plural="die Testberichte"),
        word("Bildschirm", M, "ekran", "der Teil eines Computers oder Fernsehers, auf dem man Bilder sieht",
             [("Der Bildschirm ist sehr groß.", "Ekran çok büyük."),
              ("Schau nicht so lange auf den Bildschirm.", "Ekrana bu kadar uzun bakma.")],
             [],
             article="der", plural="die Bildschirme"),
        word("Speicher", M, "hafıza, depolama", "der Platz in einem Computer für Dateien",
             [("Mein Handy hat zu wenig Speicher.", "Telefonumun hafızası çok az."),
              ("Der Speicher ist voll.", "Depolama dolu.")],
             [],
             article="der", plural="die Speicher"),
        word("günstig", "Adjektiv", "uygun fiyatlı", "nicht teuer",
             [("Das ist das günstigste Modell.", "Bu en uygun fiyatlı model."),
              ("Im Ausverkauf ist alles günstiger.", "İndirimde her şey daha ucuz.")],
             []),
        word("stark", "Adjektiv", "güçlü", "mit viel Kraft oder Leistung",
             [("Der Laptop hat einen starken Prozessor.", "Dizüstünün güçlü bir işlemcisi var."),
              ("Der Kaffee ist sehr stark.", "Kahve çok sert.")],
             [],
             "stark → stärker → am stärksten."),
        word("Prozessor", M, "işlemci", "der wichtigste Chip in einem Computer",
             [("Der neue Prozessor ist sehr schnell.", "Yeni işlemci çok hızlı."),
              ("Welchen Prozessor hat das Handy?", "Telefonda hangi işlemci var?")],
             [],
             article="der", plural="die Prozessoren"),
        word("praktisch", "Adjektiv", "kullanışlı, pratik", "so, dass es im Alltag gut nützlich ist",
             [("Ein leichter Laptop ist praktischer.", "Hafif bir dizüstü daha kullanışlı."),
              ("Das ist eine praktische Tasche.", "Bu pratik bir çanta.")],
             []),
        word("Tastatur", F, "klavye", "die Tasten, mit denen man auf einem Computer schreibt",
             [("Die Tastatur ist sehr leise.", "Klavye çok sessiz."),
              ("Auf der deutschen Tastatur gibt es ä, ö und ü.", "Almanca klavyede ä, ö ve ü var.")],
             [],
             article="die", plural="die Tastaturen"),
        word("starten", "Verb", "açılmak, başlamak", "anfangen zu laufen (Computer, Motor)",
             [("Der Laptop startet sofort.", "Dizüstü hemen açılıyor."),
              ("Das Auto startet nicht.", "Araba çalışmıyor.")],
             [], auxiliary="hat", past_participle="gestartet"),
        word("Strom", M, "elektrik (akımı)", "elektrische Energie",
             [("Der große Bildschirm braucht mehr Strom.", "Büyük ekran daha çok elektrik harcıyor."),
              ("Heute gibt es keinen Strom.", "Bugün elektrik yok.")],
             [], article="der", plural="—"),
        word("leicht", "Adjektiv", "hafif; kolay", "mit wenig Gewicht; nicht schwer",
             [("Das zweite Modell ist leichter.", "İkinci model daha hafif."),
              ("Die Aufgabe ist leicht.", "Görev kolay.")],
             []),
        word("Versicherung", F, "sigorta", "ein Vertrag, der bei einem Schaden das Geld bezahlt",
             [("Brauche ich eine Versicherung für das Handy?", "Telefon için sigortaya ihtiyacım var mı?"),
              ("Die Versicherung ist zu teuer.", "Sigorta çok pahalı.")],
             [],
             article="die", plural="die Versicherungen"),
        word("Garantie", F, "garanti", "das Versprechen, dass ein Produkt repariert wird, wenn es kaputtgeht",
             [("Der Laptop hat zwei Jahre Garantie.", "Dizüstünün iki yıl garantisi var."),
              ("Ist das noch in der Garantie?", "Bu hâlâ garantide mi?")],
             [],
             article="die", plural="die Garantien"),
        word("installieren", "Verb", "kurmak, yüklemek", "ein Programm auf einen Computer bringen",
             [("Ich installiere ein neues Programm.", "Yeni bir program kuruyorum."),
              ("Hast du die App installiert?", "Uygulamayı yükledin mi?")],
             [],
             auxiliary="hat", past_participle="installiert"),
        word("Cloud", F, "bulut", "ein Speicher im Internet für Dateien",
             [("Meine Fotos sind in der Cloud.", "Fotoğraflarım bulutta."),
              ("Speicher die Datei in der Cloud.", "Dosyayı buluta kaydet.")],
             [],
             article="die", plural="die Clouds"),
        word("hochladen", "Verb", "yüklemek (internete)", "Dateien vom Computer ins Internet schicken",
             [("Ich lade die Fotos hoch.", "Fotoğrafları yüklüyorum."),
              ("Hast du das Video hochgeladen?", "Videoyu yükledin mi?")],
             [],
             "Tersi „herunterladen“dır.",
             auxiliary="hat", past_participle="hochgeladen"),
        word("Videoanruf", M, "görüntülü arama", "ein Telefonanruf, bei dem man sich auch sieht",
             [("Ich mache einen Videoanruf mit meiner Familie.", "Ailemle görüntülü görüşüyorum."),
              ("Videoanrufe sind kostenlos.", "Görüntülü aramalar ücretsiz.")],
             [],
             article="der", plural="die Videoanrufe"),
    ],
    "questions": [
        listening_q("Das neue Handy ist leichter als das alte, aber der Akku hält nicht so lange.",
                    "Was ist beim neuen Handy schlechter?", ["Der Akku", "Das Gewicht", "Der Bildschirm"]),
        listening_q("Dieses Modell ist am günstigsten, aber das andere hat den größten Speicher.",
                    "Welches Modell hat den größten Speicher?", ["Das andere", "Das günstigste", "Keins"]),
        dictation_q("Mein neuer Laptop ist schneller als der alte."),
        vocab_q("Auf dem ___ sieht man die Bilder.", ["Bildschirm", "Speicher", "Akku"]),
        vocab_q("Mit der ___ schreibt man am Computer.", ["Tastatur", "Garantie", "Cloud"]),
        vocab_q("Der Laptop ist kaputt, aber er hat noch ___.", ["Garantie", "Versicherung", "Speicher"]),
        vocab_q("Meine Fotos speichere ich in der ___.", ["Cloud", "Tastatur", "Programmierer"]),
        vocab_q("Ich habe zu wenig ___. Ich muss Dateien löschen.", ["Speicher", "Akku", "Prozessor"]),
        vocab_q("Das Handy ist nicht teuer. Es ist sehr ___.", ["günstig", "stark", "langsam"]),
        grammar_q("Der Zug ist ___ als das Auto.", ["schneller", "schnellste", "am schnellsten"]),
        grammar_q("Welcher Laptop ist am ___?", ["besten", "gutesten", "besser"]),
        grammar_q("Mein Handy ist genauso alt ___ deins.", ["wie", "als", "so"]),
        build_q("Karşılaştır: Berlin / groß / Köln (Komparativ)", "Berlin ist größer als Köln."),
        build_q("Superlativ yap: Das ist ein guter Laptop. → Das ist der …", "Das ist der beste Laptop."),
        speaking_q("Vergleich zwei Geräte, die du benutzt (z. B. Handy und Laptop). Welches ist praktischer, schneller, teurer?",
                   "Komparativ, Superlativ ve so … wie ile karşılaştırma yapar."),
    ],
}

U8 = {
    "order": 8,
    "level": "A2",
    "title": "Resmî dairede",
    "theme_tag": "bureaucracy",
    "story": """
Nach dem Umzug muss Ayla sich in Köln-Ehrenfeld [[ummelden]]. In Deutschland muss man innerhalb von zwei Wochen zum [[Bürgeramt]] gehen, wenn man eine neue [[Adresse]] hat. Ayla hat das vergessen — jetzt sind es schon fünf Wochen.

Online gibt es keine freien Termine. Frau Schulz gibt ihr einen [[Tipp]]: „Wenn Sie morgens um halb acht da sind, bekommen Sie oft einen Termin ohne [[Anmeldung]].“

Am Dienstag steht Ayla um 7:25 Uhr vor dem Bürgeramt. Zwölf Leute sind schon da. Um acht Uhr öffnet die Tür, und sie zieht eine [[Nummer]]: 14.

Im [[Wartebereich]] setzt sie sich neben eine ältere Frau mit einem dicken [[Ordner]]. „Wissen Sie, wie lange es ungefähr dauert?“, fragt Ayla.

„Das hängt davon ab, ob alle ihre Papiere dabei haben“, sagt die Frau. „Letztes Mal habe ich drei Stunden gewartet.“

Ayla wird nervös. Hat sie alles? Sie öffnet ihre Tasche: [[Personalausweis]], Mietvertrag … und die [[Wohnungsgeberbestätigung]]? Sie sucht. Da ist sie, zum Glück.

Um 9:40 Uhr leuchtet ihre Nummer auf dem Bildschirm. Zimmer 3. Ein [[Beamter|Beamte]] mit [[Brille]] sitzt hinter einem Schreibtisch.

„Guten Morgen. Ich möchte mich ummelden.“

„Ihren Ausweis und die Wohnungsgeberbestätigung, bitte.“ Er tippt etwas. „Sie sind schon vor fünf Wochen umgezogen?“

„Ja … ich weiß nicht, ob das ein Problem ist.“

„Eigentlich [[gilt|gelten]] eine [[Frist]] von zwei Wochen. Theoretisch kann es ein [[Bußgeld]] geben.“ Er schaut sie an. „Aber heute nicht. Ich hatte auch einmal Umzugsstress.“

Ayla atmet [[erleichtert]] aus. „Danke! Können Sie mir noch sagen, wann ich die neue Adresse im Ausweis bekomme?“

„Sofort.“ Er klebt einen kleinen [[Aufkleber]] auf die [[Rückseite]]. „Fertig. Wenn Sie ein Auto haben, müssen Sie die Adresse noch bei der [[Zulassungsstelle]] ändern.“

„Ich habe kein Auto, nur ein Fahrrad.“

Er lächelt. „Dann sind Sie fertig. Schönen Tag noch!“

Draußen scheint die Sonne. Ayla ruft Emre an. „Ich wollte nur fragen, ob du dich auch schon umgemeldet hast. Du bist doch im März umgezogen.“

Lange Pause am Telefon. „Ich … wusste nicht, dass man das muss.“

Ayla lacht. „Dann [[stell|stellen]] dir morgen den Wecker auf sechs Uhr. Und vergiss die Wohnungsgeberbestätigung nicht!“
""",
    "grammar": [
        grammar(
            "Dolaylı soru: ob",
            "Evet/hayır sorularını dolaylı sorarken ob kullanılır. Fiil cümlenin sonuna gider.",
            "Wissen Sie, ob …? · Ich weiß nicht, ob …",
            "Ich weiß nicht, ob das ein Problem ist.",
            "Ich wollte nur fragen, ob du dich schon umgemeldet hast.",
            practice=[
                ("Ich weiß nicht, ___ das Amt heute geöffnet ist.", ["ob", "dass", "wenn"]),
                ("Können Sie mir sagen, ob ich hier richtig ___?", ["bin", "bin ich", "sein"]),
            ],
        ),
        grammar(
            "Dolaylı soru: W-soruları",
            "Soru kelimesiyle başlayan soruları kibarca sorarken soru kelimesi kalır, fiil sona gider.",
            "Wissen Sie, wie lange …? · Können Sie mir sagen, wann …?",
            "Wissen Sie, wie lange es ungefähr dauert?",
            "Können Sie mir sagen, wann ich die neue Adresse bekomme?",
            practice=[
                ("Wissen Sie, wo das Zimmer 3 ___?", ["ist", "ist es", "sein"]),
                ("Können Sie mir sagen, ___ das kostet?", ["wie viel", "ob", "dass"]),
            ],
        ),
        grammar(
            "wenn ile koşul",
            "Bir koşulu wenn ile anlatırız; yan cümlede fiil sona gider. Yan cümle başta gelirse ana cümle fiille başlar.",
            "Wenn + … + fiil, fiil + özne …",
            "Wenn Sie morgens um halb acht da sind, bekommen Sie oft einen Termin.",
            "Wenn Sie ein Auto haben, müssen Sie die Adresse ändern.",
            practice=[
                ("Wenn du Zeit ___, komm mit!", ["hast", "hast du", "haben"]),
                ("Wenn es regnet, ___ wir zu Hause.", ["bleiben", "wir bleiben", "bleiben wir"]),
            ],
        ),
    ],
    "words": [
        word("ummelden", "Verb", "adres değişikliği bildirmek", "einem Amt sagen, dass man eine neue Adresse hat",
             [("Ich muss mich ummelden.", "Adres değişikliği bildirmem lazım."),
              ("Hast du dich schon umgemeldet?", "Adresini değiştirdin mi?")],
             ["sich ummelden"],
             auxiliary="hat", past_participle="umgemeldet"),
        word("Bürgeramt", N, "nüfus müdürlüğü, vatandaşlık bürosu", "ein Amt der Stadt für Ausweise, Adressen usw.",
             [("Das Bürgeramt öffnet um acht.", "Vatandaşlık bürosu sekizde açılıyor."),
              ("Ich habe einen Termin beim Bürgeramt.", "Vatandaşlık bürosunda randevum var.")],
             ["beim Bürgeramt"],
             article="das", plural="die Bürgerämter"),
        word("Adresse", F, "adres", "die Straße, Hausnummer und Stadt, wo man wohnt",
             [("Wie ist Ihre Adresse?", "Adresiniz nedir?"),
              ("Ich habe eine neue Adresse.", "Yeni bir adresim var.")],
             [],
             article="die", plural="die Adressen"),
        word("Tipp", M, "ipucu, öneri", "ein nützlicher Rat",
             [("Danke für den Tipp!", "İpucu için teşekkürler!"),
              ("Hast du einen Tipp für mich?", "Bana bir önerin var mı?")],
             [],
             article="der", plural="die Tipps"),
        word("Anmeldung", F, "kayıt, randevu", "das offizielle Eintragen für einen Termin, Kurs oder Wohnort",
             [("Ohne Anmeldung geht es nicht.", "Kayıtsız olmaz."),
              ("Die Anmeldung ist online möglich.", "Kayıt internetten yapılabiliyor.")],
             [],
             article="die", plural="die Anmeldungen"),
        word("Nummer", F, "numara, sıra numarası", "eine Zahl, z. B. für die Reihenfolge beim Warten",
             [("Ziehen Sie bitte eine Nummer.", "Lütfen sıra numarası alın."),
              ("Meine Nummer ist 14.", "Numaram 14.")],
             ["eine Nummer ziehen"],
             article="die", plural="die Nummern"),
        word("Ordner", M, "klasör", "eine Mappe, in der man Papiere sammelt",
             [("Alle Dokumente sind im Ordner.", "Bütün belgeler klasörde."),
              ("Sie hatte einen dicken Ordner dabei.", "Yanında kalın bir klasör vardı.")],
             [],
             "Bilgisayarda „dosya klasörü“ anlamına da gelir.",
             article="der", plural="die Ordner"),
        word("Personalausweis", M, "kimlik kartı", "ein offizielles Dokument mit Foto, das zeigt, wer man ist",
             [("Haben Sie Ihren Personalausweis dabei?", "Kimlik kartınız yanınızda mı?"),
              ("Mein Personalausweis ist abgelaufen.", "Kimliğimin süresi doldu.")],
             [],
             "Kısaca „Ausweis“ denir.",
             article="der", plural="die Personalausweise"),
        word("Wohnungsgeberbestätigung", F, "ev sahibi onay belgesi", "ein Formular vom Vermieter, das zeigt, dass man in der Wohnung wohnt",
             [("Für die Anmeldung brauchen Sie die Wohnungsgeberbestätigung.", "Kayıt için ev sahibi onay belgesi gerekiyor."),
              ("Der Vermieter hat mir die Wohnungsgeberbestätigung geschickt.", "Ev sahibi bana onay belgesini gönderdi.")],
             [],
             "Almanya'da adres kaydı için zorunludur.",
             article="die", plural="die Wohnungsgeberbestätigungen"),
        word("gelten", "Verb", "geçerli olmak", "richtig oder gültig sein",
             [("Die Regel gilt für alle.", "Kural herkes için geçerli."),
              ("Das Ticket gilt einen Tag.", "Bilet bir gün geçerli.")],
             [],
             "Düzensizdir: es gilt.",
             auxiliary="hat", past_participle="gegolten"),
        word("Frist", F, "süre, son tarih", "die Zeit, bis wann man etwas machen muss",
             [("Die Frist ist zwei Wochen.", "Süre iki hafta."),
              ("Ich habe die Frist verpasst.", "Son tarihi kaçırdım.")],
             ["eine Frist verpassen"],
             article="die", plural="die Fristen"),
        word("Bußgeld", N, "para cezası", "Geld, das man als Strafe bezahlen muss",
             [("Für zu schnelles Fahren gibt es ein Bußgeld.", "Hız yapmanın cezası var."),
              ("Er musste fünfzig Euro Bußgeld zahlen.", "Elli avro ceza ödemek zorunda kaldı.")],
             [],
             article="das", plural="die Bußgelder"),
        word("erleichtert", "Adjektiv", "rahatlamış", "froh, weil ein Problem vorbei ist",
             [("Ich bin sehr erleichtert.", "Çok rahatladım."),
              ("Sie atmet erleichtert aus.", "Rahatlayarak nefes veriyor.")],
             []),
        word("Zulassungsstelle", F, "araç tescil dairesi", "ein Amt, wo man Autos anmeldet",
             [("Ich muss zur Zulassungsstelle.", "Tescil dairesine gitmem lazım."),
              ("Die Zulassungsstelle ist am Stadtrand.", "Tescil dairesi şehrin dışında.")],
             [],
             article="die", plural="die Zulassungsstellen"),
        word("stellen", "Verb", "koymak, kurmak (saat)", "etwas aufrecht an einen Ort tun; eine Uhr einstellen",
             [("Stell den Wecker auf sechs Uhr.", "Çalar saati altıya kur."),
              ("Ich stelle die Flasche auf den Tisch.", "Şişeyi masaya koyuyorum.")],
             ["den Wecker stellen"],
             auxiliary="hat", past_participle="gestellt"),
        word("Beamte", M, "memur", "eine Person, die für den Staat arbeitet",
             [("Der Beamte war sehr freundlich.", "Memur çok nazikti."),
              ("Sie ist Beamtin bei der Stadt.", "Belediyede memur.")],
             [],
             "Sıfat gibi çekimlenir: ein Beamter, der Beamte.",
             article="der", plural="die Beamten"),
        word("Aufkleber", M, "etiket, çıkartma", "ein kleines Papier, das klebt",
             [("Er klebt einen Aufkleber auf den Ausweis.", "Kimliğe bir etiket yapıştırıyor."),
              ("Auf meinem Laptop sind viele Aufkleber.", "Laptopumda bir sürü çıkartma var.")],
             [],
             article="der", plural="die Aufkleber"),
        word("Brille", F, "gözlük", "zwei Gläser in einem Rahmen, die man vor den Augen trägt",
             [("Er trägt eine Brille.", "Gözlük takıyor."),
              ("Ich brauche eine neue Brille.", "Yeni bir gözlüğe ihtiyacım var.")],
             [], article="die", plural="die Brillen"),
        word("Rückseite", F, "arka yüz", "die hintere Seite von etwas",
             [("Der Aufkleber ist auf der Rückseite.", "Etiket arka yüzde."),
              ("Lesen Sie auch die Rückseite.", "Arka yüzü de okuyun.")],
             [], article="die", plural="die Rückseiten"),
        word("Wartebereich", M, "bekleme alanı", "ein Platz, wo man wartet",
             [("Bitte setzen Sie sich in den Wartebereich.", "Lütfen bekleme alanına oturun."),
              ("Der Wartebereich war voll.", "Bekleme alanı doluydu.")],
             [], article="der", plural="die Wartebereiche"),
    ],
    "questions": [
        listening_q("Wenn Sie umziehen, müssen Sie sich innerhalb von zwei Wochen ummelden.",
                    "Wie lange hat man Zeit für die Ummeldung?", ["Zwei Wochen", "Zwei Monate", "Fünf Wochen"]),
        listening_q("Können Sie mir sagen, ob ich für die Ummeldung meinen Mietvertrag brauche?",
                    "Was möchte die Person wissen?", ["Ob sie den Mietvertrag braucht", "Wo das Amt ist", "Wie viel es kostet"]),
        dictation_q("Wissen Sie, wann das Bürgeramt öffnet?"),
        vocab_q("Für die Ummeldung geht man zum ___.", ["Bürgeramt", "Ordner", "Aufkleber"]),
        vocab_q("Man muss es in zwei Wochen machen. Das ist die ___.", ["Frist", "Nummer", "Adresse"]),
        vocab_q("Wenn man zu schnell fährt, muss man ein ___ bezahlen.", ["Bußgeld", "Gehalt", "Ticket"]),
        vocab_q("Zeigen Sie mir bitte Ihren ___.", ["Personalausweis", "Wecker", "Tipp"]),
        vocab_q("Es gibt kein Problem. Ich bin sehr ___.", ["erleichtert", "nervös", "gespannt"]),
        vocab_q("Im Amt muss man zuerst eine ___ ziehen.", ["Nummer", "Frist", "Anmeldung"]),
        grammar_q("Ich weiß nicht, ___ ich alle Papiere habe.", ["ob", "dass", "wenn"]),
        grammar_q("Können Sie mir sagen, wo der Ausgang ___?", ["ist", "ist er", "sein"]),
        grammar_q("Wenn ich Zeit habe, ___ ich dich.", ["besuche", "ich besuche", "besuchen"]),
        build_q("Dolaylı soru yap: Wann öffnet das Amt? → Wissen Sie, …", "Wissen Sie, wann das Amt öffnet?"),
        build_q("ob ile dolaylı soru yap: Ist das Amt heute geöffnet? → Ich weiß nicht, …", "Ich weiß nicht, ob das Amt heute geöffnet ist."),
        speaking_q("Du musst etwas bei einem Amt erledigen. Welche Fragen stellst du höflich? Was machst du, wenn ein Dokument fehlt?",
                   "ob ve W-soru kelimeleriyle dolaylı sorular ve wenn ile koşul cümleleri kurar."),
    ],
}

UNITS = [U1, U2, U3, U4, U5, U6, U7, U8]
