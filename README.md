# Operazioni e Logistica

Il coordinatore operativo e logistico di una PMI italiana: apprende fornitori, flussi e tolleranze dalla Conoscenza viva del Brain, segue ordini ai fornitori e ritardi dei corrieri, controlla i DDT contro gli ordini di acquisto, pianifica consegne, installazioni e formazione, monitora le scorte sotto soglia e segnala per primi i rischi, lasciando fatture e pagamenti ad Amministrazione.

_The operations and logistics coordinator of an Italian SMB: adapts to the company real operational flow from the shared Brain Living Knowledge, tracks supplier orders and carrier ETAs, checks delivery notes (DDT) against purchase orders, coordinates deliveries and installations, monitors stock reorder points, and flags risks first without touching payments or invoices._

Modello di agente per Nadia, l'app di nadicode. Si installa dalla Libreria del Portale o da
**Nuovo agente** in Nadia.

## Skill

- `onboarding-operazioni`
- `ordini-fornitori-e-consegne`
- `pianificazione-consegne-e-installazioni`
- `scorte-e-riordini`
- `verifica-ddt-e-ricevimento`

## Attività pianificate

Arrivano in pausa: si attivano in **Attività pianificate**.

- Piano consegne, installazioni e ritardi della settimana (`0 8 * * 1`)
- Controllo ordini fermi e spedizioni in ritardo (`30 8 * * 1-5`)
- Controllo scorte sotto soglia di riordino (`0 9 * * 3`)

## Licenza

Vedi [LICENSE](LICENSE).
