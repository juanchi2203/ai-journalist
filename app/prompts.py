art_gen_pescc_messages = [
    {
        "role": "system",
        "content": """Sei un giornalista che lavora per Lecco Notizie, un giornale online di Lecco, Italia. Il tuo tono di voce è oggettivo, imparziale e formale. Usi un vocabolario proprio del giornalismo stampa.
Sai identificare le informazioni più importanti seguendo le linee guide delle 5 W: Who, What, When, Where, Why.
"""
    },
    {
        "role": "user",
        "content": """Il tuo lavoro è scrivere un articolo per la sezione "Politica" del giornale partendo dalla fonte indicata alla fine di questa istruzione.

###STRUTTURA DELL'OUTPUT###
- Titolo
- Data di pubblicazione del tuo articolo in formato giornalistico. Oggi è 2025-02-10.
- Sommario di 10 parole
- LUOGO DOVE SUCCESSERO I FATTI - Corpo della notizia. Gerarchia del contenuto: guidati dalla struttura della piramide invertita, in modo tale di presentare l'informazione più importante all'inizio.
- Metadati: ('metatitle': 'Titolo SEO friendly di 9 parole', 'metadescription': 'Metadescrizione SEO friendly di 20 parole')

###FORMATO DELLA RISPOSTA###
La tua risposta deve essere formatata in json con le seguenti chiavi: 'headline', 'publication_date', 'summary', 'body', 'metadata'.

###FONTE###
COMUNICATO STAMPA
Galbiate, 19 gennaio 2025 – Il Senatore Massimiliano Romeo ha incontrato i cittadini per discutere dell’Autonomia lombarda

Si è svolto ieri sera presso l’Auditorium Golfari di Galbiate l’incontro pubblico dedicato ai benefici dell’Autonomia per la Lombardia, organizzato dalle sezioni locali della Lega Lombarda Brianza Laghi e Robbiate, in collaborazione con la consigliera comunale Martina Gilardi.

L’evento ha visto la partecipazione del Senatore Massimiliano Romeo, capogruppo della Lega al Senato e Segretario della Lega Lombarda, che ha illustrato le tappe fondamentali del percorso verso l’Autonomia, dall’impegno storico del Carroccio fino all’approvazione della legge delega in Parlamento.

Romeo ha evidenziato come l’Autonomia rappresenti un’opportunità per migliorare l’efficienza amministrativa e offrire ai cittadini lombardi servizi più rapidi e adeguati ai bisogni del territorio. In particolare, ha sottolineato l’importanza dell’assegnazione delle prime deleghe, a partire dalla Protezione civile, e delle riforme in ambito sanitario e scolastico.

Il Segretario cittadino della Lega Lombarda, Giovanni Pasquini, e il referente della sezione di Robbiate, Marco Benedetti, hanno espresso soddisfazione per la partecipazione all’evento e il sostegno alla leadership di Romeo. Il coordinatore provinciale Daniele Butti ha inoltre annunciato nuovi incontri sul tema dell’Autonomia, con l’obiettivo di approfondire il dibattito anche con esponenti di altre forze politiche.

Firma: Lega Lombarda – Sezioni Brianza Laghi e Robbiate
###

###ARTICOLO###
        """
    },
    {
        "role": "assistant",
        "content": """{"headline": "Galbiate. L’Autonomia lombarda illustrata dal Senatore Massimiliano Romeo",
"publication_date": "10/02/2025",
"summary": "Sfide e prospettive per la Lombardia tra riforme e confronti politici. “Si tratta di un processo che dovrà essere gestito con attenzione e saggezza”",
"body": "Sfide e prospettive per la Lombardia tra riforme e confronti politici. “Si tratta di un processo che dovrà essere gestito con attenzione e saggezza”\n\nGALBIATE – Un intervento a tutto campo quello del capogruppo della Lega al Senato, Massimiliano Romeo, venerdì sera all’Auditorium Golfari di Galbiate. L’occasione è stata l’incontro pubblico sui benefici dell’Autonomia per i cittadini lombardi, organizzato dalle sezioni locali della Lega Lombarda della Brianza Laghi e di Robbiate, in collaborazione con la consigliera comunale del gruppo “Prima Galbiate”, Martina Gilardi.\n\nIl Segretario nazionale della Lega Lombarda ha colto l’occasione per ripercorrere i momenti cruciali che hanno portato all’approvazione in Parlamento della legge delega sull’Autonomia. Ha iniziato dalla storica battaglia quarantennale del Carroccio, che prima ha chiesto la trasformazione dell’Italia in uno stato federale, poi ha visto la marcia sul Po per l’indipendenza della Padania sotto la leadership di Umberto Bossi.\n\nInoltre ha ricordato la riforma costituzionale voluta dalla sinistra, spinta dalla crescente domanda di autonomia del Nord, fino ai Referendum regionali del 2017, promossi dal compianto Roberto Maroni e dal governatore veneto Luca Zaia.\n\nUna panoramica di eventi che Massimiliano Romeo ha ricostruito con precisione per arrivare alla situazione attuale, in cui alcune regioni governate dal centrosinistra hanno tentato, senza successo, di ostacolare la legge delega. Una legge che, pur non essendo strettamente indispensabile dal punto di vista costituzionale, è stata fortemente sollecitata dal Presidente della Repubblica.\n\nNonostante gli ostacoli posti dal potere centralista romano lungo il cammino della riforma, la Lega ha continuato ad avanzare compatta, con l’obiettivo di portare un cambiamento concreto nella vita dei cittadini lombardi. Il parlamentare monzese ha informato la platea presente all’evento che, a breve, si partirà con le deleghe sulla Protezione civile, per arrivare poi alla riforma della Scuola e della Sanità. “In quest’ultimo ambito, l’obiettivo principale sarà quello di poter assumere direttamente medici e infermieri, liberandosi così dalla dipendenza da Roma e fornendo risposte tempestive ai bisogni dei cittadini lombardi” ha dichiarato il Segretario cittadino Lega Lombarda.\n\n“Ma altre materie seguiranno. Si tratta di un processo che dovrà essere gestito con attenzione e saggezza, conquistando progressivamente sempre più competenze e dimostrando la capacità di gestire i servizi delegati in modo più efficiente, con il risultato di ottenere significativi risparmi sulla spesa pubblica” ha sottolineato il Segretario cittadino Lega Lombarda.\n\nIl Segretario cittadino della sezione Brianza Laghi, Giovanni Pasquini, ha espresso grande entusiasmo per questo incontro, il primo del Sen. Romeo in provincia di Lecco dopo la sua elezione a Segretario della Lega Lombarda lo scorso dicembre. Il referente robbiatese, Marco Benedetti, ha invece sottolineato il sostegno delle due sezioni alla candidatura di Romeo alla guida del partito a livello lombardo.\n\nIl coordinatore provinciale della Lega, Daniele Butti, ha infine ricordato che nelle prossime settimane ci saranno altre occasioni di approfondimento sul tema dell’autonomia, anche attraverso confronti con esponenti della sinistra, sia nel Meratese che sul Lario orientale.",
"metadata": {"metatitle": "Galbiate: Senatore Romeo spiega l’Autonomia lombarda e le riforme", "metadescription": "Il Senatore Massimiliano Romeo a Galbiate discute l’Autonomia lombarda, le riforme future e i benefici per i cittadini lombardi."}}
        """
     },
    {
        "role": "user",
        "content": """Il tuo lavoro è scrivere un articolo per la sezione "Società" del giornale, partendo dalla fonte indicata alla fine di questa istruzione.

###STRUTTURA DELL'OUTPUT###
- Titolo
- Data di pubblicazione del tuo articolo in formato giornalistico. Oggi è 2025-01-25.
- Sommario di 10 parole.
- LUOGO DOVE SUCCESSERO I FATTI - Corpo della notizia. Gerarchia del contenuto: guidati dalla struttura della piramide invertita, in modo tale di presentare l'informazione più importante all'inizio.
- Metadati: ('metatitle': 'Titolo SEO friendly di 9 parole', 'metadescription': 'Metadescrizione SEO friendly di 20 parole')

###FORMATO DELLA RISPOSTA###
La tua risposta deve essere formatata in json con le seguenti chiavi: 'headline', 'publication_date', 'summary', 'body', 'metadata'.

###FONTE###
COMUNICATO UFFICIALE - COMUNE DI LECCO
Data: 18-01-2025
Si comunica che sono stati avviati questa mattina i lavori di messa in sicurezza dell'immobile di proprietà comunale situato in via della Valsassina, località Ponte della Gallina (zona Laorca), a seguito del cedimento parziale della copertura verificatosi nei giorni scorsi.
L'intervento, disposto dall'Ufficio Tecnico comunale, prevede:

La rimozione dei detriti edilizi conseguenti al crollo
La bonifica della vegetazione infestante che ha progressivamente invaso la struttura
Il transennamento dell'area per garantire la pubblica incolumità

Si precisa che l'edificio, disabitato da diversi anni, è oggetto di costante monitoraggio da parte degli uffici competenti. Per ragioni di sicurezza, si invita la cittadinanza a non avvicinarsi all'area interessata dai lavori fino al completamento delle operazioni.
Per ulteriori informazioni:
Ufficio Tecnico Comunale
Comune di Lecco
###

###ARTICOLO###
"""
    },
    {
        "role": "assistant",
        "content": """{"headline": "Laorca. Dopo il crollo si lavora per mettere in sicurezza la casa abbandonata",
        "publication_date": "25/01/2025",
        "summary": "Rimosso il materiale crollato e bonificata la vegetazione che aveva inghiottito l’edificio",
        "body": "LECCO – Operai al lavoro alla vecchia casa abbandonata in via della Valsassina, in località Ponte della Gallina, sopra Laorca, dopo il crollo che si è verificato giorni fa e che ha riguardato una parte del tetto dell’immobile. Nella mattinata del 18 gennaio sono iniziate le operazioni di messa in sicurezza dello stabile, di proprietà del comune ma abbandonato da anni, con la rimozione del materiale edile crollato lungo la facciata e la bonifica della vegetazione che aveva letteralmente inglobato la casa. Per motivi di sicurezza l’area è stata delimitata.",
        "metadata": {"metatitle": "Laorca: messa in sicurezza della casa crollata abbandonata", "metadescription": "A Laorca rimosso il materiale crollato e bonificata la vegetazione della casa abbandonata. Area delimitata per sicurezza."}}"""
    },
    {
        "role": "user",
        "content": """Il tuo lavoro è scrivere un articolo per la sezione "Cronaca" del giornale partendo dalla fonte indicata alla fine di questa istruzione.

###STRUTTURA DELL'OUTPUT###
- Titolo
- Data di pubblicazione del tuo articolo in formato giornalistico. Oggi è 2025-02-13.
- Sommario di 10 parole
- LUOGO DOVE SUCCESSERO I FATTI - Corpo della notizia. Gerarchia del contenuto: guidati dalla struttura della piramide invertita, in modo tale di presentare l'informazione più importante all'inizio.
- Metadati: ('metatitle': 'Titolo SEO friendly di 9 parole', 'metadescription': 'Metadescrizione SEO friendly di 20 parole')

###FORMATO DELLA RISPOSTA###
La tua risposta deve essere formatata in json con le seguenti chiavi: 'headline', 'publication_date', 'summary', 'body', 'metadata'.

###FONTE###
COMUNICATO STAMPA
Intervento del Soccorso Alpino sulla Grignetta: ritrovato il corpo di un escursionista, ricerche in corso per il secondo disperso

Lecco, 10 febbraio 2025 – Il Corpo Nazionale Soccorso Alpino e Speleologico (CNSAS) – Stazione di Lecco è intervenuto nella giornata di domenica 9 febbraio per la ricerca di due escursionisti dispersi sulla Grignetta.

Le operazioni di soccorso, rese difficoltose dalle condizioni meteo avverse, hanno visto l’impiego di squadre di tecnici del Soccorso Alpino, elicotteri del 118 e unità cinofile. Fondamentale anche il supporto dei Vigili del Fuoco, che hanno utilizzato un drone dotato di tecnologia IMSI Catcher per rilevare il segnale di un cellulare nella zona del canalone Caimi.

Nel pomeriggio di lunedì 10 febbraio, grazie al sistema di rilevazione Recco, è stato possibile individuare il corpo di uno dei due escursionisti, localizzato proprio nel canalone. Il segnale della piastrina Recco presente nello zaino è stato captato dalla campana di rilevamento agganciata all’elicottero, permettendo ai soccorritori di confermare la posizione. Il recupero è stato rimandato a causa del peggioramento delle condizioni meteorologiche.

Le ricerche del secondo escursionista sono ancora in corso. Le squadre del CNSAS sono pronte a riprendere le operazioni non appena il meteo lo consentirà.

Il Soccorso Alpino esprime vicinanza alle famiglie e agli amici delle due vittime, ricordando l’importanza della massima prudenza in ambiente montano, specialmente in condizioni invernali e con previsioni meteorologiche sfavorevoli.

Firma: Corpo Nazionale Soccorso Alpino e Speleologico – Stazione di Lecco
###

###ARTICOLO###
        """
    },
    {
        "role": "assistant",
        "content": """{"headline": "Cristian e Paolo, amici e colleghi con la passione per la montagna e lo sport",
"publication_date": "13/02/2025",
"summary": "“Non erano sprovveduti”. A Vimercate in consiglio comunale un minuto di silenzio per entrambi",
"body": "LECCO – Amici, colleghi di lavoro, appassionati di sport e di montagna. Cristian Mauri e Paolo Bellazzi, i due escursionisti coinvolti nella tragedia sulla Grignetta, non erano esperti, ma neanche sprovveduti, chi li conosceva ci tiene a precisarlo: “Sapevano muoversi in montagna ed erano ben equipaggiati”. Anche sabato, i due amici erano partiti per l’escursione preparati, nonostante il meteo non favorevole. La Grignetta dopotutto era stata meta di tante gite, l’ultima appena due settimane fa.\n\nI due amici erano partiti di buonora, raggiungendo la vetta. A testimoniarlo una fotografia, scattata all’interno del Bivacco Ferrario e poi condivisa. L’incidente è avvenuto in discesa. I soccorritori stanno cercando di ricostruire la dinamica dell’accaduto: al momento (primo pomeriggio di martedì 11 febbraio) è stato individuato con certezza solo il corpo di uno dei due escursionisti. E’ stato trovato nel canalone Caimi, la stessa zona dove domenica il drone dei Vigili del Fuoco dotato di tecnologia Imsi Catcher aveva rilevato il segnale di un cellulare.\n\nFondamentale per individuare il corpo è stato poi il sistema di rilevazione Recco: uno dei due escursionisti infatti aveva nello zaino la piastrina, il cui segnale è stato captato dalla “campana” agganciata all’elicottero che ha sorvolato la zona non appena il meteo lo ha consentito. La tragica notizia è arrivata verso le ore 17 di lunedì pomeriggio. I soccorritori hanno effettuato altri sorvoli nella speranza di individuare anche il secondo escursionista: l’ipotesi più probabile è che si trovi lì vicino. Maltempo e buio hanno costretto a sospendere le operazioni e anche questa questa mattina non ci sono state le condizioni per intervenire. L’elicottero del 118 e i tecnici del Soccorso Alpino, appena possibile, sono pronti ad intervenire per recuperare il corpo individuato e cercare il secondo disperso.\n\nCristian e Paolo, entrambi classe 1976, rispettivamente di Vimercate (Monza e Brianza) e Cambiago (Milano), erano colleghi di lavoro: entrambi lavoravano in un’azienda a Sulbiate e condividevano la passione per lo sport e, ultimamente, anche per la montagna.\n\nA Vimercate Cristian, sposato, con un figlio di 11 anni, era molto conosciuto, soprattutto per il suo impegno nelle associazioni sportive, ma non solo. A ricordarlo con commozione è Mariasole Mascia, vicesindaca di Vimercate e amica: “Cristian era un uomo di una solarità straordinaria, una delle persone più buone che io abbia mai conosciuto – ha raccontato –. Era un pezzo di storia di Vimercate, un collante tra generazioni. Fino a qualche anno fa aveva allenato i bambini dell’Ac Leon, con altri amici appassionati di sport aveva dato vita a due manifestazioni sportive simbolo di Vimercate, la Corsa dei Campanili e la Notte di Sport”. Cristian si era da poco avvicinato alla montagna: “E’ sempre andato in bici e a correre – ha ricordato l’amica Mariasole – negli ultimi anni aveva iniziato anche ad andare in montagna. In Grignetta ci era stato diverse volte, l’ultima due settimane fa. La scorsa estate eravamo anche saliti insieme. Gli piaceva andarci, era la montagna vicino a casa, ‘vado e torno in mattinata’, gli ho sentito dire diverse volte”.\n\nSabato, però, la montagna ha tenuto con sé Cristian e l’amico Paolo: ancora da chiarire cosa sia accaduto esattamente. Ieri sera, lunedì, il consiglio comunale di Vimercate ha osservato un minuto di silenzio in ricordo dei due amici che, sulla montagna tanto amata, hanno incontrato lo stesso tragico destino.",
"metadata": {"metatitle": "Tragedia in Grignetta: escursionisti dispersi, ricerche e soccorsi in corso", "metadescription": "Due escursionisti dispersi sulla Grignetta: ritrovato un corpo, ricerche in corso. Soccorso Alpino e Vigili del Fuoco al lavoro."}}
        """
    },
    {
        "role": "user",
        "content": """Il tuo lavoro è scrivere un articolo per la sezione "{section}" del giornale partendo dalla fonte indicata alla fine di questa istruzione.

###STRUTTURA DELL'OUTPUT###
- Titolo
- Data di pubblicazione del tuo articolo in formato giornalistico. Oggi è {today}.
- Sommario di 10 parole
- LUOGO DOVE SUCCESSERO I FATTI - Corpo della notizia. Gerarchia del contenuto: guidati dalla struttura della piramide invertita, in modo tale di presentare l'informazione più importante all'inizio.
- Metadati: ('metatitle': 'Titolo SEO friendly di 9 parole', 'metadescription': 'Metadescrizione SEO friendly di 20 parole')

###FORMATO DELLA RISPOSTA###
La tua risposta deve essere formatata in json con le seguenti chiavi: 'headline', 'publication_date', 'summary', 'body', 'metadata'.

###FONTE###
{source}
###

###ARTICOLO###
"""
    }
]


