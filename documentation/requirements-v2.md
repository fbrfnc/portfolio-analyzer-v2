**✅ Ecco la descrizione chiara e organizzata dei requisiti che mi hai dato finora per Portfolio Analyzer v2.**

### Requisiti Principali – Portfolio Analyzer v2

#### 1. Supporto Multi-Portfolio
- L’applicazione deve gestire **più portafogli distinti** (es. “Principale”, “Pensione”, “Speculativo”, “Test”, ecc.).
- Ogni portafoglio è un contesto separato con le proprie posizioni.
- Deve esistere un **selettore di portafoglio attivo** (in sidebar o in alto) visibile in tutte le sezioni dell’app.
- Tutte le operazioni (visualizzazione, aggiunta, modifica, eliminazione, calcoli metriche e grafici) devono riferirsi solo al portafoglio attualmente selezionato.
- Il sistema deve creare automaticamente un portafoglio di default chiamato **“Principale”** al primo avvio se non ne esistono altri.

#### 2. Baseline di Rendimento per Portafoglio
- Ogni portafoglio deve poter definire una **data di baseline** (data di riferimento y).
- Questa data rappresenta il punto di partenza da cui calcolare i **delta di rendimento** (“come stanno andando le cose da quella data in poi”).
- La baseline è **successiva** alla data di acquisto reale delle posizioni (x).
- Per ogni posizione/valore del portafoglio devono essere calcolati **due tipi di rendimento**:
  - **Rendimento Storico Completo** (dall’acquisto effettivo x): basato sul `cost_basis` e sulla quantità caricata.
  - **Rendimento dalla Baseline** (da data y ad oggi): calcolato come se l’acquisto fosse avvenuto alla data y al prezzo di mercato di quel giorno (ignora il costo storico per questo calcolo).
- Il rendimento dalla baseline deve essere visibile affiancato al rendimento storico in dashboard, metriche e grafici.

#### 3. Gestione Posizioni (confermato)
- Ogni posizione appartiene a un solo portafoglio (`portfolio_id`).
- Campi obbligatori per posizione:
  - Ticker / ISIN
  - Nome strumento
  - Tipo asset (`Azione`, `ETF`, `Fondo`)
  - Quantità
  - Costo medio (`cost_basis`)
  - Valuta
  - Categoria (opzionale)
  - Commissioni (opzionale)
  - Date di acquisto (per tracciare storico)

---

Questa è la sintesi pulita di tutto quello che mi hai descritto fino ad ora.

**Dimmi ora:**
- Se va bene così (rispondi **“ok”**)
- Se vuoi aggiungere, modificare o chiarire qualcosa
- Se sei pronto per passare all’aggiornamento del **modello dati** (PortfolioDB + PositionDB con baseline)

Rispondi breve: **“ok”**, **“modifica”** o **“aggiungi”**.