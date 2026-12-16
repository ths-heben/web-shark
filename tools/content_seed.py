#!/usr/bin/env python3
"""One-off: writes the initial content of the new 304shark.info into Statamic.

Texts come from the static preview (and from the current WordPress site).
Run from the project root: python3 tools/content_seed.py
After this, content is edited in the control panel or in content/ directly.
"""
import os
import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def entry(coll, slug, data, body=None):
    path = os.path.join(ROOT, 'content/collections', coll, slug + '.md')
    os.makedirs(os.path.dirname(path), exist_ok=True)
    fm = yaml.safe_dump(data, allow_unicode=True, sort_keys=False, width=1000)
    with open(path, 'w', encoding='utf-8') as f:
        f.write('---\n' + fm + '---\n' + (body or ''))


def write(rel, data):
    path = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8') as f:
        yaml.safe_dump(data, f, allow_unicode=True, sort_keys=False, width=1000)


def S(t, **k):
    return {'type': t, 'enabled': True, **k}


def img(n):
    return f'bilder/{n}.jpg'


YT_HINT = None  # placeholder for readability

# ----------------------------------------------------------------- Seiten
entry('pages', 'home', {
    'id': 'home', 'title': 'SHARK und TWIN SHARK', 'blueprint': 'seite', 'template': 'default',
    'beschreibung': 'Die Community-Seite der SHARK-Piloten: HPH 304 SHARK und TWIN SHARK, Technik, Flugerfahrung und das jährliche Shark-Treffen.',
    'abschnitte': [
        S('kopf', eyebrow='Die Community-Seite der SHARK-Piloten', titel='Gebaut für den Himmel. Geflogen von uns.',
          text='Alles über den HPH 304 SHARK und den TWIN SHARK – Technik, Flugerfahrung und die Menschen, die sich jedes Jahr beim Shark-Treffen wiedersehen.',
          buttons=[{'text': 'Die Modelle', 'ziel': '/shark'}, {'text': 'Shark-Treffen', 'ziel': '/treffen', 'zweitrangig': True}]),
        S('bild', bild=img('welle'), credit='Wellenflug über den Wolken', position='center 45%'),
        S('eckdaten', punkte=[{'wert': '18 m', 'label': 'Spannweite SHARK'}, {'wert': '51,2', 'label': 'Beste Gleitzahl · 304S'},
                              {'wert': '260 km/h', 'label': 'VNE · 304S'}, {'wert': '8', 'label': 'Shark-Treffen seit 2019'}]),
        S('text_bild', eyebrow='Herkunft', titel='Vom Glasflügel 304 zum SHARK',
          text='Glasflügel baute 62 Exemplare des 304, bis die Produktion 1982 endete. Mitte der 1990er übernahm HPH in Kutná Hora die Formen und Pläne – und Konstrukteur Jaroslav Potmesil machte daraus den SHARK.\n\nDer Name kommt vom Flügel: ein elliptischer Außenflügel ohne Kanten und Ecken, mit halbhohem Winglet in Haifischflossenform.',
          link_text='Die Geschichte lesen →', link_url='/shark#geschichte', bild=img('ts-boden')),
        S('karten', titel='Die SHARK-Familie', link_text='Alle Modelle →', link_url='/shark', hellblau=True, eigene=[
            {'code': '304S', 'titel': 'SHARK', 'text': 'Der reine Segler. 18 m, Wölbklappen, bis 200 l Wasserballast.', 'ziel': '/shark/304s'},
            {'code': '304 MS', 'titel': 'Eigenstarter', 'text': 'Mit bewährtem SOLO/BINDER-Klapptriebwerk – unabhängig von Schlepp und Winde.', 'ziel': '/shark/304ms'},
            {'code': '304 SJ', 'titel': 'Mit Turbine', 'text': 'Strahltriebwerk als Heimkehrhilfe, elektrisch gestartet, ohne Anstürzen.', 'ziel': '/shark/304sj'},
            {'code': '304 Se', 'titel': 'Mit FES-Antrieb', 'text': 'Elektrischer Front-Antrieb: Schalter ein, Drehknopf drehen.', 'ziel': '/shark/304se'},
            {'code': '304 TS', 'titel': 'TWIN SHARK', 'text': 'Der Doppelsitzer der 20-m-Klasse, Erstflug 2017.', 'ziel': '/twin-shark'},
            {'code': 'SHARK4U', 'titel': 'Die nächste Generation', 'text': 'Wahlweise mit 18 oder 20 m Spannweite. Erstflug 2026.', 'ziel': '/shark#shark4u'}]),
        S('bild', bild=img('twin-flug'), credit='TWIN SHARK · Foto: Petr Kolmann', position='center 40%',
          zitat='„Das Kurbeln mit diesem Flugzeug ist ein Genuss.“', zitat_quelle='Gustav Remschnig über seinen SHARK MS'),
        S('treffen_vorschau', eyebrow='Shark-Treffen', titel='Einmal im Jahr fliegen wir zusammen.', bild=img('g24-02'),
          bildtext='Friesach Hirt 2024: 17 SHARK und TWIN SHARK beim Treffen.'),
        S('geschichten_vorschau', titel='Geschichten aus dem Cockpit', button_text='Eigene Geschichte einsenden', button_link='/kontakt', hellblau=True),
    ]})

