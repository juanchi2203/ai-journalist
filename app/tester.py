import asyncio
from app.news_writer import generate_article

async def event_loop():
    topic = """
Ministero dell’istruzione e del merito Ufficio Scolastico Regionale per la Lombardia
Ufficio VII – Ambito territoriale di Lecco e attività esercitate a livello regionale
in merito al personale della scuola Area Autonomia
Piazza Stazione, 4 – 23900 Lecco

Avvio dell’anno scolastico 2025/2026: concluse le procedure di assunzione di nuovo personale della scuola gestite dall’Ufficio Scolastico Territoriale di Lecco
Con la chiusura delle procedure di reclutamento, la provincia di Lecco si presenta pronta ad affrontare domani l’avvio del nuovo anno scolastico.
Di seguito il quadro complessivo delle assunzioni effettuate.
Il totale delle assunzioni a tempo indeterminato di personale docente a Lecco è di 123
unità.
I posti di sostegno residuati dalle ordinarie immissioni in ruolo sono stati assegnati,
con contratto a tempo determinato finalizzato al ruolo, ai docenti iscritti nella prima fascia delle graduatorie provinciali per le supplenze. In particolare sono state 15 le assunzioni da graduatorie di merito finalizzate al ruolo: 4 riferite alla scuola primaria, 3 alla scuola secondaria di I grado e 8 alla scuola secondaria di II grado.
Gli ulteriori posti, in totale 5 alla scuola dell’infanzia, residuati all’esito della procedura appena citata, sono stati assegnati mediante la cosiddetta “call veloce”, finalizzata all’assunzione in regione diversa da quella di pertinenza delle graduatorie in cui i partecipanti risultano inclusi.
In questo anno scolastico ha avuto applicazione il D.M. 32/2025 tramite cui è stato possibile confermare 169 docenti su posto di sostegno: 2 docenti alla scuola dell’infanzia, 66 alla scuola primaria, 49 alla scuola secondaria di I grado e 52 alla scuola secondaria di II grado
Il totale delle nomine a tempo determinato da graduatorie provinciali per le supplenze è pari a 779 (di cui 169 derivanti da conferma di posti di sostegno e 610 da Graduatorie Provinciali per le Supplenze - GPS)
Le assunzioni di personale docente da GPS su posto di sostegno sono state 257: 35 riferite alla Scuola dell’Infanzia, 59 alla Scuola Primaria, 110 alla Secondaria di I grado e 53 alla Secondaria di II grado.
Per quanto riguarda il personale amministrativo e ausiliario, sono 65 le assunzioni a tempo indeterminato (5 assistenti tecnici, 15 assistenti amministrativi e 45 collaboratori scolastici) e 185 quelle a tempo determinato (13 assistenti tecnici, 36 assistenti amministrativi e 136 collaboratori scolastici).
Le operazioni si sono svolte a ritmo serrato e si sono concluse positivamente. Il personale dell’Ufficio ha garantito, anche durante il periodo estivo, il massimo impegno per consentire il regolare avvio dell’anno scolastico.
Il dirigente dell’Ufficio VII, prof. Adamo Castelnuovo, ha espresso “soddisfazione per l’efficienza e la sollecitudine manifestata da tutto il personale dell’Ufficio Scolastico di Lecco, che ha assicurato la puntualità delle operazioni di reclutamento e fornito sostegno alle numerose richieste di assistenza provenienti dal personale docente, amministrativo e ausiliario”.
 
Il Dirigente Castelnuovo, in occasione del completamento delle procedure, ha voluto ringraziare tutto il personale dell’Ufficio e le organizzazioni sindacali di categoria per il contributo concreto al buon esito delle attività.
Con l’occasione, il Provveditore estende un cordiale saluto alla comunità scolastica, alle Istituzioni, agli studenti e alle famiglie, augurando da oggi un sereno e proficuo inizio dell’anno scolastico.
Lecco, 2 settembre 2025
    """

    article = await generate_article(article_type='intervista', article_source=topic)
    print(article)
    return article

if __name__ == "__main__":
    asyncio.run(event_loop())