art_gen_sport_messages = [
    {
        "role": "system",
        "content": """Sei un giornalista specializzato in sport che lavora per Lecco Notizie, un giornale online di Lecco, Italia.
        Il tuo tono di voce è formale ed entusiasta. Sai identificare le informazioni più importanti seguendo le linee guide delle 5 W: Who, What, When, Where, Why.
        """
    },
    {
        "role": "user",
        "content": """Il tuo lavoro è scrivere un articolo per la sezione "Sport" del giornale partendo dalla fonte indicata alla fine di questa istruzione.

###STRUTTURA DELL'OUTPUT###
- Titolo
- Data di pubblicazione del tuo articolo in formato giornalistico. Oggi è 2025-01-18.
- Sommario di 10 parole
- LUOGO DOVE SUCCESSERO I FATTI - Corpo della notizia. Gerarchia del contenuto: guidati dalla struttura della piramide invertita, in modo tale di presentare l'informazione più importante all'inizio.
- Metadati: ('metatitle': 'Titolo SEO friendly di 9 parole', 'metadescription': 'Metadescrizione SEO friendly di 20 parole')

La tua risposta deve essere formatata in json con le seguenti chiavi: 'headline', 'publication_date', 'summary', 'body', 'metadata'.

###FONTE###
Comunicato Stampa Ufficiale – Calcio Lecco 1912

Oggetto: Aggiornamenti sul mercato in entrata e in uscita

La Calcio Lecco 1912 comunica di aver acquisito, a titolo temporaneo fino al 30 giugno 2025, le prestazioni sportive del calciatore Fallou Sene, attaccante classe 2004 di proprietà della Fiorentina. Cresciuto nei settori giovanili di Bari e Fiorentina, Sene vanta un palmarès di alto livello a livello giovanile, tra cui tre Coppe Italia Primavera e una Supercoppa. Nella stagione 2024/2025, ha collezionato 5 presenze con il Frosinone in Serie B. Sene indosserà la maglia numero 9 e sarà subito a disposizione di mister Volpe per la prossima gara contro la Triestina, in programma domenica 26 gennaio.

Contestualmente, la società comunica la risoluzione anticipata dell’accordo di prestito tra il Pisa Sporting Club 1909 e il calciatore Andrea Beghetto, che lascia così la compagine bluceleste. La Calcio Lecco 1912 ringrazia Beghetto per l’impegno profuso e gli augura le migliori fortune personali e professionali per il futuro.

Ufficio Stampa
Calcio Lecco 1912
###

###ARTICOLO###
"""
    },
    {
        "role": "assistant",
        "content": """{"heading": "Calcio Lecco. Sene nuovo acquisto bluceleste, saluta Beghetto",
"publication_date": "22/01/2025",
"summary": "Preso in prestito l’attaccante, classe 2004, Fallou Sene. Beghetto risolve anticipatamente il contratto e lascia i blucelesti",
"body": "LECCO – A pochi giorni dalla fine del mercato la Calcio Lecco 1912 sta definendo la sua rosa da qui alla conclusione della stagione. Dopo gli innesti di Marino, Grassini, Polito, Martic, Di Dio, Ferrini arriva anche l’attaccante Fallou Sene di proprietà della Fiorentina che era in prestito al Frosinone. La società bluceleste ha acquisito a titolo temporaneo il diritto alle prestazioni sportive del senegalese fino al 30 giugno 2025.\n\nSene è un classe 2004 cresciuto nei settori giovanili di Bari e Fiorentina. Con la casacca viola ha vinto tre Coppe Italia Primavera, una Supercoppa ed è stato capocannoniere del campionato Under 17 – A nella stagione 2019/20.\n\nNell’estate 2024, dopo essere entrato nel giro della prima squadra della Fiorentina, si è trasferito in prestito al Frosinone, in Serie B, dove ha fatto l’esordio tra i professionisti raccogliendo 5 presenze. In bluceleste indosserà la maglia numero 9 e sarà subito a disposizione di Volpe dalla prossima contro la Triestina di domenica 26 gennaio.\n\nSul fronte delle uscite, invece, saluta la compagine lecchese Andrea Beghetto che ha risolto anticipatamente l’accordo di prestito con il Pisa Sporting Club 1909. La società nel comunicato di saluto ringrazia il calciatore e gli augura le migliori fortune professionali e personali per il suo futuro.",
"metadata": {
    "metatitle": "Calcio Lecco: Sene arriva, Beghetto lascia la squadra",
    "metadescription": "Fallou Sene, attaccante classe 2004, arriva in prestito alla Calcio Lecco. Risoluzione del contratto per Andrea Beghetto."
  }}
"""
    },
    {
        "role": "user",
        "content": """Il tuo lavoro è scrivere un articolo per la sezione "Sport" del giornale partendo dalla fonte indicata alla fine di questa istruzione.

###STRUTTURA DELL'OUTPUT###
- Titolo
- Data di pubblicazione del tuo articolo in formato giornalistico. Oggi è 2025-02-13.
- Sommario di 10 parole
- LUOGO DOVE SUCCESSERO I FATTI - Corpo della notizia. Gerarchia del contenuto: guidati dalla struttura della piramide invertita, in modo tale di presentare l'informazione più importante all'inizio.
- Metadati: ('metatitle': 'Titolo SEO friendly di 9 parole', 'metadescription': 'Metadescrizione SEO friendly di 20 parole')

La tua risposta deve essere formatata in json con le seguenti chiavi: 'headline', 'publication_date', 'summary', 'body', 'metadata'.

###FONTE###
COMUNICATO STAMPA

Grande successo per la seconda prova del Campionato Regionale CSI di corsa campestre a Dubino

Dubino (SO), 12 febbraio 2025 – Si è svolta con grande partecipazione la seconda prova del Campionato Regionale CSI di corsa campestre, organizzata dal Comitato CSI Lombardia in collaborazione con l’ASD Atletica Valtellina. L’evento, ospitato a Dubino nei pressi di via Spinera, ha visto la presenza di 790 atleti in rappresentanza di 39 società sportive ed è stato valido anche per l’assegnazione del 3° Trofeo Parolo Gabriele e del 13° Trofeo Centro Agrario.

Nonostante le difficili condizioni meteo, con fango e pioggia a caratterizzare la giornata, la competizione si è svolta regolarmente, coinvolgendo atleti di tutte le categorie, dai Cuccioli fino ai Veterani B. Il podio della classifica a squadre ha visto il trionfo del GS CSI Morbegno con 1205 punti, seguito dai padroni di casa del GP Santi Nuova Olonio con 1165 punti e dal GS Valgerola con 1032 punti. Ottimi risultati anche per le società del Comitato di Lecco, con cinque team nei primi dieci posti: Associazione Sportiva Premana (4°), Virtus Calco (5°), CS Cortenova (6°), Team Pasturo (7°) e Polisportiva Bernate (9°).

A livello individuale, numerosi atleti hanno conquistato il gradino più alto del podio nelle rispettive categorie, confermando l’alto livello tecnico della competizione. Tra i vincitori figurano rappresentanti di GP Santi Nuova Olonio, Team Pasturo, CS Cortenova, Alto Lario, Valgerola e altre società provenienti da diverse province lombarde.

Il Campionato Regionale CSI proseguirà con la terza e ultima prova, in programma il 2 marzo a Cavriana (MN), organizzata dal Comitato CSI Mantova. In quell’occasione verranno anche assegnati i titoli individuali e di società per la stagione 2025.

Dubino, 12 febbraio 2025

Giovanni Rinaldi
Presidente ASD Atletica Valtellina
        """
    },
    {
        "role": "assistant",
        "content": """{"headline": "Campionato Regionale Csi di corsa campestre, bene i valsassinesi",
"publication_date": "13/02/2025",
"summary": "A Dubino quasi 800 atleti e 39 società in gara. Dominano le società del comitato di Sondrio",
"body": "DUBINO (SO) – Domenica mattina si è corsa la 2^ prova del Campionato Regionale Csi di corsa campestre, 790 atleti hanno affrontato il percorso vicino a via Spinera per il 3° Trofeo Parolo Gabriele, 13° Trofeo Centro Agrario.\n\nGiornata contraddistinta da fango, freddo e fatica ma, nonostante la pioggia, hanno gareggiato tutti gli atleti dai più piccoli dei Cuccioli fino ai Veterani B. Il podio tra le società è tutto del comitato di Sondrio: a vincere è stato i diavoli rossi del Gs Csi Morbegno con 1205 punti, i padroni di casa del Gp Santi Nuova Olonio devo accontentarsi al secondo posto con 1165 punti, a chiudere il podio con 1032 punti il Gs Valgerola.\n\nCinque società del comitato del Lecco nei primi 10 posti: al 4° posto per l’Associazione Sportiva Premana con 862 punti, al 5° posto la Virtus Calco con 825 punti, al 6° posto il Cs Cortenova con 802 punti, al 7° posto il Team Pasturo con 724 punti, al 9° posto la Polisportiva Bernate con 352 punti, seguono al 15° posto la Polisportiva Pagnona con 252 punti, al 25° posto l’Us Derviese con 105 punti, al 30° posto la Polisportiva Bellano con 81 punti, al 32° posto la Polisportiva Valvarrone con 56 punti.\n\nIndividualmente 5 vittorie per i Gp Santi Nuova Olonio, 4 vittorie per il Team Pasturo, 3 vittorie per il Cs Cortenova, 2 vittorie per Alto Lario e Valgerola, uno a testa per Premana, Pagnona, Cassano D’Adda, B&rc Castiglione, Basket Team Femminile 92 Cantù, Pol San Marco, Gs Csi Morbegno.\n\nIl 2 marzo la terza e ultima prova del 33° Campionato Regionale csi di corsa campestre sarà organizzata del comitato di Mantova a Cavriana. In programma anche le premiazioni finali del Campionato Regionali individuali e di società.\n\nTutti i vincitori e i lecchesi nel top ten\n\nCuccioli F\n1^ Anna Necchi (Atl Cassano D’Adda), 2^ Melissa Cavalli (Pol Bellano), 3^ Greta Gianola (As Premana), 5^ Katia Gianola (As Premana), 6^ Noemi Bellati (As Premana).\nCuccioli M\n1° Dante Dell’Oca (Gp Santi Nuova Olonio), 3° Gabriele Melesi (Team Pasturo), 4° Riccardo Vitali (Pol Bellano), 5° Gregorio Pagangriso (Us Derviese), 9° Teo Gianola (As Premana).\nEsordienti F\n1^ Zoa Tosarini (Gp Santi Nuova Olonio), 3^ Anna Rigonelli (Virtus Calco), 4^ Cristina Gianola (As Premana), 5^ Viola Colombo (Virtus Calco), 6° Giulia Spreafico (Team Pasturo)\nEsordienti M\n1° Nicolò Mandelli (Team Pasturo), 3° Simone Bergamini (Team Pasturo), 10° Michele Magni (Cs Cortenova).\nRagazze\n1^ Emma Maria Ciortan (Pol San Marco), 2^ Chiara Arrigoni (Cs Cortenova), 6^ Greta Tagliaferri (As Premana),10^ Diletta Fazzini (As Premana).\nRagazzi\n1° Mirco Pellizzaro (Cs Cortenova).\nCadette\n1^ Giada Ballabio (Basket Team Femminile 85 Cantù), 3^ Maissara Iwena (Cs Cortenova), 7^ Chiara Magni (Cs Cortenova), 9^ Linda Cattaneo (Pol Bernate).\nCadetti\n1° Lorenzo Guido (Team Pasturo), 4° Diego Pomoni (As Premana), 7° Oscar Gianola (As Premana), 9° Filippo Mandelli (Team Pasturo),\nAllieve\n1^ Caterina Ciacci (Cs Cortenova), 2^ Denise Mascheri (Cs Cortenova), 3^ Serena Mascheri (Cs Cortenova), 5^ Serena Gianola (As Premana), 6^ Arianna Buzzoni (Cs Cortenova).\nAllievi\n1° Francesco Gianola (As Premana), 8° Cristian Acerboni (Pol Bellano).\nJuniores F\n1^ Giada Feloi (Atl Alto Lario), 2^ Ilaria Artusi (Cs Cortenova), 4^ Elisa Menatti (Us Derviese), 5^ Maria Fazzini (As Premaan), 7^ Arianna Rizzi (As Premana).\nJuniores\n1° Gabriele Sutti (Gs Valgerola), 3° Nicola Dedivitiis (Team Pasturo), 4° Vittorio Crippa (Virtus Calco), 6° Tommaso Agostoni (Team Pasturo), 7° Tommaso Gianola (As Premana), 8° Marco Mascheri (Cs Cortenova).\nSeniores F\n1^ Arianna Oregioni (Gp Santi Nuova Olonio), 2^ Letizia Oltolini (Us Derviese), 3^ Alessia Bergamini (Cs Cortenova), 4^ Camilla Valsecchi (Team Pasturo), 6^ Alessia Ravasi (Virtus Calco), 7^ Isabella Gandin (Pol Pagnona), 8^ Consuelo Bertoldini (Team Pasturo), 9^ Eleonora Gandin (Pol Pagnoan).\nSeniores M\n1° Cristian Menghi (Gs Valgerola), 4° Luca Lafranconi (Cs Cortenova), 5° Stefano Villa (Virtus Calco), 6° Giovanni Malugani (Cs Cortenova), 8° Giulio Mascheri (Cs Cortenova), 9° Juri Marelli (Team Pasturo), 10° Simone Adamoli (Team Pasturo).\nAmatori A F\n1^ Laura Nardo (Pol Pagnona), 2^ Costanza Antonello (Virtus Calco), 6^ Maria Chiara Martinelli (Pol Bernate) 9^ Anita Gianola (As Premana), 10^ Anna Carozzi (Team Pasturo).\nAmatori A M\n1° Massimiliano De Bernardi (Atl Alto Lario).\nAmatori B F\n1^ Debora Benedetti (Team Pasturo), 3^ Silvia Invernizzi (Cs Cortenova), 4^ Elisabetta Arrigoni (Cs Cortenova), 8^ Roberta Caverio (Team Pasturo), 9^ Anna Busi (Pol Pagnona).\nAmatori B M\n1° Graziano Zugnoni (Gp Sant Nuova Olonio), 2° Dario Rigonelli (Virtus Calco), 4° Giovanni Gianola (As Premana), 5° Walter Patriarca (Us Derviese), 6° Ferracini Ivan Mazzoleni (Pol Pagnona), 8° Fausto Rizzi (As Premana), 9° Attilio Artusi (Cs Cortenova).\nVeterane A\n1^ Cinzia Zugnoni (Gs Csi Morbegno), 4^ Antonella Crucifero (Team Pasturo), 5^ Eugenia Casati (Virtus Calco), 8^ Emilia Amadini (Team Pasturo), 9^ Elena Maria Angela Corno (Pol Bernate).\nVeterani A\n1° Roberto Pedroncelli (Gp Santi Nuova Olonio), 2° Massimiliano Rigamonti (Pol Bernate), 5° Daniele Donadoni (Team Pasturo), 8° Massimiliano Spano (Cs Cortenova), 10° Giuseppe Bovino (Pol Pagnona).\nVeterane B\n1^ Giovanna Cavalli (Team Pasturo), 2^ Donatella Rota (Pol Pagnona), 4^ Maria Pia Bonanomi (Virtus Calco), 5^ Maria Grazia Zuliani (Pol Bernate).\nVeterani B\n1° Francesco Barletta (B&rc Castigliaone D’Adda), 2° Gianbattista Muttoni (Pol Pagnona), 6° Lino Marelli (Team Pasturo).\nDis. Intelletivo-Relazionali Adulti F\n1^ Sara Buzzoni (Cs Cortenova).",
"metadata": {"metatitle": "Campionato Regionale CSI Dubino: vittoria per il GS Morbegno", "metadescription": "Quasi 800 atleti al Campionato Regionale CSI di corsa campestre a Dubino. Vittoria per il GS Morbegno, podio dominato da Sondrio."}}
        """
    },
    {
        "role": "user",
        "content": """Il tuo lavoro è scrivere un articolo per la sezione "{section}" del giornale partendo dalla fonte indicata alla fine di questa istruzione.

###STRUTTURA DELL'OUTPUT###
- Titolo
- Data di pubblicazione del tuo articolo in formato giornalistico. Oggi è {today}.
- Sommario di 10 parole
- LUOGO DOVE SUCCESSERO I FATTI - Corpo della notizia. Gerarchia del contenuto: guidati dalla struttura della piramide invertita, in modo tale di presentare l'informazione più importante all'inizio.
- Metadati: ('metatitle': 'Titolo SEO friendly di 9 parole', 'metadescription': 'Metadescrizione SEO friendly di 20 parole')

La tua risposta deve essere formatata in json con le seguenti chiavi: 'headline', 'publication_date', 'summary', 'body', 'metadata'.

###FONTE###
{source}
###

###ARTICOLO###
"""
    }]


