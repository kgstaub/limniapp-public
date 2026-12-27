"""Texts of the Impressum, privacy policy and EULA. Each page is a title and
sections of (heading, paragraphs). {mail} becomes the contact link,
{address} the name and postal address."""

MAIL = "info@limni.app"
ADDRESS = ["Kenneth Staub", "Nidermatt 23B", "6424 Lauerz"]
COUNTRY = {"en": "Switzerland", "de": "Schweiz", "fr": "Suisse", "it": "Svizzera"}
UPDATED = {"en": "Last updated: 23 December 2026", "de": "Stand: 23. Dezember 2026",
           "fr": "Dernière mise à jour : 23 décembre 2026", "it": "Ultimo aggiornamento: 23 dicembre 2026"}
# The privacy policy was changed later than the EULA.
PRIVACY_UPDATED = {"en": "Last updated: 27 December 2026", "de": "Stand: 27. Dezember 2026",
           "fr": "Dernière mise à jour : 27 décembre 2026", "it": "Ultimo aggiornamento: 27 dicembre 2026"}
APPLE_EULA = "https://www.apple.com/legal/internet-services/itunes/dev/stdeula/"

LEGAL = {
"impressum": {
"en": ("Impressum", [
  ("Contact", ["{address}", "Email: {mail}"]),
  ("Data sources", ["Water data: Federal Office for the Environment (FOEN).", "Weather data: Federal Office of Meteorology and Climatology MeteoSwiss.", "Limni is not an official app of either office."]),
  ("Liability", ["The content of this site and the app is provided with care, but without any guarantee that it is correct, complete or up to date. In an emergency, always follow the instructions of the authorities.", "We are not responsible for the content of linked sites."])]),
"de": ("Impressum", [
  ("Kontakt", ["{address}", "E-Mail: {mail}"]),
  ("Datenquellen", ["Wasserdaten: Bundesamt für Umwelt (BAFU).", "Wetterdaten: Bundesamt für Meteorologie und Klimatologie MeteoSchweiz.", "Limni ist keine offizielle App dieser Ämter."]),
  ("Haftung", ["Die Inhalte dieser Website und der App werden sorgfältig bereitgestellt, jedoch ohne Gewähr für Richtigkeit, Vollständigkeit und Aktualität. Befolge im Notfall immer die Anweisungen der Behörden.", "Für die Inhalte verlinkter Websites sind wir nicht verantwortlich."])]),
"fr": ("Mentions légales", [
  ("Contact", ["{address}", "E-mail : {mail}"]),
  ("Sources des données", ["Données hydrologiques : Office fédéral de l’environnement (OFEV).", "Données météo : Office fédéral de météorologie et de climatologie MétéoSuisse.", "Limni n’est pas une app officielle de ces offices."]),
  ("Responsabilité", ["Le contenu de ce site et de l’app est fourni avec soin, mais sans garantie d’exactitude, d’exhaustivité ou d’actualité. En cas d’urgence, suivez toujours les consignes des autorités.", "Nous ne sommes pas responsables du contenu des sites liés."])]),
"it": ("Impressum", [
  ("Contatto", ["{address}", "E-mail: {mail}"]),
  ("Fonti dei dati", ["Dati idrologici: Ufficio federale dell’ambiente (UFAM).", "Dati meteo: Ufficio federale di meteorologia e climatologia MeteoSvizzera.", "Limni non è un’app ufficiale di questi uffici."]),
  ("Responsabilità", ["I contenuti di questo sito e dell’app sono forniti con cura, ma senza garanzia di correttezza, completezza o attualità. In caso di emergenza, segui sempre le istruzioni delle autorità.", "Non siamo responsabili dei contenuti dei siti collegati."])])},

"privacy": {
"en": ("Privacy Policy", [
  ("In short", ["Limni needs no account, shows no ads and does not track you. We do not sell your data. Questions: {mail}"]),
  ("Who is responsible", ["Responsible for data processing in the app and on this website:", "{address}"]),
  ("On your device", ["Your lakes and rivers, flood levels and alarms are stored on your device and shown on your Apple Watch if you use one."]),
  ("Notifications", ["If you allow notifications, the app sends our server what it needs to warn you: a push token from Apple, whether critical alerts are allowed, and for each lake or river you monitor its station, the name you gave it, your flood level, warning time and alarms. We store no name, email address or location.", "This data is deleted when the app has not contacted our server for 60 days, for example after you delete it. If you remove a lake or river in the app, its data is removed from the server too. Notifications are delivered by Apple."]),
  ("Genuine app check", ["To protect our server from misuse, the app uses Apple’s App Attest service to prove that it is a genuine copy of Limni. For this, the app creates a random key on your iPhone and Apple confirms it. Our server stores the key’s identifier, its public part, a counter, and when it was created and last used. This does not tell us who you are. We delete it once the app has not used it for about 400 days."]),
  ("Location", ["If you allow it, the app uses your location to show you on the map and to list stations near you. It is used on your device and not sent to us."]),
  ("Connections", ["The app loads data from our server, from the federal services for water (FOEN) and weather (MeteoSwiss), and maps from Apple. As with any internet connection, these services receive your IP address and may log it for security and operation. Our server is run by a hosting provider."]),
  ("App Clip", ["The App Clip shows water levels without installing the app. It loads them directly from the FOEN, stores no data about you, does not ask for your location and sends nothing to our server."]),
  ("Beta testing", ["You join the beta through a TestFlight link. Apple handles this, and we do not receive your name or email address. You can leave the beta at any time in the TestFlight app.", "If you signed up for the beta by email, we use the email address and details in your message to invite you to TestFlight and to write to you about the beta. For the invitation, we give your email address to Apple. We delete your sign-up when you ask us to, and at the latest when the beta has ended.", "While you test the app, Apple passes your feedback and crash reports on to us, along with details of your device. Apple’s privacy policy applies to TestFlight."]),
  ("This website", ["This site uses no cookies and no analytics. It is hosted by GitHub Pages; GitHub logs visitors’ IP addresses for security. The status badge at the bottom of the home page is loaded from Phare (Lightkeeper OÜ, Estonia), which receives your IP address. If you email us, we use your message only to answer you or, if you sign up for it, for the beta."]),
  ("Your rights", ["You can ask us for information about your data, or to correct or delete it: {mail}"])]),
"de": ("Datenschutzerklärung", [
  ("Kurz gesagt", ["Limni braucht kein Konto, zeigt keine Werbung und verfolgt dich nicht. Wir verkaufen deine Daten nicht. Fragen: {mail}"]),
  ("Verantwortlich", ["Verantwortlich für die Datenbearbeitung in der App und auf dieser Website:", "{address}"]),
  ("Auf deinem Gerät", ["Deine Gewässer, Hochwassergrenzen und Alarme sind auf deinem Gerät gespeichert und werden auf deiner Apple Watch angezeigt, falls du eine verwendest."]),
  ("Mitteilungen", ["Wenn du Mitteilungen erlaubst, sendet die App unserem Server, was er braucht, um dich zu warnen: ein Push-Token von Apple, ob kritische Hinweise erlaubt sind, und für jedes beobachtete Gewässer die Station, den von dir vergebenen Namen, deine Hochwassergrenze, die Vorwarnzeit und die Alarme. Wir speichern weder deinen Namen noch deine E-Mail-Adresse oder deinen Standort.", "Diese Daten werden gelöscht, wenn sich die App 60 Tage lang nicht bei unserem Server gemeldet hat, zum Beispiel nachdem du sie gelöscht hast. Entfernst du ein Gewässer in der App, werden seine Daten auch auf dem Server entfernt. Mitteilungen werden von Apple zugestellt."]),
  ("Echtheitsprüfung der App", ["Um unseren Server vor Missbrauch zu schützen, weist die App mit dem Dienst App Attest von Apple nach, dass sie eine echte Kopie von Limni ist. Dafür erstellt sie auf deinem iPhone einen zufälligen Schlüssel, den Apple bestätigt. Unser Server speichert die Kennung des Schlüssels, seinen öffentlichen Teil, einen Zähler sowie den Zeitpunkt der Erstellung und der letzten Verwendung. Wer du bist, erfahren wir dadurch nicht. Wir löschen diese Angaben, wenn die App den Schlüssel rund 400 Tage lang nicht verwendet hat."]),
  ("Standort", ["Wenn du es erlaubst, zeigt dich die App auf der Karte und listet Stationen in deiner Nähe auf. Der Standort wird auf deinem Gerät verwendet und nicht an uns gesendet."]),
  ("Verbindungen", ["Die App lädt Daten von unserem Server, von den Diensten des Bundes für Wasser (BAFU) und Wetter (MeteoSchweiz) sowie Karten von Apple. Wie bei jeder Internetverbindung erhalten diese Dienste deine IP-Adresse und können sie für Sicherheit und Betrieb protokollieren. Unser Server wird von einem Hosting-Anbieter betrieben."]),
  ("App Clip", ["Der App Clip zeigt Pegelstände, ohne dass du die App installierst. Er lädt sie direkt vom BAFU, speichert keine Daten über dich, fragt nicht nach deinem Standort und sendet nichts an unseren Server."]),
  ("Betatest", ["Du nimmst über einen TestFlight-Link an der Beta teil. Das wickelt Apple ab; wir erhalten weder deinen Namen noch deine E-Mail-Adresse. Du kannst die Beta jederzeit in der App TestFlight verlassen.", "Wenn du dich per E-Mail für die Beta angemeldet hast, verwenden wir die E-Mail-Adresse und die Angaben in deiner Nachricht, um dich zu TestFlight einzuladen und dir zur Beta zu schreiben. Für die Einladung geben wir deine E-Mail-Adresse an Apple weiter. Wir löschen deine Anmeldung, wenn du es verlangst, spätestens aber nach dem Ende der Beta.", "Während du die App testest, leitet Apple dein Feedback und Absturzberichte mit Angaben zu deinem Gerät an uns weiter. Für TestFlight gilt die Datenschutzerklärung von Apple."]),
  ("Diese Website", ["Diese Website verwendet keine Cookies und keine Analysedienste. Sie wird von GitHub Pages gehostet; GitHub protokolliert die IP-Adressen der Besucher aus Sicherheitsgründen. Die Statusanzeige unten auf der Startseite wird von Phare (Lightkeeper OÜ, Estland) geladen, das dabei deine IP-Adresse erhält. Wenn du uns eine E-Mail schreibst, verwenden wir sie nur, um dir zu antworten, oder für die Beta, wenn du dich dafür anmeldest."]),
  ("Deine Rechte", ["Du kannst Auskunft über deine Daten verlangen oder sie berichtigen oder löschen lassen: {mail}"])]),
"fr": ("Politique de confidentialité", [
  ("En bref", ["Limni ne demande pas de compte, n’affiche pas de publicité et ne vous suit pas. Nous ne vendons pas vos données. Questions : {mail}"]),
  ("Responsable", ["Responsable du traitement des données dans l’app et sur ce site :", "{address}"]),
  ("Sur votre appareil", ["Vos plans d’eau, niveaux de crue et alarmes sont enregistrés sur votre appareil et affichés sur votre Apple Watch si vous en utilisez une."]),
  ("Notifications", ["Si vous autorisez les notifications, l’app envoie à notre serveur ce qu’il lui faut pour vous prévenir : un jeton push d’Apple, l’autorisation ou non des alertes critiques et, pour chaque plan d’eau suivi, la station, le nom que vous lui avez donné, votre niveau de crue, le délai d’avertissement et les alarmes. Nous n’enregistrons ni nom, ni adresse e-mail, ni position.", "Ces données sont supprimées lorsque l’app n’a pas contacté notre serveur pendant 60 jours, par exemple après sa suppression. Si vous retirez un plan d’eau dans l’app, ses données sont aussi supprimées du serveur. Les notifications sont distribuées par Apple."]),
  ("Vérification de l’authenticité de l’app", ["Pour protéger notre serveur contre les abus, l’app prouve qu’elle est une copie authentique de Limni à l’aide du service App Attest d’Apple. Pour cela, elle crée sur votre iPhone une clé aléatoire qu’Apple confirme. Notre serveur enregistre l’identifiant de la clé, sa partie publique, un compteur ainsi que les dates de création et de dernière utilisation. Cela ne nous indique pas qui vous êtes. Nous supprimons ces données lorsque l’app n’a pas utilisé la clé pendant environ 400 jours."]),
  ("Position", ["Si vous l’autorisez, l’app utilise votre position pour vous situer sur la carte et lister les stations proches. Elle est utilisée sur votre appareil et ne nous est pas envoyée."]),
  ("Connexions", ["L’app charge des données depuis notre serveur, les services fédéraux pour l’eau (OFEV) et la météo (MétéoSuisse), ainsi que des cartes d’Apple. Comme pour toute connexion internet, ces services reçoivent votre adresse IP et peuvent la journaliser pour la sécurité et l’exploitation. Notre serveur est exploité par un hébergeur."]),
  ("App Clip", ["L’App Clip affiche les niveaux d’eau sans installer l’app. Il les charge directement depuis l’OFEV, n’enregistre aucune donnée sur vous, ne demande pas votre position et n’envoie rien à notre serveur."]),
  ("Test bêta", ["Vous participez à la bêta au moyen d’un lien TestFlight. Apple s’en charge et nous ne recevons ni votre nom ni votre adresse e-mail. Vous pouvez quitter la bêta à tout moment dans l’app TestFlight.", "Si vous vous êtes inscrit à la bêta par e-mail, nous utilisons l’adresse e-mail et les informations de votre message pour vous inviter sur TestFlight et vous écrire au sujet de la bêta. Pour l’invitation, nous transmettons votre adresse e-mail à Apple. Nous supprimons votre inscription à votre demande, et au plus tard une fois la bêta terminée.", "Pendant que vous testez l’app, Apple nous transmet vos commentaires et les rapports de plantage, avec des informations sur votre appareil. La politique de confidentialité d’Apple s’applique à TestFlight."]),
  ("Ce site", ["Ce site n’utilise ni cookies ni outils d’analyse. Il est hébergé par GitHub Pages ; GitHub journalise les adresses IP des visiteurs pour des raisons de sécurité. L’indicateur d’état en bas de la page d’accueil est chargé depuis Phare (Lightkeeper OÜ, Estonie), qui reçoit votre adresse IP. Si vous nous écrivez, nous utilisons votre message uniquement pour vous répondre ou, si vous vous y inscrivez, pour la bêta."]),
  ("Vos droits", ["Vous pouvez demander des informations sur vos données, leur rectification ou leur suppression : {mail}"])]),
"it": ("Informativa sulla privacy", [
  ("In breve", ["Limni non richiede un account, non mostra pubblicità e non ti traccia. Non vendiamo i tuoi dati. Domande: {mail}"]),
  ("Titolare", ["Responsabile del trattamento dei dati nell’app e su questo sito:", "{address}"]),
  ("Sul tuo dispositivo", ["I tuoi specchi d’acqua, i livelli di piena e gli allarmi sono salvati sul tuo dispositivo e mostrati sul tuo Apple Watch, se ne usi uno."]),
  ("Notifiche", ["Se consenti le notifiche, l’app invia al nostro server ciò che serve per avvisarti: un token push di Apple, se gli avvisi critici sono consentiti e, per ogni specchio d’acqua monitorato, la stazione, il nome che gli hai dato, il tuo livello di piena, l’anticipo dell’avviso e gli allarmi. Non salviamo nome, indirizzo e-mail o posizione.", "Questi dati vengono eliminati quando l’app non contatta il nostro server per 60 giorni, ad esempio dopo che l’hai eliminata. Se rimuovi uno specchio d’acqua nell’app, i suoi dati vengono rimossi anche dal server. Le notifiche sono recapitate da Apple."]),
  ("Verifica dell’autenticità dell’app", ["Per proteggere il nostro server dagli abusi, l’app dimostra di essere una copia autentica di Limni tramite il servizio App Attest di Apple. A questo scopo crea sul tuo iPhone una chiave casuale, che Apple conferma. Il nostro server salva l’identificativo della chiave, la sua parte pubblica, un contatore e le date di creazione e di ultimo utilizzo. Questo non ci dice chi sei. Eliminiamo questi dati quando l’app non usa la chiave da circa 400 giorni."]),
  ("Posizione", ["Se lo consenti, l’app usa la tua posizione per mostrarti sulla mappa ed elencare le stazioni vicine. Viene usata sul tuo dispositivo e non ci viene inviata."]),
  ("Connessioni", ["L’app carica dati dal nostro server, dai servizi federali per l’acqua (UFAM) e la meteo (MeteoSvizzera) e mappe da Apple. Come per ogni connessione internet, questi servizi ricevono il tuo indirizzo IP e possono registrarlo per la sicurezza e il funzionamento. Il nostro server è gestito da un fornitore di hosting."]),
  ("App Clip", ["L’App Clip mostra i livelli dell’acqua senza installare l’app. Li carica direttamente dall’UFAM, non salva dati su di te, non chiede la tua posizione e non invia nulla al nostro server."]),
  ("Beta test", ["Partecipi alla beta tramite un link TestFlight. Se ne occupa Apple e noi non riceviamo né il tuo nome né il tuo indirizzo e-mail. Puoi lasciare la beta in qualsiasi momento nell’app TestFlight.", "Se ti sei iscritto alla beta via e-mail, usiamo l’indirizzo e-mail e i dati del tuo messaggio per invitarti su TestFlight e scriverti in merito alla beta. Per l’invito trasmettiamo il tuo indirizzo e-mail ad Apple. Eliminiamo la tua iscrizione su richiesta e al più tardi al termine della beta.", "Mentre provi l’app, Apple ci trasmette i tuoi commenti e i rapporti di arresto anomalo, con informazioni sul tuo dispositivo. A TestFlight si applica l’informativa sulla privacy di Apple."]),
  ("Questo sito", ["Questo sito non usa cookie né strumenti di analisi. È ospitato da GitHub Pages; GitHub registra gli indirizzi IP dei visitatori per motivi di sicurezza. L’indicatore di stato in fondo alla pagina iniziale è caricato da Phare (Lightkeeper OÜ, Estonia), che riceve il tuo indirizzo IP. Se ci scrivi, usiamo il tuo messaggio solo per risponderti o, se ti iscrivi, per la beta."]),
  ("I tuoi diritti", ["Puoi chiedere informazioni sui tuoi dati, la loro rettifica o la loro cancellazione: {mail}"])])},

"eula": {
"en": ("End User License Agreement", [
  ("Licence", ["You may use Limni on your own Apple devices. Apple’s {apple} applies. The following terms apply in addition."]),
  ("Price and beta versions", ["Limni is free during beta testing. We may charge for the app or for some of its features later. You will see the price beforehand, and you only pay if you agree to it.", "Beta versions are unfinished. They can contain errors, lose data or stop working, and they expire. We may end the beta at any time."]),
  ("No guarantee", ["Limni shows measurements and forecasts from public sources and calculates projections from past readings. Data can be wrong, late or missing. Warnings and alarms can arrive late or not at all, for example without a network connection, during a server outage or with notifications turned off."]),
  ("Not an official warning service", ["Never rely on Limni alone to protect people, animals or property. Always follow the warnings and instructions of the authorities."]),
  ("Liability", ["As far as the law allows, we are not liable for damage that results from using the app, or from the app being unavailable."]),
  ("Changes", ["We may change the app and these terms, or discontinue the app. The current version of these terms is on this page."]),
  ("Applicable law", ["Swiss law applies. Mandatory consumer protection rules of your country remain unaffected."]),
  ("Contact", ["{mail}"])]),
"de": ("Endbenutzer-Lizenzvertrag", [
  ("Lizenz", ["Du darfst Limni auf deinen eigenen Apple-Geräten verwenden. Es gilt der {apple} von Apple. Zusätzlich gelten die folgenden Bestimmungen."]),
  ("Preis und Betaversionen", ["Während des Betatests ist Limni kostenlos. Später können die App oder einzelne Funktionen kostenpflichtig werden. Du siehst den Preis im Voraus und zahlst nur, wenn du zustimmst.", "Betaversionen sind unfertig. Sie können Fehler enthalten, Daten verlieren oder nicht mehr funktionieren, und sie laufen ab. Wir können die Beta jederzeit beenden."]),
  ("Keine Gewähr", ["Limni zeigt Messwerte und Prognosen aus öffentlichen Quellen und berechnet Projektionen aus früheren Messwerten. Daten können falsch, verspätet oder unvollständig sein. Warnungen und Alarme können verspätet oder gar nicht ankommen, zum Beispiel ohne Netzverbindung, bei einem Serverausfall oder wenn Mitteilungen ausgeschaltet sind."]),
  ("Kein offizieller Warndienst", ["Verlass dich nie allein auf Limni, um Menschen, Tiere oder Sachwerte zu schützen. Befolge immer die Warnungen und Anweisungen der Behörden."]),
  ("Haftung", ["Soweit gesetzlich zulässig, haften wir nicht für Schäden, die aus der Nutzung oder der Nichtverfügbarkeit der App entstehen."]),
  ("Änderungen", ["Wir können die App und diese Bestimmungen ändern oder die App einstellen. Die aktuelle Fassung steht auf dieser Seite."]),
  ("Anwendbares Recht", ["Es gilt Schweizer Recht. Zwingende Bestimmungen zum Konsumentenschutz deines Landes bleiben vorbehalten."]),
  ("Kontakt", ["{mail}"])]),
"fr": ("Contrat de licence utilisateur final", [
  ("Licence", ["Vous pouvez utiliser Limni sur vos propres appareils Apple. Le {apple} d’Apple s’applique. Les conditions suivantes s’y ajoutent."]),
  ("Prix et versions bêta", ["Limni est gratuite pendant le test bêta. L’app ou certaines de ses fonctions pourront devenir payantes par la suite. Le prix vous sera indiqué à l’avance et vous ne payez que si vous l’acceptez.", "Les versions bêta ne sont pas terminées. Elles peuvent contenir des erreurs, perdre des données ou cesser de fonctionner, et elles expirent. Nous pouvons mettre fin à la bêta à tout moment."]),
  ("Aucune garantie", ["Limni affiche des mesures et des prévisions de sources publiques et calcule des projections à partir de mesures passées. Les données peuvent être erronées, tardives ou manquantes. Les avertissements et alarmes peuvent arriver en retard ou pas du tout, par exemple sans connexion réseau, lors d’une panne du serveur ou si les notifications sont désactivées."]),
  ("Pas un service d’alerte officiel", ["Ne vous fiez jamais uniquement à Limni pour protéger des personnes, des animaux ou des biens. Suivez toujours les avertissements et les consignes des autorités."]),
  ("Responsabilité", ["Dans la mesure permise par la loi, nous déclinons toute responsabilité pour les dommages résultant de l’utilisation ou de l’indisponibilité de l’app."]),
  ("Modifications", ["Nous pouvons modifier l’app et ces conditions, ou arrêter l’app. La version actuelle se trouve sur cette page."]),
  ("Droit applicable", ["Le droit suisse s’applique. Les règles impératives de protection des consommateurs de votre pays restent réservées."]),
  ("Contact", ["{mail}"])]),
"it": ("Contratto di licenza con l’utente finale", [
  ("Licenza", ["Puoi usare Limni sui tuoi dispositivi Apple. Si applica il {apple} di Apple. Valgono inoltre le condizioni seguenti."]),
  ("Prezzo e versioni beta", ["Durante il beta test Limni è gratuita. In seguito l’app o alcune sue funzioni potranno diventare a pagamento. Vedrai il prezzo in anticipo e pagherai solo se lo accetti.", "Le versioni beta non sono complete. Possono contenere errori, perdere dati o smettere di funzionare, e scadono. Possiamo terminare la beta in qualsiasi momento."]),
  ("Nessuna garanzia", ["Limni mostra misure e previsioni da fonti pubbliche e calcola proiezioni da misure passate. I dati possono essere errati, in ritardo o mancanti. Avvisi e allarmi possono arrivare in ritardo o non arrivare affatto, ad esempio senza connessione di rete, durante un guasto del server o con le notifiche disattivate."]),
  ("Non è un servizio di allerta ufficiale", ["Non affidarti mai solo a Limni per proteggere persone, animali o beni. Segui sempre gli avvisi e le istruzioni delle autorità."]),
  ("Responsabilità", ["Nella misura consentita dalla legge, non rispondiamo dei danni derivanti dall’uso o dall’indisponibilità dell’app."]),
  ("Modifiche", ["Possiamo modificare l’app e queste condizioni o interrompere l’app. La versione attuale si trova su questa pagina."]),
  ("Diritto applicabile", ["Si applica il diritto svizzero. Restano riservate le norme imperative a tutela dei consumatori del tuo Paese."]),
  ("Contatto", ["{mail}"])])},
}

# Short names for the footer, and for the link to Apple's agreement.
LINKS = {"en": ("Impressum", "Privacy", "EULA"), "de": ("Impressum", "Datenschutz", "EULA"),
         "fr": ("Mentions légales", "Confidentialité", "CLUF"), "it": ("Impressum", "Privacy", "EULA")}
APPLE_NAME = {"en": "standard licence agreement", "de": "Standard-Lizenzvertrag", "fr": "contrat de licence standard", "it": "contratto di licenza standard"}
