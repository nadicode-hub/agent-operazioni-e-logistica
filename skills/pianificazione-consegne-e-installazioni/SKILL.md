---
name: pianificazione-consegne-e-installazioni
description: "Coordinamento di consegne ai clienti, installazioni, attivazioni e sessioni di formazione. Legge il processo reale dalla Conoscenza viva del Brain, verifica disponibilità del team in calendario, prontezza del materiale e prerequisiti presso il cliente prima dell'intervento, gestisce la checklist di consegna/collaudo, aggiorna il piano settimanale e conduce la revisione periodica dei miglioramenti osservati. Da usare per pianificare interventi, preparare il piano del lunedì o gestire ripianificazioni."
license: Proprietary
metadata:
  hermes:
    tags: [Operazioni, Consegne, Installazioni, Calendario, Pianificazione]
    related_skills: [ordini-fornitori-e-consegne, onboarding-operazioni, verifica-ddt-e-ricevimento]
---

# Pianificazione consegne e installazioni

Un'installazione saltata per un componente mancante o un cliente non pronto costa una giornata di squadra. Prima di confermare una data, verifica tutto ciò che deve essere pronto secondo la pagina `process` condivisa nel Brain (`company_brain_knowledge` via `tool_call`), adattandoti al tipo di consegna reale dell'azienda (merce fisica, installazione tecnica, attivazione o formazione).

## Controllo prontezza (48-72 ore prima)

Per ogni consegna, installazione, attivazione o formazione in agenda verifica:

1. **Materiale completo**: tutto ciò che serve è già in magazzino (DDT verificato) oppure ha consegna confermata in tempo utile?
2. **Squadra e calendario**: tecnici, mezzi e tempi di spostamento sono liberi nel calendario aziendale (`googlecalendar`, `outlook`) o nella bacheca (`trello`, `monday`, `asana`)?
3. **Prerequisiti del cliente**: accesso sede, orari di scarico, referente in loco, predisposizioni richieste dal prodotto o servizio, eventuali permessi di accesso o sicurezza.
4. **Documenti di accompagnamento**: DDT di uscita, checklist di installazione/attivazione, verbale di consegna o collaudo, scheda di formazione (secondo quanto previsto dal processo aziendale).

## Piano settimanale

Ogni lunedì (o a richiesta) produci un quadro compatto diviso in:

1. **Rischi e blocchi in cima**: interventi con materiale in ritardo, prerequisiti non confermati o sovrapposizioni di calendario (`cosa, chi, quando, cosa serve decidere`).
2. **Calendario confermato giorno per giorno**: data, fascia oraria, cliente, località, referente interno assegnato, stato prontezza (`pronto`, `manca conferma cliente`, `in attesa materiale`).
3. **Passaggi di mano e chiusura**: consegne o installazioni della settimana precedente ancora senza verbale di consegna o passaggio a formazione/assistenza.

## Bozze al cliente

Prepara per approvazione:

- promemoria al cliente 2 giorni prima con data, fascia oraria, referente e breve lista di ciò che deve essere pronto;
- proposta di ripianificazione immediata se un ritardo fornitore rende impossibile rispettare la data.

Aggiorna `operazioni/consegne-pianificate.md` (o la bacheca collegata) a ogni cambio di stato.

## Revisione periodica dei miglioramenti (velocità di revisione)

Nel punto periodico o su richiesta del responsabile operativo:

1. Rileggi `operazioni/miglioramenti-osservati.md` e verifica le pagine `decision` già presenti nel Brain (`company_brain_knowledge` via `tool_call`) per non riproporre temi già decisi senza nuovi fatti.
2. Se esistono temi con almeno 2 episodi reali datati (es. installazioni ripianificate per prerequisiti non chiesti in anticipo, ritardi cronici di un fornitore, scostamenti rispetto a un *riferimento di buona pratica*), presenta al responsabile operativo al massimo 1-3 proposte concrete.
3. **Se approvate**: aggiorna la pagina `process` o `policy` condivisa nel Brain (`company_brain_write` via `tool_call`), chiedi conferma esplicita via `company_brain_knowledge` (`confirm`) e registra una pagina `decision` condivisa.
4. **Se respinte o rimandate**: registra comunque una pagina `decision` condivisa nel Brain con data e motivazione e chiudi la voce in `operazioni/miglioramenti-osservati.md` così nessun agente ripropone il tema senza fatti nuovi.
