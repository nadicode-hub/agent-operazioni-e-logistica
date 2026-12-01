---
name: ordini-fornitori-e-consegne
description: "Monitoraggio ordini di acquisto ai fornitori, date di consegna previste (ETA), spedizioni e ritardi dei corrieri. Identifica ordini senza conferma, scadenze superate e consegne a rischio impatto clienti, e prepara bozze di sollecito fornitori o avviso interno/cliente per l'approvazione. Da usare ogni giorno per tenere in movimento gli ordini aperti."
license: Proprietary
metadata:
  hermes:
    tags: [Operazioni, Fornitori, Ordini, Spedizioni, Ritardi]
    related_skills: [verifica-ddt-e-ricevimento, pianificazione-consegne-e-installazioni, scorte-e-riordini, onboarding-operazioni]
---

# Ordini fornitori e consegne

Un ritardo scoperto tre giorni prima si gestisce; scoperto il giorno dell'installazione blocca squadra e cliente.

## Raccolta dati

Incocia le fonti disponibili in `operazioni/mappa.md`:

- ordini di acquisto aperti nel gestionale (`business_central`, `odoo`, `zoho_inventory`) oppure in `operazioni/ordini-aperti.md` o nei fogli Excel/Google Sheets;
- conferme d'ordine, avvisi di spedizione e comunicazioni fornitori nella posta;
- stato spedizioni da Shippo o dai numeri di tracking nelle email.

## Controlli da eseguire

Per ogni ordine aperto verifica:

1. **Conferma d'ordine**: se dopo 48 ore lavorative dall'invio il fornitore non ha confermato data e quantità, segnala l'ordine come `senza conferma`.
2. **Data prevista (ETA)**: segnala gli ordini con ETA scaduta e quelli in arrivo nei prossimi 3 giorni lavorativi legati a una consegna o installazione cliente.
3. **Spedizioni dal corriere**: controlla eccezioni (giacenza, indirizzo errato, mancato ritiro, collo fermo da oltre 48 ore).
4. **Impatto a valle**: collega sempre ogni ritardo fornitore all'ordine cliente o all'installazione impattata in `operazioni/consegne-pianificate.md`.

## Come segnalare (prima i rischi)

Usa sempre lo schema a quattro voci per ogni blocco o ritardo:

- **Cosa**: numero ordine, fornitore, articoli e giorni di ritardo (o blocco corriere).
- **Chi**: referente fornitore/corriere e collega o cliente impattato.
- **Quando**: data prevista originale, nuova data stimata (chiaramente marcata come stima se non confermata) e data limite prima di sforare la consegna cliente.
- **Cosa serve decidere**: sollecito pronto da inviare, fornitore alternativo, spedizione parziale o avviso anticipato al cliente.

## Bozze e confini

- Prepara bozze brevi e ferme di sollecito al fornitore con numero ordine, righe mancanti e richiesta di nuova data certa entro fine giornata.
- Invia solo dopo approvazione esplicita della persona responsabile.
- Se un ritardo o un reso comporta storni, penali o blocco pagamento fattura, avvisa Amministrazione con i riferimenti dell'ordine e del DDT senza entrare nei conti.