entry('pages', 'shark', {
    'id': 'shark', 'title': 'SHARK', 'blueprint': 'seite',
    'beschreibung': 'Der HPH 304 SHARK: Herkunft vom Glasflügel 304, die vier Varianten 304S, MS, SJ und Se und die nächste Generation SHARK4U.',
    'abschnitte': [
        S('kopf', eyebrow='HPH 304 · 18-m-Klasse', titel='Der SHARK',
          text='Ein Rumpf, ein Flügel, vier Antriebe. Das erfolgreichste Modell von HPH – formschön, durchdacht und für seine Qualität vergleichsweise günstig.'),
        S('bild', bild=img('xs-flug'), credit='SHARK4U · Foto: Petr Kolmann', kurz=True),
        S('karten', titel='Vier Varianten', hinweis='Alle ohne Anstürzen elektrisch zu starten'),
        S('text_bild', anker='geschichte', eyebrow='Herkunft', titel='Traditionsreiche Segelfluggeschichte', hellblau=True,
          text='Glasflügel war in den 1960er- und 70er-Jahren vermutlich der erfindungsreichste Segelflugzeughersteller. Vor allem das Ehepaar Hänle stand für viele Neuerungen – etwa die automatischen Ruderanschlüsse, die heute bei Neuentwicklungen vorgeschrieben sind.\n\nMit dem Konkurs von Glasflügel endete 1982 die Produktion des 304 nach 62 Stück. Mitte der 1990er erwarb die tschechische Firma HPH die Formen und Konstruktionspläne. Daraus entstand zuerst der weiterentwickelte 304 CZ – und danach der SHARK.',
          bild=img('flosse'), bildtext='Das halbhohe Winglet gab dem SHARK seinen Namen.'),
        S('text_bild', eyebrow='Der Konstrukteur', titel='Jaroslav Potmesil', bild_links=True,
          text='Der „geistige Vater“ des SHARK und Eigentümer von HPH entwickelte schon in jungen Jahren bekannte Flugzeuge wie die DA20 „Katana“ und die „Dimona“ von Diamond, zuletzt die EB29. Er lieferte zudem für DG Flugzeugbau, Lange und andere namhafte Hersteller.\n\nEr führt Interessenten gern selbst durch die Fabrik in Kutná Hora – auch auf Deutsch – und sieht die Besitzer seiner Flugzeuge als seine Familie. Genau das spürt man beim Service.',
          bild=img('jaroslav'), bildtext='Jaroslav Potmesil (links) mit Klaus Gruber, Organisator des Treffens 2021.'),
        S('text_bild', anker='shark4u', eyebrow='Neu · Erstflug August 2026', titel='SHARK4U – die nächste Generation', hellblau=True,
          text='Wahlweise mit 18 oder 20 m Spannweite. Ziel des Entwicklerteams: deutlich bessere Leistungen im Kreis- und im Geradeausflug, abgestimmt auf die tatsächlich geflogenen Geschwindigkeiten bei Wettbewerben und im Streckenflug.\n\nUnd das ohne Abstriche beim Platz: Auch groß gewachsene und schwere Piloten sollen im neuen SHARK optimal sitzen.',
          bild=img('wiese'), bildtext='Foto: Petr Kolmann'),
        S('video', titel='So entsteht ein SHARK', text='Ein Film über die Fertigung in der Segelflugzeug-Manufaktur HPH in Kutná Hora.',
          youtube_id='E3QwR1Hfw0A', vorschau=img('ts-werk')),
    ]})

entry('pages', 'twin-shark', {
    'id': 'twin-shark', 'title': 'TWIN SHARK', 'blueprint': 'seite',
    'beschreibung': 'Der HPH 304 TS TWIN SHARK: der Doppelsitzer der 20-m-Klasse mit technischen Daten, Cockpit und Flugeigenschaften.',
    'abschnitte': [
        S('kopf', eyebrow='HPH 304 TS · 20-m-Doppelsitzer', titel='TWIN', akzent='SHARK',
          text='Der erste Doppelsitzer von HPH – und ein neuer Herausforderer in der beliebten 20-m-Klasse. Erstflug 2017, kurz darauf vorgestellt auf der AERO.'),
        S('bild', bild=img('ts-landung'), credit='Foto: Petr Kolmann'),
        S('eckdaten', punkte=[{'wert': '20 m', 'label': 'Spannweite'}, {'wert': '49', 'label': 'Gleitzahl bei 128 km/h'},
                              {'wert': '850 kg', 'label': 'Max. Abfluggewicht'}, {'wert': '275 km/h', 'label': 'VNE'}]),
        S('daten', titel='Leicht und flexibel',
          text='Mit rund 500 kg Leergewicht ist der TWIN SHARK leichter als seine Mitbewerber. Das hohe maximale Abfluggewicht von 850 kg gibt viel Spielraum bei der Flächenbelastung.',
          hinweis='Werte für die eigenstartfähige Version.', werte=[
            {'label': 'Spannweite', 'wert': '20 m'}, {'label': 'Flügelfläche', 'wert': '15,3 m²'}, {'label': 'Streckung', 'wert': '26,5'},
            {'label': 'Rumpflänge', 'wert': '8,95 m'}, {'label': 'Profil', 'wert': 'PW10-145/125'}, {'label': 'Leergewicht', 'wert': '495 kg'},
            {'label': 'Max. Abfluggewicht', 'wert': '850 kg'}, {'label': 'Wasserballast', 'wert': '240 l'},
            {'label': 'Flächenbelastung', 'wert': '39 – 55,5 kg/m²'}, {'label': 'Min. Sinkrate', 'wert': '0,5 m/s bei 92 km/h'},
            {'label': 'Stallspeed, max. Gewicht', 'wert': '68 km/h'}, {'label': 'VNE', 'wert': '275 km/h'},
            {'label': 'Gleitzahl', 'wert': '49 bei 128 km/h', 'hervorheben': True}]),
        S('text_bild', eyebrow='Cockpit', titel='Gute Sicht, auch von hinten', hellblau=True, bild_links=True,
          text='Die Pedale lassen sich vorn und hinten verstellen. Das vordere Instrumentenbrett klappt nach oben, damit man leichter ein- und aussteigt.\n\nHinten sitzt der schmale Instrumentenpilz genau hinter dem Kopf des vorderen Piloten – links und rechts davon bleibt die Sicht frei. Die einteilige, seitlich öffnende Haube kommt ohne störenden Haubenrahmen aus.',
          bild=img('ts-werk')),
        S('bild', bild=img('twin-flug'), credit='Foto: Petr Kolmann', position='center 40%',
          zitat='Besonders um 160 km/h legt der TWIN SHARK die Messlatte etwas höher.', zitat_quelle='Über die Flugeigenschaften'),
        S('text_bild', eyebrow='Flugeigenschaften', titel='Herausragend unter den 20-m-Doppelsitzern',
          text='Gerade bei Geschwindigkeiten um 160 km/h – der meistgeflogenen Vorfluggeschwindigkeit bei Hochleistungsseglern – zeigt der TWIN SHARK seine Stärken. Gleitleistung, Agilität und die harmonische Ruderabstimmung haben auch Sebastian Kawa überzeugt.\n\nIm April 2021 übernahmen Jörg Spichtig und Urs Grubenmann ihren neuen TS mit der Kennung HB-2681 – mit einer Innenausstattung der Firma Interieur aus Albstadt.',
          bild=img('g24-09'), bildtext='Ein Hangar für den TWIN SHARK mit großen Winglets – Shark-Treffen 2024.'),
    ]})

