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
    "title": "Ev gezmesi",
    "theme_tag": "renting",
    "story": """
Selin Arslan ist Grafikdesignerin und sucht seit drei Monaten eine Wohnung in München. Der [[Wohnungsmarkt]] in der Stadt ist extrem [[angespannt]]: Auf jede Anzeige melden sich Hunderte von Menschen. Selin hat über vierzig Nachrichten geschrieben und fast nur [[Absagen|Absage]] bekommen.

Am Dienstag konnte sie endlich einen Termin für eine [[Besichtigung]] [[vereinbaren]]. Die Wohnung liegt in einem [[Altbau]] in Haidhausen, eine gute [[Lage]], nur zehn Minuten von ihrem Büro entfernt. Als sie ankommt, warten vor dem Haus schon zwölf andere [[Interessenten|Interessent]].

Der [[Vermieter]], Herr Huber, ist ein älterer Herr mit freundlichen Augen. Er führt die Gruppe durch die Wohnung: zwei Zimmer, eine kleine Küche und ein Bad mit Fenster, insgesamt 58 [[Quadratmeter]]. Die Böden sind alt, aber gepflegt, und weil das Schlafzimmer zum Hof geht, ist es erstaunlich [[ruhig]].

„Wie hoch ist die [[Miete]]?“, fragt Selin.

„1.150 Euro kalt, dazu kommen etwa 200 Euro [[Nebenkosten]]. Die [[Kaution]] beträgt drei Monatsmieten.“

Selin rechnet schnell im Kopf. Das ist fast die Hälfte ihres Gehalts. Trotzdem will sie sich [[bewerben]], obwohl ihre Chancen bei so vielen Interessenten nicht groß sind.

Anders als die meisten hat sie alle [[Unterlagen]] in einer Mappe dabei: eine Kopie ihres Ausweises, die letzten drei [[Gehaltsnachweise|Gehaltsnachweis]] und ein Schreiben ihres jetzigen Vermieters, dass sie die Miete immer pünktlich bezahlt hat. Herr Huber blättert die Mappe durch und nickt.

„Warum möchten Sie umziehen?“, fragt er.

„Meine jetzige Wohnung liegt weit außerhalb, und ich pendle jeden Tag fast zwei Stunden“, antwortet Selin. „Ich muss sie erst zum Juli [[kündigen]], deshalb wäre ein Einzug im Juni ideal.“

Herr Huber erzählt, dass die letzte [[Mieterin|Mieter]] zwanzig Jahre hier gewohnt hat. „Ich suche jemanden, der [[zuverlässig]] ist und lange bleibt. Das ist mir wichtiger als ein hohes Gehalt.“

Zwei Wochen später klingelt Selins Telefon. Sie hat schon nicht mehr damit gerechnet.

„Hier Huber. Sie haben bei der Besichtigung einen sehr guten [[Eindruck]] gemacht“, sagt er. „Wenn Sie noch Interesse haben, bekommen Sie die [[Zusage]]. Dann können wir am Freitag den [[Mietvertrag]] [[unterschreiben]].“

Selin muss sich erst einmal setzen. Nach drei Monaten Suche kann sie es kaum glauben.
""",
    "grammar": [
        grammar(
            "Nebensatz: weil, dass, obwohl",
            "Yan cümlede çekimli fiil en sona gider.",
            "… , weil/dass/obwohl + özne + … + fiil",
            "Sie ist ruhig, weil die Fenster zum Hof gehen.",
            "Selin weiß, dass das viel Geld ist.",
            practice=[
                ("Ich weiß, dass die Miete sehr hoch ___.", ["ist", "sein", "bin"], "Yan cümlede fiil sonda."),
                ("Hangisi doğru?", ["Ich bleibe, weil die Lage gut ist.", "Ich bleibe, weil ist die Lage gut.", "Ich bleibe, weil die Lage ist gut."]),
            ],
        ),
        grammar(
            "trotzdem ile obwohl",
            "İkisi de karşıtlık verir. trotzdem ana cümle kurar (fiil ikinci sırada), obwohl yan cümle kurar (fiil sonda).",
            "trotzdem + fiil + özne · obwohl + özne + … + fiil",
            "Es ist teuer. Trotzdem will sie sich bewerben.",
            "Sie bewirbt sich, obwohl es teuer ist.",
            practice=[
                ('Die Wohnung ist teuer. Trotzdem ___ sie.', ['nehme ich', 'ich nehme', 'ich sie nehme'], "trotzdem'den sonra fiil gelir."),
                ("Sie bewirbt sich, ___ ihre Chancen klein sind.", ["obwohl", "trotzdem", "deshalb"]),
            ],
        ),
        grammar(
            "wenn ile koşul",
            "Yan cümle başta ise ana cümle fiille başlar.",
            "Wenn …, fiil + özne …",
            "Wenn Sie Interesse haben, können wir unterschreiben.",
            practice=[
                ("Wenn Sie Interesse haben, ___ wir am Freitag unterschreiben.", ["können", "könnt", "kann"]),
                ("Hangisi doğru?", ["Wenn es regnet, bleibe ich zu Hause.", "Wenn es regnet, ich bleibe zu Hause.", "Wenn regnet es, bleibe ich zu Hause."]),
            ],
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
        word("Nebenkosten", PL, "yan giderler", "Kosten für Wasser, Heizung und Müll zusätzlich zur Miete",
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
        word("Wohnungsmarkt", M, "konut piyasası", "das Angebot von Wohnungen und die Nachfrage danach in einem Ort",
             [("Der Wohnungsmarkt in München ist sehr schwierig.", "Münih'te konut piyasası çok zor."),
              ("Die Lage auf dem Wohnungsmarkt hat sich verschlechtert.", "Konut piyasasındaki durum kötüleşti.")],
             ["ein angespannter Wohnungsmarkt", "auf dem Wohnungsmarkt"],
             article="der", plural="die Wohnungsmärkte"),
        word("angespannt", "Adjektiv", "gergin, sıkışık", "voller Spannung; so, dass es zu wenig von etwas gibt",
             [("Die Lage ist angespannt.", "Durum gergin."),
              ("Er wirkt heute sehr angespannt.", "Bugün çok gergin görünüyor.")],
             ["ein angespannter Markt", "angespannt wirken"]),
        word("Absage", F, "ret yanıtı", "eine Antwort, in der man Nein sagt",
             [("Ich habe schon wieder eine Absage bekommen.", "Yine bir ret yanıtı aldım."),
              ("Die Absage kam per E-Mail.", "Ret yanıtı e-postayla geldi.")],
             ["eine Absage bekommen", "eine Absage erteilen"],
             "Olumlu yanıt „die Zusage“.",
             article="die", plural="die Absagen"),
        word("vereinbaren", "Verb", "kararlaştırmak, (randevu) ayarlamak", "mit jemandem gemeinsam etwas festlegen",
             [("Wir haben einen Termin vereinbart.", "Bir randevu ayarladık."),
              ("Wie vereinbart, schicke ich Ihnen die Unterlagen.", "Kararlaştırdığımız gibi belgeleri gönderiyorum.")],
             ["einen Termin vereinbaren", "wie vereinbart"],
             "Ayrılmayan fiildir; Partizip II'de „ge-“ almaz.",
             auxiliary="hat", past_participle="vereinbart"),
        word("Altbau", M, "eski bina", "ein altes Haus, meist mit hohen Decken, das vor etwa 1950 gebaut wurde",
             [("Wir wohnen in einem schönen Altbau.", "Güzel bir eski binada oturuyoruz."),
              ("Altbauwohnungen haben oft hohe Decken.", "Eski bina daireleri genellikle yüksek tavanlıdır.")],
             ["eine Altbauwohnung", "im Altbau wohnen"],
             "Yeni yapı „der Neubau“.",
             article="der", plural="die Altbauten"),
        word("Lage", F, "konum; durum", "der Ort, an dem etwas liegt; die Situation",
             [("Die Wohnung hat eine zentrale Lage.", "Dairenin merkezi bir konumu var."),
              ("Die Lage ist ernst.", "Durum ciddi.")],
             ["in ruhiger Lage", "eine gute Lage"],
             article="die", plural="die Lagen"),
        word("Interessent", M, "ilgilenen kişi, aday", "eine Person, die etwas kaufen oder mieten möchte",
             [("Zur Besichtigung kamen dreißig Interessenten.", "Ev gezmesine otuz kişi geldi."),
              ("Es gibt schon mehrere Interessenten.", "Şimdiden birkaç aday var.")],
             ["viele Interessenten"],
             "N-Deklination: den/dem/des Interessenten. Kadın: die Interessentin.",
             article="der", plural="die Interessenten"),
        word("Quadratmeter", M, "metrekare", "eine Fläche von einem Meter mal einem Meter (m²)",
             [("Die Wohnung hat 58 Quadratmeter.", "Daire 58 metrekare."),
              ("Was kostet hier der Quadratmeter?", "Burada metrekaresi kaç para?")],
             ["pro Quadratmeter"],
             article="der", plural="die Quadratmeter"),
        word("Unterlagen", PL, "belgeler", "Dokumente und Papiere, die man für etwas braucht",
             [("Bitte bringen Sie alle Unterlagen mit.", "Lütfen tüm belgeleri getirin."),
              ("Meine Unterlagen sind vollständig.", "Belgelerim eksiksiz.")],
             ["Unterlagen einreichen", "vollständige Unterlagen"],
             "Bu anlamda yalnızca çoğul kullanılır.",
             article="die", plural="die Unterlagen"),
        word("Gehaltsnachweis", M, "maaş bordrosu", "ein Dokument, das zeigt, wie viel man verdient",
             [("Der Vermieter möchte drei Gehaltsnachweise sehen.", "Ev sahibi üç maaş bordrosu görmek istiyor."),
              ("Bitte legen Sie einen Gehaltsnachweis bei.", "Lütfen bir maaş bordrosu ekleyin.")],
             ["Gehaltsnachweise vorlegen"],
             "Günlük dilde „Gehaltsabrechnung“ da denir.",
             article="der", plural="die Gehaltsnachweise"),
        word("Mieter", M, "kiracı", "eine Person, die für eine Wohnung Miete bezahlt",
             [("Die Mieter haben sich über die Heizung beschwert.", "Kiracılar kaloriferden şikâyet etti."),
              ("Sie ist eine ideale Mieterin.", "O ideal bir kiracı.")],
             ["einen Mieter suchen"],
             "Kadın kiracı „die Mieterin“; ev sahibi „der Vermieter“.",
             article="der", plural="die Mieter"),
        word("zuverlässig", "Adjektiv", "güvenilir", "so, dass man sich auf jemanden oder etwas verlassen kann",
             [("Sie ist eine sehr zuverlässige Kollegin.", "Çok güvenilir bir meslektaş."),
              ("Der Zug ist nicht immer zuverlässig.", "Tren her zaman güvenilir değil.")],
             ["absolut zuverlässig"]),
        word("Eindruck", M, "izlenim", "das Bild, das man von jemandem oder etwas bekommt",
             [("Sie hat einen guten Eindruck gemacht.", "İyi bir izlenim bıraktı."),
              ("Mein erster Eindruck war positiv.", "İlk izlenimim olumluydu.")],
             ["einen guten Eindruck machen", "der erste Eindruck"],
             article="der", plural="die Eindrücke"),
        word("Zusage", F, "olumlu yanıt", "eine Antwort, in der man Ja sagt oder etwas verspricht",
             [("Ich habe die Zusage für die Wohnung!", "Daire için olumlu yanıtı aldım!"),
              ("Wir warten noch auf eine Zusage.", "Hâlâ olumlu bir yanıt bekliyoruz.")],
             ["eine Zusage bekommen"],
             article="die", plural="die Zusagen"),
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
        vocab_q("Für die Bewerbung brauchen Sie folgende ___: Ausweis und Gehaltsnachweise.",
                ["Unterlagen", "Nebenkosten", "Kautionen"]),
        vocab_q("Die Wohnung ist zentral, die ___ ist also sehr gut.", ["Lage", "Absage", "Miete"]),
        vocab_q("„Leider haben wir uns für jemand anderen entschieden.“ Das ist eine ___.",
                ["Absage", "Zusage", "Besichtigung"]),
        grammar_q("Ich suche einen Mieter, ___ zuverlässig ist.", ["der", "den", "dem"],
                  "Yan cümlede özne olduğu için Nominativ: der."),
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


U2 = {
    "order": 2,
    "level": "B1",
    "title": "Şefle kibar bir konuşma",
    "theme_tag": "work-negotiation",
    "story": """
Seit Selin in der neuen Wohnung in Haidhausen wohnt, ist ihr Arbeitsweg kurz. Trotzdem hat sie ein Problem: In ihrer Agentur sitzen zwölf Leute in einem [[Großraumbüro]], und es ist so laut, dass sie sich kaum konzentrieren kann. Telefone klingeln, Kollegen [[diskutieren]], und die Kaffeemaschine macht Geräusche wie ein Flugzeug.

Sie möchte zwei Tage pro Woche im [[Homeoffice]] arbeiten. In ihrem [[Arbeitsvertrag]] steht dazu nichts, also muss sie mit ihrem Chef, Herrn Wagner, sprechen. Herr Wagner ist ein netter Mann, aber er ist [[skeptisch]], wenn es um Homeoffice geht. „Kreativität entsteht im Team“, sagt er immer.

Am Abend vorher übt Selin mit ihrer Freundin Jana. „Sag nicht ‚Ich will‘“, rät Jana. „Sag ‚Ich hätte eine Bitte‘ oder ‚Wäre es möglich, dass…‘. Und bring gute Argumente mit.“

Am nächsten Morgen klopft Selin an seine Tür. „Hätten Sie kurz Zeit, Herr Wagner? Ich würde gern etwas mit Ihnen [[besprechen]].“

„Natürlich, kommen Sie rein.“

„Es geht um meine [[Arbeitsbedingungen|Arbeitsbedingung]]. Wie Sie wissen, arbeite ich gerade an dem großen [[Auftrag]] für den Verlag. Dafür brauche ich viel Ruhe. Im Büro werde ich ständig [[unterbrochen|unterbrechen]]. Wäre es möglich, dass ich dienstags und donnerstags von zu Hause aus arbeite?“

Herr Wagner lehnt sich zurück. „Hm. Und wie würden Sie [[erreichbar]] sein?“

„Ich wäre die ganze Zeit online, im Chat und am Telefon. Und an den anderen drei Tagen wäre ich natürlich hier, auch für alle [[Besprechungen|Besprechung]].“

„Und wenn es nicht funktioniert?“

„Dann könnten wir es nach drei Monaten [[überprüfen]]. Wir könnten es als [[Probephase]] sehen.“

Herr Wagner denkt nach. „Eine Probephase… das klingt [[vernünftig]]. Aber ich hätte eine [[Bedingung]]: Die Qualität darf nicht schlechter werden.“

„Das verspreche ich. Ich glaube sogar, dass sie besser wird.“

„Gut. Würden Sie mir das bitte noch per E-Mail schicken? Dann leite ich es an die [[Personalabteilung]] weiter.“

Als Selin aus dem Büro kommt, schreibt sie Jana sofort: „Es hat geklappt!!!“

Drei Monate später ist der Auftrag fertig — eine Woche vor dem [[Abgabetermin]]. Herr Wagner ist so [[beeindruckt|beeindrucken]], dass er das Modell jetzt für das ganze Team [[einführt|einführen]]. In der Teambesprechung sagt er: „Ich muss zugeben: Ich war am Anfang skeptisch. Aber Frau Arslan hatte recht.“

Selin [[lächelt|lächeln]] und sagt nichts. Manchmal ist Schweigen das beste Argument.
""",
    "grammar": [
        grammar(
            "Konjunktiv II ile kibar rica",
            "Kibar rica ve sorular için Konjunktiv II kullanılır: hätte, wäre, könnte ve würde + mastar.",
            "Hätten Sie Zeit? · Wäre es möglich, dass …? · Könnten Sie …? · Würden Sie …?",
            "Hätten Sie kurz Zeit, Herr Wagner?",
            "Würden Sie mir das bitte per E-Mail schicken?",
            practice=[
                ("___ Sie mir bitte helfen?", ["Könnten", "Können würden", "Konnten"]),
                ("Ich ___ eine Frage.", ["hätte", "hatte", "habe würde"]),
            ],
        ),
        grammar(
            "würde + mastar",
            "Çoğu fiilin Konjunktiv II biçimi günlük dilde würde + mastar ile yapılır. sein, haben ve modal fiiller ise kendi biçimlerini kullanır.",
            "ich würde … besprechen · Sie würden … sein → wären",
            "Ich würde gern etwas mit Ihnen besprechen.",
            "Ich wäre die ganze Zeit online.",
            practice=[
                ("Ich ___ gern mehr von zu Hause arbeiten.", ["würde", "wurde", "werde"]),
                ("Das ___ wirklich toll!", ["wäre", "würde", "war"]),
            ],
        ),
        grammar(
            "Kibar öneri: Wir könnten …",
            "Öneri yaparken könnten ve sollten yumuşak bir ton verir.",
            "Wir könnten … · Vielleicht sollten wir … · Wie wäre es mit …?",
            "Dann könnten wir es nach drei Monaten überprüfen.",
            "Wir könnten es als Probephase sehen.",
            practice=[
                ("Wie ___ es mit einer Probephase?", ["wäre", "würde", "hätte"]),
                ("Wir ___ morgen darüber sprechen.", ["könnten", "konnten", "können würden"]),
            ],
        ),
    ],
    "words": [
        word("Großraumbüro", N, "açık ofis", "ein großes Büro, in dem viele Menschen zusammen arbeiten",
             [("Im Großraumbüro ist es oft laut.", "Açık ofiste genellikle gürültü olur."),
              ("Wir arbeiten zu zwanzig in einem Großraumbüro.", "Açık bir ofiste yirmi kişi çalışıyoruz.")],
             [],
             article="das", plural="die Großraumbüros"),
        word("diskutieren", "Verb", "tartışmak", "über ein Thema sprechen und Meinungen austauschen",
             [("Wir diskutieren über das Projekt.", "Proje üzerine tartışıyoruz."),
              ("Darüber müssen wir noch diskutieren.", "Bunu daha tartışmamız gerek.")],
             ["diskutieren über"],
             auxiliary="hat", past_participle="diskutiert"),
        word("Homeoffice", N, "evden çalışma", "Arbeit, die man von zu Hause aus macht",
             [("Ich bin heute im Homeoffice.", "Bugün evden çalışıyorum."),
              ("Viele Firmen erlauben Homeoffice.", "Birçok şirket evden çalışmaya izin veriyor.")],
             ["im Homeoffice arbeiten"],
             "İngilizceden alınmış bir Almanca kelimedir; İngilizcede „remote work“ denir.",
             article="das", plural="—"),
        word("Arbeitsvertrag", M, "iş sözleşmesi", "ein Vertrag zwischen Arbeitgeber und Arbeitnehmer",
             [("Im Arbeitsvertrag steht die Arbeitszeit.", "İş sözleşmesinde çalışma saatleri yazıyor."),
              ("Ich habe den Arbeitsvertrag unterschrieben.", "İş sözleşmesini imzaladım.")],
             [],
             article="der", plural="die Arbeitsverträge"),
        word("skeptisch", "Adjektiv", "şüpheci", "so, dass man an etwas zweifelt",
             [("Mein Chef ist skeptisch.", "Patronum şüpheci."),
              ("Ich bin skeptisch, ob das funktioniert.", "İşe yarayacağından şüpheliyim.")],
             []),
        word("Arbeitsbedingung", F, "çalışma koşulu", "die Umstände, unter denen man arbeitet (Zeit, Ort, Lohn usw.)",
             [("Die Arbeitsbedingungen sind gut.", "Çalışma koşulları iyi."),
              ("Sie kämpfen für bessere Arbeitsbedingungen.", "Daha iyi çalışma koşulları için mücadele ediyorlar.")],
             [],
             "Çoğunlukla çoğul kullanılır.",
             article="die", plural="die Arbeitsbedingungen"),
        word("besprechen", "Verb", "görüşmek, konuşmak", "über etwas sprechen, um eine Lösung zu finden",
             [("Ich möchte etwas mit Ihnen besprechen.", "Sizinle bir konuyu görüşmek istiyorum."),
              ("Das besprechen wir morgen.", "Bunu yarın konuşuruz.")],
             [],
             auxiliary="hat", past_participle="besprochen"),
        word("Auftrag", M, "sipariş, iş, görev", "eine Arbeit, die eine Firma für einen Kunden macht",
             [("Wir haben einen großen Auftrag bekommen.", "Büyük bir iş aldık."),
              ("Der Auftrag muss bis Freitag fertig sein.", "İşin cumaya kadar bitmesi lazım.")],
             ["einen Auftrag bekommen"],
             article="der", plural="die Aufträge"),
        word("unterbrechen", "Verb", "sözünü kesmek, kesintiye uğratmak", "etwas für kurze Zeit stoppen; jemanden beim Sprechen stören",
             [("Entschuldigung, dass ich Sie unterbreche.", "Sözünüzü kestiğim için özür dilerim."),
              ("Ich werde ständig unterbrochen.", "Sürekli bölünüyorum.")],
             [],
             "Ayrılmayan fiildir: ich unterbreche.",
             auxiliary="hat", past_participle="unterbrochen"),
        word("erreichbar", "Adjektiv", "ulaşılabilir", "so, dass man jemanden kontaktieren kann",
             [("Ich bin ab neun Uhr erreichbar.", "Saat dokuzdan itibaren ulaşılabilirim."),
              ("Er ist telefonisch nicht erreichbar.", "Telefonla ulaşılamıyor.")],
             []),
        word("Besprechung", F, "toplantı", "ein Treffen, bei dem man über die Arbeit spricht",
             [("Ich bin den ganzen Tag in Besprechungen.", "Bütün gün toplantılardayım."),
              ("Die Besprechung beginnt um zehn.", "Toplantı onda başlıyor.")],
             [],
             article="die", plural="die Besprechungen"),
        word("überprüfen", "Verb", "kontrol etmek, gözden geçirmek", "genau kontrollieren, ob etwas richtig ist",
             [("Wir überprüfen das nach drei Monaten.", "Bunu üç ay sonra gözden geçiririz."),
              ("Bitte überprüfen Sie Ihre Daten.", "Lütfen bilgilerinizi kontrol edin.")],
             [],
             auxiliary="hat", past_participle="überprüft"),
        word("Probephase", F, "deneme süreci", "eine Zeit, in der man etwas testet",
             [("Wir machen eine Probephase von drei Monaten.", "Üç aylık bir deneme süreci yapıyoruz."),
              ("Die Probephase war erfolgreich.", "Deneme süreci başarılı oldu.")],
             [],
             article="die", plural="die Probephasen"),
        word("vernünftig", "Adjektiv", "makul, mantıklı", "so, dass es klug und logisch ist",
             [("Das klingt vernünftig.", "Kulağa makul geliyor."),
              ("Sei doch vernünftig!", "Biraz mantıklı ol!")],
             []),
        word("Bedingung", F, "koşul, şart", "etwas, das erfüllt sein muss",
             [("Ich habe eine Bedingung.", "Bir şartım var."),
              ("Unter dieser Bedingung bin ich einverstanden.", "Bu şartla kabul ediyorum.")],
             ["unter einer Bedingung"],
             article="die", plural="die Bedingungen"),
        word("Abgabetermin", M, "teslim tarihi", "der Tag, an dem eine Arbeit fertig sein muss",
             [("Der Abgabetermin ist am Freitag.", "Teslim tarihi cuma."),
              ("Wir haben den Abgabetermin verpasst.", "Teslim tarihini kaçırdık.")],
             [],
             article="der", plural="die Abgabetermine"),
        word("beeindrucken", "Verb", "etkilemek", "so gut sein, dass jemand es bewundert",
             [("Ihre Arbeit hat mich beeindruckt.", "İşiniz beni etkiledi."),
              ("Er war sehr beeindruckt.", "Çok etkilenmişti.")],
             [],
             auxiliary="hat", past_participle="beeindruckt"),
        word("einführen", "Verb", "uygulamaya koymak, getirmek", "etwas Neues beginnen zu benutzen",
             [("Die Firma führt Homeoffice ein.", "Şirket evden çalışmayı uygulamaya koyuyor."),
              ("Das Gesetz wurde 2020 eingeführt.", "Yasa 2020'de getirildi.")],
             [],
             auxiliary="hat", past_participle="eingeführt"),
        word("Personalabteilung", F, "insan kaynakları departmanı", "die Abteilung einer Firma, die für die Mitarbeiter zuständig ist",
             [("Schicken Sie den Antrag an die Personalabteilung.", "Başvuruyu insan kaynaklarına gönderin."),
              ("Die Personalabteilung kümmert sich um die Verträge.", "Sözleşmelerle insan kaynakları ilgileniyor.")],
             [],
             article="die", plural="die Personalabteilungen"),
        word("lächeln", "Verb", "gülümsemek", "mit dem Mund freundlich zeigen, dass man froh ist",
             [("Sie lächelt und sagt nichts.", "Gülümsüyor ve bir şey demiyor."),
              ("Lächeln Sie bitte für das Foto!", "Fotoğraf için gülümseyin lütfen!")],
             [],
             auxiliary="hat", past_participle="gelächelt"),
    ],
    "questions": [
        listening_q("Wäre es möglich, dass ich am Freitag früher gehe? Ich habe einen Arzttermin.",
                    "Warum möchte die Person früher gehen?", ["Sie hat einen Arzttermin", "Sie ist müde", "Sie hat Urlaub"]),
        listening_q("Wir könnten das Homeoffice für drei Monate testen und dann entscheiden.",
                    "Was schlägt die Person vor?", ["Eine Testphase von drei Monaten", "Sofort Homeoffice für alle", "Kein Homeoffice"]),
        dictation_q("Könnten Sie mir bitte helfen?"),
        vocab_q("Im ___ arbeiten viele Leute zusammen in einem Raum.", ["Großraumbüro", "Homeoffice", "Auftrag"]),
        vocab_q("Ich möchte das nicht sofort entscheiden. Machen wir eine ___.", ["Probephase", "Frist", "Bedingung"]),
        vocab_q("Bitte ___ Sie mich nicht, wenn ich spreche.", ["unterbrechen", "überprüfen", "einführen"]),
        vocab_q("Du kannst mich jederzeit anrufen. Ich bin immer ___.", ["erreichbar", "skeptisch", "vernünftig"]),
        vocab_q("Ich helfe dir, aber unter einer ___: Du kochst heute.", ["Bedingung", "Besprechung", "Probephase"]),
        vocab_q("Der Chef glaubt nicht, dass es funktioniert. Er ist ___.", ["skeptisch", "erreichbar", "beeindruckt"]),
        grammar_q("___ Sie das Fenster bitte schließen?", ["Würden", "Wurden", "Werden würden"]),
        grammar_q("Es ___ schön, wenn du mitkommst.", ["wäre", "würde", "hätte"]),
        grammar_q("Ich ___ gern einen Termin.", ["hätte", "hatte", "habe würde"]),
        build_q("Kibar yap: Gib mir das Salz!", "Könntest du mir bitte das Salz geben? | Würdest du mir bitte das Salz geben? | Könntest du mir das Salz geben? | Würdest du mir das Salz geben? | Könntest du mir bitte das Salz reichen?"),
        build_q("Kibar yap: Ich will mit Ihnen sprechen.", "Ich würde gern mit Ihnen sprechen. | Ich möchte gern mit Ihnen sprechen. | Ich würde gerne mit Ihnen sprechen. | Ich möchte gerne mit Ihnen sprechen. | Ich möchte mit Ihnen sprechen."),
        speaking_q("Du möchtest deinen Chef um etwas bitten (z. B. mehr Urlaub oder Homeoffice). Wie formulierst du das höflich und mit Argumenten?",
                   "Konjunktiv II (hätte, wäre, könnte, würde) ile kibar rica ve öneri yapar."),
    ],
}

U3 = {
    "order": 3,
    "level": "B1",
    "title": "Mahallede çevre",
    "theme_tag": "environment",
    "story": """
In Selins Haus wohnen sechzehn Parteien, und es gibt einen gemeinsamen [[Hinterhof]] mit [[Mülltonnen|Mülltonne]], ein paar Fahrrädern und einem alten Kastanienbaum. Seit Wochen ärgert sich Selin über den Hof: Der [[Müll]] wird nicht richtig [[getrennt|trennen]], Plastikflaschen liegen in der [[Biotonne]], und im Herbst wird das Laub einfach liegen gelassen.

Eines Tages hängt ein Zettel im [[Treppenhaus]]: „Wer hat Lust, unseren Hof schöner zu machen? Treffen am Samstag um 11 Uhr. Liebe Grüße, Herr Huber.“ Herr Huber ist ihr Vermieter.

Am Samstag kommen sieben Leute. Herr Huber hat einen Plan mitgebracht. „Der Hof ist [[ungenutzt|ungenutzt]]“, sagt er. „Hier könnten Hochbeete gebaut werden, und an der Wand könnte ein [[Kompost]] aufgestellt werden.“

Ein junger Mann aus dem dritten Stock, Tobias, studiert [[Umweltwissenschaften]]. Er erklärt, warum Mülltrennung so wichtig ist: „Wenn Biomüll mit Plastik gemischt wird, kann er nicht mehr [[kompostiert|kompostieren]] werden. Dann wird alles [[verbrannt|verbrennen]]. Das ist schlecht fürs [[Klima]].“

„Und was passiert mit dem Altpapier?“, fragt eine ältere Dame.

„Das wird [[recycelt|recyceln]]. Aus alten Zeitungen wird neues Papier hergestellt. Aber nur, wenn es sauber ist. Pizzakartons mit Fett gehören zum Beispiel in den Restmüll.“

Die Gruppe beschließt einen Plan. Im Frühling werden vier [[Hochbeete|Hochbeet]] gebaut. Holz wird von einer Schreinerei in der Nähe [[gespendet|spenden]]. Tobias malt große, bunte Schilder für die Mülltonnen, damit jeder weiß, was wohin gehört. Und Selin [[gestaltet|gestalten]] ein Plakat, auf dem erklärt wird, wie man richtig trennt — auf Deutsch, Englisch, Türkisch und Arabisch, weil im Haus Menschen aus sechs Ländern wohnen.

Im Mai wird im Hof zum ersten Mal [[geerntet|ernten]]: Salat, Radieschen und Kräuter. Die Kinder aus dem Erdgeschoss gießen jeden Abend die Beete. Die ältere Dame, Frau Brandl, bringt Kuchen. Und die Mülltonnen? Plötzlich ist alles richtig sortiert.

„Wissen Sie, was das Beste ist?“, sagt Herr Huber eines Abends zu Selin. „Ich wohne seit dreißig Jahren in diesem Haus, und ich kannte fast niemanden. Jetzt kenne ich alle.“

Selin denkt darüber nach. Der Hof hat nicht nur die Umwelt ein bisschen besser gemacht. Er hat aus [[Nachbarn|Nachbar]] eine [[Gemeinschaft]] gemacht. Vielleicht, denkt sie, fängt [[Nachhaltigkeit]] genau so an: klein, vor der eigenen Haustür.
""",
    "grammar": [
        grammar(
            "Passiv: Präsens",
            "Eylemi kimin yaptığı önemli değilse Passiv kullanılır: werden + Partizip II.",
            "wird/werden + Partizip II",
            "Der Müll wird nicht richtig getrennt.",
            "Aus alten Zeitungen wird neues Papier hergestellt.",
            practice=[
                ("Das Altpapier ___ recycelt.", ["wird", "werden", "ist"]),
                ("Die Flaschen ___ gesammelt.", ["werden", "wird", "sind"]),
            ],
        ),
        grammar(
            "Passiv: Präteritum ve Perfekt",
            "Geçmişte Passiv wurde + Partizip II ya da ist … worden ile yapılır.",
            "wurde + Partizip II · ist + Partizip II + worden",
            "Das Holz wurde von einer Schreinerei gespendet.",
            "Im Mai ist zum ersten Mal geerntet worden.",
            practice=[
                ("Die Beete ___ im Frühling gebaut.", ["wurden", "wurde", "werden worden"]),
                ("Das Plakat ist von Selin gestaltet ___.", ["worden", "geworden", "wurde"]),
            ],
        ),
        grammar(
            "Modal fiille Passiv",
            "Modal fiil + Partizip II + werden. Modal fiil ikinci sırada, werden en sonda kalır.",
            "kann/muss/könnte + Partizip II + werden",
            "Hier könnten Hochbeete gebaut werden.",
            "Biomüll kann dann nicht mehr kompostiert werden.",
            practice=[
                ("Der Müll muss getrennt ___.", ["werden", "wird", "worden"]),
                ("Hier ___ ein Kompost aufgestellt werden.", ["könnte", "würde", "wäre"]),
            ],
        ),
    ],
    "words": [
        word("Hinterhof", M, "arka avlu", "ein Hof hinter einem Haus, oft zwischen mehreren Häusern",
             [("Die Kinder spielen im Hinterhof.", "Çocuklar arka avluda oynuyor."),
              ("Im Hinterhof stehen die Mülltonnen.", "Çöp kutuları arka avluda.")],
             [],
             article="der", plural="die Hinterhöfe"),
        word("Müll", M, "çöp", "Dinge, die man wegwirft",
             [("Bring bitte den Müll raus.", "Lütfen çöpü dışarı çıkar."),
              ("In Deutschland wird der Müll getrennt.", "Almanya'da çöpler ayrıştırılır.")],
             ["den Müll trennen", "den Müll rausbringen"],
             article="der", plural="—"),
        word("trennen", "Verb", "ayırmak, ayrıştırmak", "Dinge voneinander teilen oder sortieren",
             [("Wir trennen Papier, Plastik und Glas.", "Kâğıt, plastik ve camı ayırıyoruz."),
              ("Der Müll wird nicht richtig getrennt.", "Çöp doğru ayrıştırılmıyor.")],
             [],
             auxiliary="hat", past_participle="getrennt"),
        word("Mülltonne", F, "çöp konteyneri", "ein großer Behälter für Müll vor oder hinter dem Haus",
             [("Die Mülltonnen stehen im Hof.", "Çöp konteynerleri avluda."),
              ("Die Mülltonne wird jeden Dienstag geleert.", "Çöp konteyneri her salı boşaltılıyor.")],
             [],
             article="die", plural="die Mülltonnen"),
        word("Biotonne", F, "organik atık kutusu", "eine Mülltonne für Essensreste und Gartenabfälle",
             [("Kaffeesatz gehört in die Biotonne.", "Kahve telvesi organik atık kutusuna gider."),
              ("Plastik hat in der Biotonne nichts zu suchen.", "Plastiğin organik kutuda işi yok.")],
             [],
             article="die", plural="die Biotonnen"),
        word("Treppenhaus", N, "merdiven boşluğu", "der Teil eines Hauses mit den Treppen",
             [("Im Treppenhaus hängt ein Zettel.", "Merdiven boşluğunda bir not asılı."),
              ("Das Treppenhaus wird jede Woche geputzt.", "Merdivenler her hafta temizleniyor.")],
             [],
             article="das", plural="die Treppenhäuser"),
        word("ungenutzt", "Adjektiv", "kullanılmayan, atıl", "so, dass niemand es benutzt",
             [("Der Hof ist ungenutzt.", "Avlu kullanılmıyor."),
              ("Viele Räume stehen ungenutzt.", "Birçok oda boş duruyor.")],
             []),
        word("Kompost", M, "kompost", "eine Mischung aus Pflanzenresten, die zu Erde wird",
             [("Wir legen einen Kompost an.", "Bir kompost kuruyoruz."),
              ("Gemüsereste kommen auf den Kompost.", "Sebze artıkları komposta gider.")],
             [],
             article="der", plural="die Komposte"),
        word("Umweltwissenschaften", PL, "çevre bilimleri", "ein Studienfach über Natur und Umweltschutz",
             [("Er studiert Umweltwissenschaften.", "Çevre bilimleri okuyor."),
              ("Umweltwissenschaften sind ein beliebtes Fach.", "Çevre bilimleri popüler bir bölüm.")],
             [],
             article="die", plural="die Umweltwissenschaften"),
        word("kompostieren", "Verb", "kompost yapmak", "Pflanzenreste zu Erde werden lassen",
             [("Bioabfall kann man kompostieren.", "Organik atık kompost yapılabilir."),
              ("Wir kompostieren unsere Küchenabfälle.", "Mutfak atıklarımızı kompost yapıyoruz.")],
             [],
             auxiliary="hat", past_participle="kompostiert"),
        word("verbrennen", "Verb", "yakmak", "etwas mit Feuer zerstören",
             [("Der Restmüll wird verbrannt.", "Evsel atık yakılıyor."),
              ("Ich habe mir die Hand verbrannt.", "Elimi yaktım.")],
             [],
             auxiliary="hat", past_participle="verbrannt"),
        word("Klima", N, "iklim", "das typische Wetter in einer Region über lange Zeit",
             [("Das Klima verändert sich.", "İklim değişiyor."),
              ("Das ist schlecht fürs Klima.", "Bu iklim için kötü.")],
             ["der Klimawandel"],
             article="das", plural="die Klimata"),
        word("recyceln", "Verb", "geri dönüştürmek", "aus alten Materialien neue Produkte machen",
             [("Glas kann man gut recyceln.", "Cam iyi geri dönüştürülebilir."),
              ("Das Papier wird recycelt.", "Kâğıt geri dönüştürülüyor.")],
             [],
             auxiliary="hat", past_participle="recycelt"),
        word("Hochbeet", N, "yükseltilmiş bahçe yatağı", "ein Gartenbeet in einem hohen Holzkasten",
             [("Wir bauen vier Hochbeete.", "Dört yükseltilmiş bahçe yatağı yapıyoruz."),
              ("Im Hochbeet wachsen Tomaten.", "Yatakta domates yetişiyor.")],
             [],
             article="das", plural="die Hochbeete"),
        word("spenden", "Verb", "bağışlamak", "Geld oder Dinge kostenlos für einen guten Zweck geben",
             [("Das Holz wurde gespendet.", "Kereste bağışlandı."),
              ("Ich spende jedes Jahr für ein Kinderheim.", "Her yıl bir çocuk yurduna bağış yapıyorum.")],
             [],
             auxiliary="hat", past_participle="gespendet"),
        word("gestalten", "Verb", "tasarlamak, düzenlemek", "etwas kreativ planen und formen",
             [("Selin gestaltet ein Plakat.", "Selin bir afiş tasarlıyor."),
              ("Wir gestalten den Hof neu.", "Avluyu yeniden düzenliyoruz.")],
             [],
             auxiliary="hat", past_participle="gestaltet"),
        word("ernten", "Verb", "hasat etmek", "Obst oder Gemüse vom Feld oder Beet holen",
             [("Im Mai wird zum ersten Mal geerntet.", "Mayısta ilk kez hasat yapılıyor."),
              ("Wir ernten Tomaten und Kräuter.", "Domates ve otlar topluyoruz.")],
             [],
             auxiliary="hat", past_participle="geerntet"),
        word("Nachbar", M, "komşu", "eine Person, die neben einem wohnt",
             [("Meine Nachbarn sind sehr nett.", "Komşularım çok iyi."),
              ("Er hat seine Nachbarn nie kennengelernt.", "Komşularıyla hiç tanışmadı.")],
             [],
             "n-Deklination: den/dem Nachbarn.",
             article="der", plural="die Nachbarn"),
        word("Gemeinschaft", F, "topluluk", "eine Gruppe von Menschen, die zusammengehören",
             [("Aus den Nachbarn ist eine Gemeinschaft geworden.", "Komşular bir topluluğa dönüştü."),
              ("Die Gemeinschaft hilft sich gegenseitig.", "Topluluk birbirine yardım ediyor.")],
             [],
             article="die", plural="die Gemeinschaften"),
        word("Nachhaltigkeit", F, "sürdürülebilirlik", "ein Verhalten, das die Umwelt für die Zukunft schützt",
             [("Nachhaltigkeit ist ein wichtiges Thema.", "Sürdürülebilirlik önemli bir konu."),
              ("Die Firma legt Wert auf Nachhaltigkeit.", "Şirket sürdürülebilirliğe önem veriyor.")],
             [],
             article="die", plural="—"),
    ],
    "questions": [
        listening_q("Bei uns wird der Müll in vier Tonnen getrennt: Papier, Plastik, Bio und Restmüll.",
                    "In wie viele Tonnen wird der Müll getrennt?", ["Vier", "Drei", "Zwei"]),
        listening_q("Das Holz für die Hochbeete wurde von einer Schreinerei gespendet.",
                    "Woher kam das Holz?", ["Von einer Schreinerei", "Vom Vermieter", "Aus dem Baumarkt"]),
        dictation_q("Der Müll wird in Deutschland getrennt."),
        vocab_q("Essensreste gehören in die ___.", ["Biotonne", "Gemeinschaft", "Treppenhaus"]),
        vocab_q("Aus alten Flaschen werden neue gemacht. Sie werden ___.", ["recycelt", "verbrannt", "geerntet"]),
        vocab_q("Im Herbst ___ wir Äpfel im Garten.", ["ernten", "spenden", "trennen"]),
        vocab_q("Er gibt jeden Monat Geld für Kinder in Not. Er ___.", ["spendet", "gestaltet", "kompostiert"]),
        vocab_q("Die Umwelt für die Zukunft schützen: Das ist ___.", ["Nachhaltigkeit", "Kompost", "Klima"]),
        vocab_q("Der Raum wird nie benutzt. Er ist ___.", ["ungenutzt", "getrennt", "gestaltet"]),
        grammar_q("Das Papier ___ recycelt.", ["wird", "werden", "wurde worden"]),
        grammar_q("Die Hochbeete ___ letztes Jahr gebaut.", ["wurden", "werden", "sind"]),
        grammar_q("Der Müll muss richtig getrennt ___.", ["werden", "worden", "wird"]),
        build_q("Passiv yap: Man trennt den Müll.", "Der Müll wird getrennt."),
        build_q("Passiv Präteritum yap: Die Nachbarn bauten die Beete.", "Die Beete wurden von den Nachbarn gebaut."),
        speaking_q("Was wird in deiner Stadt für die Umwelt getan? Was könnte noch besser gemacht werden?",
                   "Passiv (wird/wurde/kann … werden) ile çevre konusunu anlatır."),
    ],
}

U4 = {
    "order": 4,
    "level": "B1",
    "title": "Okul yılları",
    "theme_tag": "school-memories",
    "story": """
Im Oktober bekam Selin eine Nachricht, mit der sie nicht gerechnet hatte: Ihre alte Schule in Augsburg feierte ihr hundertjähriges [[Jubiläum]], und alle [[ehemaligen|ehemalig]] Schülerinnen und Schüler waren eingeladen. Selin hatte dort 2012 ihr [[Abitur]] gemacht. Seitdem war sie nicht mehr dort gewesen.

Als sie an dem Samstag durch das alte Schultor ging, fühlte sie sich plötzlich wieder wie sechzehn. Der [[Schulhof]] war derselbe, nur die Bäume waren größer. In der [[Aula]] hingen Fotos aus hundert Jahren: Mädchen in langen Röcken, Jungen mit Mützen, und irgendwo in der Mitte eine Klasse aus den Neunzigern mit sehr großen Frisuren.

Vor dem Foto ihres eigenen [[Jahrgangs|Jahrgang]] traf sie Markus, mit dem sie früher [[Banknachbarin]] gewesen war.

„Selin! Du hast dich überhaupt nicht verändert!“

„[[Lügner]]“, lachte sie. „Aber danke.“

Sie gingen zusammen durch die Flure und erinnerten sich. Wenn sie morgens zu spät kamen, mussten sie beim [[Hausmeister]] unterschreiben. Jedes Mal, wenn es in der [[Kantine]] Fischstäbchen gab, war die Schlange doppelt so lang. Und wenn Frau Krüger, die Mathelehrerin, ihre Brille auf die [[Stirn]] schob, wusste jeder, dass gleich eine schwere Frage kam.

„Erinnerst du dich an die [[Klassenfahrt]] nach Berlin?“, fragte Markus.

„Natürlich! Als wir im Bus saßen, hast du die ganze Zeit Gitarre gespielt, und alle wollten schlafen.“

„Ich war ein [[Künstler]], der nicht [[verstanden|verstehen]] wurde.“

Dann standen sie vor dem Kunstraum. Hier hatte Selin die glücklichsten Stunden ihrer Schulzeit verbracht. Ihr Kunstlehrer, Herr Novak, hatte als Erster ihr [[Talent]] erkannt. Als sie in der zehnten Klasse überlegte, die Schule zu wechseln, weil sie in Mathe so schlecht war, sprach er lange mit ihr und ihren Eltern. „Mathe ist wichtig“, sagte er damals, „aber du hast ein Auge für Farben, das man nicht lernen kann.“ Ohne ihn, dachte Selin oft, wäre sie heute keine Grafikdesignerin.

Und dann sah sie ihn. Herr Novak, mit weißen Haaren und derselben karierten Jacke, stand in der Tür und sprach mit einer jungen Lehrerin.

Selin [[zögerte|zögern]] einen Moment. Dann ging sie zu ihm. „Herr Novak? Ich weiß nicht, ob Sie sich an mich erinnern…“

Er schaute sie an, und nach ein paar Sekunden lächelte er. „Selin Arslan. Das Mädchen, das den ganzen [[Matheunterricht|Unterricht]] über [[Skizzen|Skizze]] in sein Heft gezeichnet hat.“

Sie lachte, und plötzlich hatte sie Tränen in den Augen. „Ich wollte Ihnen immer sagen: Ich bin [[Grafikdesignerin]] geworden. Wegen Ihnen.“

Herr Novak schwieg einen Moment. „Wissen Sie“, sagte er dann leise, „das ist das schönste [[Zeugnis]], das ein Lehrer bekommen kann.“
""",
    "grammar": [
        grammar(
            "Präteritum: düzenli ve düzensiz fiiller",
            "Yazılı anlatımda ve hikâyelerde geçmiş için Präteritum kullanılır. Düzenli fiiller -te alır, düzensizlerin kökü değişir.",
            "machen → machte · gehen → ging · stehen → stand · sprechen → sprach · denken → dachte",
            "Sie gingen zusammen durch die Flure.",
            "Herr Novak sprach lange mit ihr.",
            practice=[
                ("Gestern ___ ich meinen alten Lehrer.", ["traf", "treffte", "trefte"]),
                ("Wir ___ zusammen durch den Park.", ["gingen", "gehten", "gangen"]),
            ],
        ),
        grammar(
            "als mı, wenn mi?",
            "Geçmişte bir kez olan olay için als, geçmişte tekrarlanan olaylar için wenn (her … -diğinde) kullanılır. Şimdiki ve gelecek zamanda da wenn kullanılır.",
            "Als ich zehn war, … (bir kez) · Wenn/Immer wenn wir zu spät kamen, … (her seferinde)",
            "Als wir im Bus saßen, hast du Gitarre gespielt.",
            "Wenn sie morgens zu spät kamen, mussten sie unterschreiben.",
            practice=[
                ("___ ich das Abitur machte, war ich achtzehn.", ["Als", "Wenn", "Wann"]),
                ("Immer ___ es regnete, blieben wir im Klassenzimmer.", ["wenn", "als", "wann"]),
            ],
        ),
        grammar(
            "Plusquamperfekt",
            "Geçmişteki bir olaydan daha önce olanı anlatır: hatte/war + Partizip II.",
            "hatte + Partizip II · war + Partizip II",
            "Selin hatte dort 2012 ihr Abitur gemacht.",
            "Seitdem war sie nicht mehr dort gewesen.",
            practice=[
                ("Als ich ankam, ___ der Film schon angefangen.", ["hatte", "war", "hat"]),
                ("Sie ___ schon nach Hause gegangen.", ["war", "hatte", "ist"]),
            ],
        ),
    ],
    "words": [
        word("Jubiläum", N, "yıl dönümü (kuruluş)", "ein Fest, wenn etwas viele Jahre existiert",
             [("Die Firma feiert ihr fünfzigjähriges Jubiläum.", "Şirket ellinci yılını kutluyor."),
              ("Zum Jubiläum gab es ein großes Fest.", "Yıl dönümünde büyük bir kutlama yapıldı.")],
             [],
             article="das", plural="die Jubiläen"),
        word("Abitur", N, "lise bitirme sınavı/diploması", "die Abschlussprüfung am Gymnasium in Deutschland",
             [("Ich habe 2012 mein Abitur gemacht.", "Liseyi 2012'de bitirdim."),
              ("Mit dem Abitur kann man studieren.", "Abitur ile üniversiteye girilebilir.")],
             ["das Abitur machen"],
             "Günlük dilde kısaca „Abi“ denir.",
             article="das", plural="die Abiture"),
        word("Schulhof", M, "okul bahçesi", "der Platz draußen an einer Schule, wo Schüler in der Pause sind",
             [("In der Pause spielen die Kinder auf dem Schulhof.", "Teneffüste çocuklar okul bahçesinde oynuyor."),
              ("Der Schulhof war voller Schüler.", "Okul bahçesi öğrenci doluydu.")],
             [],
             article="der", plural="die Schulhöfe"),
        word("Jahrgang", M, "sınıf/dönem (aynı yıl mezunlar)", "alle Menschen, die im selben Jahr geboren sind oder die Schule beendet haben",
             [("Wir sind derselbe Jahrgang.", "Aynı dönemdeniz."),
              ("Unser Jahrgang hatte drei Klassen.", "Bizim dönemde üç sınıf vardı.")],
             [],
             article="der", plural="die Jahrgänge"),
        word("Klassenfahrt", F, "sınıf gezisi", "eine Reise, die eine Schulklasse zusammen macht",
             [("Die Klassenfahrt ging nach Berlin.", "Sınıf gezisi Berlin'e yapıldı."),
              ("Auf der Klassenfahrt hatten wir viel Spaß.", "Sınıf gezisinde çok eğlendik.")],
             [],
             article="die", plural="die Klassenfahrten"),
        word("Künstler", M, "sanatçı", "eine Person, die Kunst macht, z. B. Bilder oder Musik",
             [("Er ist ein bekannter Künstler.", "Tanınmış bir sanatçı."),
              ("Die Künstlerin stellt ihre Bilder aus.", "Sanatçı resimlerini sergiliyor.")],
             [],
             article="der", plural="die Künstler"),
        word("verstehen", "Verb", "anlamak", "die Bedeutung von etwas erkennen",
             [("Ich habe die Frage nicht verstanden.", "Soruyu anlamadım."),
              ("Er fühlte sich nicht verstanden.", "Anlaşılmadığını hissetti.")],
             [],
             auxiliary="hat", past_participle="verstanden"),
        word("Talent", N, "yetenek", "eine besondere Fähigkeit, etwas gut zu können",
             [("Sie hat ein großes Talent für Musik.", "Müziğe büyük yeteneği var."),
              ("Er hat ihr Talent erkannt.", "Onun yeteneğini fark etti.")],
             [],
             article="das", plural="die Talente"),
        word("Skizze", F, "eskiz, taslak çizim", "eine schnelle, einfache Zeichnung",
             [("Sie zeichnete Skizzen in ihr Heft.", "Defterine eskizler çiziyordu."),
              ("Mach erst eine Skizze.", "Önce bir taslak çiz.")],
             [],
             article="die", plural="die Skizzen"),
        word("Grafikdesignerin", F, "grafik tasarımcı (kadın)", "eine Frau, die beruflich Bilder, Logos und Layouts gestaltet",
             [("Selin ist Grafikdesignerin.", "Selin grafik tasarımcı."),
              ("Sie arbeitet als Grafikdesignerin in München.", "Münih'te grafik tasarımcı olarak çalışıyor.")],
             [],
             "Erkek: der Grafikdesigner.",
             article="die", plural="die Grafikdesignerinnen"),
        word("Zeugnis", N, "karne; referans", "ein Dokument mit den Noten eines Schülers; eine Bewertung",
             [("Am Ende des Jahres gibt es Zeugnisse.", "Yıl sonunda karneler verilir."),
              ("Das ist das schönste Zeugnis für einen Lehrer.", "Bu bir öğretmen için en güzel karne.")],
             [],
             article="das", plural="die Zeugnisse"),
        word("ehemalig", "Adjektiv", "eski, önceki", "früher, aber nicht mehr jetzt",
             [("Alle ehemaligen Schüler sind eingeladen.", "Bütün eski öğrenciler davetli."),
              ("Er ist mein ehemaliger Chef.", "Eski patronum.")],
             []),
        word("Aula", F, "konferans salonu (okul)", "ein großer Saal in einer Schule für Feiern und Versammlungen",
             [("Die Feier findet in der Aula statt.", "Tören konferans salonunda yapılıyor."),
              ("In der Aula hingen alte Fotos.", "Salonda eski fotoğraflar asılıydı.")],
             [],
             article="die", plural="die Aulen"),
        word("Banknachbarin", F, "sıra arkadaşı (kadın)", "eine Mitschülerin, die neben einem sitzt",
             [("Sie war meine Banknachbarin.", "O benim sıra arkadaşımdı."),
              ("Mein Banknachbar hat immer abgeschrieben.", "Sıra arkadaşım hep kopya çekerdi.")],
             [],
             article="die", plural="die Banknachbarinnen"),
        word("Hausmeister", M, "hademe, apartman görevlisi", "eine Person, die sich um ein Gebäude kümmert",
             [("Der Hausmeister repariert die Heizung.", "Görevli kaloriferi tamir ediyor."),
              ("Wir mussten beim Hausmeister unterschreiben.", "Görevliye imza atmamız gerekirdi.")],
             [],
             article="der", plural="die Hausmeister"),
        word("Kantine", F, "yemekhane", "ein Raum in einer Schule oder Firma, wo man zu Mittag isst",
             [("In der Kantine gab es Fischstäbchen.", "Yemekhanede balık kroket vardı."),
              ("Das Essen in der Kantine ist günstig.", "Yemekhanede yemek ucuz.")],
             [],
             article="die", plural="die Kantinen"),
        word("Stirn", F, "alın", "der Teil des Gesichts über den Augen",
             [("Sie schob die Brille auf die Stirn.", "Gözlüğünü alnına itti."),
              ("Er hat eine hohe Stirn.", "Geniş bir alnı var.")],
             [],
             article="die", plural="die Stirnen"),
        word("zögern", "Verb", "tereddüt etmek", "nicht sofort handeln, weil man unsicher ist",
             [("Sie zögerte einen Moment.", "Bir an tereddüt etti."),
              ("Zögern Sie nicht, mich anzurufen.", "Beni aramaktan çekinmeyin.")],
             [],
             auxiliary="hat", past_participle="gezögert"),
        word("Lügner", M, "yalancı", "eine Person, die nicht die Wahrheit sagt",
             [("Du bist ein Lügner!", "Sen bir yalancısın!"),
              ("Niemand mag Lügner.", "Kimse yalancıları sevmez.")],
             [],
             "Şakayla da kullanılır.",
             article="der", plural="die Lügner"),
        word("Unterricht", M, "ders (eğitim)", "die Zeit, in der Lehrer etwas unterrichten",
             [("Der Unterricht beginnt um acht.", "Ders sekizde başlıyor."),
              ("Im Matheunterricht hat sie gezeichnet.", "Matematik dersinde resim çizerdi.")],
             [],
             article="der", plural="—"),
    ],
    "questions": [
        listening_q("Als ich in der fünften Klasse war, hatte ich einen Lehrer, der mich sehr inspiriert hat.",
                    "Wann hatte die Person diesen Lehrer?", ["In der fünften Klasse", "Im Studium", "Im Kindergarten"]),
        listening_q("Immer wenn wir eine Klassenarbeit schrieben, hatte ich Bauchschmerzen.",
                    "Wann hatte die Person Bauchschmerzen?", ["Bei jeder Klassenarbeit", "Nur einmal", "In den Ferien"]),
        dictation_q("Als ich zur Schule ging, war ich sehr schüchtern."),
        vocab_q("Am Ende des Gymnasiums macht man das ___.", ["Abitur", "Zeugnis", "Jubiläum"]),
        vocab_q("In der Pause sind die Schüler auf dem ___.", ["Schulhof", "Unterricht", "Jahrgang"]),
        vocab_q("Mittags isst man in der ___.", ["Kantine", "Aula", "Klassenfahrt"]),
        vocab_q("Sie war unsicher und ___ einen Moment.", ["zögerte", "verstand", "lächelte"]),
        vocab_q("Er ist nicht mehr mein Chef. Er ist mein ___ Chef.", ["ehemaliger", "ehemalig", "ehemaligen"]),
        vocab_q("Sie kann sehr gut zeichnen. Sie hat viel ___.", ["Talent", "Zeugnis", "Unterricht"]),
        grammar_q("Gestern ___ ich einen alten Freund.", ["traf", "trefte", "trafte"]),
        grammar_q("___ ich klein war, wohnten wir in Augsburg.", ["Als", "Wenn", "Wann"]),
        grammar_q("Bevor sie nach München zog, ___ sie in Augsburg studiert.", ["hatte", "war", "hat"]),
        build_q("Präteritum yap: Wir gehen jeden Tag zur Schule.", "Wir gingen jeden Tag zur Schule."),
        build_q("als ile birleştir: Ich war zehn. Wir zogen um.", "Als ich zehn war, zogen wir um. | Wir zogen um, als ich zehn war."),
        speaking_q("Erzähl von deiner Schulzeit. Welcher Lehrer oder welches Erlebnis ist dir besonders in Erinnerung geblieben?",
                   "Präteritum, als/wenn ve Plusquamperfekt ile okul anılarını anlatır."),
    ],
}

U5 = {
    "order": 5,
    "level": "B1",
    "title": "Şikâyet ve iade",
    "theme_tag": "complaints",
    "story": """
Selin hatte sich lange auf ihre neue [[Kaffeemaschine]] gefreut. Es war eine Siebträgermaschine, die sie drei Monate lang verglichen und online für 489 Euro bestellt hatte. Die ersten zwei Wochen machte sie den besten Cappuccino, den Selin je zu Hause getrunken hatte.

Dann, an einem Montagmorgen, kam kein Kaffee mehr heraus. Die Maschine machte nur ein lautes Brummen, und unten tropfte Wasser auf die Arbeitsplatte.

Selin rief beim [[Kundenservice]] des Online-Shops an. Nach zwanzig Minuten in der [[Warteschleife]] meldete sich ein Mitarbeiter, der sehr müde klang.

„Haben Sie die Maschine vielleicht nicht richtig [[entkalkt|entkalken]]?“, fragte er.

„Sie ist zwei Wochen alt!“

„Hm. Dann schicken Sie sie bitte ein. Die Reparatur dauert vier bis sechs Wochen.“

„Sechs Wochen? Ich möchte keine [[Reparatur]]. Ich möchte eine neue Maschine oder mein Geld zurück. Das Gerät war von Anfang an [[mangelhaft]].“

„Das kann ich leider nicht entscheiden.“

Selin legte auf und war wütend. Am Abend erzählte sie es ihrem Nachbarn Tobias, dem Studenten, der den Hof mitgestaltet hatte. Tobias' Mutter war [[Rechtsanwältin]], und er wusste erstaunlich viel über [[Verbraucherrechte|Verbraucherrecht]].

„Du hast ein [[Recht]] auf [[Nacherfüllung]]“, erklärte er. „Das heißt: Der Händler darf zuerst reparieren oder ein neues Gerät schicken. Aber du darfst wählen, was dir lieber ist. Und wenn die Reparatur zweimal [[scheitert|scheitern]], kannst du vom Kauf [[zurücktreten]]. Wichtig ist: Schreib alles schriftlich, nicht nur am Telefon.“

Also schrieb Selin eine [[Reklamation]], die höflich, aber klar war:

„Sehr geehrte Damen und Herren,
am 3. März habe ich bei Ihnen die Kaffeemaschine ‚Barista Pro‘ (Bestellnummer 48-2210) gekauft. Nach zwei Wochen ist ein [[Defekt]] aufgetreten, der eine Nutzung unmöglich macht. Gemäß meinem [[gesetzlichen|gesetzlich]] [[Gewährleistungsanspruch|Gewährleistungsanspruch]] bitte ich Sie um die Lieferung eines neuen, [[einwandfreien|einwandfrei]] Geräts innerhalb von 14 Tagen. Fotos und ein Video des Defekts finden Sie im Anhang.
Mit freundlichen Grüßen
Selin Arslan“

Drei Tage später kam eine E-Mail, die ganz anders klang als das Telefonat. Man entschuldigte sich für die [[Unannehmlichkeiten|Unannehmlichkeit]] und schickte ihr einen [[Paketschein]] für die kaputte Maschine. Eine neue wurde sofort versandt — mit einem [[Gutschein]] über 30 Euro für Kaffeebohnen.

Am Samstag lud Selin Tobias auf einen Cappuccino ein. „Auf das Verbraucherrecht“, sagte sie und hob die Tasse.

„Und auf schriftliche Beschwerden“, sagte Tobias. „Die Leute, die nur am Telefon schimpfen, warten meistens am längsten.“
""",
    "grammar": [
        grammar(
            "Relativsätze: Nominativ ve Akkusativ",
            "Relatif zamir, atıfta bulunduğu ismin cinsini ve yan cümledeki görevini (hâlini) alır. Fiil sona gider.",
            "der/die/das (Nom.) · den/die/das (Akk.) · Plural: die",
            "Es war eine Maschine, die sie drei Monate lang verglichen hatte.",
            "Es war der beste Cappuccino, den Selin je getrunken hatte.",
            practice=[
                ("Das ist der Mann, ___ mir geholfen hat.", ["der", "den", "dem"]),
                ("Das ist die Maschine, ___ ich gekauft habe.", ["die", "der", "den"]),
            ],
        ),
        grammar(
            "Relativsätze: Dativ ve edatla",
            "Relatif zamir Dativ olabilir (dem, der, dem, denen) ya da bir edattan sonra gelebilir.",
            "dem/der/dem · Plural: denen · mit dem, von der, auf das …",
            "Tobias, dem sie alles erzählte, wusste viel über Verbraucherrechte.",
            "Das ist der Shop, bei dem ich bestellt habe.",
            practice=[
                ("Das ist die Kollegin, mit ___ ich arbeite.", ["der", "die", "dem"]),
                ("Die Kunden, ___ wir geholfen haben, sind zufrieden.", ["denen", "die", "den"]),
            ],
        ),
        grammar(
            "Resmî mektup kalıpları",
            "Resmî şikâyette sabit giriş ve kapanış kalıpları kullanılır; istek açık ve kibar ifade edilir.",
            "Sehr geehrte Damen und Herren, … · Ich bitte Sie um … · Mit freundlichen Grüßen",
            "Ich bitte Sie um die Lieferung eines neuen Geräts.",
            "Fotos finden Sie im Anhang.",
            practice=[
                ("Resmî mektup girişi hangisi?", ["Sehr geehrte Damen und Herren,", "Hallo Leute,", "Liebe Firma,"]),
                ("Resmî kapanış hangisi?", ["Mit freundlichen Grüßen", "Tschüss", "Bis bald"]),
            ],
        ),
    ],
    "words": [
        word("Kaffeemaschine", F, "kahve makinesi", "ein Gerät, das Kaffee macht",
             [("Die Kaffeemaschine ist kaputt.", "Kahve makinesi bozuk."),
              ("Ich habe eine neue Kaffeemaschine gekauft.", "Yeni bir kahve makinesi aldım.")],
             [],
             article="die", plural="die Kaffeemaschinen"),
        word("Kundenservice", M, "müşteri hizmetleri", "die Abteilung einer Firma, die Kunden hilft",
             [("Ich rufe beim Kundenservice an.", "Müşteri hizmetlerini arıyorum."),
              ("Der Kundenservice war sehr hilfreich.", "Müşteri hizmetleri çok yardımcıydı.")],
             [],
             article="der", plural="die Kundenservices"),
        word("Warteschleife", F, "bekleme hattı", "wenn man am Telefon wartet und Musik hört",
             [("Ich hänge seit zwanzig Minuten in der Warteschleife.", "Yirmi dakikadır hatta bekliyorum."),
              ("Die Warteschleife ist kostenlos.", "Bekleme hattı ücretsiz.")],
             ["in der Warteschleife hängen"],
             article="die", plural="die Warteschleifen"),
        word("entkalken", "Verb", "kireçten arındırmak", "den Kalk aus einem Gerät entfernen",
             [("Man sollte die Maschine regelmäßig entkalken.", "Makineyi düzenli olarak kireçten arındırmak gerekir."),
              ("Hast du den Wasserkocher entkalkt?", "Su ısıtıcısının kirecini temizledin mi?")],
             [],
             auxiliary="hat", past_participle="entkalkt"),
        word("Reparatur", F, "tamir", "die Arbeit, mit der man etwas Kaputtes wieder in Ordnung bringt",
             [("Die Reparatur dauert sechs Wochen.", "Tamir altı hafta sürüyor."),
              ("Die Reparatur ist kostenlos.", "Tamir ücretsiz.")],
             [],
             article="die", plural="die Reparaturen"),
        word("mangelhaft", "Adjektiv", "kusurlu", "mit Fehlern; nicht in Ordnung",
             [("Das Gerät war mangelhaft.", "Cihaz kusurluydu."),
              ("Die Qualität ist mangelhaft.", "Kalite yetersiz.")],
             [],
             "Okul notu olarak 5 (yetersiz) anlamına da gelir."),
        word("Rechtsanwältin", F, "avukat (kadın)", "eine Frau, die Menschen in rechtlichen Fragen berät und vertritt",
             [("Seine Mutter ist Rechtsanwältin.", "Annesi avukat."),
              ("Ich brauche einen Rechtsanwalt.", "Bir avukata ihtiyacım var.")],
             [],
             "Erkek: der Rechtsanwalt.",
             article="die", plural="die Rechtsanwältinnen"),
        word("Verbraucherrecht", N, "tüketici hakkı", "die Gesetze, die Kunden beim Kaufen schützen",
             [("Er weiß viel über Verbraucherrechte.", "Tüketici hakları konusunda çok şey biliyor."),
              ("Das Verbraucherrecht schützt die Kunden.", "Tüketici hukuku müşterileri korur.")],
             [],
             article="das", plural="die Verbraucherrechte"),
        word("Recht", N, "hak; hukuk", "etwas, das man laut Gesetz bekommen oder tun darf",
             [("Sie haben ein Recht auf Umtausch.", "Değişim hakkınız var."),
              ("Jeder hat das Recht auf Bildung.", "Herkesin eğitim hakkı vardır.")],
             ["ein Recht auf etwas haben", "recht haben"],
             "„recht haben“ (haklı olmak) küçük harfle yazılır.",
             article="das", plural="die Rechte"),
        word("Nacherfüllung", F, "ayıbın giderilmesi (onarım/değişim)", "das Recht des Käufers auf Reparatur oder ein neues Produkt",
             [("Der Kunde verlangt Nacherfüllung.", "Müşteri onarım ya da değişim talep ediyor."),
              ("Bei der Nacherfüllung kann man wählen.", "Ayıbın giderilmesinde seçim yapılabilir.")],
             [],
             article="die", plural="—"),
        word("scheitern", "Verb", "başarısız olmak", "nicht erfolgreich sein",
             [("Die Reparatur ist zweimal gescheitert.", "Tamir iki kez başarısız oldu."),
              ("Der Plan ist gescheitert.", "Plan suya düştü.")],
             [],
             auxiliary="ist", past_participle="gescheitert"),
        word("zurücktreten", "Verb", "(sözleşmeden) cayma hakkını kullanmak; istifa etmek", "einen Vertrag oder ein Amt aufgeben",
             [("Sie können vom Kauf zurücktreten.", "Satıştan cayabilirsiniz."),
              ("Der Minister ist zurückgetreten.", "Bakan istifa etti.")],
             ["vom Vertrag zurücktreten"],
             auxiliary="ist", past_participle="zurückgetreten"),
        word("Reklamation", F, "şikâyet (ürün kusuru)", "eine Beschwerde über ein fehlerhaftes Produkt",
             [("Ich schreibe eine Reklamation.", "Bir şikâyet yazıyorum."),
              ("Die Reklamation wurde schnell bearbeitet.", "Şikâyet hızlıca işleme alındı.")],
             [],
             article="die", plural="die Reklamationen"),
        word("Defekt", M, "arıza", "ein Fehler, durch den ein Gerät nicht funktioniert",
             [("Das Gerät hat einen Defekt.", "Cihazda bir arıza var."),
              ("Der Defekt trat nach zwei Wochen auf.", "Arıza iki hafta sonra ortaya çıktı.")],
             [],
             article="der", plural="die Defekte"),
        word("gesetzlich", "Adjektiv", "yasal", "so, wie es im Gesetz steht",
             [("Das ist gesetzlich geregelt.", "Bu yasayla düzenlenmiş."),
              ("die gesetzliche Garantie", "yasal garanti")],
             []),
        word("Gewährleistungsanspruch", M, "garanti/ayıp hakkı talebi", "das gesetzliche Recht, bei einem Mangel Reparatur oder Ersatz zu verlangen",
             [("Sie haben einen Gewährleistungsanspruch von zwei Jahren.", "İki yıllık ayıp sorumluluğu hakkınız var."),
              ("Der Gewährleistungsanspruch gilt auch online.", "Bu hak internet alışverişinde de geçerli.")],
             [],
             "Resmî bir kelimedir; günlük dilde „Gewährleistung“ denir.",
             article="der", plural="die Gewährleistungsansprüche"),
        word("einwandfrei", "Adjektiv", "kusursuz", "ohne Fehler; perfekt",
             [("Das neue Gerät funktioniert einwandfrei.", "Yeni cihaz kusursuz çalışıyor."),
              ("Ihr Deutsch ist einwandfrei.", "Almancası kusursuz.")],
             []),
        word("Unannehmlichkeit", F, "rahatsızlık, zahmet", "etwas Unangenehmes, ein Ärger",
             [("Wir entschuldigen uns für die Unannehmlichkeiten.", "Yaşanan rahatsızlık için özür dileriz."),
              ("Das hat viele Unannehmlichkeiten verursacht.", "Bu pek çok soruna yol açtı.")],
             [],
             "Resmî özürlerde kalıp ifadedir.",
             article="die", plural="die Unannehmlichkeiten"),
        word("Paketschein", M, "kargo etiketi", "ein Papier mit Adresse, das man auf ein Paket klebt",
             [("Wir schicken Ihnen einen Paketschein.", "Size bir kargo etiketi gönderiyoruz."),
              ("Den Paketschein kann man ausdrucken.", "Kargo etiketi yazdırılabilir.")],
             [],
             article="der", plural="die Paketscheine"),
        word("Gutschein", M, "hediye çeki, kupon", "ein Papier, mit dem man etwas kostenlos oder billiger bekommt",
             [("Ich habe einen Gutschein über 30 Euro bekommen.", "30 avroluk bir hediye çeki aldım."),
              ("Der Gutschein ist ein Jahr gültig.", "Kupon bir yıl geçerli.")],
             [],
             article="der", plural="die Gutscheine"),
    ],
    "questions": [
        listening_q("Ich möchte die Jacke zurückgeben, die ich letzte Woche gekauft habe. Der Reißverschluss ist kaputt.",
                    "Was ist das Problem?", ["Der Reißverschluss ist kaputt", "Die Jacke ist zu klein", "Die Farbe gefällt nicht"]),
        listening_q("Wir schicken Ihnen ein neues Gerät, das Sie innerhalb von drei Tagen bekommen.",
                    "Wann bekommt der Kunde das neue Gerät?", ["Innerhalb von drei Tagen", "In sechs Wochen", "Morgen"]),
        dictation_q("Das ist die Maschine, die ich gekauft habe."),
        vocab_q("Wenn ein Produkt kaputt ist, schreibt man eine ___.", ["Reklamation", "Reparatur", "Warteschleife"]),
        vocab_q("Ich habe zwanzig Minuten in der ___ gewartet.", ["Warteschleife", "Kaffeemaschine", "Nacherfüllung"]),
        vocab_q("Die Maschine hat einen ___. Sie funktioniert nicht.", ["Defekt", "Recht", "Kundenservice"]),
        vocab_q("Das neue Gerät funktioniert ___.", ["einwandfrei", "mangelhaft", "gesetzlich"]),
        vocab_q("Wir entschuldigen uns für die ___.", ["Unannehmlichkeiten", "Reparaturen", "Rechte"]),
        vocab_q("Die Reparatur hat nicht funktioniert. Sie ist ___.", ["gescheitert", "zurückgetreten", "entkalkt"]),
        grammar_q("Das ist der Kollege, ___ ich jeden Tag sehe.", ["den", "der", "dem"]),
        grammar_q("Die Frau, ___ ich das Paket gegeben habe, war sehr nett.", ["der", "die", "den"]),
        grammar_q("Das sind die Kunden, mit ___ ich gesprochen habe.", ["denen", "die", "den"]),
        build_q("Relativ cümleyle birleştir: Das ist das Handy. Ich habe es gestern gekauft.", "Das ist das Handy, das ich gestern gekauft habe."),
        build_q("Relativ cümleyle birleştir: Der Mann ist mein Nachbar. Er wohnt oben.", "Der Mann, der oben wohnt, ist mein Nachbar."),
        speaking_q("Du hast etwas gekauft, das nicht funktioniert. Erkläre am Telefon das Problem und sag, was du möchtest.",
                   "Relativ cümleler ve resmî ifadelerle şikâyetini açıklar."),
    ],
}

U6 = {
    "order": 6,
    "level": "B1",
    "title": "Gönüllü çalışma",
    "theme_tag": "volunteering",
    "story": """
Seit dem Hofprojekt hatte Selin Lust, sich noch mehr zu [[engagieren]]. Sie hatte keine Zeit für ein großes [[Ehrenamt]], aber zwei Stunden pro Woche, dachte sie, müssten möglich sein. Im Internet fand sie eine [[Organisation]], die [[Lesepaten|Lesepate]] für Grundschulkinder suchte: Erwachsene, die einmal pro Woche mit einem Kind lesen, um seine Lesefähigkeit zu [[fördern]].

Sie schrieb eine kurze Nachricht, und eine Woche später saß sie in einem [[Einführungskurs]]. Die [[Koordinatorin]], Frau Lehmann, erklärte die Regeln. „Es ist wichtig, pünktlich zu sein. Die Kinder verlassen sich auf Sie. Und versuchen Sie nicht, Lehrerin zu spielen. Sie sind da, damit das Kind Freude am Lesen bekommt — nicht, um es zu [[korrigieren]].“

Ihr Lesekind hieß Amir, war acht Jahre alt und vor zwei Jahren mit seiner Familie aus Syrien gekommen. Er sprach schon gut Deutsch, aber Lesen fand er langweilig. In der ersten Stunde saß er mit verschränkten Armen da und sagte kaum ein Wort.

„Was liest du gern?“, fragte Selin.

„Nichts.“

„Und was machst du gern?“

Er zuckte mit den Schultern. „Fußball. Und Dinosaurier.“

In der nächsten Woche brachte Selin ein Buch über Dinosaurier mit — und ihren [[Zeichenblock]]. Sie lasen eine Seite, und dann zeichnete Selin den Dinosaurier, über den sie gelesen hatten. Amir war [[fasziniert|faszinieren]]. „Kannst du einen T-Rex zeichnen, der Fußball spielt?“

„Klar. Aber nur, wenn du mir zuerst vorliest, was ein T-Rex frisst.“

So entstand ein [[Ritual]]. Amir las, um eine Zeichnung zu bekommen, und Selin zeichnete, damit er weiterlas. Nach drei Monaten las er nicht mehr nur eine Seite, sondern ein ganzes [[Kapitel]]. Seine Lehrerin erzählte Frau Lehmann, dass er sich zum ersten Mal [[freiwillig]] für das Vorlesen in der Klasse [[gemeldet|melden]] hatte.

Im Juni gab es ein kleines Fest für alle Lesepaten. Amirs Mutter kam auch. Sie sprach nur wenig Deutsch, aber sie gab Selin eine Dose mit selbst gebackenen Süßigkeiten und sagte: „Danke. Er liest jetzt zu Hause. Auch für seine kleine Schwester.“

Selin war [[sprachlos]]. Sie hatte angefangen, um etwas zu geben. Jetzt hatte sie das Gefühl, mehr bekommen zu haben.

Auf dem Heimweg dachte sie darüber nach, warum ihr das so wichtig geworden war. Vielleicht, weil Herr Novak, ihr Kunstlehrer, damals dasselbe für sie getan hatte: Er hatte nicht versucht, sie zu ändern. Er hatte [[herausgefunden|herausfinden]], was sie begeisterte, und es [[genutzt|nutzen]], um ihr Türen zu öffnen.

Im September [[verlängerte|verlängern]] sie ihr [[Engagement]] für ein weiteres Jahr. Amir hatte schon eine Bedingung gestellt: „Diesmal will ich einen Dinosaurier zeichnen. Du musst es mir [[beibringen]].“
""",
    "grammar": [
        grammar(
            "zu + Infinitiv",
            "Bazı fiil, sıfat ve kalıplardan sonra ikinci fiil zu + mastar ile gelir: versuchen, vergessen, Lust haben, es ist wichtig …",
            "Ich habe Lust, … zu + Infinitiv · Es ist wichtig, … zu sein",
            "Es ist wichtig, pünktlich zu sein.",
            "Versuchen Sie nicht, Lehrerin zu spielen.",
            practice=[
                ("Ich habe keine Zeit, das Buch ___.", ["zu lesen", "lesen", "zu lese"]),
                ("Es ist schön, dich ___.", ["zu sehen", "sehen", "zu siehst"]),
            ],
        ),
        grammar(
            "um … zu",
            "Amaç bildirir (… -mek için). İki cümlenin öznesi aynıysa kullanılır.",
            "…, um + … + zu + Infinitiv",
            "Erwachsene lesen mit Kindern, um ihre Lesefähigkeit zu fördern.",
            "Amir las, um eine Zeichnung zu bekommen.",
            practice=[
                ("Ich lerne Deutsch, ___ in Deutschland zu arbeiten.", ["um", "damit", "dass"]),
                ("Sie spart Geld, um ein Auto ___.", ["zu kaufen", "kaufen", "kauft"]),
            ],
        ),
        grammar(
            "damit",
            "Amaç bildirir; özneler farklıysa (ya da aynıyken de) damit + yan cümle kullanılır. Fiil sona gider.",
            "…, damit + özne + … + fiil",
            "Sie sind da, damit das Kind Freude am Lesen bekommt.",
            "Selin zeichnete, damit er weiterlas.",
            practice=[
                ("Ich erkläre es langsam, ___ du es verstehst.", ["damit", "um", "weil"]),
                ("Sie spricht laut, damit alle sie ___.", ["hören", "zu hören", "hören können zu"]),
            ],
        ),
    ],
    "words": [
        word("engagieren", "Verb", "(sich) bir işe gönüllü katılmak", "sich aktiv für eine Sache einsetzen",
             [("Sie engagiert sich für Kinder.", "Çocuklar için gönüllü çalışıyor."),
              ("Er hat sich in der Politik engagiert.", "Siyasette aktif rol aldı.")],
             ["sich engagieren für"],
             auxiliary="hat", past_participle="engagiert"),
        word("Ehrenamt", N, "gönüllü görev", "eine Arbeit, die man ohne Bezahlung für andere macht",
             [("Sie hat ein Ehrenamt im Sportverein.", "Spor kulübünde gönüllü görevi var."),
              ("Viele Rentner übernehmen ein Ehrenamt.", "Pek çok emekli gönüllü görev üstleniyor.")],
             [],
             article="das", plural="die Ehrenämter"),
        word("Organisation", F, "kuruluş, örgüt", "eine Gruppe mit einem bestimmten Ziel, z. B. ein Verein",
             [("Die Organisation hilft Kindern.", "Kuruluş çocuklara yardım ediyor."),
              ("Sie arbeitet für eine internationale Organisation.", "Uluslararası bir kuruluşta çalışıyor.")],
             [],
             article="die", plural="die Organisationen"),
        word("Lesepate", M, "okuma gönüllüsü", "ein Erwachsener, der regelmäßig mit einem Kind liest",
             [("Sie ist Lesepatin an einer Grundschule.", "Bir ilkokulda okuma gönüllüsü."),
              ("Die Schule sucht neue Lesepaten.", "Okul yeni okuma gönüllüleri arıyor.")],
             [],
             "Kadın: die Lesepatin.",
             article="der", plural="die Lesepaten"),
        word("fördern", "Verb", "desteklemek, geliştirmek", "jemandem helfen, sich zu entwickeln",
             [("Wir fördern junge Talente.", "Genç yetenekleri destekliyoruz."),
              ("Lesen fördert die Fantasie.", "Okumak hayal gücünü geliştirir.")],
             [],
             auxiliary="hat", past_participle="gefördert"),
        word("Einführungskurs", M, "tanıtım kursu, oryantasyon", "ein Kurs, der die Grundlagen erklärt",
             [("Vor dem Start gibt es einen Einführungskurs.", "Başlamadan önce bir tanıtım kursu var."),
              ("Der Einführungskurs dauert zwei Stunden.", "Oryantasyon iki saat sürüyor.")],
             [],
             article="der", plural="die Einführungskurse"),
        word("korrigieren", "Verb", "düzeltmek", "Fehler finden und verbessern",
             [("Die Lehrerin korrigiert die Tests.", "Öğretmen sınavları okuyor."),
              ("Bitte korrigieren Sie mich, wenn ich Fehler mache.", "Hata yaparsam lütfen düzeltin.")],
             [],
             auxiliary="hat", past_participle="korrigiert"),
        word("faszinieren", "Verb", "büyülemek", "großes Interesse wecken",
             [("Dinosaurier faszinieren Kinder.", "Dinozorlar çocukları büyüler."),
              ("Er war von dem Bild fasziniert.", "Resimden büyülenmişti.")],
             [],
             auxiliary="hat", past_participle="fasziniert"),
        word("freiwillig", "Adjektiv", "gönüllü olarak, isteyerek", "ohne dass man es muss; aus eigenem Willen",
             [("Er hat sich freiwillig gemeldet.", "Gönüllü olarak parmak kaldırdı."),
              ("Die Teilnahme ist freiwillig.", "Katılım isteğe bağlı.")],
             []),
        word("melden", "Verb", "(sich) parmak kaldırmak, haber vermek", "in der Schule die Hand heben; Bescheid geben",
             [("Er meldet sich im Unterricht.", "Derste parmak kaldırıyor."),
              ("Melde dich, wenn du angekommen bist.", "Varınca haber ver.")],
             ["sich melden"],
             auxiliary="hat", past_participle="gemeldet"),
        word("sprachlos", "Adjektiv", "dili tutulmuş", "so überrascht, dass man nichts sagen kann",
             [("Ich war sprachlos.", "Dilim tutuldu."),
              ("Die Nachricht machte sie sprachlos.", "Haber onu suskun bıraktı.")],
             []),
        word("herausfinden", "Verb", "öğrenmek, keşfetmek", "etwas durch Suchen oder Fragen erfahren",
             [("Ich habe herausgefunden, was ihn interessiert.", "Onu neyin ilgilendirdiğini buldum."),
              ("Wir müssen herausfinden, wer das war.", "Bunu kimin yaptığını bulmalıyız.")],
             [],
             auxiliary="hat", past_participle="herausgefunden"),
        word("nutzen", "Verb", "yararlanmak, kullanmak", "etwas für einen Zweck verwenden",
             [("Er hat ihr Interesse genutzt.", "Onun ilgisinden yararlandı."),
              ("Nutzen Sie die Gelegenheit!", "Fırsatı değerlendirin!")],
             [],
             auxiliary="hat", past_participle="genutzt"),
        word("verlängern", "Verb", "uzatmak", "länger machen; die Zeit von etwas vergrößern",
             [("Ich habe meinen Vertrag verlängert.", "Sözleşmemi uzattım."),
              ("Kann ich das Visum verlängern?", "Vizeyi uzatabilir miyim?")],
             [],
             auxiliary="hat", past_participle="verlängert"),
        word("Koordinatorin", F, "koordinatör (kadın)", "eine Frau, die die Arbeit einer Gruppe organisiert",
             [("Die Koordinatorin erklärte die Regeln.", "Koordinatör kuralları açıkladı."),
              ("Fragen Sie die Koordinatorin.", "Koordinatöre sorun.")],
             [],
             "Erkek: der Koordinator.",
             article="die", plural="die Koordinatorinnen"),
        word("Zeichenblock", M, "çizim defteri", "ein Block mit Papier zum Zeichnen",
             [("Sie brachte ihren Zeichenblock mit.", "Çizim defterini getirdi."),
              ("Der Zeichenblock ist fast voll.", "Çizim defteri neredeyse dolu.")],
             [],
             article="der", plural="die Zeichenblöcke"),
        word("beibringen", "Verb", "öğretmek", "jemandem zeigen, wie man etwas macht",
             [("Kannst du mir Zeichnen beibringen?", "Bana resim çizmeyi öğretebilir misin?"),
              ("Mein Vater hat mir Schwimmen beigebracht.", "Babam bana yüzmeyi öğretti.")],
             [],
             "Kişi Dativ, öğretilen şey Akkusativ'dir: jemandem etwas beibringen.",
             auxiliary="hat", past_participle="beigebracht"),
        word("Ritual", N, "ritüel, alışkanlık", "eine Handlung, die man immer auf die gleiche Weise wiederholt",
             [("So entstand ein Ritual.", "Böylece bir ritüel oluştu."),
              ("Der Morgenkaffee ist mein Ritual.", "Sabah kahvesi benim ritüelim.")],
             [],
             article="das", plural="die Rituale"),
        word("Kapitel", N, "bölüm (kitap)", "ein Teil eines Buches",
             [("Er liest jetzt ein ganzes Kapitel.", "Artık bütün bir bölüm okuyor."),
              ("Das Buch hat zwölf Kapitel.", "Kitap on iki bölüm.")],
             [],
             article="das", plural="die Kapitel"),
        word("Engagement", N, "katılım, gönüllü bağlılık", "der aktive Einsatz für eine Sache",
             [("Danke für Ihr Engagement!", "Katkınız için teşekkürler!"),
              ("Ihr Engagement für Kinder ist bewundernswert.", "Çocuklar için gösterdiği çaba takdire değer.")],
             [],
             "Fransızca kökenlidir.",
             article="das", plural="die Engagements"),
    ],
    "questions": [
        listening_q("Ich lese mit Kindern, um ihnen die Freude am Lesen zu zeigen.",
                    "Warum liest die Person mit Kindern?", ["Um Freude am Lesen zu zeigen", "Um Geld zu verdienen", "Um Deutsch zu lernen"]),
        listening_q("Es ist wichtig, pünktlich zu sein, damit die Kinder nicht warten müssen.",
                    "Warum soll man pünktlich sein?", ["Damit die Kinder nicht warten", "Weil der Kurs kurz ist", "Damit man früher geht"]),
        dictation_q("Ich habe Lust, mich ehrenamtlich zu engagieren."),
        vocab_q("Eine Arbeit ohne Bezahlung für andere ist ein ___.", ["Ehrenamt", "Ritual", "Kapitel"]),
        vocab_q("Kannst du mir Gitarre ___?", ["beibringen", "herausfinden", "verlängern"]),
        vocab_q("Niemand hat ihn gezwungen. Er hat es ___ gemacht.", ["freiwillig", "sprachlos", "fasziniert"]),
        vocab_q("Ich war so überrascht, dass ich ___ war.", ["sprachlos", "freiwillig", "engagiert"]),
        vocab_q("Ich möchte den Vertrag um ein Jahr ___.", ["verlängern", "korrigieren", "fördern"]),
        vocab_q("Das Buch hat zwanzig ___.", ["Kapitel", "Rituale", "Bedingungen"]),
        grammar_q("Ich versuche, jeden Tag zu ___.", ["lesen", "lese", "gelesen"]),
        grammar_q("Er spart, ___ eine Reise zu machen.", ["um", "damit", "dass"]),
        grammar_q("Ich spreche langsam, ___ alle mich verstehen.", ["damit", "um", "zu"]),
        build_q("um … zu ile birleştir: Ich lerne Deutsch. Ich will in München studieren.", "Ich lerne Deutsch, um in München zu studieren."),
        build_q("damit ile birleştir: Ich erkläre es noch einmal. Du verstehst es.", "Ich erkläre es noch einmal, damit du es verstehst."),
        speaking_q("Würdest du gern ein Ehrenamt machen? Was würdest du tun, und warum? Was ist dir dabei wichtig?",
                   "zu + Infinitiv, um … zu ve damit ile amaçlarını açıklar."),
    ],
}

U7 = {
    "order": 7,
    "level": "B1",
    "title": "Dijital yaşam",
    "theme_tag": "digital-life",
    "story": """
Im Januar machte Selin ein Experiment. Ihr Handy zeigte ihr am Ende der Woche ihre [[Bildschirmzeit]]: durchschnittlich fünf Stunden und zwölf Minuten pro Tag. Außerhalb der Arbeit. Sie war [[schockiert|schockieren]]. Das waren über 36 Stunden pro Woche — fast eine zweite Arbeitsstelle.

Wegen dieser Zahl beschloss sie, einen Monat lang ihr digitales Leben zu verändern. Nicht ganz ohne Handy — das war wegen der Arbeit unmöglich — aber [[bewusster|bewusst]].

Zuerst löschte sie die sozialen [[Netzwerke|Netzwerk]] vom Handy. Sie konnte sie noch am Laptop benutzen, aber nicht mehr nebenbei im Bus oder im Bett. Dann schaltete sie alle [[Benachrichtigungen|Benachrichtigung]] aus, außer für Anrufe und Nachrichten von ihrer Familie. Und das Handy durfte nicht mehr ins Schlafzimmer; sie kaufte sich einen alten [[Radiowecker]] für zwölf Euro auf dem [[Flohmarkt]].

Die erste Woche war schwer. Trotz ihres guten [[Vorsatzes|Vorsatz]] griff sie ständig nach dem Handy, ohne zu wissen, warum. Im Bus wusste sie nicht, wohin mit ihren Augen. Beim Warten in der Bäckerei fühlte sie sich fast nackt. Sie bemerkte, wie oft sie früher [[gescrollt|scrollen]] hatte, nur um ein Gefühl der Langeweile zu [[vermeiden]].

In der zweiten Woche wurde es leichter. Sie fing an, im Bus aus dem Fenster zu schauen, und entdeckte Dinge in ihrem eigenen Viertel, die sie noch nie bemerkt hatte: einen kleinen Buchladen, eine Mosaikwand aus den Siebzigern, eine Bäckerei mit türkischem Simit. Sie las abends wieder Bücher — innerhalb eines Monats vier Stück, mehr als im ganzen letzten Jahr.

Aber nicht alles war positiv. Wegen ihrer [[Abwesenheit]] in den sozialen Medien verpasste sie die Einladung zu einer Geburtstagsfeier, die nur in einer Gruppe [[verschickt|verschicken]] worden war. Ihre Freundin Jana war ein bisschen [[beleidigt]]. Und Selin merkte, dass ein Teil ihrer Arbeit als Designerin davon abhing, die [[Trends|Trend]] im Internet zu kennen.

Am Ende des Monats zog sie [[Bilanz]]. Ihre Bildschirmzeit lag bei einer Stunde und vierzig Minuten pro Tag. Sie schlief besser und war [[konzentrierter|konzentriert]]. Gleichzeitig wusste sie jetzt, dass es nicht um ein [[Verbot]] ging, sondern um [[Kontrolle]].

Sie installierte die Netzwerke wieder — aber nur auf dem Laptop, und mit einem [[Zeitlimit]] von zwanzig Minuten pro Tag. Jana schrieb sie eine lange, persönliche Nachricht, um sich zu entschuldigen. Und den Radiowecker behielt sie.

„Die Ironie des Ganzen“, schrieb sie später in einem Blogbeitrag, den erstaunlich viele Leute lasen, „ist, dass ich das Internet zu schätzen gelernt habe, seit ich weniger Zeit darin verbringe. Die Technik ist nicht das Problem. Das Problem ist die [[Gewohnheit]], sie ohne Nachdenken zu benutzen.“
""",
    "grammar": [
        grammar(
            "Genitiv",
            "Sahiplik ve aidiyet için Genitiv kullanılır: des/eines (eril, nötr; isim -s/-es alır), der/einer (dişil, çoğul).",
            "des Monats · der Woche · eines Kindes · der Freunde",
            "Am Ende der Woche zeigte das Handy ihre Bildschirmzeit.",
            "Die Ironie des Ganzen ist …",
            practice=[
                ("Am Ende ___ Monats zog sie Bilanz.", ["des", "dem", "der"]),
                ("Das ist das Auto ___ Nachbarin.", ["der", "des", "die"]),
            ],
        ),
        grammar(
            "wegen ve trotz + Genitiv",
            "wegen (… yüzünden) sebep, trotz (… -e rağmen) karşıtlık bildirir. Yazı dilinde ikisi de Genitiv alır; konuşmada sık sık Dativ duyulur.",
            "wegen des Wetters · trotz des Regens · wegen der Arbeit",
            "Das war wegen der Arbeit unmöglich.",
            "Trotz ihres guten Vorsatzes griff sie ständig nach dem Handy.",
            practice=[
                ("___ des Regens gingen wir spazieren.", ["Trotz", "Wegen", "Während"]),
                ("Wegen ___ Staus kam ich zu spät.", ["des", "dem", "den"]),
            ],
        ),
        grammar(
            "innerhalb, außerhalb, während + Genitiv",
            "Zaman ve yer bildiren bu edatlar da Genitiv alır.",
            "innerhalb eines Monats · außerhalb der Arbeit · während des Essens",
            "Innerhalb eines Monats las sie vier Bücher.",
            "Außerhalb der Arbeit war sie fünf Stunden online.",
            practice=[
                ("___ des Essens ist das Handy tabu.", ["Während", "Trotz", "Wegen"]),
                ("Innerhalb ___ Woche bekommen Sie eine Antwort.", ["einer", "eine", "einem"]),
            ],
        ),
    ],
    "words": [
        word("Bildschirmzeit", F, "ekran süresi", "die Zeit, die man am Handy oder Computer verbringt",
             [("Meine Bildschirmzeit ist zu hoch.", "Ekran sürem çok yüksek."),
              ("Das Handy zeigt die Bildschirmzeit an.", "Telefon ekran süresini gösteriyor.")],
             [],
             article="die", plural="die Bildschirmzeiten"),
        word("schockieren", "Verb", "şok etmek", "sehr überraschen, meistens negativ",
             [("Die Zahl hat mich schockiert.", "Rakam beni şok etti."),
              ("Sie war schockiert.", "Şoktaydı.")],
             [],
             auxiliary="hat", past_participle="schockiert"),
        word("bewusst", "Adjektiv", "bilinçli", "so, dass man genau weiß, was man tut",
             [("Ich möchte bewusster leben.", "Daha bilinçli yaşamak istiyorum."),
              ("Sie hat sich bewusst dafür entschieden.", "Bilinçli olarak buna karar verdi.")],
             []),
        word("Netzwerk", N, "ağ; sosyal ağ", "ein System von Verbindungen; eine Plattform im Internet",
             [("Sie löschte die sozialen Netzwerke vom Handy.", "Sosyal ağları telefondan sildi."),
              ("Ein gutes Netzwerk hilft bei der Jobsuche.", "İyi bir çevre iş aramada yardımcı olur.")],
             ["soziale Netzwerke"],
             article="das", plural="die Netzwerke"),
        word("Benachrichtigung", F, "bildirim", "eine Nachricht auf dem Handy, die über etwas Neues informiert",
             [("Ich habe alle Benachrichtigungen ausgeschaltet.", "Bütün bildirimleri kapattım."),
              ("Die Benachrichtigungen stören mich.", "Bildirimler beni rahatsız ediyor.")],
             [],
             article="die", plural="die Benachrichtigungen"),
        word("Radiowecker", M, "radyolu çalar saat", "ein Wecker mit Radio",
             [("Sie kaufte einen alten Radiowecker.", "Eski bir radyolu çalar saat aldı."),
              ("Der Radiowecker weckt mich mit Musik.", "Radyolu saat beni müzikle uyandırıyor.")],
             [],
             article="der", plural="die Radiowecker"),
        word("scrollen", "Verb", "kaydırmak (ekranda)", "auf einem Bildschirm nach oben oder unten bewegen",
             [("Er scrollt stundenlang durch Instagram.", "Saatlerce Instagram'da geziniyor."),
              ("Scrollen Sie nach unten.", "Aşağı kaydırın.")],
             [],
             auxiliary="hat", past_participle="gescrollt"),
        word("vermeiden", "Verb", "kaçınmak", "etwas nicht tun, um ein Problem nicht zu haben",
             [("Sie wollte Langeweile vermeiden.", "Can sıkıntısından kaçınmak istiyordu."),
              ("Vermeiden Sie Zucker am Abend.", "Akşam şekerden kaçının.")],
             [],
             auxiliary="hat", past_participle="vermieden"),
        word("Abwesenheit", F, "yokluk, bulunmama", "die Zeit, in der jemand nicht da ist",
             [("Wegen ihrer Abwesenheit verpasste sie die Einladung.", "Orada olmadığı için daveti kaçırdı."),
              ("Während meiner Abwesenheit hilft Ihnen Herr Weber.", "Yokluğumda size Bay Weber yardımcı olacak.")],
             [],
             article="die", plural="die Abwesenheiten"),
        word("verschicken", "Verb", "göndermek", "etwas an viele Leute schicken",
             [("Die Einladung wurde in der Gruppe verschickt.", "Davet grupta gönderilmişti."),
              ("Wir verschicken die Pakete morgen.", "Paketleri yarın gönderiyoruz.")],
             [],
             auxiliary="hat", past_participle="verschickt"),
        word("Trend", M, "trend, eğilim", "eine neue Entwicklung, die viele Menschen mitmachen",
             [("Sie muss die Trends kennen.", "Trendleri bilmesi gerekiyor."),
              ("Das ist ein neuer Trend.", "Bu yeni bir trend.")],
             [],
             article="der", plural="die Trends"),
        word("Bilanz", F, "bilanço, değerlendirme", "eine Zusammenfassung von Ergebnissen",
             [("Am Ende des Monats zog sie Bilanz.", "Ay sonunda değerlendirme yaptı."),
              ("Die Bilanz ist positiv.", "Sonuç olumlu.")],
             ["Bilanz ziehen"],
             article="die", plural="die Bilanzen"),
        word("konzentriert", "Adjektiv", "odaklanmış", "mit voller Aufmerksamkeit",
             [("Sie war konzentrierter als vorher.", "Eskisinden daha odaklıydı."),
              ("Er arbeitet sehr konzentriert.", "Çok odaklanmış çalışıyor.")],
             []),
        word("Verbot", N, "yasak", "eine Regel, die sagt, dass etwas nicht erlaubt ist",
             [("Es geht nicht um ein Verbot.", "Mesele bir yasak değil."),
              ("Hier gilt ein Rauchverbot.", "Burada sigara yasağı var.")],
             [],
             article="das", plural="die Verbote"),
        word("Kontrolle", F, "kontrol", "die Fähigkeit, etwas zu steuern",
             [("Es geht um Kontrolle.", "Mesele kontrol."),
              ("Er hat die Kontrolle verloren.", "Kontrolü kaybetti.")],
             [],
             article="die", plural="die Kontrollen"),
        word("Zeitlimit", N, "süre sınırı", "eine feste maximale Zeit für etwas",
             [("Ich habe ein Zeitlimit von zwanzig Minuten.", "Yirmi dakikalık bir süre sınırım var."),
              ("Die Prüfung hat ein Zeitlimit.", "Sınavın süre sınırı var.")],
             [],
             article="das", plural="die Zeitlimits"),
        word("Gewohnheit", F, "alışkanlık", "etwas, das man immer wieder macht, oft ohne nachzudenken",
             [("Das ist eine schlechte Gewohnheit.", "Bu kötü bir alışkanlık."),
              ("Alte Gewohnheiten zu ändern ist schwer.", "Eski alışkanlıkları değiştirmek zordur.")],
             [],
             article="die", plural="die Gewohnheiten"),
        word("Vorsatz", M, "niyet, karar", "etwas, das man sich fest vornimmt",
             [("Trotz ihres guten Vorsatzes griff sie nach dem Handy.", "İyi niyetine rağmen telefona uzandı."),
              ("Was sind deine Vorsätze fürs neue Jahr?", "Yeni yıl kararların neler?")],
             ["gute Vorsätze"],
             article="der", plural="die Vorsätze"),
        word("Flohmarkt", M, "bit pazarı", "ein Markt, auf dem man alte, gebrauchte Sachen kauft und verkauft",
             [("Ich habe den Wecker auf dem Flohmarkt gekauft.", "Saati bit pazarından aldım."),
              ("Am Sonntag gehen wir auf den Flohmarkt.", "Pazar günü bit pazarına gidiyoruz.")],
             [],
             article="der", plural="die Flohmärkte"),
        word("beleidigt", "Adjektiv", "alınmış, gücenmiş", "traurig oder ärgerlich, weil man sich schlecht behandelt fühlt",
             [("Jana war ein bisschen beleidigt.", "Jana biraz alınmıştı."),
              ("Sei nicht beleidigt!", "Gücenme!")],
             []),
    ],
    "questions": [
        listening_q("Wegen des Regens haben wir den Ausflug abgesagt, aber trotz des Wetters waren alle gut gelaunt.",
                    "Warum wurde der Ausflug abgesagt?", ["Wegen des Regens", "Wegen der Arbeit", "Wegen einer Krankheit"]),
        listening_q("Innerhalb eines Monats habe ich meine Bildschirmzeit um die Hälfte reduziert.",
                    "Wie viel hat die Person ihre Bildschirmzeit reduziert?", ["Um die Hälfte", "Um ein Viertel", "Gar nicht"]),
        dictation_q("Trotz des schlechten Wetters gingen wir spazieren."),
        vocab_q("Die Zeit am Handy nennt man ___.", ["Bildschirmzeit", "Bilanz", "Abwesenheit"]),
        vocab_q("Ich habe alle ___ ausgeschaltet, damit mich das Handy nicht stört.", ["Benachrichtigungen", "Netzwerke", "Trends"]),
        vocab_q("Jeden Morgen Kaffee trinken ist meine ___.", ["Gewohnheit", "Kontrolle", "Verbot"]),
        vocab_q("Am Ende des Jahres ___ wir Bilanz.", ["ziehen", "machen", "stellen"]),
        vocab_q("Gebrauchte Sachen kann man auf dem ___ kaufen.", ["Flohmarkt", "Radiowecker", "Vorsatz"]),
        vocab_q("Sie war ___, weil ich sie nicht eingeladen habe.", ["beleidigt", "konzentriert", "bewusst"]),
        grammar_q("Das ist das Handy ___ Bruders.", ["meines", "meinem", "meinen"]),
        grammar_q("___ der Arbeit konnte ich nicht kommen.", ["Wegen", "Trotz", "Innerhalb"]),
        grammar_q("Trotz ___ Müdigkeit arbeitete er weiter.", ["seiner", "seine", "seinem"]),
        build_q("Genitiv ile yaz: das Ende / der Film", "das Ende des Films"),
        build_q("trotz ile yaz: Es regnet, aber wir gehen spazieren. (der Regen)", "Trotz des Regens gehen wir spazieren. | Wir gehen trotz des Regens spazieren."),
        speaking_q("Wie viel Zeit verbringst du am Handy? Was ist positiv, was negativ? Was möchtest du ändern?",
                   "Genitiv ve wegen/trotz ile dijital alışkanlıklarını değerlendirir."),
    ],
}

U8 = {
    "order": 8,
    "level": "B1",
    "title": "Hayaller ve planlar",
    "theme_tag": "future-plans",
    "story": """
An einem warmen Abend im Juli saßen Selin und Jana auf Selins Balkon in Haidhausen. Unten im Hof wuchsen Tomaten in den Hochbeeten, und irgendwo spielte jemand Gitarre. Es war genau ein Jahr her, dass Selin in die Wohnung eingezogen war.

„Weißt du noch, wie [[verzweifelt]] du letzten Sommer warst?“, fragte Jana. „Vierzig Absagen.“

„Erinnere mich nicht daran“, lachte Selin. „Wenn Herr Huber mich damals nicht genommen hätte, würde ich vielleicht immer noch bei meinen Eltern in Augsburg wohnen.“

„Und jetzt? Was kommt als Nächstes?“

Selin dachte nach. Sie hatte eine gute Arbeit, nette Nachbarn und mit Amir einen kleinen Freund, der inzwischen eigene Dinosaurier-Comics zeichnete. Aber es gab etwas, das sie schon lange [[beschäftigte|beschäftigen]].

„Wenn ich [[mutiger|mutig]] wäre“, sagte sie langsam, „würde ich mich selbstständig machen. Ein eigenes kleines [[Studio]] für [[Illustration]]. Bücher für Kinder, Plakate für Projekte wie unseren Hof… Arbeit, die etwas [[bedeutet|bedeuten]].“

„Und warum machst du es nicht?“

„Weil es ein [[Risiko]] ist. Ich hätte kein festes [[Einkommen]] mehr. Und was wäre, wenn keine Aufträge kämen?“

Jana schwieg einen Moment. „Weißt du, was du mir letztes Jahr gesagt hast, als ich überlegt habe, nach Wien zu ziehen? ‚Wenn du es nicht versuchst, wirst du es immer [[bereuen]].‘“

Selin musste lächeln. „Das klingt nach mir.“

„Also: Was bräuchtest du?“

Sie fingen an, Pläne zu machen — auf einer [[Serviette]], wie in einem Film. Selin würde nicht sofort kündigen. Zuerst würde sie mit Herrn Wagner sprechen, ob sie auf [[Teilzeit]] gehen könnte. Mit den freien Tagen würde sie ein [[Portfolio]] aufbauen und erste [[Kunden|Kunde]] suchen. Sie hatte etwas [[Erspartes]], genug für sechs Monate. Und die Organisation der Lesepaten hatte schon gefragt, ob sie ihre neuen [[Flyer]] gestalten könnte.

„In zwei Jahren“, sagte Jana, „wirst du dein eigenes Studio haben. Ich sehe es schon. Mit einem großen Fenster und Pflanzen und einem Schild an der Tür.“

„Und einer Kaffeemaschine, die funktioniert“, sagte Selin.

Sie lachten. Dann wurde Selin [[ernst]]. „Ich wünschte, ich wäre so [[zuversichtlich]] wie du.“

„Du musst nicht zuversichtlich sein. Du musst nur anfangen.“

Später in der Nacht, als Jana gegangen war, blieb Selin noch auf dem Balkon sitzen. Sie dachte an ihre Großeltern, die in den Sechzigerjahren aus einem Dorf in Anatolien nach Augsburg gekommen waren, ohne ein Wort Deutsch, mit einem Koffer und einem [[Traum]]. Sie hatten nie [[aufgegeben|aufgeben]].

Selin nahm ihr Handy, öffnete den Kalender und trug einen Termin ein: „Montag, 10 Uhr — Gespräch mit Herrn Wagner.“

Dann, nach kurzem Zögern, schrieb sie darunter: „Der [[Anfang]] von etwas.“
""",
    "grammar": [
        grammar(
            "Konjunktiv II ile gerçek dışı koşul",
            "Gerçek olmayan ya da hayalî durumlar için wenn + Konjunktiv II, ana cümlede würde + mastar (ya da wäre/hätte) kullanılır.",
            "Wenn ich … wäre/hätte, würde ich …",
            "Wenn ich mutiger wäre, würde ich mich selbstständig machen.",
            "Was wäre, wenn keine Aufträge kämen?",
            practice=[
                ("Wenn ich Zeit ___, würde ich reisen.", ["hätte", "habe", "hatte"]),
                ("Wenn ich reich wäre, ___ ich ein Haus kaufen.", ["würde", "werde", "wurde"]),
            ],
        ),
        grammar(
            "Dilek bildirmek: Ich wünschte …",
            "Gerçek olmayan dilekler Ich wünschte, … ya da Wenn … nur … ile Konjunktiv II kullanılarak anlatılır.",
            "Ich wünschte, ich wäre/hätte … · Wenn ich nur … hätte!",
            "Ich wünschte, ich wäre so zuversichtlich wie du.",
            "Wenn ich nur mehr Mut hätte!",
            practice=[
                ("Ich wünschte, ich ___ mehr Zeit.", ["hätte", "habe", "würde"]),
                ("Ich wünschte, er ___ hier.", ["wäre", "ist", "war"]),
            ],
        ),
        grammar(
            "Futur I",
            "Gelecek için plan, tahmin ve kesin beklenti bildirir: werden + mastar. Günlük dilde çoğu zaman Präsens + zaman ifadesi yeterlidir.",
            "ich werde · du wirst · er/sie wird · wir werden + Infinitiv",
            "In zwei Jahren wirst du dein eigenes Studio haben.",
            "Wenn du es nicht versuchst, wirst du es immer bereuen.",
            practice=[
                ("Nächstes Jahr ___ ich nach Wien ziehen.", ["werde", "würde", "wird"]),
                ("Du ___ es schaffen!", ["wirst", "wird", "werdest"]),
            ],
        ),
    ],
    "words": [
        word("verzweifelt", "Adjektiv", "çaresiz, umutsuz", "ohne Hoffnung; sehr unglücklich, weil man keine Lösung findet",
             [("Letzten Sommer war ich verzweifelt.", "Geçen yaz çaresizdim."),
              ("Sie suchte verzweifelt eine Wohnung.", "Umutsuzca bir ev arıyordu.")],
             []),
        word("beschäftigen", "Verb", "meşgul etmek, aklını kurcalamak", "jemanden in Gedanken nicht loslassen",
             [("Diese Frage beschäftigt mich schon lange.", "Bu soru uzun zamandır aklımı kurcalıyor."),
              ("Die Firma beschäftigt 200 Mitarbeiter.", "Şirket 200 kişi çalıştırıyor.")],
             [],
             auxiliary="hat", past_participle="beschäftigt"),
        word("Illustration", F, "illüstrasyon, resimleme", "ein Bild, das einen Text erklärt oder schmückt",
             [("Sie zeichnet Illustrationen für Kinderbücher.", "Çocuk kitapları için illüstrasyon çiziyor."),
              ("Die Illustrationen sind wunderschön.", "Resimler çok güzel.")],
             [],
             article="die", plural="die Illustrationen"),
        word("Studio", N, "stüdyo, atölye", "ein Raum, in dem ein Künstler oder Designer arbeitet",
             [("Sie träumt von einem eigenen Studio.", "Kendi stüdyosunu hayal ediyor."),
              ("Das Studio hat ein großes Fenster.", "Atölyenin büyük bir penceresi var.")],
             [],
             article="das", plural="die Studios"),
        word("bedeuten", "Verb", "anlamına gelmek, önemli olmak", "einen Sinn haben; wichtig sein",
             [("Was bedeutet dieses Wort?", "Bu kelime ne anlama geliyor?"),
              ("Die Arbeit bedeutet mir viel.", "İş benim için çok şey ifade ediyor.")],
             [],
             auxiliary="hat", past_participle="bedeutet"),
        word("Risiko", N, "risk", "die Möglichkeit, dass etwas schiefgeht",
             [("Das ist ein großes Risiko.", "Bu büyük bir risk."),
              ("Er geht kein Risiko ein.", "Hiç risk almıyor.")],
             ["ein Risiko eingehen"],
             article="das", plural="die Risiken"),
        word("bereuen", "Verb", "pişman olmak", "traurig sein, dass man etwas getan oder nicht getan hat",
             [("Du wirst es nicht bereuen.", "Pişman olmayacaksın."),
              ("Ich bereue nichts.", "Hiçbir şeyden pişman değilim.")],
             [],
             auxiliary="hat", past_participle="bereut"),
        word("Portfolio", N, "portfolyo", "eine Sammlung von Arbeitsbeispielen",
             [("Sie baut ein Portfolio auf.", "Bir portfolyo oluşturuyor."),
              ("Schicken Sie uns Ihr Portfolio.", "Bize portfolyonuzu gönderin.")],
             [],
             article="das", plural="die Portfolios"),
        word("Erspartes", N, "birikim", "Geld, das man gespart hat",
             [("Sie hat etwas Erspartes.", "Biraz birikimi var."),
              ("Er hat sein ganzes Erspartes investiert.", "Bütün birikimini yatırdı.")],
             [],
             "Sıfat gibi çekimlenir: mein Erspartes.",
             article="das", plural="—"),
        word("zuversichtlich", "Adjektiv", "umutlu, kendinden emin", "sicher, dass etwas gut wird",
             [("Ich bin zuversichtlich, dass es klappt.", "İşe yarayacağından eminim."),
              ("Sie klang sehr zuversichtlich.", "Çok umutlu görünüyordu.")],
             []),
        word("Traum", M, "rüya, hayal", "ein großer Wunsch für die Zukunft; Bilder im Schlaf",
             [("Sie kamen mit einem Koffer und einem Traum.", "Bir bavul ve bir hayalle geldiler."),
              ("Mein Traum ist ein eigenes Haus.", "Hayalim kendi evim.")],
             [],
             article="der", plural="die Träume"),
        word("Anfang", M, "başlangıç", "der erste Teil oder Moment von etwas",
             [("Das ist der Anfang von etwas Neuem.", "Bu yeni bir şeyin başlangıcı."),
              ("Am Anfang war es schwer.", "Başta zordu.")],
             ["am Anfang"],
             article="der", plural="die Anfänge"),
        word("mutig", "Adjektiv", "cesur", "ohne Angst; bereit, etwas Schwieriges zu tun",
             [("Wenn ich mutiger wäre…", "Daha cesur olsaydım…"),
              ("Das war eine mutige Entscheidung.", "Cesur bir karardı.")],
             []),
        word("Einkommen", N, "gelir", "das Geld, das man regelmäßig verdient",
             [("Ich hätte kein festes Einkommen mehr.", "Artık düzenli bir gelirim olmazdı."),
              ("Ihr Einkommen ist gestiegen.", "Geliri arttı.")],
             ["festes Einkommen"],
             article="das", plural="die Einkommen"),
        word("Teilzeit", F, "yarı zamanlı çalışma", "Arbeit mit weniger Stunden als normal",
             [("Sie möchte auf Teilzeit gehen.", "Yarı zamanlıya geçmek istiyor."),
              ("Ich arbeite in Teilzeit.", "Yarı zamanlı çalışıyorum.")],
             ["in Teilzeit arbeiten"],
             "Tam zamanlı: Vollzeit.",
             article="die", plural="—"),
        word("Kunde", M, "müşteri", "eine Person oder Firma, die etwas kauft oder eine Arbeit bestellt",
             [("Sie sucht erste Kunden.", "İlk müşterilerini arıyor."),
              ("Der Kunde ist zufrieden.", "Müşteri memnun.")],
             [],
             "Kadın: die Kundin.",
             article="der", plural="die Kunden"),
        word("Flyer", M, "el ilanı, broşür", "ein kleines Blatt Papier mit Werbung oder Informationen",
             [("Sie gestaltet die neuen Flyer.", "Yeni broşürleri tasarlıyor."),
              ("Wir verteilen Flyer in der Stadt.", "Şehirde el ilanı dağıtıyoruz.")],
             [],
             article="der", plural="die Flyer"),
        word("Serviette", F, "peçete", "ein kleines Tuch aus Papier oder Stoff, das man beim Essen benutzt",
             [("Sie machten Pläne auf einer Serviette.", "Bir peçetenin üstünde plan yaptılar."),
              ("Kann ich bitte eine Serviette haben?", "Bir peçete alabilir miyim?")],
             [],
             article="die", plural="die Servietten"),
        word("ernst", "Adjektiv", "ciddi", "nicht lustig; mit wichtigen Gedanken",
             [("Dann wurde sie ernst.", "Sonra ciddileşti."),
              ("Das ist ein ernstes Problem.", "Bu ciddi bir sorun.")],
             ["ernst nehmen"]),
        word("aufgeben", "Verb", "pes etmek, vazgeçmek", "aufhören, etwas zu versuchen",
             [("Sie hatten nie aufgegeben.", "Hiç pes etmemişlerdi."),
              ("Gib nicht auf!", "Pes etme!")],
             [],
             auxiliary="hat", past_participle="aufgegeben"),
    ],
    "questions": [
        listening_q("Wenn ich mehr Geld hätte, würde ich ein eigenes Café eröffnen.",
                    "Was würde die Person mit mehr Geld machen?", ["Ein Café eröffnen", "Reisen", "Ein Haus kaufen"]),
        listening_q("Nächstes Jahr werde ich auf Teilzeit gehen, um mehr Zeit für meine Familie zu haben.",
                    "Warum geht die Person auf Teilzeit?", ["Für mehr Zeit mit der Familie", "Wegen einer Krankheit", "Für ein Studium"]),
        dictation_q("Wenn ich mutiger wäre, würde ich mich selbstständig machen."),
        vocab_q("Geld, das man gespart hat, ist das ___.", ["Ersparte", "Einkommen", "Risiko"]),
        vocab_q("Sie arbeitet nur zwanzig Stunden pro Woche. Sie arbeitet in ___.", ["Teilzeit", "Studio", "Traum"]),
        vocab_q("Eine Sammlung von Arbeitsproben ist ein ___.", ["Portfolio", "Flyer", "Studio"]),
        vocab_q("Ich bin sicher, dass alles gut wird. Ich bin ___.", ["zuversichtlich", "verzweifelt", "ernst"]),
        vocab_q("Es ist schwer, aber gib nicht ___!", ["auf", "an", "zu"]),
        vocab_q("Eine eigene Firma zu gründen ist immer ein ___.", ["Risiko", "Zögern", "Erspartes"]),
        grammar_q("Wenn ich Zeit hätte, ___ ich mehr lesen.", ["würde", "werde", "wurde"]),
        grammar_q("Ich wünschte, ich ___ reicher.", ["wäre", "bin", "würde"]),
        grammar_q("In zehn Jahren ___ wir in einem eigenen Haus wohnen.", ["werden", "würden", "wurden"]),
        build_q("Konjunktiv II ile yaz: Ich habe kein Auto. Ich fahre nicht ans Meer. (Wenn ich …)",
                "Wenn ich ein Auto hätte, würde ich ans Meer fahren. | Wenn ich ein Auto hätte, führe ich ans Meer. | Ich würde ans Meer fahren, wenn ich ein Auto hätte."),
        build_q("Futur I ile yaz: Ich ziehe nächstes Jahr nach Berlin.", "Ich werde nächstes Jahr nach Berlin ziehen."),
        speaking_q("Was würdest du machen, wenn du keine Angst hättest? Was wirst du in den nächsten fünf Jahren tun?",
                   "Konjunktiv II ile hayallerini, Futur I ile planlarını anlatır."),
    ],
}

UNITS = [U1, U2, U3, U4, U5, U6, U7, U8]
