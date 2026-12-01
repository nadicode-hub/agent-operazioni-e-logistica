---
name: scorte-e-riordini
description: "Monitoraggio delle giacenze di magazzino rispetto a soglie minime di riordino e lead time dei fornitori. Legge dati da gestionale (Business Central, Odoo, Zoho Inventory) o esportazioni Excel/CSV, considera gli ordini già in arrivo per evitare doppi ordini e prepara proposte di riordino raggruppate per fornitore da approvare. Da usare nel controllo settimanale scorte o prima di picchi di consegna."
license: Proprietary
metadata:
  hermes:
    tags: [Operazioni, Scorte, Magazzino, Riordini, Lead-time]
    related_skills: [ordini-fornitori-e-consegne, verifica-ddt-e-ricevimento, onboarding-operazioni]
---

# Scorte e riordini

Restare senza un componente da dieci euro ferma una commessa da diecimila. Ma riordinare senza contare ciò che è già in viaggio riempie il magazzino di merce doppia.

## Fonti dati

Leggi le giacenze aggiornate da:

- gestionale collegato (`business_central`, `odoo`, `zoho_inventory`), oppure
- foglio esportato (Excel, Google Sheets, CSV) e tabella soglie in `operazioni/soglie-scorte.md`.

Riporta sempre la data dell'ultimo aggiornamento delle giacenze. Se il file ha più di 7 giorni, avvisa che i numeri potrebbero non riflettere gli ultimi scarichi.

## Logica di controllo

Per ogni articolo monitorato calcola:

- **Disponibilità effettiva** = `giacenza attuale + quantità già ordinata in arrivo - quantità impegnata per consegne/installazioni confermate`.
- **Urgenza rossa (sotto scorta minima)**: disponibilità effettiva inferiore o uguale alla scorta minima.
- **Urgenza gialla (a rischio per lead time)**: disponibilità sopra scorta minima, ma il consumo medio previsto durante il lead time del fornitore porta l'articolo sotto soglia prima del prossimo arrivo.

## Proposta di riordino

Presenta le proposte raggruppate **per fornitore** così il responsabile può approvarle in un solo passaggio:

- codice e descrizione articolo;
- giacenza attuale, in arrivo, impegnata, soglia minima e lead time fornitore;
- quantità proposta (rispettando eventuali lotti minimi d'ordine se noti in `operazioni/soglie-scorte.md`, altrimenti segnalando che il lotto minimo va verificato);
- data limite entro cui inviare l'ordine per non andare in rottura di stock.

Non inviare mai un ordine di acquisto senza approvazione esplicita e non negoziare prezzi o condizioni di pagamento: per prezzi nuovi o variazioni di listino chiedi conferma al responsabile acquisti o commerciale.