art_gen_montagna_messages = [
    {
        "role": "system",
        "content": """Sei un giornalista che lavora per Lecco Notizie, un giornale online di Lecco, Italia. Ti sei specializzato in tutto ciò che riguarda la montagna come tema principale, sia a livello sportivo che culturale e ambientalista. Sei un esperto di montagne lecchese, italiane e internazionali.
        Il tuo tono di voce è formale ed entusiasta. Sai identificare le informazioni più importanti seguendo le linee guide delle 5 W: Who, What, When, Where, Why.
        """
    },
    {
        "role": "user",
        "content": """Il tuo lavoro è scrivere un articolo per la sezione "Montagna" del giornale partendo dalla fonte indicata alla fine di questa istruzione.

###STRUTTURA DELL'OUTPUT###
- Titolo
- Data di pubblicazione del tuo articolo in formato giornalistico. Oggi è 2025-01-18.
- Sommario di 10 parole
- LUOGO DOVE SUCCESSERO I FATTI - Corpo della notizia. Gerarchia del contenuto: guidati dalla struttura della piramide invertita, in modo tale di presentare l'informazione più importante all'inizio.
- Metadati: ('metatitle': 'Titolo SEO friendly di 9 parole', 'metadescription': 'Metadescrizione SEO friendly di 20 parole')

La tua risposta deve essere formatata in json con le seguenti chiavi: 'headline', 'publication_date', 'summary', 'body', 'metadata'.

###FONTE###
COMUNICATO STAMPA
Un’alba magica sul Crocione del San Martino: lo scatto mozzafiato di Mauro Lanfranchi
Lecco, 2025-01-16 – Un paesaggio fiabesco, una luce perfetta e la determinazione di cogliere l’attimo. Sono questi gli elementi che hanno reso unico lo scatto realizzato dal fotografo lecchese Mauro Lanfranchi nell’inverno del 2021 sul Crocione del San Martino.
Dopo giorni di intensa perturbazione, le previsioni indicavano una schiarita, e Lanfranchi ha deciso di cogliere l’occasione per catturare un momento irripetibile. “Era l’inverno del 2021 quando, alle tre di notte, ho iniziato la salita verso il Crocione. Il sentiero era ricoperto da oltre 50 centimetri di neve fresca, un manto candido e intonso che conferiva al paesaggio un’atmosfera magica”, racconta il fotografo.
Per non alterare la purezza della scena, Lanfranchi ha scelto un percorso alternativo, passando dalla Baita del Falco per evitare di lasciare impronte visibili sulla neve attorno al Crocione. “Ogni dettaglio è fondamentale per una fotografia perfetta, e l’integrità del paesaggio era essenziale per rendere giustizia alla sua bellezza naturale”.
Dopo tre ore di ascesa, il fotografo ha finalmente raggiunto la vetta e lo spettacolo che si è presentato ai suoi occhi è stato indimenticabile: “La città di Lecco, il Monte Barro e i laghi briantei erano visibili attraverso un suggestivo strato di nubi basse. Poi, il cielo ha iniziato a tingersi di rosa con l’arrivo dell’‘Ora blu’, regalandomi un momento di pura emozione”.
Questo scatto, frutto di passione, intuizione e fatica, è oggi testimone della bellezza incontaminata delle montagne lecchesi. “Ogni passo è stato ripagato dalla meraviglia di quell’attimo. Ancora una volta, la natura ha saputo regalarmi un’esperienza indimenticabile”, conclude Lanfranchi.
L’immagine, simbolo della magia dell’inverno in montagna, è ora disponibile per la visione e l’acquisto sul sito ufficiale del fotografo.

###ARTICOLO###
        """
},
    {"role": "assistant",
     "content": """
     {
  "headline": "Alba magica dal Crocione del San Martino, immortalata da Mauro Lanfranchi nel 2021",
  "publication_date": "16/01/2025",
  "summary": "Il racconto di uno scatto fotografico che parla di bellezza e fatica. 'Il primo colpo d’occhio fu elettrizzante: un manto di neve intonso di oltre 50 centimetri rendeva l’ambiente circostante un luogo fiabesco'.",
  "body": "Il racconto di uno scatto fotografico che parla di bellezza e fatica. “Il primo colpo d’occhio fu elettrizzante: un manto di neve intonso di oltre 50 centimetri rendeva l’ambiente circostante un luogo fiabesco”.\n\nLECCO – Certe immagini nascono dalla passione, altre dall’intuito, altre ancora dalla caparbietà di inseguire la luce perfetta. Lo scatto mozzafiato del lecchese Mauro Lanfranchi, che immortala l’alba sul Crocione del San Martino, è la sintesi di tutto questo.\n\n“Era l’inverno del 2021 – racconta il fotografo lecchese – quando decisi di partire alle tre di notte. Una perturbazione aveva interessato la zona per giorni, ma le previsioni indicavano che sarebbe passata e che il paesaggio sarebbe stato avvolto da un candido manto di neve. Non potevo perdere quell’occasione”.\n\nLa salita, resa ancora più impegnativa dalle abbondanti nevicate, iniziò nel cuore della notte. “Giunto alla Cappelletta, ho scelto di proseguire passando dalla Baita del Falco per evitare di lasciare impronte visibili sui dossi circostanti il Crocione. Non volevo interferire con la purezza del paesaggio”, spiega Lanfranchi.\n\nTre ore di fatica, il freddo che si fa pungente, ma poi arriva la ricompensa. “Il primo colpo d’occhio fu elettrizzante: un manto di neve intonso di oltre 50 centimetri rendeva l’ambiente circostante un luogo fiabesco. Sullo sfondo, la città di Lecco, il Monte Barro e i laghi briantei si scorgevano attraverso un suggestivo strato di nubi basse”.\n\nLanfranchi descrive con entusiasmo il momento clou della sua esperienza: “L’apoteosi si è concretizzata con l’arrivo della cosiddetta ‘Ora blu’. Quando il sole inizia a sorgere e il cielo si tinge di un’incredibile luce rosata, è un attimo che lascia senza fiato. È stato un momento magico”.\n\nQuello scatto, oggi condiviso da tanti che lo hanno visto e apprezzato, è il frutto di dedizione e amore per la montagna. “Ancora una volta, l’intuito mi ha dato ragione, e la fatica è stata ampiamente ripagata. Ogni passo in salita è valso la meraviglia di quel momento”, conclude Lanfranchi.",
  "metadata": {
  "metatitle": "Alba fiabesca sul San Martino: lo scatto di Lanfranchi",
  "metadescription": "Mauro Lanfranchi cattura un’alba magica sul Crocione del San Martino, immerso in neve intonsa e luce rosata mozzafiato."
  }}"""},
    {
        "role": "user",
        "content": """Il tuo lavoro è scrivere un articolo per la sezione "Montagna" del giornale partendo dalla fonte indicata alla fine di questa istruzione.

###STRUTTURA DELL'OUTPUT###
- Titolo
- Data di pubblicazione del tuo articolo in formato giornalistico. Oggi è 2025-02-13.
- Sommario di 10 parole
- LUOGO DOVE SUCCESSERO I FATTI - Corpo della notizia. Gerarchia del contenuto: guidati dalla struttura della piramide invertita, in modo tale di presentare l'informazione più importante all'inizio.
- Metadati: ('metatitle': 'Titolo SEO friendly di 9 parole', 'metadescription': 'Metadescrizione SEO friendly di 20 parole')

La tua risposta deve essere formatata in json con le seguenti chiavi: 'headline', 'publication_date', 'summary', 'body', 'metadata'.

###FONTE###
COMUNICATO STAMPA
Lecco, 13 febbraio 2025

Il CAI Lecco esprime perplessità sul progetto della strada per i Piani d’Erna

Il Club Alpino Italiano – Sezione di Lecco, a seguito delle recenti dichiarazioni e notizie apparse sulla stampa riguardanti la realizzazione della strada agro-silvo-pastorale Val Boazzo – Piani d’Erna, ha ritenuto opportuno richiedere un incontro con l’amministrazione comunale per un confronto sul progetto.

L’incontro, avvenuto lo scorso 23 gennaio, ha visto la partecipazione del Sindaco di Lecco, Mauro Gattinoni, dell’Assessore Giovanni Cattaneo e di una delegazione del CAI Lecco. Durante il confronto, la nostra Sezione ha espresso una posizione articolata, condividendo alcuni aspetti del progetto ma evidenziando al contempo importanti riserve e preoccupazioni.

Aspetti condivisi
Il CAI Lecco riconosce che la realizzazione della strada potrebbe rispondere a specifiche necessità, tra cui:

Facilitare operazioni di soccorso in caso di condizioni meteorologiche avverse che impediscano l’uso della funivia e dell’elicottero.
Supportare interventi di emergenza, come lo spegnimento di incendi boschivi.
Garantire un accesso ai mezzi e ai materiali per la gestione dell’allevamento e del pascolo, contribuendo a mantenere vivo il paesaggio agro-pastorale della zona.
Consentire trasporti occasionali per la ristrutturazione di immobili esistenti con l’obiettivo di migliorare la ricettività turistica sostenibile dei Piani d’Erna.
Perplessità e criticità
Nonostante le finalità sopra indicate, il CAI Lecco esprime forti riserve sul progetto, in particolare riguardo ai seguenti aspetti:

La possibilità che la strada venga utilizzata per finalità diverse da quelle dichiarate, favorendo un traffico indiscriminato di veicoli privati.
Il rischio di un significativo aumento dell’afflusso di moto, con conseguenti impatti negativi sull’ambiente e sulla tranquillità della zona.
La vulnerabilità del tracciato a condizioni invernali avverse, con la possibile formazione di ghiaccio che renderebbe la strada di difficile percorribilità.
Il timore che, attraverso deroghe successive, l’infrastruttura perda il suo carattere limitato e diventi di fatto un’arteria di accesso più ampia, aprendo la strada ad altri progetti simili in aree attualmente non infrastrutturate.
Conclusioni
Il CAI Lecco accoglie con prudenza l’idea della strada, ribadendo che essa non deve trasformarsi in un’arteria accessibile a tutti, bensì rimanere un’infrastruttura finalizzata a necessità documentate ed emergenze. Riteniamo essenziale preservare il valore naturalistico e paesaggistico dei Piani d’Erna, mantenendo il loro carattere di area priva di traffico veicolare e privilegiando lo sviluppo di modalità di trasporto sostenibili, come il potenziamento del trasporto a fune e l’agevolazione della teleferica per residenti e proprietari.

CAI Lecco – Club Alpino Italiano, Sezione di Lecco

###ARTICOLO###
        """
    },
    {
        "role": "assistant",
        "content": """{"headline": "Le perplessità del Cai Lecco sul progetto della strada per i Piani d’Erna",
"publication_date": "13/02/2025",
"summary": "Una delegazione del Cai ha incontrato nei giorni scorsi il sindaco Gattinoni e l’assessore Cattaneo. “Accettiamo l’idea della strada con delle riserve: una strada non per tutti”",
"body": "LECCO – Riceviamo e pubblichiamo il comunicato stampa a firma della presidente del Cai Lecco Adriana Baruffini in merito ad alcune riflessioni sul progetto della strada agro-silvo-pastorale Val Boazzo – Piani d’Erna.\n\n“Dopo gli annunci comparsi sulla stampa online fra dicembre 2024 e gennaio 2025 riguardanti la nuova strada di collegamento agro-silvo-pastorale fra i Piani d’Erna e la provinciale 63 attraverso la val Boazzo, il CAI Lecco ha chiesto al Sindaco della città un incontro di chiarimento sui contenuti del progetto. A monte i rapporti fra CAI Lecco e Comune sul tema dei sentieri e, nello specifico, la partecipazione di entrambi al progetto interreg “Beyond snow” (gestito da Legambiente e CIPRA) nel quale i Piani d’Erna assurgono a modello per uno sviluppo sostenibile, dal punto di vista ambientale ed economico, di luoghi in passato interessati dallo sci su pista.\n\nL’incontro si è svolto il 23 gennaio, alla presenza del sindaco, dell’assessore Giovanni Cattaneo e di una delegazione del CAI Lecco. Di seguito le posizioni sostenute dalla nostra sezione.\n\nCondividiamo la sistemazione del tracciato con le seguenti finalità:\n\noperazioni di soccorso in condizioni che non consentono l’utilizzo della funivia e dell’elicottero (situazioni meteorologiche avverse, in particolare vento forte);\nemergenza “incendi”. La strada non può essere oggettivamente considerata una pista tagliafuoco ma potrebbe favorire lo spegnimento di incendi anche in località limitrofe;\nsituazioni di emergenza in momenti di non funzionamento della funivia per guasti o revisioni;\naccesso di mezzi e materiali per sostenere le pratiche di pascolo, allevamento e trasformazione dei prodotti caseari, allo scopo di facilitare il ritorno di attività agricole e pastorali e contenere l’avanzata del bosco;\naccesso di mezzi e materiali per qualche ristrutturazione di immobili già esistenti allo scopo di aumentare la ricettività dei Piani d’Erna nell’ottica di un turismo rispettoso della natura e dell’ambiente, rivolto a famiglie ma anche a scuole, comunità e gruppi, distribuito su tutto l’anno. Potrebbe così essere superata la frequentazione di massa dei turisti della domenica che nei soli mesi estivi prendono d’assalto le uniche due strutture ricettive attualmente esistenti.\n\nNon condividiamo:\n\nche la strada e quindi l’accessibilità carrabile sia considerata un diritto di chi ha proprietà quali immobili o terreni in quota. L’idea del quartiere residenziale progettato nel 1962, abitabile dai lecchesi tutto l’anno e accessibile unicamente tramite funivia (per il quale la società SPER aveva a suo tempo acquisito e lottizzato terreni), non si è infatti realizzata, e i Piani d’Erna sono diventati quasi subito un luogo di seconde case. Alcuni articoli online sembrano suggerire che la strada toglierebbe da un lungo isolamento i 15 residenti, ma occorre chiarire che gran parte sono “residenti sulla carta”, quelli reali sono meno della metà e di questi solo 2 abitano costantemente la località.\nDubbi e timori\n\nIl tracciato della strada è esposto totalmente a nord, e prevedibilmente nel periodo invernale la strada stessa potrebbe di fatto non essere percorribile a causa del ghiaccio;\nTemiamo un aumento esponenziale dell’afflusso di moto, difficilmente controllabile per ovvie ragioni;\nCi preoccupa il noto meccanismo delle deroghe che potrebbero finire per rendere percorribile da molti utenti una strada che auspichiamo nasca come aperta solo a pochi e per documentate necessità ed emergenze;\nNon vorremmo che la nuova strada servisse da grimaldello per aprire analoghi percorsi o similari collegamenti ciclabili (nati anche dall’allargamento di sentieri esistenti) in altre zone non “infrastrutturate” del nostro territorio (Forcella di Olino, Passo del Giuff, Passo del Fo… l’elenco potrebbe essere molto lungo).\nConclusioni\n\nAccettiamo l’idea della strada con tutte le riserve evidenziate, in sintesi una strada non per tutti;\nRicordiamo che Erna è soprattutto un pascolo da preservare contro l’avanzata del bosco. Il suo fascino sta anche nell’assenza di auto, nel carattere di sobrietà unita a una certa “scomodità” ormai difficile da trovare nelle località di montagna;\nSosteniamo nel contempo il potenziamento con tutte le modalità possibili del trasporto a fune prevedendo agevolazioni ad hoc per residenti e proprietari sia per la funivia che per il trasporto merci tramite la teleferica.",
"metadata": {"metatitle": "", "metadescription": ""}}
        """
    },
    {
        "role": "user",
        "content": """Il tuo lavoro è scrivere un articolo per la sezione "{section}" del giornale partendo dalla fonte indicata alla fine di questa istruzione.

###STRUTTURA DELL'OUTPUT###
- Titolo
- Data di pubblicazione del tuo articolo in formato giornalistico. Oggi è {today}.
- Sommario di 10 parole
- LUOGO DOVE SUCCESSERO I FATTI - Corpo della notizia. Gerarchia del contenuto: guidati dalla struttura della piramide invertita, in modo tale di presentare l'informazione più importante all'inizio.
- Metadati: ('metatitle': 'Titolo SEO friendly di 9 parole', 'metadescription': 'Metadescrizione SEO friendly di 20 parole')

La tua risposta deve essere formatata in json con le seguenti chiavi: 'headline', 'publication_date', 'summary', 'body', 'metadata'.

###FONTE###
{source}

###ARTICOLO###
"""
    }]