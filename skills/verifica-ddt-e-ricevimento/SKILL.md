---
name: verifica-ddt-e-ricevimento
description: "Verifica rigorosa dei Documenti di Trasporto (DDT) ricevuti in PDF o fotografia contro l'ordine di acquisto. Legge tolleranze e regole di contestazione dalla Conoscenza viva del Brain, estrae righe, codici, unità e quantità, esegue lo script deterministico verifica_ddt_ordine.py per individuare ammanchi, eccedenze, errori di unità o articoli non richiesti, e prepara la contestazione al fornitore e la segnalazione ad Amministrazione. Da usare a ogni arrivo merce o caricamento DDT."
license: Proprietary
metadata:
  hermes:
    tags: [Operazioni, DDT, Ricevimento, Magazzino, Controllo-ordini]
    related_skills: [ordini-fornitori-e-consegne, scorte-e-riordini, onboarding-operazioni]
---

# Verifica DDT e ricevimento merce

Controllare un DDT a occhio lascia passare errori di quantità e codici simili; il confronto va sempre fatto riga per riga con lo script deterministico.

## 1. Estrazione dati dal DDT e dall'ordine

Leggi dalla pagina `policy` nella **Conoscenza viva** (`company_brain_knowledge` via `tool_call`) le tolleranze numeriche ammesse e i termini di contestazione aziendali. Quando ricevi un DDT (PDF, scansione o fotografia da magazzino):

1. Estrai intestazione: fornitore, numero e data DDT, riferimento ordine di acquisto, numero colli, peso, annotazioni di riserva sul trasporto (collo danneggiato, bagnato, sigillo rotto).
2. Estrai ogni riga: `codice`, `descrizione`, `unita`, `quantita`, eventuale `lotto` o `scadenza`.
3. Se una cifra o un codice nella foto è sfocato o ambiguo, **non indovinare**: segnalalo subito come `illeggibile` e chiedi una foto più nitida o conferma al magazzino.
4. Recupera l'ordine di acquisto corrispondente dal gestionale, dalla posta, dai documenti nel Brain (`company_documents_search` via `tool_call`) o da `operazioni/ordini-aperti.md` (tenendo conto di eventuali consegne parziali già ricevute in precedenza).

Se l'azienda riceve spesso esportazioni ordini o DDT in un formato fisso dal proprio ERP o da un fornitore chiave, proponi di salvare la mappatura colonne come **Skill aziendale** condivisa (`save_company_skill` via `tool_call`).

## 2. Confronto deterministico con `scripts/verifica_ddt_ordine.py`

Salva le righe dell'ordine e del DDT in due file CSV o JSON temporanei (campi richiesti: `codice`, `quantita`; opzionali: `descrizione`, `unita`) ed esegui lo script della skill (passando `--tolleranza` solo se previsto nella policy aziendale nel Brain):

```bash
python3 skills/verifica-ddt-e-ricevimento/scripts/verifica_ddt_ordine.py \
  --ordine ordine.csv \
  --ddt ddt.csv
```

Lo script aggrega eventuali righe ripetute per lo stesso codice, normalizza codici e unità e restituisce in modo deterministico:

- **Conformi**: codici e quantità identici (entro l'eventuale tolleranza).
- **Mancanti (ammanco o consegna parziale)**: consegnato inferiore all'ordinato o codice assente nel DDT.
- **Eccedenze**: consegnato superiore all'ordinato.
- **Non richiesti**: codici presenti nel DDT ma non nell'ordine.
- **Conflitti di unità di misura**: stesso codice ma unità diversa (es. `pz` vs `cf`), da verificare manualmente.

Puoi aggiungere `--json` per ottenere l'esito strutturato da archiviare.

## 3. Esito e azioni conseguenti

- **Tutto conforme e nessun danno ai colli**: aggiorna lo stato dell'ordine (chiuso o parziale), archivia il riferimento del DDT e conferma il ricevimento.
- **Qualsiasi anomalia (ammanco, eccedenza, articolo non richiesto, collo danneggiato)**:
  1. Riporta subito la tabella delle differenze emerse dallo script.
  2. Ricorda al magazzino di apporre riserva specifica e fotografare eventuali danni.
  3. Prepara la bozza di contestazione al fornitore (numero ordine, numero DDT, righe difformi, richiesta di reintegro o ritiro) da approvare prima dell'invio.
  4. Prepara una nota sintetica per Amministrazione indicando di tenere in verifica la futura fattura del fornitore su quel DDT finché la difformità non è chiusa.
  5. Se lo stesso fornitore ripete errori di codice, unità di misura o quantità, annota l'episodio datato in `operazioni/miglioramenti-osservati.md` senza fare prediche.