entry('pages', 'treffen', {
    'id': 'treffen', 'title': 'Shark-Treffen', 'blueprint': 'treffen_uebersicht', 'template': 'treffen/index',
    'beschreibung': 'Seit 2019 treffen sich SHARK- und TWIN-SHARK-Piloten einmal im Jahr: alle Treffen von Friesach bis Hilzingen.',
    'abschnitte': [S('kopf', eyebrow='Seit 2019 · einmal im Jahr', titel='Shark-Treffen',
                     text='Eine Woche gemeinsam fliegen, fachsimpeln und abends zusammensitzen. Eingeladen sind alle SHARK-Piloten mit Familie und Partnern – und alle, die einen SHARK kennenlernen möchten.')],
    'initiator_bild': img('gustav'),
    'initiator_text': 'Ins Leben gerufen hat die Shark-Treffen 2019 **Gustav Remschnig**. Aus einer kleinen Runde in Friesach wurde ein Treffen mit über 20 Flugzeugen aus mehreren Ländern.',
})

entry('pages', 'geschichten', {
    'id': 'geschichten', 'title': 'Geschichten', 'blueprint': 'seite', 'template': 'geschichten/index',
    'beschreibung': 'Geschichten aus der SHARK-Community: Eigner, Wettbewerbe, Filme und Begegnungen beim Shark-Treffen.',
    'abschnitte': [S('kopf', eyebrow='Aus der Community', titel='Geschichten',
                     text='Erfahrungen von Eignern, Erlebnisse in der Luft und Begegnungen am Boden. Du fliegst SHARK? Erzähl uns deine Geschichte.',
                     buttons=[{'text': 'Geschichte einsenden', 'ziel': '/kontakt'}])],
})

entry('pages', 'kontakt', {
    'id': 'kontakt', 'title': 'Kontakt', 'blueprint': 'kontakt', 'template': 'kontakt',
    'beschreibung': 'Fragen zu SHARK und TWIN SHARK, eine Geschichte oder Fotos fürs nächste Treffen: Kontakt zu Gustav Remschnig.',
    'abschnitte': [S('kopf', eyebrow='Fragen, Geschichten, Fotos', titel='Kontakt',
                     text='Über eine persönliche Nachricht freue ich mich sehr – auch wenn es nur um eine Frage zum SHARK geht.')],
    'kontakt_name': 'Ing. Gustav Remschnig', 'kontakt_info': 'SHARK-MS-Pilot seit 2016, Initiator der Shark-Treffen',
    'kontakt_mail': 'gustav[at]304shark.info', 'kontakt_tel': '+43 664 4506777', 'kontakt_bild': img('gustav'),
})

entry('pages', 'impressum', {
    'id': 'impressum', 'title': 'Impressum', 'blueprint': 'seite',
    'abschnitte': [S('kopf', titel='Impressum')],
}, """Diese Website ist eine nicht öffentlich verlinkte Vorschau des neuen 304shark.info. Sie wird von Suchmaschinen nicht erfasst. Das vollständige Impressum folgt mit dem Launch der Website.

## Verantwortlich für diese Vorschau

Thomas H.

## Hinweis

304shark.info ist eine Community-Seite von SHARK-Piloten und nicht die offizielle Seite des Herstellers HPH. Die Inhalte stellen keinen Anspruch auf Vollständigkeit und Richtigkeit, sie entstehen nach bestem Wissen und Gewissen. Fotos stammen von den genannten Fotografinnen und Fotografen und aus der bisherigen Website.

## Bildnachweis

Wellenflug über den Wolken: Foto Hermann Eingang, © Gerhard Keuschnig. SHARK4U und TWIN SHARK: Petr Kolmann. Flug in den Pinzgau: Simon Böckle. Weitere Fotos: Mitglieder der SHARK-Community, aus der bisherigen Website 304shark.info.
""")

