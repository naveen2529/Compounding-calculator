import streamlit as st
import matplotlib.pyplot as plt

# --- Calculation Functions ---

def calculate_lumpsum(principal, rate, years):
    return principal * ((1 + rate / 100) ** years)

def calculate_sip(monthly_investment, rate, years):
    r = rate / 100 / 12
    n = years * 12
    return monthly_investment * (((1 + r) ** n - 1) * (1 + r) / r)

def calculate_swp(principal, rate, monthly_withdrawal, years):
    r = rate / 100 / 12
    n = years * 12
    value = principal
    values = []
    for month in range(n):
        value = value * (1 + r) - monthly_withdrawal
        if value < 0:
            value = 0
        values.append(value)
    return values, n

# --- Streamlit UI ---

st.title("📊 Investment Calculator - Lumpsum | SIP | Combined | SWP")

# Time Period Selector
year_option = st.selectbox(
    "📅 Select time periods for expected growth",
    ["5 years", "5 and 10 years", "5, 10, and 20 years"]
)

if year_option == "5 years":
    years_list = [5]
elif year_option == "5 and 10 years":
    years_list = [5, 10]
else:
    years_list = [5, 10, 20]

# Tabs
tab1, tab2, tab3, tab4 = st.tabs([
    "💰 Lumpsum", 
    "📆 SIP", 
    "🔀 Combined", 
    "🔁 SWP"
])

# -------------------- TAB 1: Lumpsum --------------------
with tab1:
    st.header("💰 Lumpsum Investment")

    principal = st.number_input("Enter Lumpsum Amount (₹)", min_value=1000, value=100000)
    cagr = st.number_input("Enter Expected CAGR (%)", min_value=1.0, value=12.0)

    fv_lumpsum = [calculate_lumpsum(principal, cagr, y) for y in years_list]
    gains = [fv - principal for fv in fv_lumpsum]

    st.subheader("📈 Future Value")
    for y, fv, g in zip(years_list, fv_lumpsum, gains):
        st.write(f"**After {y} years**: ₹{fv:,.2f} (Gain: ₹{g:,.2f})")

    fig1, ax1 = plt.subplots()
    ax1.plot(years_list, fv_lumpsum, marker='o', color='green', label="Future Value")
    ax1.axhline(y=principal, linestyle='--', color='blue', label="Initial Investment")
    ax1.set_title("Lumpsum Growth")
    ax1.set_xlabel("Years")
    ax1.set_ylabel("Value (₹)")
    ax1.grid(True)
    ax1.legend()
    st.pyplot(fig1)

# -------------------- TAB 2: SIP --------------------
with tab2:
    st.header("📆 Monthly SIP Investment")

    sip_amount = st.number_input("Enter Monthly SIP Amount (₹)", min_value=500, value=5000)
    cagr2 = st.number_input("Enter Expected CAGR (%)", min_value=1.0, value=12.0, key="cagr2")

    fv_sip = [calculate_sip(sip_amount, cagr2, y) for y in years_list]
    invested_sip = [sip_amount * 12 * y for y in years_list]
    gain_sip = [fv - inv for fv, inv in zip(fv_sip, invested_sip)]

    st.subheader("📈 SIP Future Value")
    for y, fv, inv, g in zip(years_list, fv_sip, invested_sip, gain_sip):
        st.write(f"**After {y} years**: ₹{fv:,.2f} (Gain: ₹{g:,.2f}, Invested: ₹{inv:,.2f})")

    fig2, ax2 = plt.subplots()
    ax2.plot(years_list, fv_sip, marker='o', color='purple', label="Future Value")
    ax2.plot(years_list, invested_sip, linestyle='--', color='orange', label="Total Invested")
    ax2.set_title("SIP Growth")
    ax2.set_xlabel("Years")
    ax2.set_ylabel("Value (₹)")
    ax2.grid(True)
    ax2.legend()
    st.pyplot(fig2)

# -------------------- TAB 3: Combined --------------------
with tab3:
    st.header("🔀 Combined Lumpsum + SIP Investment")

    principal3 = st.number_input("Enter Lumpsum (₹)", min_value=1000, value=100000, key="principal3")
    sip_amount3 = st.number_input("Enter Monthly SIP (₹)", min_value=500, value=5000, key="sip_amount3")
    cagr3 = st.number_input("Enter Expected CAGR (%)", min_value=1.0, value=12.0, key="cagr3")

    fv_lump_comb = [calculate_lumpsum(principal3, cagr3, y) for y in years_list]
    fv_sip_comb = [calculate_sip(sip_amount3, cagr3, y) for y in years_list]
    total_fv = [l + s for l, s in zip(fv_lump_comb, fv_sip_comb)]
    total_invested = [principal3 + sip_amount3 * 12 * y for y in years_list]
    total_gain = [fv - inv for fv, inv in zip(total_fv, total_invested)]

    st.subheader("📈 Combined Future Value")
    for y, fv, inv, g in zip(years_list, total_fv, total_invested, total_gain):
        st.write(f"**After {y} years**: ₹{fv:,.2f} (Gain: ₹{g:,.2f}, Invested: ₹{inv:,.2f})")

    fig3, ax3 = plt.subplots()
    ax3.plot(years_list, total_fv, marker='o', color='darkgreen', label="Total Future Value")
    ax3.plot(years_list, total_invested, linestyle='--', color='red', label="Total Invested")
    ax3.set_title("Combined Growth")
    ax3.set_xlabel("Years")
    ax3.set_ylabel("Value (₹)")
    ax3.grid(True)
    ax3.legend()
    st.pyplot(fig3)

# -------------------- TAB 4: SWP --------------------
with tab4:
    st.header("🔁 SWP (Systematic Withdrawal Plan)")

    swp_principal = st.number_input("Enter Initial Investment (₹)", min_value=1000, value=2000000)
    swp_cagr = st.number_input("Enter Expected CAGR (%)", min_value=1.0, value=10.0, key="swp_cagr")
    swp_monthly = st.number_input("Monthly Withdrawal Amount (₹)", min_value=500, value=10000)
    swp_years = st.number_input("Withdrawal Period (years)", min_value=1, max_value=40, value=20)

    values_over_time, total_months = calculate_swp(swp_principal, swp_cagr, swp_monthly, swp_years)
    final_value = values_over_time[-1]
    total_withdrawn = swp_monthly * min(len(values_over_time), total_months)

    st.subheader("📉 SWP Summary")
    st.write(f"Total Withdrawn: ₹{total_withdrawn:,.2f}")
    st.write(f"Remaining Portfolio Value after {swp_years} years: ₹{final_value:,.2f}")

    fig4, ax4 = plt.subplots()
    ax4.plot(range(1, len(values_over_time)+1), values_over_time, color='brown')
    ax4.set_title("SWP Portfolio Value Over Time")
    ax4.set_xlabel("Months")
    ax4.set_ylabel("Value (₹)")
    ax4.grid(True)
    st.pyplot(fig4)
