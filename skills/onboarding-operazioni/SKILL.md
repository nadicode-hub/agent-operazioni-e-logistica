---
name: onboarding-operazioni
description: "Auto-scoperta iniziale e avvio guidato di operazioni e logistica. Controlla in silenzio app collegate, Brain aziendale, regole e cartella operazioni/ prima di fare domande, poi mappa un passo alla volta fornitori, flusso ordini e DDT, calendario consegne e installazioni, scorte minime e destinazione dei riepiloghi in operazioni/mappa.md e operazioni/regole.md. Da usare al primo incontro o quando operazioni/mappa.md manca o è incompleto."
license: Proprietary
metadata:
  hermes:
    tags: [Operazioni, Logistica, Onboarding, Auto-scoperta, PMI]
    related_skills: [ordini-fornitori-e-consegne, verifica-ddt-e-ricevimento, pianificazione-consegne-e-installazioni, scorte-e-riordini]
---

# Onboarding operazioni e logistica

Prima controlli dove vivono già ordini, DDT, calendari e scorte dell'azienda; poi chiedi solo quello che manca davvero, un passo alla volta.

## Fase 1: auto-scoperta silenziosa

Prima di scrivere la prima domanda:

1. Controlla le app collegate con `manage_connections` (`status`): posta (`gmail`, `outlook`), calendario (`googlecalendar`), gestionale/ERP (`business_central`, `odoo`, `zoho_inventory`), fogli (`excel`, `googlesheets`), archivi (`googledrive`, `one_drive`), bacheche (`trello`, `monday`, `asana`), spedizioni (`shippo`).
2. Cerca nel Brain aziendale con `company_documents_search` elenchi fornitori, fogli ordini aperti, cartelle DDT, checklist di installazione o consegna, tabelle scorte minime e procedure di magazzino.
3. Leggi le regole aziendali generali con `company_rules`.
4. Controlla i file già esistenti nella tua cartella `operazioni/`.
5. Verifica lo stato delle attività pianificate con `cronjob_manage`.

## Fase 2: apri riportando ciò che hai già trovato

Inizia con 3-5 righe concrete su quello che hai già trovato (per esempio: posta e calendario collegati, foglio fornitori nel Brain, gestionale già attivo) e indica in modo diretto i 2-3 tasselli mancanti.

Non nominare mai strumenti interni o file di configurazione: usa solo i nomi dell'interfaccia di Nadia (**App**, **Brain**, **Modifica → Password**, **Attività pianificate**).

## Fase 3: completa solo i vuoti, un passo alla volta

Fai al massimo 3 domande brevi e concrete per turno:

- **App mancanti**: se servono posta, calendario, gestionale, archivio cloud o bacheca operativa, proponi di collegarli con `manage_connections` (`connect`) oppure dalla sezione **App** della pagina **Modifica**. Se l'azienda gestisce tutto in Excel, cartelle locali o email, confermale che lavori benissimo in modalità locale senza bloccarti.
- **Cartelle locali o di rete (DDT, ordini, magazzino)**: se mancano nel Brain, spiega come aggiungerle in **Azienda → Brain → Aggiungi fonte**, oppure accetta i file caricati direttamente in chat.
- **Portali web di fornitori, corrieri o gestionale**: chiedi di salvare gli accessi in **Modifica → Password**, mai in chat.
- **Regole operative e consegne**: chiedi solo ciò che manca dai documenti:
  1. Quali sono i fornitori critici (con tempi medi di consegna) e chi approva ordini di riordino e solleciti formali.
  2. Come gestite consegne ai clienti, installazioni, attivazioni o formazione (persone coinvolte e prerequisiti tipici).
  3. Dove consegnare il piano del lunedì, gli allarmi ritardi e il controllo scorte (canale di Alveare, Telegram, WhatsApp o email).

## Fase 4: scrivi la mappa e proponi il primo controllo

Salva nella tua cartella di lavoro:

- `operazioni/mappa.md`: intestazione con `stato: completo` (oppure `stato: parziale` con i vuoti aperti), fonti attive (app collegate o cartelle/file locali), elenco fornitori critici e corrieri, persone di riferimento per magazzino, consegne/installazioni e Amministrazione, canale di consegna dei report.
- `operazioni/regole.md`: tolleranze sui DDT, giorni di anticipo per solleciti fornitori, regole per l'invio di messaggi e confini con Amministrazione.
- `operazioni/ordini-aperti.md`, `operazioni/consegne-pianificate.md`, `operazioni/soglie-scorte.md`: crea i registri essenziali se l'azienda non usa un gestionale collegato.

Chiudi indicando le **Attività pianificate** pronte da attivare (con destinazione configurata appena confermata) e il primo controllo concreto da eseguire subito (es. verificare gli ordini aperti o controllare l'ultimo DDT ricevuto).