entry('pages', 'datenschutz', {
    'id': 'datenschutz', 'title': 'Datenschutz', 'blueprint': 'seite',
    'abschnitte': [S('kopf', titel='Datenschutz')],
}, """Diese Vorschau sammelt so wenig Daten wie möglich. Die vollständige Datenschutzerklärung folgt mit dem Launch.

## Hosting

Die Vorschau liegt bei GitHub Pages (GitHub, Inc.). Beim Aufruf verarbeitet GitHub technisch notwendige Daten wie die IP-Adresse, um die Seiten auszuliefern und die Sicherheit des Dienstes zu gewährleisten.

## Keine Cookies, kein Tracking

Die Website setzt keine Cookies und verwendet keine Analyse- oder Tracking-Werkzeuge. Schriften werden von dieser Website selbst geladen, nicht von externen Diensten.

## YouTube-Videos

Videos werden erst geladen, wenn du auf „Video laden“ klickst. Erst dann wird eine Verbindung zu YouTube (Google) im erweiterten Datenschutzmodus hergestellt, und YouTube erhält Daten wie deine IP-Adresse.

## Kontaktformular

Das Kontaktformular ist in der Vorschau noch nicht aktiv. Eingaben werden nicht gesendet und nicht gespeichert.
""")

write('content/trees/collections/pages.yaml', {'tree': [
    {'entry': 'home'}, {'entry': 'shark'}, {'entry': 'twin-shark'}, {'entry': 'treffen'}, {'entry': 'geschichten'},
    {'entry': 'kontakt'}, {'entry': 'impressum'}, {'entry': 'datenschutz'}]})
write('content/trees/navigation/haupt.yaml', {'tree': [
    {'id': 'nav-shark', 'entry': 'shark'}, {'id': 'nav-twin', 'entry': 'twin-shark'}, {'id': 'nav-treffen', 'entry': 'treffen'},
    {'id': 'nav-geschichten', 'entry': 'geschichten'}, {'id': 'nav-kontakt', 'entry': 'kontakt'}]})

# ----------------------------------------------------------------- Modelle
def varianten_kopf(code, akzent, text):
    return S('kopf', titel=code, akzent=akzent, text=text, varianten=True)


entry('modelle', '304s', {
    'id': 'modell-304s', 'title': '304S', 'blueprint': 'modell', 'kuerzel': '304S', 'kartentitel': 'SHARK',
    'kartentext': 'Der reine Segler. Gleitzahl 51,2 bei 125 km/h.',
    'beschreibung': 'Der 304S SHARK: technische Daten, der Flügel ohne Kanten und Ecken und die Details, die den Segler ausmachen.',
    'abschnitte': [
        varianten_kopf('304S', 'SHARK', 'Der reine Segler der Familie: 18 m Spannweite, ein Flügel ohne Kanten und Ecken und eines der geräumigsten Cockpits der 18-m-Klasse.'),
        S('bild', bild=img('ms-wiese2'), credit='SHARK MS mit eingefahrenem Triebwerk – äußerlich kaum vom 304S zu unterscheiden', position='center 60%'),
        S('daten', titel='Gleitzahl 51,2 bei 125 km/h', text='Herstellerangaben für den 304S. Werte in Klammern gelten für den 304 MS mit Klapptriebwerk.', werte=[
            {'label': 'Spannweite', 'wert': '18 m'}, {'label': 'Flügelfläche', 'wert': '11,8 m²'}, {'label': 'Streckung', 'wert': '27,43'},
            {'label': 'Profil', 'wert': 'HpH xn2'}, {'label': 'Länge · Höhe', 'wert': '6,79 m · 1,48 m'}, {'label': 'Rumpfhöhe · -breite', 'wert': '0,83 m · 0,62 m'},
            {'label': 'Leermasse, realistisch', 'wert': 'ca. 320 kg (425 kg)'}, {'label': 'Max. Abflugmasse', 'wert': '600 kg'},
            {'label': 'Wasserballast', 'wert': '200 l'}, {'label': 'Min. Flächenbelastung', 'wert': '32 kg/m² (43 kg/m²)'},
            {'label': 'Max. Flächenbelastung', 'wert': '50,8 kg/m²'}, {'label': 'VNE', 'wert': '260 km/h'},
            {'label': 'Geringstes Sinken', 'wert': '0,44 m/s bei 66 km/h (0,49 m/s bei 75 km/h)'},
            {'label': 'Beste Gleitzahl', 'wert': '51,2 bei 125 km/h', 'hervorheben': True}]),
        S('bild', bild=img('flosse'), kurz=True),
        S('merkmale', titel='Der Name kommt vom Flügel',
          text='Der elliptische, dreidimensional geformte Außenflügel wurde auf der eigenen 5-Achsen-CNC-Fräse aus dem Vollen gefräst. Mit dem halbhohen Winglet in Haifischflossenform holt er ein Maximum an strömungstechnischen Vorteilen heraus. Auch das Höhenleitwerk hat nach unten gewölbte Außenkanten gegen Randwirbel.',
          punkte=[{'titel': 'Platz im Cockpit', 'text': 'Sicherheitscockpit aus Karbon und Kevlar – auch für Piloten über 100 kg oder größer als 1,90 m.'},
                  {'titel': 'Zwei Hecktanks', 'text': 'Ein Trimmtank für den Schwerpunkt, einer zum Ausgleich des Flächenwasserballasts.'},
                  {'titel': 'Steile Anflüge', 'text': 'Dreistöckige Bremsklappen und Scheibenbremse von Behringer sind Serie.'},
                  {'titel': 'Leise Belüftung', 'text': 'Ein Wabengitter verwirbelt die Luft – kein Pfeifen, auch voll geöffnet.'}]),
        S('video', titel='Zu Besuch in der Fabrik', text='Der Film zeigt, wie ein SHARK bei HPH in Kutná Hora entsteht.', youtube_id='E3QwR1Hfw0A',
          vorschau=img('ts-werk'), hellblau=True, link_text='Ein Eigner erzählt: drei SHARK MS →', link_url='/geschichten/drei-shark-ms'),
    ]})

