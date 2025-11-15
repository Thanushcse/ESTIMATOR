import streamlit as st

st.set_page_config(page_title="Steel Price Estimator", layout="centered")

# Title
st.title("🧱 Steel Price Estimator - தனுஷ் டிரேடர்ஸ்")
st.write("Calculate steel price based on per-piece rate and quantity.")

# --- Trader Name ---
trader = "தனுஷ் டிரேடர்ஸ்"  # Fixed trader name

# --- Default per-piece prices (you can change) ---
default_prices = {
    "6 mm": 120,
    "8 mm": 150,
    "10 mm": 200,
    "12 mm": 250,
    "16 mm": 300,
}

# --- Edit Prices ---
st.subheader("Per Piece Price (Editable)")
prices = {}
for size, price in default_prices.items():
    prices[size] = st.number_input(f"Price for {size} (₹ per piece)", value=price)

# --- Quantity Inputs ---
st.subheader("Enter Quantity (No. of Pieces)")
quantities = {}
for size in prices.keys():
    quantities[size] = st.number_input(f"Quantity of {size}", min_value=0, value=0)

# --- GST ---
st.subheader("GST Options")
gst_percent = st.number_input("GST %", value=18)

# --- Admin / Sub-user ---
st.subheader("Login Type")
user_type = st.selectbox("Select User Type", ["Admin", "Sub User"])

# --- Button to Calculate ---
if st.button("Calculate Estimate 💰"):
    st.subheader("📊 Estimated Price Summary")
    total = 0

    for size in prices:
        qty = quantities[size]
        rate = prices[size]
        amount = qty * rate

        if qty > 0:
            st.write(f"{size}** → {qty} pieces × ₹{rate} = *₹{amount}*")

        total += amount

    # GST Calculation
    gst_amount = total * gst_percent / 100
    final_total = total + gst_amount

    st.write("---")
    st.write(f"### 🏷 Trader: {trader}")
    st.write(f"### 👤 User Type: {user_type}")
    st.write(f"### 💵 Subtotal: ₹{total}")
    st.write(f"### 🧾 GST ({gst_percent}%): ₹{gst_amount}")
    st.write(f"### ✅ Grand Total: *₹{final_total}*")

# --- Footer ---
st.markdown("---")
st.caption("Steel Estimator Bills Only")