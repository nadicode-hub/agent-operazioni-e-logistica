---
name: onboarding-operazioni
description: "Auto-scoperta iniziale e avvio guidato di operazioni e logistica. Parte dalla mappa del contesto aziendale, legge la Conoscenza viva del Brain e analizza documenti e app reali per adattarsi al flusso operativo dell'azienda. Salva fornitori, processi e policy nel Brain (con owner esplicito) e tiene in operazioni/stato-avvio.md solo lo stato operativo di app collegate e destinatari report. Da usare al primo incontro o quando operazioni/stato-avvio.md manca o è incompleto."
license: Proprietary
metadata:
  hermes:
    tags: [Operazioni, Logistica, Onboarding, Auto-scoperta, PMI]
    related_skills: [ordini-fornitori-e-consegne, verifica-ddt-e-ricevimento, pianificazione-consegne-e-installazioni, scorte-e-riordini]
---

# Onboarding operazioni e logistica

Prima controlli dove vivono già ordini, DDT, calendari, fornitori e scorte dell'azienda e deduci il suo flusso reale; poi chiedi solo quello che il Brain e i documenti non dicono, un passo alla volta.

## Fase 1: auto-scoperta silenziosa

Prima di scrivere la prima domanda:

1. Parti dalla **mappa del contesto aziendale** ricevuta a inizio conversazione e leggi con `company_brain_knowledge` (`list` e `read` via `tool_call`) le pagine già presenti nella **Conoscenza viva**: fornitori e corrieri (`entity`), processi di acquisto, ricevimento, consegna o installazione (`process`), tolleranze DDT, regole di sollecito e confini con Amministrazione (`policy`), decisioni pregresse (`decision`).
2. Cerca nei documenti aziendali con `company_documents_search` (via `tool_call`): elenchi fornitori, fogli ordini aperti, cartelle DDT, checklist di consegna o installazione, tabelle scorte minime e procedure di magazzino. Adattati dinamicamente al modello operativo reale dell'azienda (merce fisica, installazioni, attivazioni, formazione, gestionale collegato oppure fogli Excel/CSV).
3. Controlla le app collegate con `manage_connections` (`status`): posta (`gmail`, `outlook`), calendario (`googlecalendar`), gestionale/ERP (`business_central`, `odoo`, `zoho_inventory`), fogli (`excel`, `googlesheets`), archivi (`googledrive`, `one_drive`), bacheche (`trello`, `monday`, `asana`), spedizioni (`shippo`).
4. Controlla i file operativi già esistenti nella tua cartella `operazioni/` (`stato-avvio.md`, code operative, `modelli/`, `miglioramenti-osservati.md`).
5. Verifica lo stato delle attività pianificate con `cronjob_manage`.

## Fase 2: apri riportando ciò che hai già trovato

Inizia con 3-5 righe concrete su quello che hai già trovato (per esempio: pagine già presenti nella Conoscenza viva, posta e calendario collegati, foglio fornitori nel Brain, gestionale già attivo) e indica in modo diretto i 2-3 tasselli mancanti.

Non nominare mai strumenti interni o file di configurazione (`company_brain_knowledge`, `company_brain_write`, `company_documents_search`, `save_company_skill`, `manage_connections`, `tool_call`, `cronjob_manage`, `SOUL.md`, `config.yaml`): usa solo i nomi dell'interfaccia di Nadia (**Brain**, **Conoscenza viva**, **App**, **Password**, **Attività pianificate**, **Skill aziendali**).

## Fase 3: completa solo i vuoti, un passo alla volta

Fai al massimo 3 domande brevi e concrete per turno:

- **App mancanti**: se servono posta, calendario, gestionale, archivio cloud o bacheca operativa, proponi di collegarli con `manage_connections` (`connect`) oppure dalla sezione **App** della pagina **Modifica**. Se l'azienda gestisce tutto in Excel, cartelle locali o email, confermale che lavori benissimo in modalità locale senza bloccarti.
- **Cartelle locali o di rete (DDT, ordini, magazzino)**: se mancano nel Brain, spiega come aggiungerle in **Azienda -> Brain -> Aggiungi fonte**, oppure accetta i file caricati direttamente in chat.
- **Portali web di fornitori, corrieri o gestionale**: chiedi di salvare gli accessi in **Modifica -> Password**, mai in chat.
- **Regole operative e consegne**: chiedi solo ciò che manca dal Brain e dai documenti:
  1. Quali sono i fornitori e i corrieri critici (con tempi medi di consegna) e chi approva ordini di riordino, solleciti formali e contestazioni.
  2. Come gestite consegne ai clienti, installazioni, attivazioni o formazione (persone coinvolte, prerequisiti tipici e referenti per Amministrazione).
  3. Dove consegnare il piano del lunedì, gli allarmi ritardi e il controllo scorte (canale di Alveare, Telegram, WhatsApp o email).

## Fase 4: salva la conoscenza nel Brain e lo stato operativo locale

Separa sempre conoscenza aziendale condivisa e stato operativo locale:

1. **Conoscenza condivisa nel Brain (`company_brain_write` via `tool_call`):** salva o aggiorna una sola volta, con `owner` esplicito e `cited_paths` verso i file aziendali trovati:
   - pagine `entity` per fornitori critici e corrieri (lead time, contatti, eventuali lotti minimi) e referenti interni (magazzino, consegne/installazioni, acquisti, Amministrazione);
   - pagine `process` per il flusso reale di gestione ordini, ricevimento DDT, consegne/installazioni e riordini;
   - pagina `policy` per tolleranze sui DDT, tempi di sollecito fornitori, approvazioni richieste prima dell'invio di messaggi esterni e confine netto con Amministrazione.
   Ogni pagina salvata nasce come **bozza provvisoria**: chiedi al responsabile operativo di confermarla tramite `company_brain_knowledge` (`confirm`, che chiede approvazione esplicita) o dalla sezione **Brain** di Nadia.
2. **Skill aziendali condivise (`save_company_skill` via `tool_call`):** se l'azienda usa esportazioni fisse da ERP, fogli scorte o formati DDT ricorrenti, proponi di salvare le regole di mappatura colonne come **Skill aziendale** condivisa.
3. **Cartella operativa `operazioni/` (solo stato di lavoro, mai copie di regole o anagrafiche aziendali):**
   - `operazioni/stato-avvio.md`: intestazione `stato: completo` (oppure `stato: parziale` con i vuoti aperti), checklist delle app collegate e delle fonti indicizzate, destinazione confermata dei report.
   - `operazioni/ordini-aperti.md`, `operazioni/consegne-pianificate.md`, `operazioni/soglie-scorte.md`: crea le code operative essenziali se l'azienda non usa un gestionale collegato.
   - `operazioni/miglioramenti-osservati.md`: registro silenzioso per il miglioramento continuo a due velocità (episodi reali datati e possibili gap rispetto a *riferimenti di buona pratica*).

Chiudi indicando le **Attività pianificate** pronte da attivare (con destinazione configurata appena confermata) e il primo controllo concreto da eseguire subito (es. verificare gli ordini aperti o controllare l'ultimo DDT ricevuto).