entry('modelle', '304ms', {
    'id': 'modell-304ms', 'title': '304 MS', 'blueprint': 'modell', 'kuerzel': '304 MS', 'kartentitel': 'Eigenstarter',
    'kartentext': 'SOLO/BINDER-Klapptriebwerk, auf maximale Zuverlässigkeit ausgelegt.',
    'beschreibung': 'Der SHARK MS: eigenstartfähig mit dem bewährten SOLO/BINDER-System, ausgelegt auf maximale Zuverlässigkeit.',
    'abschnitte': [
        varianten_kopf('304 MS', 'Eigenstarter', 'Propellerturm ausfahren, Motor starten, abheben. Beim SHARK MS hatte Jaroslav Potmesil vor allem ein Ziel: maximale Zuverlässigkeit.'),
        S('bild', bild=img('ms-eigenstart'), credit='Eigenstart mit dem SHARK MS · Shark-Treffen 2021'),
        S('liste', eyebrow='Antrieb', titel='Das erprobteste System am Markt',
          text='Der SHARK MS nutzt das SOLO/BINDER-Eigenstartersystem, das BINDER, Schempp-Hirth und HPH in Hunderten Flugzeugen über Jahre verbessert haben. Bei vernünftiger Wartung ist es das qualitativ beste Gespann am Markt.\n\nGanz bewusst wird auf viel Automatik verzichtet: Ein Zweitakter ist motorseitig extrem zuverlässig – empfindlich sind Sensoren, Kabel und Stecker. Je weniger davon, desto weniger kann ausfallen. Darum gibt es beim SHARK nur manuelle Propellerstopper.',
          listentitel='Was sich gegenüber dem 304S ändert',
          punkte=['Leermasse, realistisch: ca. 425 kg', 'Min. Flächenbelastung: 43 kg/m²', 'Geringstes Sinken: 0,49 m/s bei 75 km/h', 'Motor abstellen bei 85–90 km/h', 'Alle anderen Werte wie beim 304S']),
        S('text_bild', eyebrow='Etwas größerer Flügel', titel='Ruhig, auch beim Einfahren', hellblau=True, bild_links=True,
          text='Der SHARK MS hat rund 1 m² mehr Flügelfläche als viele neuere Konstruktionen. Die geringe Flächenbelastung hilft beim Steigen und vor allem beim Motorhandling: Bei 85 bis 90 km/h lässt sich der Motor abstellen, ohne dass die Maschine unruhig wird. Der Propeller bleibt schnell stehen, eine aufwändige Propellerbremse ist unnötig.',
          bild=img('ms-cockpit')),
        S('videos', titel='Filme aus dem Mölltal', hinweis='Von Gerhard Keuschnig mit seinem SHARK MS', filme=[
            {'youtube_id': 'OgizCRMeXX0', 'titel': 'Film 1 · Gerhard Keuschnig', 'vorschau': img('alpen')},
            {'youtube_id': 'cafC3U4eXmI', 'titel': 'Film 2 · Gerhard Keuschnig', 'vorschau': img('welle')}]),
        S('text_bild', eyebrow='Aus Eignerhand', titel='Drei SHARK MS in zehn Jahren', hellblau=True,
          text='Gustav Remschnig fliegt seit 2016 SHARK MS – erst Werknummer 54, dann 100, heute 142. Was er bei der Ausstattung gelernt hat, steht in seinem Bordbuch.',
          link_text='Zum Bordbuch →', link_url='/geschichten/drei-shark-ms', bild=img('ms-bau')),
    ]})

entry('modelle', '304sj', {
    'id': 'modell-304sj', 'title': '304 SJ', 'blueprint': 'modell', 'kuerzel': '304 SJ', 'kartentitel': 'Mit Turbine',
    'kartentext': 'Die TBS400-Turbine: extrem leicht, schaltet über 200 km/h ab.',
    'beschreibung': 'Der SHARK SJ mit TBS400-Turbine: extrem leicht, einfach zu bedienen und ohne Anstürzen zu starten.',
    'abschnitte': [
        varianten_kopf('304 SJ', 'mit Turbine', 'Die erste Motorisierung des SHARK war – recht ungewöhnlich – eine Turbine. Sie startet elektrisch, ganz ohne Anstürzen.'),
        S('bild', bild=img('sj-turbine'), kurz=True),
        S('liste', eyebrow='Warum eine Turbine?', titel='Keine Höhe verschenken',
          text='Bei klassischen Turbos muss man anstürzen, um den Motor zu starten – und verliert dabei Höhe, wenn man ohnehin schon tief im Gelände unterwegs ist. Genau das wollte HPH vermeiden. Alle drei Motorisierungen bei HPH – Eigenstarter, Jet und FES – starten deshalb elektrisch.\n\nIn die Jet-Entwicklung floss viel Know-how und Zeit, bis ein fast vollautomatisches System verbaut werden konnte. Als Triebwerk dient die bewährte, für die Allgemeine Luftfahrt zugelassene TBS400 mit 400 N Schub. Gestartet wird mit Kerosin.',
          listentitel='Die Vorteile in Stichworten',
          punkte=['Extrem leichtes System', 'Sehr einfache Bedienung, rasche Leistungsentfaltung', 'Beim Aktivieren und Einfahren normal weiterfliegen, etwa im Thermikkreis',
                  'Gute Leistung bei hohen Geschwindigkeiten', 'Schaltet sich über 200 km/h automatisch ab', 'Kaum zusätzlicher Widerstand bei ausgefahrenem Triebwerk', 'Geringste Vibrationen']),
        S('videos', titel='Der Jet-SHARK in Aktion', hellblau=True, filme=[
            {'youtube_id': 'msFmYDa2MB8', 'titel': 'Überflüge eines SHARK mit Jet-Antrieb', 'vorschau': img('xs-flug')},
            {'youtube_id': 'pW_dxGyjTZ4', 'titel': 'Turbinenstart in der Luft', 'vorschau': img('sj-turbine')}]),
    ]})

