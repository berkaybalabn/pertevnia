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

M = "Substantiv (maskulin)"
F = "Substantiv (feminin)"

A1 = {
    "level": "A1",
    "title": "Köşedeki kafede",
    "theme_tag": "food-and-drink",
    "story": """
[[Heute|heute]] ist Samstag. Mert und Lena sitzen in einem kleinen Café. Ihr [[Tisch]] steht am Fenster.

Die Kellnerin kommt. „Was möchten Sie [[bestellen]]?“

„Ich nehme einen [[Kaffee]] und ein Stück Apfelkuchen“, sagt Lena.

„Für mich bitte einen Tee. Ich trinke [[gern]] Tee“, sagt Mert.

Der Kuchen ist sehr [[lecker]]. Lena und Mert sprechen über die [[Woche]] und lachen viel.

Dann sagt Mert: „Die [[Rechnung]], bitte!“

„[[Zusammen|zusammen]] oder getrennt?“, fragt die Kellnerin.

„Zusammen. Heute [[bezahle|bezahlen]] ich.“
""",
    "grammar": [
        grammar(
            "Präsens: fiil çekimi",
            "Fiil kökü özneye göre ek alır. Fiil düz cümlede her zaman ikinci sıradadır.",
            "ich -e · du -st · er/sie -t · wir -en",
            "Ich trinke Tee.",
            "Heute bezahle ich.",
        ),
        grammar(
            "möchten ile istek",
            "Kibarca bir şey istemek için kullanılır. İkinci fiil mastar hâlinde sona gider.",
            "özne + möchte + … + mastar",
            "Ich möchte einen Kaffee.",
            "Was möchten Sie bestellen?",
        ),
        grammar(
            "Akkusativ: einen / ein / eine",
            "Nesne durumunda yalnızca eril artikel değişir: ein → einen.",
            "der → den · ein → einen",
            "Ich nehme einen Kaffee.",
            "Ich nehme ein Stück Kuchen.",
        ),
    ],
    "words": [
        word("bestellen", "Verb", "sipariş etmek", "in einem Café oder Restaurant sagen, was man haben möchte",
             [("Wir bestellen zwei Pizzen.", "İki pizza sipariş ediyoruz."),
              ("Hast du schon bestellt?", "Sipariş verdin mi?")],
             ["ein Getränk bestellen", "online bestellen"],
             auxiliary="hat", past_participle="bestellt"),
        word("Rechnung", F, "hesap, fatura", "das Papier, auf dem steht, wie viel man bezahlen muss",
             [("Die Rechnung, bitte!", "Hesap lütfen!"),
              ("Die Rechnung ist zu hoch.", "Hesap çok yüksek.")],
             ["die Rechnung bezahlen", "die Rechnung bringen"],
             article="die", plural="die Rechnungen"),
        word("Kaffee", M, "kahve", "ein heißes, dunkles Getränk aus gerösteten Bohnen",
             [("Möchtest du einen Kaffee?", "Bir kahve ister misin?"),
              ("Der Kaffee ist noch heiß.", "Kahve hâlâ sıcak.")],
             ["Kaffee trinken", "Kaffee kochen"],
             "„Kaffee“ içecek, „Café“ ise mekândır.",
             article="der", plural="die Kaffees"),
        word("bezahlen", "Verb", "ödemek", "Geld für etwas geben",
             [("Kann ich mit Karte bezahlen?", "Kartla ödeyebilir miyim?"),
              ("Er bezahlt den Kuchen.", "Keki o ödüyor.")],
             ["bar bezahlen", "mit Karte bezahlen"],
             auxiliary="hat", past_participle="bezahlt"),
        word("lecker", "Adjektiv", "lezzetli", "so, dass etwas sehr gut schmeckt",
             [("Die Suppe ist wirklich lecker.", "Çorba gerçekten lezzetli."),
              ("Das war ein leckeres Essen.", "Lezzetli bir yemekti.")],
             ["richtig lecker", "lecker aussehen"],
             "Günlük dilde çok yaygındır; resmî metinde „köstlich“ tercih edilebilir."),
        word("Tisch", M, "masa", "ein Möbelstück mit einer flachen Platte, an dem man sitzt",
             [("Der Tisch ist frei.", "Masa boş."),
              ("Ich habe einen Tisch reserviert.", "Bir masa ayırttım.")],
             ["am Tisch sitzen", "den Tisch decken"],
             article="der", plural="die Tische"),
        word("heute", "Adverb", "bugün", "an diesem Tag",
             [("Heute habe ich frei.", "Bugün izinliyim."),
              ("Was kochst du heute?", "Bugün ne pişiriyorsun?")],
             ["heute Morgen", "heute Abend"]),
        word("zusammen", "Adverb", "birlikte, hepsi bir arada", "eine Person mit einer anderen; alles in einem",
             [("Wir lernen zusammen Deutsch.", "Birlikte Almanca öğreniyoruz."),
              ("Das macht zusammen zwölf Euro.", "Toplam on iki avro eder.")],
             ["zusammen bezahlen", "alles zusammen"],
             "Hesabı ayrı ödemek için „getrennt“ denir."),
        word("gern", "Adverb", "severek, memnuniyetle", "mit Freude; so, dass man etwas mag",
             [("Ich lese gern.", "Okumayı severim."),
              ("Kommst du mit? – Ja, gern!", "Geliyor musun? – Evet, memnuniyetle!")],
             ["gern trinken", "sehr gern"],
             "„Sevmek“ anlamı fiilin yanına „gern“ konarak verilir."),
        word("Woche", F, "hafta", "ein Zeitraum von sieben Tagen",
             [("Die Woche war lang.", "Hafta uzundu."),
              ("Ich komme nächste Woche.", "Gelecek hafta geliyorum.")],
             ["nächste Woche", "jede Woche"],
             article="die", plural="die Wochen"),
    ],
    "questions": [
        listening_q("Ich möchte bitte einen Tee und ein Stück Kuchen.",
                    "Was möchte die Person trinken?", ["Tee", "Kaffee", "Saft"]),
        listening_q("Das macht zusammen neun Euro fünfzig.",
                    "Wie viel kostet es?", ["9,50 Euro", "19,50 Euro", "5,90 Euro"]),
        dictation_q("Die Rechnung, bitte!"),
        vocab_q("Der Kuchen schmeckt sehr ___.", ["lecker", "heute", "getrennt"]),
        vocab_q("Kann ich mit Karte ___?", ["bezahlen", "bestellen", "trinken"]),
        vocab_q("Wir sitzen am ___.", ["Tisch", "Kaffee", "Rechnung"]),
        vocab_q("Ich trinke ___ Tee. (severek)", ["gern", "zusammen", "lecker"]),
        grammar_q("Ich nehme ___ Kaffee.", ["einen", "ein", "eine"], "der Kaffee → Akkusativ: einen."),
        build_q("Cümleyi sıraya diz: ich / heute / bezahle (cümle „Heute“ ile başlasın)",
                "Heute bezahle ich.", "Fiil ikinci sırada kalır."),
        build_q("Cümleyi sıraya diz: möchte / ich / bestellen / einen Tee",
                "Ich möchte einen Tee bestellen.", "Mastar cümlenin sonuna gider."),
        speaking_q("Du bist im Café. Bestelle ein Getränk und etwas zu essen.",
                   "möchte veya nehme ile bir içecek ve yiyecek sipariş eder."),
    ],
    "reading": {
        "title": "Der Markt am Sonntag",
        "minutes": 2,
        "content": """
Frau Yıldız geht jeden Sonntag auf den Markt. Der Markt ist neben dem Bahnhof. Sie kauft Äpfel, Brot und Käse.

Der Käsemann kennt sie gut. „Guten Morgen! Wie immer?“, fragt er. Frau Yıldız lacht und sagt: „Ja, wie immer.“

Danach trinkt sie einen Kaffee. Sie sitzt draußen, auch wenn es kalt ist. Um elf Uhr geht sie nach Hause und kocht für ihre Familie.
""",
        "questions": [
            reading_q("Wo ist der Markt?", ["neben dem Bahnhof", "neben der Schule", "im Café"]),
            reading_q("Was bedeutet „Wie immer?“ hier?",
                      ["Sie kauft meistens das Gleiche.", "Sie kommt zum ersten Mal.", "Sie hat kein Geld."]),
            reading_q("Wann geht Frau Yıldız nach Hause?", ["um elf Uhr", "am Abend", "um sieben Uhr"]),
            reading_q("Was macht sie zu Hause?", ["Sie kocht.", "Sie schläft.", "Sie arbeitet im Büro."]),
        ],
    },
}

