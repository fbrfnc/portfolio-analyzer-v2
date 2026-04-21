# app/main.py
import streamlit as st
from app.config import APP_TITLE, APP_ICON
from app.data.database import init_db, get_db
from app.models.portfolio import PositionDB
import pandas as pd

# Inizializzazione DB
init_db()

st.set_page_config(page_title=APP_TITLE, page_icon=APP_ICON, layout="wide")

st.title(f"{APP_ICON} {APP_TITLE} v2")
st.markdown("### MVP pulito - Struttura nuova")

# Sidebar navigazione semplice
pagina = st.sidebar.radio("Sezione", ["🏠 Dashboard", "📋 Gestione Posizioni"])

# ====================== DASHBOARD ======================
if pagina == "🏠 Dashboard":
    st.header("Dashboard Principale")

    if st.button("🔄 Aggiorna", type="primary"):
        with st.spinner("Caricamento posizioni..."):
            db = next(get_db())
            positions = db.query(PositionDB).all()
            
            if positions:
                total_value = 0.0
                total_cost = 0.0
                
                for pos in positions:
                    st.write(f"• {pos.ticker} ({pos.asset_type}): {pos.quantity} @ €{pos.cost_basis:.2f}")
                    total_cost += pos.quantity * pos.cost_basis
                    # TODO: prezzo reale da yfinance nel prossimo step
                
                st.metric("Costo Totale", f"€ {total_cost:,.2f}")
                st.success(f"{len(positions)} posizioni caricate")
            else:
                st.info("Nessuna posizione presente. Vai su Gestione Posizioni.")

# ====================== GESTIONE POSIZIONI ======================
elif pagina == "📋 Gestione Posizioni":
    st.header("Gestione Posizioni")

    tab1, tab2 = st.tabs(["➕ Aggiungi Posizione", "📋 Lista Posizioni"])

    with tab1:
        with st.form("add_position", clear_on_submit=True):
            col1, col2 = st.columns(2)
            with col1:
                ticker = st.text_input("Ticker / ISIN *").upper().strip()
                name = st.text_input("Nome Strumento *")
                asset_type = st.selectbox("Tipo Asset *", ["Azione", "ETF", "Fondo"])
            with col2:
                quantity = st.number_input("Quantità *", min_value=0.0001, format="%.4f")
                cost_basis = st.number_input("Costo Medio (€) *", min_value=0.01, format="%.4f")
                currency = st.selectbox("Valuta", ["EUR", "USD"])
                category = st.text_input("Categoria (opzionale)")

            submitted = st.form_submit_button("💾 Salva Posizione", type="primary")
            if submitted:
                if not ticker or not name:
                    st.error("Ticker e Nome sono obbligatori")
                else:
                    try:
                        db = next(get_db())
                        pos = PositionDB(
                            ticker=ticker,
                            name=name,
                            asset_type=asset_type,
                            quantity=quantity,
                            cost_basis=cost_basis,
                            currency=currency,
                            category=category or None
                        )
                        db.add(pos)
                        db.commit()
                        st.success(f"✅ Posizione {ticker} salvata")
                        st.rerun()
                    except Exception as e:
                        st.error(f"Errore salvataggio: {e}")

    with tab2:
        st.subheader("Lista Posizioni")
        db = next(get_db())
        positions = db.query(PositionDB).all()

        if positions:
            df = pd.DataFrame([{
                "ID": p.id,
                "Ticker": p.ticker,
                "Nome": p.name,
                "Tipo": p.asset_type,
                "Quantità": p.quantity,
                "Costo Medio": f"€ {p.cost_basis:.2f}",
                "Valuta": p.currency,
                "Categoria": p.category or "-"
            } for p in positions])
            st.dataframe(df, use_container_width=True, hide_index=True)
        else:
            st.info("Nessuna posizione nel portafoglio.")

st.caption("Portfolio Analyzer v2 - Struttura pulita • Pronto per metriche e yfinance")