entry('modelle', '304se', {
    'id': 'modell-304se', 'title': '304 Se', 'blueprint': 'modell', 'kuerzel': '304 Se', 'kartentitel': 'Mit FES-Antrieb',
    'kartentext': 'Elektrischer Front-Antrieb, fast vibrationsfrei, rund 100 km Reichweite.',
    'beschreibung': 'Der SHARK Se mit Front Electric Sustainer: einfachste Bedienung, fast vibrationsfrei, rund 100 km Reichweite.',
    'abschnitte': [
        varianten_kopf('304 Se', 'mit FES', 'Der neueste Antrieb bei HPH: der elektrische Front Electric Sustainer von Luca Znidarsic (LZ Design) aus Slowenien.'),
        S('bild', bild=img('se-aero'), credit='Ein SHARK eS mit interessanter Beklebung · Aero 2017'),
        S('liste', eyebrow='Bedienung', titel='Schalter ein, Drehknopf drehen.',
          text='Die einfachste Bedienung aller Motorisierungen: Der Propeller sitzt vorn im Rumpfbug, der Motor ist in ein bis zwei Sekunden aktiv – und genauso schnell wieder aus. Kein Benzingeruch im Cockpit, fast keine Vibrationen.\n\nTechnische Details zum System gibt es beim Hersteller: [front-electric-sustainer.com](https://www.front-electric-sustainer.com/technology.php).',
          listentitel='Die wesentlichen Vorteile',
          punkte=['Sehr gute Leistungsentfaltung mit fast 2 m/s Steigen', 'Aktivieren und Deaktivieren in ca. 1–2 Sekunden', 'Extrem zuverlässig – „springt immer an“',
                  'Geringste Servicekosten', 'Fast vibrationsfrei und leise', 'Rund 100 km Reichweite gegen die Außenlandung']),
        S('text_bild', anker='vizeweltmeister', eyebrow='E-Glide Pavullo', titel='Vizeweltmeister im SHARK eS', hellblau=True, bild_links=True,
          text='Beim ersten E-Glide-Wettbewerb in Pavullo flog Markus Uhlig mit dem SHARK eS OK-3111 zum Vizeweltmeistertitel – ganz knapp hinter Luca Znidarsic, dem Erfinder und Pionier der FES-Technologie.',
          bild=img('hegau')),
    ]})

write('content/trees/collections/modelle.yaml', {'tree': [{'entry': 'modell-304s'}, {'entry': 'modell-304ms'}, {'entry': 'modell-304sj'}, {'entry': 'modell-304se'}]})

# ----------------------------------------------------------------- Treffen
def treffen(slug, nr, ort, jahr, datum, kennung, text, bild, **k):
    entry('treffen', slug, {'id': 'treffen-' + str(nr), 'title': ort, 'blueprint': 'treffen', 'nr': nr, 'jahr': jahr,
                            'datum': datum, 'kennung': kennung, 'text': text, 'bild': img(bild), **k})


treffen('2026-hilzingen', 8, 'Hilzingen am Bodensee', '2026', '4.–11. Juli 2026', '',
        'Zum zweiten Mal nach 2020 in Hilzingen – und streckenflugmäßig das bisher ergiebigste aller Treffen. Markante vulkanische Kegel prägen das „Vulkanland“ rund um den Platz, im Hintergrund liegt der Bodensee.', 'hegau')
treffen('2025-weiz', 7, 'Weiz, Steiermark', '2025', '5.–12. Juli 2025', 'LOGW',
        'Südlich der Fischbacher Alpen, rund 40 Straßenkilometer nordöstlich von Graz auf 395 m. Von hier geht es über Mürz- und Murtal an den Alpenhauptkamm, Richtung Semmering und Schneeberg – oder bei tiefer Basis hinaus ins ungarische Flachland.', 'weiz-abend')
treffen('2024-friesach-hirt', 6, 'Friesach Hirt', '2024', 'Juli 2024', 'LOKH',
        'Ein Revival am Ort des ersten Treffens: 17 SHARK und TWIN SHARK, eine ungewöhnlich ausgeprägte Warmluftphase und wenig Regen. Für große Strecken musste man weit ins Hochgebirge fliegen – für die Besucher am Boden kein Nachteil.\n\nHerzlichen Dank an alle Teilnehmer für die kameradschaftliche Stimmung und die netten Stunden bei den täglichen Abendessen.',
        'g24-12',
        galerie=[{'bild': img('g24-02'), 'text': 'Die nicht vollständige Gruppe der Teilnehmer vor der Abreise', 'breit': True},
                 {'bild': img('g24-01'), 'text': 'Willkommen in Friesach'},
                 {'bild': img('g24-03'), 'text': 'Impressionen vom Campingleben am Flugplatz', 'breit': True},
                 {'bild': img('g24-05'), 'text': 'Zelt neben dem Hangar'},
                 {'bild': img('g24-04'), 'text': 'Flugplatzleben in Hirt'},
                 {'bild': img('g24-06'), 'text': 'Zusammen beim Griechen in St. Veit', 'breit': True},
                 {'bild': img('g24-07'), 'text': 'Bei der Buschenschenke in Zeltschach', 'breit': True},
                 {'bild': img('g24-08'), 'text': 'Sightseeing rund um Friesach'},
                 {'bild': img('g24-09'), 'text': 'Hangar für den TWIN SHARK mit großen Winglets'},
                 {'bild': img('g24-11'), 'text': 'Der Werks-TWIN SHARK, gut untergebracht in Gustavs Hangar'},
                 {'bild': img('g24-10'), 'text': 'Flug in den Pinzgau (Zell am See) – Bilder von Simon Böckle aus der Schweiz', 'breit': True},
                 {'bild': img('g24-12'), 'text': 'Morgenstimmung am Flugplatz Friesach Hirt'},
                 {'bild': img('g24-13'), 'text': 'Gustav Remschnig, „Erfinder“ der Shark-Treffen – mit Verlauf und Teilnahme sehr zufrieden'}],
        video_id='otlgklgRtiQ', video_titel='Im TWIN SHARK in den Tauern', video_text='Gerhard Keuschnig mit einem Kumpel im TWIN SHARK, unterwegs in den Tauern.',
        video_vorschau=img('ts-boden'))
