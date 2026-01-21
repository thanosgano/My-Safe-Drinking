import streamlit as st

# Ρυθμίσεις Σελίδας
st.set_page_config(page_title="Alco-Lab Web", page_icon="🍷")

st.title("🍷 Alco-Lab Professional")
st.write("Υπολογισμός Αλκοόλ & Ορίων Ασφαλείας")

# --- ΠΛΕΥΡΙΚΗ ΜΠΑΡΑ (Βασικά Στοιχεία) ---
st.sidebar.header("Βασικά Στοιχεία")
weight = st.sidebar.number_input("Βάρος (kg)", min_value=40.0, max_value=200.0, value=80.0, step=0.5)
gender = st.sidebar.selectbox("Φύλο", ["Άνδρας", "Γυναίκα"])
hours = st.sidebar.number_input("Ώρες από το 1ο ποτό", min_value=0.0, value=1.0, step=0.5)
beta = st.sidebar.number_input("Συντελεστής β (ρυθμός αποβολής)", value=0.12, step=0.01, format="%.3f")

gender_factor = 0.68 if gender == "Άνδρας" else 0.55

# --- ΚΥΡΙΩΣ ΜΕΝΟΥ ---
tab1, tab2 = st.tabs(["📊 Ένδειξη Αλκοτέστ", "🚗 Πόσο μπορώ να πιω;"])

with tab1:
    st.subheader("Κατανάλωση Ποτών")
    col1, col2 = st.columns(2)
    with col1:
        beers = st.number_input("Μπύρες (330ml)", min_value=0.0, step=0.5)
        wines = st.number_input("Κρασιά (125ml)", min_value=0.0, step=0.5)
    with col2:
        drinks = st.number_input("Ποτά (50ml)", min_value=0.0, step=0.5)
        shots = st.number_input("Σφηνάκια (20ml)", min_value=0.0, step=0.5)

    total_gr = (beers * 13.2) + (wines * 12) + (drinks * 16) + (shots * 6.4)
    
    if st.button("Υπολογισμός Ένδειξης"):
        blood_bac = (total_gr / (weight * gender_factor)) - (beta * hours)
        blood_bac = max(0, blood_bac)
        air_bac = blood_bac / 2
        
        st.metric(label="Ένδειξη Αέρα (mg/L)", value=f"{air_bac:.3f}")
        
        if air_bac < 0.25:
            st.success("Είστε εντός νόμιμου ορίου (0.25 mg/L)")
        else:
            st.error("ΠΡΟΣΟΧΗ: Είστε ΠΑΝΩ από το νόμιμο όριο!")

with tab2:
    st.subheader("Όρια Ασφαλείας")
    st.info(f"Υπολογισμός για να είστε στο 0.25 mg/L μετά από {hours} ώρες.")
    
    limit_blood = 0.50
    max_alcohol_gr = (limit_blood + (beta * hours)) * (weight * gender_factor)
    
    st.write("Μπορείτε να καταναλώσετε **ΕΝΑ** από τα παρακάτω:")
    st.code(f"• {max(0, max_alcohol_gr/13.2):.1f} Μπύρες\n"
            f"• {max(0, max_alcohol_gr/12):.1f} Ποτήρια Κρασί\n"
            f"• {max(0, max_alcohol_gr/16):.1f} Ποτά\n"
            f"• {max(0, max_alcohol_gr/6.4):.1f} Σφηνάκια")

# --- ΒΑΘΜΟΝΟΜΗΣΗ (Expander) ---
with st.expander("🛠️ Βαθμονόμηση (Βρες το δικό σου β)"):
    st.write("Κάντε ένα πραγματικό αλκοτέστ και εισάγετε το αποτέλεσμα:")
    test_val = st.number_input("Ένδειξη Αλκοτέστ (mg/L)", min_value=0.0, format="%.3f")
    if st.button("Υπολόγισε το β μου"):
        if hours > 0 and total_gr > 0:
            calc_beta = ((total_gr / (weight * gender_factor)) - (test_val * 2)) / hours
            st.write(f"Το προσωπικό σου β είναι: **{calc_beta:.3f}**")
            st.info("Αντιγράψτε αυτή την τιμή στο πεδίο 'Συντελεστής β' αριστερά.")