A2 = {
    "level": "A2",
    "title": "Taşınma günü",
    "theme_tag": "housing",
    "story": """
Letzten Samstag ist Ayla in eine neue Wohnung [[umgezogen|umziehen]]. Um acht Uhr hat ihr Bruder an der Tür geklingelt. „Ich bin da, um zu [[helfen]]!“, hat er gesagt.

Die alte Wohnung war im vierten Stock, und der [[Aufzug]] hat nicht funktioniert. Also haben sie jede [[Kiste]] über die Treppe [[geschleppt|schleppen]]. Das war sehr [[anstrengend]].

Am Mittag hat eine [[Nachbarin]] aus dem neuen Haus Tee und Brötchen gebracht. „Willkommen!“, hat sie gesagt. „Brauchen Sie noch [[Werkzeug]]?“

Am Abend waren alle Möbel da. Ayla hat nur eine Kiste [[ausgepackt|auspacken]]: die mit der Bettwäsche. Dann ist sie [[endlich]] ins Bett gefallen.
""",
    "grammar": [
        grammar(
            "Perfekt",
            "Konuşma dilinde geçmiş zaman. Yardımcı fiil ikinci sırada, Partizip II sondadır.",
            "haben/sein + … + Partizip II",
            "Sie hat eine Kiste ausgepackt.",
            "Er ist spät gekommen.",
        ),
        grammar(
            "sein mi, haben mi?",
            "Yer veya durum değiştirme bildiren fiiller (gehen, kommen, umziehen, fallen) çoğunlukla sein alır.",
            "hareket / değişim → sein",
            "Ayla ist umgezogen.",
            "Wir haben Kisten getragen.",
        ),
        grammar(
            "Ayrılabilen fiiller",
            "Partizip II'de „ge“, ön ek ile kök arasına girer.",
            "ön ek + ge + kök",
            "auspacken → ausgepackt",
            "umziehen → umgezogen",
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
        word("Werkzeug", "Substantiv (neutral)", "alet, takım", "Dinge wie Hammer oder Zange, mit denen man etwas repariert",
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

B1 = {
    "level": "B1",
    "title": "Ev gezmesi",
    "theme_tag": "renting",
    "story": """
Selin sucht seit drei Monaten eine Wohnung in München. Heute hat sie endlich eine [[Besichtigung]]. Vor dem Haus warten schon zwölf andere Leute.

Der [[Vermieter]], Herr Huber, führt sie durch zwei Zimmer. Die Wohnung ist klein, aber [[ruhig]], weil die Fenster zum Hof gehen.

„Wie hoch ist die [[Miete]]?“, fragt Selin.

„900 Euro, dazu kommen die [[Nebenkosten]]. Die [[Kaution]] beträgt drei Monatsmieten.“

Selin weiß, dass das viel Geld ist. Trotzdem will sie sich [[bewerben]], obwohl ihre Chancen nicht groß sind. Sie hat alle Unterlagen dabei und erzählt, dass sie ihre alte Wohnung erst zum Juli [[kündigen]] muss.

Zwei Wochen später klingelt ihr Telefon. „Wenn Sie noch Interesse haben“, sagt Herr Huber, „können wir am Freitag den [[Mietvertrag]] [[unterschreiben]].“
""",
    "grammar": [
        grammar(
            "Nebensatz: weil, dass, obwohl",
            "Yan cümlede çekimli fiil en sona gider.",
            "… , weil/dass/obwohl + özne + … + fiil",
            "Sie ist ruhig, weil die Fenster zum Hof gehen.",
            "Selin weiß, dass das viel Geld ist.",
        ),
        grammar(
            "trotzdem ile obwohl",
            "İkisi de karşıtlık verir. trotzdem ana cümle kurar (fiil ikinci sırada), obwohl yan cümle kurar (fiil sonda).",
            "trotzdem + fiil + özne · obwohl + özne + … + fiil",
            "Es ist teuer. Trotzdem will sie sich bewerben.",
            "Sie bewirbt sich, obwohl es teuer ist.",
        ),
        grammar(
            "wenn ile koşul",
            "Yan cümle başta ise ana cümle fiille başlar.",
            "Wenn …, fiil + özne …",
            "Wenn Sie Interesse haben, können wir unterschreiben.",
        ),
    ],
    "words": [
        word("Besichtigung", F, "(ev, yer) gezme, görme", "ein Termin, bei dem man sich etwas genau ansieht",
             [("Die Besichtigung ist um 17 Uhr.", "Ev gezmesi saat 17'de."),
              ("Nach der Besichtigung hatte ich viele Fragen.", "Gezdikten sonra çok sorum vardı.")],
             ["einen Besichtigungstermin vereinbaren", "zur Besichtigung kommen"],
             article="die", plural="die Besichtigungen"),
        word("Vermieter", M, "ev sahibi (kiraya veren)", "eine Person, die anderen eine Wohnung gegen Geld überlässt",
             [("Mein Vermieter wohnt im Erdgeschoss.", "Ev sahibim zemin katta oturuyor."),
              ("Der Vermieter muss die Heizung reparieren.", "Ev sahibi kaloriferi tamir etmek zorunda.")],
             ["den Vermieter informieren"],
             "Kiracı „der Mieter“; iki sözcüğü karıştırma.",
             article="der", plural="die Vermieter"),
        word("Miete", F, "kira", "das Geld, das man regelmäßig für eine Wohnung bezahlt",
             [("Die Miete ist letztes Jahr gestiegen.", "Kira geçen yıl arttı."),
              ("Ich überweise die Miete am Monatsanfang.", "Kirayı ay başında havale ediyorum.")],
             ["die Miete erhöhen", "zur Miete wohnen"],
             "„Kaltmiete“ yan giderler hariç, „Warmmiete“ dahil kiradır.",
             article="die", plural="die Mieten"),
        word("Nebenkosten", "Substantiv (Plural)", "yan giderler", "Kosten für Wasser, Heizung und Müll zusätzlich zur Miete",
             [("Die Nebenkosten sind sehr hoch.", "Yan giderler çok yüksek."),
              ("Sind die Nebenkosten schon enthalten?", "Yan giderler dahil mi?")],
             ["die Nebenkosten abrechnen", "inklusive Nebenkosten"],
             "Yalnızca çoğul kullanılır.",
             article="die", plural="die Nebenkosten"),
        word("Kaution", F, "depozito", "Geld, das man als Sicherheit zahlt und später zurückbekommt",
             [("Die Kaution beträgt zwei Monatsmieten.", "Depozito iki aylık kira."),
              ("Wir haben die Kaution zurückbekommen.", "Depozitoyu geri aldık.")],
             ["die Kaution hinterlegen", "die Kaution zurückzahlen"],
             article="die", plural="die Kautionen"),
        word("ruhig", "Adjektiv", "sessiz, sakin", "ohne Lärm oder Aufregung",
             [("Wir wohnen in einer ruhigen Straße.", "Sakin bir sokakta oturuyoruz."),
              ("Bleib bitte ruhig.", "Lütfen sakin ol.")],
             ["eine ruhige Lage", "ruhig bleiben"],
             "Konuşmada „ruhig“ cesaretlendirme de katar: „Frag ruhig!“"),
        word("bewerben", "Verb", "başvurmak", "schriftlich oder persönlich zeigen, dass man etwas haben möchte",
             [("Ich bewerbe mich um die Wohnung.", "Daireye başvuruyorum."),
              ("Er hat sich bei einer Bank beworben.", "Bir bankaya başvurdu.")],
             ["sich um eine Wohnung bewerben", "sich bei einer Firma bewerben"],
             "Dönüşlüdür: „sich bewerben um“ (şey), „bei“ (kurum).",
             auxiliary="hat", past_participle="beworben"),
        word("kündigen", "Verb", "(sözleşmeyi) feshetmek", "offiziell sagen, dass ein Vertrag enden soll",
             [("Ich muss den Handyvertrag kündigen.", "Telefon sözleşmesini iptal etmeliyim."),
              ("Sie hat ihre Wohnung zum März gekündigt.", "Dairesini marttan itibaren boşaltacağını bildirdi.")],
             ["fristgerecht kündigen", "den Vertrag kündigen"],
             "İşten ayrılmak için de kullanılır.",
             auxiliary="hat", past_participle="gekündigt"),
        word("Mietvertrag", M, "kira sözleşmesi", "ein schriftliches Abkommen zwischen Mieter und Vermieter",
             [("Lies den Mietvertrag genau.", "Kira sözleşmesini dikkatle oku."),
              ("Der Mietvertrag läuft zwei Jahre.", "Kira sözleşmesi iki yıllık.")],
             ["den Mietvertrag unterschreiben", "ein befristeter Mietvertrag"],
             article="der", plural="die Mietverträge"),
        word("unterschreiben", "Verb", "imzalamak", "den eigenen Namen unter einen Text schreiben",
             [("Bitte unterschreiben Sie hier.", "Lütfen burayı imzalayın."),
              ("Wir haben den Vertrag gestern unterschrieben.", "Sözleşmeyi dün imzaladık.")],
             ["einen Vertrag unterschreiben"],
             "Ayrılmayan fiildir: „ich unterschreibe“.",
             auxiliary="hat", past_participle="unterschrieben"),
    ],
    "questions": [
        listening_q("Die Wohnung kostet 700 Euro kalt. Mit Nebenkosten sind es 880 Euro.",
                    "Wie hoch sind die Nebenkosten?", ["180 Euro", "880 Euro", "700 Euro"]),
        listening_q("Leider kann ich am Montag nicht zur Besichtigung kommen. Geht es auch am Mittwoch?",
                    "Was möchte die Person?", ["den Termin verschieben", "die Wohnung kündigen",
                                               "die Kaution zurückbekommen"]),
        dictation_q("Wir möchten den Mietvertrag am Freitag unterschreiben."),
        vocab_q("Die ___ bekommt man beim Auszug zurück.", ["Kaution", "Miete", "Besichtigung"]),
        vocab_q("Ich bewerbe mich ___ die Wohnung.", ["um", "bei", "an"]),
        vocab_q("Wer eine Wohnung an andere vermietet, ist der ___.", ["Vermieter", "Mieter", "Nachbar"]),
        vocab_q("Hier ist es sehr ___, man hört keinen Verkehr.", ["ruhig", "teuer", "anstrengend"]),
        grammar_q("Ich nehme die Wohnung, obwohl sie klein ___.", ["ist", "sein", "sind"]),
        build_q("„weil“ ile birleştir: Ich ziehe um. Die Miete ist zu hoch.",
                "Ich ziehe um, weil die Miete zu hoch ist.", "Yan cümlede fiil sonda."),
        build_q("„Trotzdem“ ile ikinci cümleyi yaz: Die Wohnung ist teuer. (ich / nehme / sie)",
                "Trotzdem nehme ich sie.", "trotzdem'den sonra fiil gelir."),
        speaking_q("Du bist bei einer Wohnungsbesichtigung. Stell dich vor und stell dem Vermieter zwei Fragen.",
                   "Kendini tanıtır ve ev hakkında iki düzgün soru sorar."),
    ],
    "reading": {
        "title": "Wohnen mit Fremden",
        "minutes": 4,
        "content": """
In vielen deutschen Städten sind Wohnungen so teuer geworden, dass nicht nur Studierende in Wohngemeinschaften leben. Auch Berufstätige über dreißig teilen sich Küche und Bad.

Katrin, 34, ist Krankenpflegerin und wohnt seit einem Jahr mit zwei Menschen zusammen, die sie vorher nicht kannte. Am Anfang war sie skeptisch. Sie arbeitet oft nachts und hatte Angst, tagsüber nicht schlafen zu können. Deshalb haben die drei gleich zu Beginn Regeln aufgeschrieben.

Heute sagt sie, dass sie nicht nur Geld spart. Wenn sie nach einer schweren Schicht nach Hause kommt, steht manchmal ein Teller Suppe für sie bereit. Allerdings fehlt ihr ein Ort, der ganz ihr gehört. Sobald sie genug gespart hat, möchte sie wieder allein wohnen, auch wenn sie die Gespräche am Küchentisch vermissen wird.
""",
        "questions": [
            reading_q("Warum leben auch Berufstätige in Wohngemeinschaften?",
                      ["weil Wohnungen sehr teuer sind", "weil sie noch studieren", "weil es Pflicht ist"]),
            reading_q("Warum waren die Regeln für Katrin wichtig?",
                      ["Sie muss manchmal am Tag schlafen.", "Sie kocht nicht gern.",
                       "Sie kannte die anderen schon lange."]),
            reading_q("Wie sieht Katrin das Zusammenleben heute?",
                      ["Es hat Vorteile, ist aber nicht ihr Ziel für immer.", "Es ist nur schlecht.",
                       "Sie will für immer so wohnen."]),
            reading_q("„Allerdings fehlt ihr ein Ort, der ganz ihr gehört.“ Was bedeutet „allerdings“?",
                      ["jedoch", "deshalb", "außerdem"]),
        ],
    },
}

UNITS = [A1, A2, B1]

PLACEMENT = {
    "A1": [
        grammar_q("Ich ___ aus der Türkei.", ["komme", "kommst", "kommt"]),
        grammar_q("___ du Deutsch?", ["Sprichst", "Sprecht", "Spreche"]),
        grammar_q("Das ist ___ Buch.", ["ein", "eine", "einen"]),
        vocab_q("Im ___ schläft man.", ["Schlafzimmer", "Badezimmer", "Keller"]),
        vocab_q("Das Gegenteil von „groß“ ist ___.", ["klein", "lang", "alt"]),
        vocab_q("Die Schwester meiner Mutter ist meine ___.", ["Tante", "Nichte", "Oma"]),
        reading_q("„Geöffnet von 9 bis 17 Uhr. Sonntag geschlossen.“ Wann kann man einkaufen?",
                  ["Montag um 10 Uhr", "Sonntag um 10 Uhr", "Montag um 8 Uhr"]),
        dictation_q("Ich habe einen Bruder und eine Schwester."),
        speaking_q("Stell dich vor: Name, Wohnort und etwas, das du magst.",
                   "Basit Präsens cümleleriyle kendini tanıtır."),
    ],
    "A2": [
        grammar_q("Wir ___ gestern ins Kino gegangen.", ["sind", "haben", "werden"]),
        grammar_q("Ich fahre ___ dem Bus zur Arbeit.", ["mit", "bei", "für"]),
        grammar_q("Mein Zimmer ist ___ als deins.", ["größer", "mehr groß", "am größten"]),
        vocab_q("Kannst du mir deinen Stift ___?", ["leihen", "mieten", "schulden"]),
        vocab_q("Beim Arzt braucht man einen ___.", ["Termin", "Fahrplan", "Kassenzettel"]),
        vocab_q("Es regnet. Nimm deinen ___ mit.", ["Regenschirm", "Sonnenhut", "Badeanzug"]),
        reading_q("„Ich konnte nicht ans Telefon gehen. Ich rufe nach dem Essen zurück.“ Was passiert?",
                  ["Die Person ruft später an.", "Man soll sofort anrufen.", "Sie essen zusammen."]),
        dictation_q("Gestern haben wir das Museum besucht."),
        speaking_q("Was hast du gestern gemacht?", "Perfekt ile en az üç eylem anlatır."),
    ],
    "B1": [
        grammar_q("Ich bleibe zu Hause, weil ich krank ___.", ["bin", "sein", "war ich"]),
        grammar_q("Das ist der Mann, ___ ich gestern geholfen habe.", ["dem", "den", "der"]),
        grammar_q("Wenn ich mehr Zeit ___, würde ich öfter kochen.", ["hätte", "habe", "hatte"]),
        grammar_q("Die Brücke ___ 1890 gebaut.", ["wurde", "hat", "ist gewesen"]),
        vocab_q("Ich interessiere mich ___ Geschichte.", ["für", "an", "über"]),
        vocab_q("Das Spiel wurde wegen Schnee ___.", ["abgesagt", "abgeholt", "ausgemacht"]),
        vocab_q("Ich kann mir dieses Jahr kein neues Auto ___.", ["leisten", "zahlen", "ausgeben"]),
        reading_q("„Die Karten können nicht zurückgegeben, aber einmal kostenlos umgebucht werden.“ Was ist möglich?",
                  ["den Termin einmal ändern", "das Geld zurückbekommen", "beliebig oft umbuchen"]),
        reading_q("„Schlecht war der Film nicht, aber ich habe ständig auf die Uhr geschaut.“ Wie war der Film?",
                  ["eher langweilig", "sehr spannend", "zu kurz"]),
        dictation_q("Ich bin noch nie in einem Land gewesen, in dem es viel schneit."),
        speaking_q("Welche Fähigkeit möchtest du lernen und warum?",
                   "Görüşünü weil / damit gibi bağlaçlarla gerekçelendirir."),
    ],
    "B2": [
        grammar_q("Hätte ich das gewusst, ___ ich früher gekommen.", ["wäre", "hätte", "würde"]),
        grammar_q("___ des schlechten Wetters fand das Fest statt.", ["Trotz", "Obwohl", "Dennoch"]),
        grammar_q("Der Antrag muss bis Freitag ___ werden.", ["eingereicht", "einreichen", "reichte ein"]),
        vocab_q("Die Regierung will das Problem endlich ___.", ["angehen", "eingehen", "vergehen"]),
        vocab_q("Nach langer Diskussion haben wir eine Entscheidung ___.", ["getroffen", "gemacht", "genommen"]),
        vocab_q("Seine Kritik war zwar hart, aber ___.", ["berechtigt", "berechnet", "berühmt"]),
        reading_q("„Die Regel wurde grundsätzlich begrüßt; geändert hat sich in der Praxis jedoch wenig.“ "
                  "Was ist gemeint?",
                  ["Zustimmung führte kaum zu Taten.", "Die meisten lehnten die Regel ab.",
                   "Die Regel hat viel verändert."]),
        dictation_q("Die Sitzung wurde auf unbestimmte Zeit verschoben."),
        speaking_q("Sollten Innenstädte für private Autos gesperrt werden? Begründe deine Meinung.",
                   "Net bir tez, en az iki gerekçe ve bir karşı görüşe yanıt verir."),
    ],
    "C1": [
        grammar_q("Der Sprecher erklärte, die Zahlen ___ noch nicht bestätigt.", ["seien", "wären worden", "sind worden"]),
        grammar_q("Die ___ Maßnahmen zeigen erste Wirkung.", ["ergriffenen", "ergreifenden", "ergriffene"]),
        grammar_q("___ er sich auch bemühte, es gelang ihm nicht.", ["So sehr", "Obwohl", "Wenngleich"]),
        vocab_q("Die Beweislage ist äußerst ___ und belegt nichts.", ["dürftig", "bedürftig", "üppig"]),
        vocab_q("Die Äußerungen haben den Konflikt nur noch ___.", ["verschärft", "entschärft", "erläutert"]),
        vocab_q("Dieser Aspekt darf nicht außer Acht ___ werden.", ["gelassen", "gesetzt", "gestellt"]),
        reading_q("„Man mag von den Schlussfolgerungen halten, was man will – an Ehrgeiz mangelt es dem Bericht nicht.“ "
                  "Was tut der Autor?",
                  ["Er lobt eingeschränkt, ohne zuzustimmen.", "Er stimmt dem Bericht voll zu.",
                   "Er hält den Bericht für anspruchslos."]),
        dictation_q("Kaum jemand hätte die Folgen dieser scheinbar belanglosen Entscheidung vorhersehen können."),
        speaking_q("Inwiefern prägt Technik unser Denken? Erörtere die Frage anhand von Beispielen.",
                   "Karmaşık yapılar ve nüanslı bir kelime dağarcığıyla tutarlı bir tartışma kurar."),
    ],
}
