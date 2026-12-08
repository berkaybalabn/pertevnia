from .. import build_q, dictation_q, grammar_q, reading_q, speaking_q, vocab_q
from .a1 import UNITS as A1
from .a2 import UNITS as A2
from .b1 import UNITS as B1

UNITS = A1 + A2 + B1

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