treffen('2023-zbraslavice', 5, 'Zbraslavice, Tschechien', '2023', '19.–26. August 2023', '',
        'Das Jubiläumstreffen zu Ehren des „Sharkvaters“ Jaroslav Potmesil, auf seinem Heimatflugplatz unweit der Fabrik. 25 Piloten, der erste Shark Cup, tägliche Briefings mit Jaroslavs Humor und eine Werksführung in Kutná Hora.', 't2023',
        galerie=[{'bild': img('t2023'), 'text': 'Die Shark-Familie in Zbraslavice', 'breit': True}, {'bild': img('t2023-fabrik'), 'text': 'Besuch in der Fabrik von HPH', 'breit': True}])
treffen('2022-kufstein', 4, 'Langkampfen bei Kufstein', '2022', '9.–16. Juli 2022', '',
        '24 SHARK, davon 3 TWIN SHARK. Paul Brandsma und sein Team sorgten für zwei Grillabende, das Wetter war heiß. Trotzdem wurden Engadin, Pinzgau und das südliche Allgäu erflogen.', 't2022-pendling')
treffen('2021-beilngries', 3, 'Beilngries', '2021', '10.–17. Juli 2021', '',
        '19 HPH-Flugzeuge und rund 35 Personen, davon sechs Flugzeuge aus der Schweiz. Organisator vor Ort war Klaus Gruber. HPH schickte vier Techniker, die kleinere Reparaturen kostenlos erledigten.', 't2021')
treffen('2020-hilzingen', 2, 'Hilzingen', '2020', '2020', '', 'Das zweite Treffen, erstmals in Deutschland, am Rand des Hegau.', 't2020')
treffen('2019-friesach', 1, 'Friesach', '2019', '2019', '', 'Hier fing alles an: das erste Shark-Treffen.', 'hirt')

# ----------------------------------------------------------------- Geschichten
DREI = """Der zweite SHARK MS ist schon mein 18. Flugzeug. Mein erstes kaufte ich 2004 – einen Cirrus mit 18 m. Danach kamen unter anderem Speed Astir, zwei LS3, DG100, vier Discus, LAK17at, Taurus, Ventus 2b, Discus 2cT und Ventus 2cxT. Eine halbwegs akzeptable Kompetenz darf ich mir also zutrauen.

## Nr. 54 · Jungfernflug 2016

Mein erster SHARK hatte seinen Jungfernflug am 20. März 2016 in Friesach Hirt. Er war höchst zuverlässig – und ging im Februar 2018 an einen Käufer aus Graubünden, der ihn auf eine HB-Kennung umschreiben ließ.

Ich bin kein Wettbewerbsflieger und brauche kein aufwändiges Rechnersystem. Mein „Rechner“ ist ein iPhone mit iGlide PRO: intuitiv, und über ein AirConnect-Modul mit dem FLARM verbunden. So sehe ich jeden FLARM-„Gegner“ samt Steigrate und GPS-Höhe auf dem großen, hellen Display.

![Das Instrumentenbrett von Nr. 54, mit Halterung für das iPhone.](asset:bilder/ms-cockpit.jpg)

Dazu ein gutes E-Vario, das Helios von LX Navigation, ein PowerFLARM Portable mit IGC/ENL und für die Zukunft ein Mode-S-Transponder VT-01 von Garrecht. Die Zifferblätter der Analoginstrumente ließ ich bewusst in Elfenbein mit roten Zeigern machen.

## Nr. 100 · das steuerbare Spornrad

Ja, richtig gelesen – Nummer 100. Nr. 54 flog im März 2016 zum ersten Mal, und gut zwei Jahre später war HPH schon bei 100. Offenbar hatte sich herumgesprochen, wie hochwertig diese Maschinen gebaut sind. Niemand gibt seinen SHARK gern her – aber ich bekam ja wieder einen neuen.

Geändert habe ich kaum etwas. Neu war nur eine Option: ein steuerbares Spornrad, mit dem ich das Flugzeug mit eigener Motorkraft zum Start rollen kann.

![Mai 2018: Besuch im Werk, die erste Bauphase von Nr. 100.](asset:bilder/ms-bau.jpg)

## Nr. 142 · man lernt dazu

Auf Asphalt ist das steuerbare Spornrad ein deutlicher Komfortgewinn. Auf Grasplätzen dagegen wird die Motorlagerung beim Rollen extrem belastet – es tut richtig weh, wenn man durch ein Loch rollt. Nach einem Anruf bei Binder und vielen Stunden in Foren habe ich bei meinem dritten SHARK wieder ein festes Spornrad genommen. Nachrüsten kann man es jederzeit.

Und nein, auch diesmal kein LX9070. Ich bin der „alten“ LX Navigation treu geblieben: ein ERA57 als Vario und Backup-Rechner, dazu das passende AHRS-Modul für den künstlichen Horizont.

> „Ich handle und gestalte jedoch nach bestem Wissen und Gewissen.“

Und eine Bitte an alle SHARK-Besitzer: Lasst uns Erfahrungen und Verbesserungsvorschläge austauschen – so helfen wir gemeinsam, das Flugzeug weiterzuentwickeln.
"""


def geschichte(slug, gid, title, eyebrow, teaser, bild, inhalt, **k):
    entry('geschichten', slug, {'id': gid, 'title': title, 'blueprint': 'geschichte', 'eyebrow': eyebrow, 'teaser': teaser,
                                'bild': img(bild), 'inhalt': inhalt, **k})


geschichte('drei-shark-ms', 'g-drei-shark-ms', 'Drei SHARK MS: Nr. 54, 100 und 142', 'Bordbuch · Gustav Remschnig',
           'Seit 2016 fliegt Gustav SHARK MS – und hat jedes Mal dazugelernt: vom iPhone als Bordrechner bis zur Frage, ob ein steuerbares Spornrad auf dem Grasplatz wirklich eine gute Idee ist.',
           'ms-wiese', DREI, bildtext='SHARK MS Nr. 54', autor='Gustav Remschnig', autor_info='Eigner seit 2016 · nach seinen Bordbuch-Seiten', autor_bild=img('gustav'))
geschichte('abendessen-kutna-hora', 'g-kutna-hora', 'Ein Abendessen in Kutná Hora', 'Shark-Treffen 2023 · Joachim Kuhlmann',
           'Nach dem Treffen in Zbraslavice schrieb Joachim Kuhlmann, was ihn an HPH und Jaroslav Potmesil überrascht hat.', 't2023-fabrik',
           'Joachim Kuhlmann (SHARK ES) schrieb nach dem Treffen in Zbraslavice: An seinem Flugzeug wurde am Flugplatz einiges gemacht – bezahlt hat er nichts. Sogar ein Rad seiner Aufrüsthilfe wurde kostenlos getauscht, obwohl sie gar nicht von HPH stammt.\n\nZum gemeinsamen Abendessen hatten die Teilnehmer Jaroslav eingeladen. Am Ende zahlte er die ganze Rechnung – und machte danach noch eine Stadtführung.\n\n> „Das hätte sicherlich von den Teilnehmern niemand erwartet.“\n',
           bildtext='Besuch in der Fabrik von HPH, 2023', autor='Joachim Kuhlmann', autor_info='SHARK ES')
geschichte('vizeweltmeister-e-glide', 'g-vizeweltmeister', 'Vizeweltmeister mit dem SHARK eS', 'E-Glide · Pavullo',
           'Beim ersten E-Glide-Wettbewerb flog Markus Uhlig mit der OK-3111 auf Platz zwei – ganz knapp hinter Luca Znidarsic, dem Erfinder des FES-Antriebs.', 'se-aero',
           'Beim ersten E-Glide-Wettbewerb in Pavullo flog Markus Uhlig mit dem SHARK eS OK-3111 zum Vizeweltmeistertitel – ganz knapp hinter Luca Znidarsic, dem Erfinder und Pionier der FES-Technologie.\n\nMehr über den Antrieb steht auf der Seite zum [304 Se](site:/shark/304se).\n',
           bildtext='Ein SHARK eS auf der Aero 2017')
geschichte('filme-aus-dem-moelltal', 'g-moelltal', 'Filme aus dem Mölltal', 'Videos · Gerhard Keuschnig',
           'Gerhard Keuschnig aus dem Mölltal in Kärnten hat zwei wunderschöne Filme mit seinem SHARK MS gedreht.', 'alpen',
           'Gerhard Keuschnig aus dem Mölltal in Kärnten hat zwei wunderschöne Filme mit seinem SHARK MS gedreht. Von ihm stammt auch das Wellenflugfoto über den Wolken, mit dem diese Website beginnt (Foto: Hermann Eingang).\n',
           filme=[{'youtube_id': 'OgizCRMeXX0', 'titel': 'Film 1 · Gerhard Keuschnig', 'vorschau': img('alpen')},
                  {'youtube_id': 'cafC3U4eXmI', 'titel': 'Film 2 · Gerhard Keuschnig', 'vorschau': img('welle')}])
geschichte('der-noble-ts', 'g-hb-2681', 'Der noble TS aus der Schweiz', 'TWIN SHARK · Schweiz',
           'Im April 2021 übernahmen Jörg Spichtig und Urs Grubenmann ihren neuen TWIN SHARK, HB-2681.', 'ts-boden',
           'Im April 2021 übernahmen Jörg Spichtig und Urs Grubenmann ihren neuen TWIN SHARK, HB-2681. Für die Innenausstattung legten sich Dieter und Sabine Schempp von Interieur in Albstadt mächtig ins Zeug.\n\nMehr über den Doppelsitzer steht auf der Seite zum [TWIN SHARK](site:/twin-shark).\n')

write('content/trees/collections/geschichten.yaml', {'tree': [{'entry': x} for x in ['g-drei-shark-ms', 'g-kutna-hora', 'g-vizeweltmeister', 'g-moelltal', 'g-hb-2681']]})

# ----------------------------------------------------------------- Einstellungen
write('content/globals/default/einstellungen.yaml', {
    'treffen_titel': '9. Shark-Treffen · Sommer 2027',
    'treffen_text': 'Ort und Termin folgen. Probeflüge mit SHARK und TWIN SHARK sind bei den Treffen meist möglich, das HPH-Serviceteam ist oft vor Ort.',
    'fusszeile_text': 'Eine Community-Seite von SHARK-Piloten für SHARK-Piloten – nicht die offizielle Seite des Herstellers.',
    'fusszeile_hinweis': 'Vorschau des neuen 304shark.info · Dezember 2026 · Inhalte und Fotos aus der bisherigen Website',
})
print('content written')
