"""
LIC Policy Management CRM
A comprehensive policy management system for LIC agents
Built with Streamlit and SQLite
"""

import streamlit as st
from datetime import date, datetime
import database as db
import pandas as pd

# Page configuration
st.set_page_config(
    page_title="LIC Policy CRM",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Modern Trendy CSS
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700&display=swap');

    * {
        font-family: 'Outfit', sans-serif !important;
    }

    /* Main background */
    .stApp {
        background: linear-gradient(135deg, #0f0f1a 0%, #1a1a2e 50%, #16213e 100%);
        min-height: 100vh;
    }

    /* Sidebar */
    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #1a1a2e 0%, #0f0f1a 100%) !important;
        border-right: 1px solid rgba(255,255,255,0.1);
    }

    /* Sidebar title */
    .sidebar-title {
        font-size: 24px !important;
        font-weight: 700 !important;
        background: linear-gradient(90deg, #f97316, #fbbf24);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        padding: 20px 0;
    }

    /* Navigation radio */
    div[data-testid="stRadio"] > div {
        gap: 8px;
    }

    div[data-testid="stRadio"] label {
        background: rgba(255,255,255,0.05);
        border-radius: 12px;
        padding: 12px 16px;
        transition: all 0.3s ease;
        border: 1px solid transparent;
    }

    div[data-testid="stRadio"] label:hover {
        background: rgba(249, 115, 22, 0.15);
        border-color: rgba(249, 115, 22, 0.3);
    }

    div[data-testid="stRadio"] label:has(input:checked) {
        background: linear-gradient(90deg, rgba(249, 115, 22, 0.2), rgba(251, 191, 36, 0.1));
        border-color: #f97316;
    }

    /* Cards */
    .modern-card {
        background: linear-gradient(145deg, rgba(255,255,255,0.1) 0%, rgba(255,255,255,0.05) 100%);
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255,255,255,0.1);
        border-radius: 20px;
        padding: 24px;
        transition: all 0.3s ease;
    }

    .modern-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 20px 40px rgba(0,0,0,0.3);
    }

    /* Stat cards */
    .stat-card {
        background: linear-gradient(145deg, rgba(255,255,255,0.08) 0%, rgba(255,255,255,0.02) 100%);
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255,255,255,0.1);
        border-radius: 20px;
        padding: 28px;
        text-align: center;
        transition: all 0.3s ease;
        position: relative;
        overflow: hidden;
    }

    .stat-card::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        height: 3px;
        background: linear-gradient(90deg, #f97316, #fbbf24);
    }

    .stat-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 15px 35px rgba(249, 115, 22, 0.2);
    }

    .stat-card h3 {
        color: rgba(255,255,255,0.7);
        font-size: 14px;
        font-weight: 500;
        text-transform: uppercase;
        letter-spacing: 1px;
        margin: 0;
    }

    .stat-card h1 {
        background: linear-gradient(90deg, #fbbf24, #f97316);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-size: 36px;
        font-weight: 700;
        margin: 10px 0;
    }

    /* Status badges */
    .status-active {
        background: linear-gradient(135deg, #10b981, #059669);
        color: white;
        padding: 6px 14px;
        border-radius: 20px;
        font-size: 12px;
        font-weight: 600;
        box-shadow: 0 4px 15px rgba(16, 185, 129, 0.3);
    }

    .status-grace {
        background: linear-gradient(135deg, #f59e0b, #d97706);
        color: white;
        padding: 6px 14px;
        border-radius: 20px;
        font-size: 12px;
        font-weight: 600;
        box-shadow: 0 4px 15px rgba(245, 158, 11, 0.3);
    }

    .status-lapsed {
        background: linear-gradient(135deg, #ef4444, #dc2626);
        color: white;
        padding: 6px 14px;
        border-radius: 20px;
        font-size: 12px;
        font-weight: 600;
        box-shadow: 0 4px 15px rgba(239, 68, 68, 0.3);
    }

    .status-matured {
        background: linear-gradient(135deg, #8b5cf6, #7c3aed);
        color: white;
        padding: 6px 14px;
        border-radius: 20px;
        font-size: 12px;
        font-weight: 600;
        box-shadow: 0 4px 15px rgba(139, 92, 246, 0.3);
    }

    /* Alert sections */
    .alert-section {
        background: linear-gradient(145deg, rgba(255,255,255,0.08) 0%, rgba(255,255,255,0.02) 100%);
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255,255,255,0.1);
        border-radius: 20px;
        padding: 24px;
        margin-bottom: 20px;
    }

    .alert-section h4 {
        background: linear-gradient(90deg, #fbbf24, #f97316);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-size: 18px;
        font-weight: 600;
        padding-bottom: 12px;
        margin-bottom: 16px;
    }

    /* Expanders */
    .streamlit-expanderHeader {
        background: rgba(255,255,255,0.05) !important;
        border-radius: 12px !important;
        border: 1px solid rgba(255,255,255,0.1) !important;
    }

    /* Form inputs */
    .stTextInput > div > div > input,
    .stTextArea > div > div > textarea,
    .stSelectbox > div > div > div {
        background: rgba(255,255,255,0.05) !important;
        border: 1px solid rgba(255,255,255,0.1) !important;
        border-radius: 12px !important;
        color: white !important;
    }

    .stTextInput > div > div > input:focus,
    .stTextArea > div > div > textarea:focus {
        border-color: #f97316 !important;
        box-shadow: 0 0 0 3px rgba(249, 115, 22, 0.2) !important;
    }

    /* Buttons */
    .stButton > button {
        background: linear-gradient(135deg, #f97316, #fbbf24) !important;
        border: none !important;
        border-radius: 12px !important;
        color: #1a1a2e !important;
        font-weight: 600 !important;
        padding: 12px 24px !important;
        transition: all 0.3s ease !important;
    }

    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 10px 25px rgba(249, 115, 22, 0.4) !important;
    }

    /* Dataframes */
    .dataframe {
        background: transparent !important;
    }

    div[data-testid="stDataFrame"] {
        background: rgba(255,255,255,0.05);
        border-radius: 16px;
        border: 1px solid rgba(255,255,255,0.1);
    }

    /* Headings */
    h1, h2, h3 {
        color: white !important;
        font-weight: 600 !important;
    }

    /* Info and success messages */
    .stInfo, .stSuccess {
        background: rgba(255,255,255,0.05) !important;
        border: 1px solid rgba(255,255,255,0.1) !important;
        border-radius: 12px !important;
    }

    /* Subheader line */
    .subheader-with-line {
        display: flex;
        align-items: center;
        gap: 16px;
        margin-bottom: 24px;
    }

    .subheader-with-line::after {
        content: '';
        flex: 1;
        height: 1px;
        background: linear-gradient(90deg, rgba(255,255,255,0.2), transparent);
    }

    /* Title gradient text */
    .title-gradient {
        background: linear-gradient(90deg, #fbbf24, #f97316, #fbbf24);
        background-size: 200% auto;
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        animation: gradient 3s linear infinite;
    }

    @keyframes gradient {
        0% { background-position: 0% center; }
        100% { background-position: 200% center; }
    }

    /* Smooth fade in */
    @keyframes fadeIn {
        from { opacity: 0; transform: translateY(20px); }
        to { opacity: 1; transform: translateY(0); }
    }

    .animate-in {
        animation: fadeIn 0.5s ease forwards;
    }

    /* Client/Policy items */
    .item-card {
        background: rgba(255,255,255,0.05);
        border-radius: 12px;
        padding: 16px;
        margin-bottom: 12px;
        border: 1px solid rgba(255,255,255,0.1);
        transition: all 0.3s ease;
    }

    .item-card:hover {
        background: rgba(255,255,255,0.08);
        border-color: rgba(249, 115, 22, 0.3);
    }

    /* Metrics */
    div[data-testid="stMetricValue"] {
        background: linear-gradient(90deg, #fbbf24, #f97316);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
</style>
""", unsafe_allow_html=True)

# Initialize database
db.init_database()

def get_status_badge(status):
    """Return HTML for status badge"""
    status_map = {
        'Active': 'status-active',
        'Grace Period': 'status-grace',
        'Lapsed': 'status-lapsed',
        'Matured': 'status-matured'
    }
    css_class = status_map.get(status, 'status-active')
    return f'<span class="{css_class}">{status}</span>'

def format_currency(amount):
    """Format amount as Indian Rupees"""
    if amount is None:
        return "₹0"
    return f"₹{amount:,.0f}"

def format_date(date_obj):
    """Format date for display"""
    if date_obj is None:
        return "N/A"
    if isinstance(date_obj, str):
        try:
            return datetime.strptime(date_obj, "%Y-%m-%d").strftime("%d-%b-%Y")
        except:
            return date_obj
    return date_obj.strftime("%d-%b-%Y")

# Sidebar navigation
with st.sidebar:
    st.markdown('<div class="sidebar-title">🎯 LIC Policy CRM</div>', unsafe_allow_html=True)
    st.markdown("---")

    menu = st.radio(
        "Menu",
        ["Dashboard", "Add Client", "Add Policy", "View Clients", "View Policies", "Search & Filter"],
        label_visibility="collapsed"
    )

    st.markdown("---")
    st.markdown("""
    <div style="text-align: center; color: rgba(255,255,255,0.5); font-size: 12px;">
        📅 Version 2.0<br>Modern Interface
    </div>
    """, unsafe_allow_html=True)

# ==================== DASHBOARD ====================
if menu == "Dashboard":
    st.markdown('<h1 class="title-gradient">Dashboard</h1>', unsafe_allow_html=True)
    st.markdown('<p style="color: rgba(255,255,255,0.7);">Your LIC business at a glance</p>', unsafe_allow_html=True)

    # Get dashboard stats
    stats = db.get_dashboard_stats()

    # Display stat cards in a row
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.markdown(f"""
        <div class="stat-card">
            <h3>👥 Total Clients</h3>
            <h1>{stats['total_clients']}</h1>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
        <div class="stat-card">
            <h3>📋 Total Policies</h3>
            <h1>{stats['total_policies']}</h1>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown(f"""
        <div class="stat-card">
            <h3>💰 Sum Assured</h3>
            <h1>{format_currency(stats['total_sum_assured'])}</h1>
        </div>
        """, unsafe_allow_html=True)

    with col4:
        st.markdown(f"""
        <div class="stat-card">
            <h3>✅ Active Policies</h3>
            <h1>{stats['active_policies']}</h1>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")

    # Quick Alerts Section
    st.markdown('<div class="subheader-with-line"><h2>🔔 Quick Alerts</h2></div>', unsafe_allow_html=True)

    col_alert1, col_alert2, col_alert3 = st.columns(3)

    # Upcoming Premiums
    with col_alert1:
        st.markdown('<div class="alert-section">', unsafe_allow_html=True)
        st.markdown("<h4>⏰ Upcoming Premiums</h4>", unsafe_allow_html=True)
        upcoming_premiums = db.get_upcoming_premiums(30)
        if upcoming_premiums:
            for p in upcoming_premiums[:4]:
                st.markdown(f"""
                <div class="item-card">
                    <div style="font-weight: 600; color: white;">{p['client_name']}</div>
                    <div style="font-size: 12px; color: rgba(255,255,255,0.6);">Policy: {p['policy_number']}</div>
                    <div style="display: flex; justify-content: space-between; margin-top: 8px;">
                        <span style="color: #fbbf24;">📅 {format_date(p['next_due_date'])}</span>
                        <span style="color: #10b981;">{format_currency(p['premium_amount'])}</span>
                    </div>
                </div>
                """, unsafe_allow_html=True)
            if len(upcoming_premiums) > 4:
                st.markdown(f"<p style='color: rgba(255,255,255,0.5); font-size: 12px;'>+ {len(upcoming_premiums) - 4} more</p>", unsafe_allow_html=True)
        else:
            st.info("No upcoming premiums")
        st.markdown('</div>', unsafe_allow_html=True)

    # Lapsed Policies
    with col_alert2:
        st.markdown('<div class="alert-section">', unsafe_allow_html=True)
        st.markdown("<h4>⚠️ Lapsed Policies</h4>", unsafe_allow_html=True)
        lapsed = db.get_lapsed_policies()
        if lapsed:
            for p in lapsed[:4]:
                st.markdown(f"""
                <div class="item-card">
                    <div style="font-weight: 600; color: white;">{p['client_name']}</div>
                    <div style="font-size: 12px; color: rgba(255,255,255,0.6);">Policy: {p['policy_number']}</div>
                    <div style="display: flex; justify-content: space-between; margin-top: 8px;">
                        <span style="color: #ef4444;">⚠️ {p['days_overdue']} days overdue</span>
                        <span style="color: #f97316;">{format_currency(p['premium_amount'])}</span>
                    </div>
                </div>
                """, unsafe_allow_html=True)
            if len(lapsed) > 4:
                st.markdown(f"<p style='color: rgba(255,255,255,0.5); font-size: 12px;'>+ {len(lapsed) - 4} more</p>", unsafe_allow_html=True)
        else:
            st.success("No lapsed policies!")
        st.markdown('</div>', unsafe_allow_html=True)

    # Upcoming Maturities
    with col_alert3:
        st.markdown('<div class="alert-section">', unsafe_allow_html=True)
        st.markdown("<h4>🎉 Upcoming Maturities</h4>", unsafe_allow_html=True)
        maturities = db.get_upcoming_maturities(60)
        if maturities:
            for p in maturities[:4]:
                st.markdown(f"""
                <div class="item-card">
                    <div style="font-weight: 600; color: white;">{p['client_name']}</div>
                    <div style="font-size: 12px; color: rgba(255,255,255,0.6);">Policy: {p['policy_number']}</div>
                    <div style="display: flex; justify-content: space-between; margin-top: 8px;">
                        <span style="color: #8b5cf6;">🎯 {format_date(p['maturity_date'])}</span>
                        <span style="color: #10b981;">{format_currency(p['sum_assured'])}</span>
                    </div>
                </div>
                """, unsafe_allow_html=True)
            if len(maturities) > 4:
                st.markdown(f"<p style='color: rgba(255,255,255,0.5); font-size: 12px;'>+ {len(maturities) - 4} more</p>", unsafe_allow_html=True)
        else:
            st.info("No upcoming maturities")
        st.markdown('</div>', unsafe_allow_html=True)

# ==================== ADD CLIENT ====================
elif menu == "Add Client":
    st.markdown('<h1 class="title-gradient">Add New Client</h1>', unsafe_allow_html=True)
    st.markdown('<p style="color: rgba(255,255,255,0.7);">Register a new client in your database</p>', unsafe_allow_html=True)

    with st.form("add_client_form", clear_on_submit=True):
        col1, col2 = st.columns(2)

        with col1:
            name = st.text_input("Client Name *", placeholder="Enter full name")
            phone = st.text_input("Phone Number", placeholder="Enter phone number")
            email = st.text_input("Email Address", placeholder="Enter email address")

        with col2:
            dob = st.date_input("Date of Birth", min_value=date(1940, 1, 1), max_value=date(2010, 12, 31))
            address = st.text_area("Address", placeholder="Enter full address", height=120)

        st.markdown("")
        submitted = st.form_submit_button("➕ Add Client")

        if submitted:
            if name:
                try:
                    client_id = db.add_client(
                        name=name,
                        phone=phone if phone else None,
                        email=email if email else None,
                        date_of_birth=dob.strftime("%Y-%m-%d") if dob else None,
                        address=address if address else None
                    )
                    st.success(f"✅ Client '{name}' added successfully! (ID: {client_id})")
                except Exception as e:
                    st.error(f"❌ Error: {str(e)}")
            else:
                st.error("❌ Client name is required!")

    st.markdown("---")

    # Show existing clients
    st.markdown('<h3>📋 Existing Clients</h3>', unsafe_allow_html=True)
    clients = db.get_all_clients()
    if clients:
        client_data = []
        for c in clients:
            client_data.append({
                "ID": c['client_id'],
                "Name": c['name'],
                "Phone": c['phone'] or "N/A",
                "Email": c['email'] or "N/A"
            })
        st.dataframe(pd.DataFrame(client_data), use_container_width=True, hide_index=True)
    else:
        st.info("No clients added yet!")

# ==================== ADD POLICY ====================
elif menu == "Add Policy":
    st.markdown('<h1 class="title-gradient">Add New Policy</h1>', unsafe_allow_html=True)
    st.markdown('<p style="color: rgba(255,255,255,0.7);">Create a new policy for an existing client</p>', unsafe_allow_html=True)

    clients = db.get_all_clients()

    if not clients:
        st.warning("⚠️ Please add a client first before creating a policy!")
    else:
        with st.form("add_policy_form", clear_on_submit=True):
            col1, col2 = st.columns(2)

            with col1:
                client_options = {c['client_id']: c['name'] for c in clients}
                selected_client = st.selectbox(
                    "Select Client *",
                    options=list(client_options.keys()),
                    format_func=lambda x: client_options[x],
                    index=None,
                    placeholder="Select a client"
                )

                policy_number = st.text_input("Policy Number *", placeholder="Enter unique policy number")
                plan_name = st.text_input("Plan Name / Table No. *", placeholder="e.g., Jeevan Anand, Table 49")
                sum_assured = st.number_input("Sum Assured (₹) *", min_value=0.0, value=100000.0, step=10000.0)

            with col2:
                premium_amount = st.number_input("Premium Amount (₹) *", min_value=0.0, value=10000.0, step=1000.0)
                premium_frequency = st.selectbox("Premium Frequency *", ["Monthly", "Quarterly", "Half-Yearly", "Yearly"])
                doc = st.date_input("Date of Commencement (DOC) *", min_value=date(1990, 1, 1), max_value=date.today())
                maturity_date = st.date_input("Maturity Date *", min_value=date(2020, 1, 1), max_value=date(2060, 12, 31))

            st.markdown("---")
            last_paid = st.date_input("Last Premium Paid Date (Optional)", help="Leave empty if no premiums paid yet", min_value=date(1990, 1, 1), max_value=date.today())

            st.markdown("")
            submitted = st.form_submit_button("➕ Add Policy")

            if submitted:
                if selected_client and policy_number and plan_name and sum_assured and premium_amount and doc and maturity_date:
                    try:
                        db.add_policy(
                            policy_number=policy_number,
                            client_id=selected_client,
                            plan_name=plan_name,
                            sum_assured=sum_assured,
                            premium_amount=premium_amount,
                            premium_frequency=premium_frequency,
                            doc=doc.strftime("%Y-%m-%d"),
                            maturity_date=maturity_date.strftime("%Y-%m-%d"),
                            last_premium_paid_date=last_paid.strftime("%Y-%m-%d") if last_paid else None
                        )
                        st.success(f"✅ Policy '{policy_number}' added successfully!")
                    except Exception as e:
                        if "UNIQUE constraint failed" in str(e):
                            st.error("❌ Policy number already exists!")
                        else:
                            st.error(f"❌ Error: {str(e)}")
                else:
                    st.error("❌ Please fill in all required fields!")

    st.markdown("---")

    # Show existing policies
    st.markdown('<h3>📋 Existing Policies</h3>', unsafe_allow_html=True)
    policies = db.get_policies_with_status()
    if policies:
        policy_data = []
        for p in policies:
            policy_data.append({
                "Policy No.": p['policy_number'],
                "Client": p['client_name'],
                "Plan": p['plan_name'],
                "Status": p['status']
            })
        st.dataframe(pd.DataFrame(policy_data), use_container_width=True, hide_index=True)
    else:
        st.info("No policies added yet!")

# ==================== VIEW CLIENTS ====================
elif menu == "View Clients":
    st.markdown('<h1 class="title-gradient">All Clients</h1>', unsafe_allow_html=True)
    st.markdown('<p style="color: rgba(255,255,255,0.7);">Browse and manage your client database</p>', unsafe_allow_html=True)

    clients = db.get_all_clients()

    if not clients:
        st.info("No clients found! Add your first client.")
    else:
        for c in clients:
            with st.expander(f"📋 {c['name']} (ID: {c['client_id']})"):
                col1, col2 = st.columns(2)

                with col1:
                    st.markdown(f"**Phone:** {c['phone'] if c['phone'] else 'N/A'}")
                    st.markdown(f"**Email:** {c['email'] if c['email'] else 'N/A'}")
                    st.markdown(f"**Date of Birth:** {format_date(c['date_of_birth'])}")

                with col2:
                    st.markdown(f"**Address:** {c['address'] if c['address'] else 'N/A'}")
                    st.markdown(f"**Added On:** {format_date(c['created_at'])}")

                policies = db.get_policies_with_status()
                client_policies = [p for p in policies if p['client_id'] == c['client_id']]

                if client_policies:
                    st.markdown("---")
                    st.markdown("**Policies:**")
                    for p in client_policies:
                        st.markdown(f"- {p['policy_number']} - {p['plan_name']} - {get_status_badge(p['status'])}")

                st.markdown("---")
                if st.button(f"Delete Client", key=f"del_client_{c['client_id']}"):
                    db.delete_client(c['client_id'])
                    st.success(f"Client {c['name']} deleted!")
                    st.rerun()

        st.markdown("---")
        st.markdown(f"**Total Clients:** {len(clients)}")

# ==================== VIEW POLICIES ====================
elif menu == "View Policies":
    st.markdown('<h1 class="title-gradient">All Policies</h1>', unsafe_allow_html=True)
    st.markdown('<p style="color: rgba(255,255,255,0.7);">Complete policy overview with status</p>', unsafe_allow_html=True)

    policies = db.get_policies_with_status()

    if not policies:
        st.info("No policies found! Add your first policy.")
    else:
        policy_data = []
        for p in policies:
            policy_data.append({
                "Policy No.": p['policy_number'],
                "Client": p['client_name'],
                "Plan": p['plan_name'],
                "Sum Assured": format_currency(p['sum_assured']),
                "Premium": format_currency(p['premium_amount']),
                "Frequency": p['premium_frequency'],
                "DOC": format_date(p['doc']),
                "Maturity": format_date(p['maturity_date']),
                "Next Due": format_date(p['next_premium_due']),
                "Status": p['status']
            })

        df = pd.DataFrame(policy_data)
        st.dataframe(df, use_container_width=True, hide_index=True)

        st.markdown("---")
        col1, col2, col3, col4 = st.columns(4)
        status_counts = df['Status'].value_counts()

        with col1:
            st.metric("Active", status_counts.get("Active", 0))
        with col2:
            st.metric("Grace Period", status_counts.get("Grace Period", 0))
        with col3:
            st.metric("Lapsed", status_counts.get("Lapsed", 0))
        with col4:
            st.metric("Matured", status_counts.get("Matured", 0))

# ==================== SEARCH & FILTER ====================
elif menu == "Search & Filter":
    st.markdown('<h1 class="title-gradient">Search & Filter</h1>', unsafe_allow_html=True)
    st.markdown('<p style="color: rgba(255,255,255,0.7);">Find clients and policies quickly</p>', unsafe_allow_html=True)

    # Search section
    st.markdown('<h3>🔍 Search</h3>', unsafe_allow_html=True)

    search_type = st.radio("", ["Search by Client Name", "Search by Policy Number"], horizontal=True)
    search_term = st.text_input("Enter search term:", placeholder="Type to search...")

    if search_term:
        if "Client" in search_type:
            clients = db.search_clients(search_term)
            if clients:
                st.markdown(f"**Found {len(clients)} client(s)**")
                for c in clients:
                    with st.expander(f"👤 {c['name']} (ID: {c['client_id']})"):
                        st.markdown(f"**Phone:** {c['phone'] if c['phone'] else 'N/A'}")
                        st.markdown(f"**Email:** {c['email'] if c['email'] else 'N/A'}")
                        st.markdown(f"**Address:** {c['address'] if c['address'] else 'N/A'}")

                        policies = db.get_policies_with_status()
                        client_policies = [p for p in policies if p['client_id'] == c['client_id']]
                        if client_policies:
                            st.markdown("**Policies:**")
                            for p in client_policies:
                                st.markdown(f"- {p['policy_number']}: {p['plan_name']} - {get_status_badge(p['status'])}")
            else:
                st.info("No clients found!")

        else:
            policies = db.search_policies(search_term)
            if policies:
                st.markdown(f"**Found {len(policies)} policy/policies**")
                for p in policies:
                    with st.expander(f"📋 {p['policy_number']} - {p['name']}"):
                        st.markdown(f"**Client:** {p['name']}")
                        st.markdown(f"**Plan:** {p['plan_name']}")
                        st.markdown(f"**Sum Assured:** {format_currency(p['sum_assured'])}")
                        st.markdown(f"**Premium:** {format_currency(p['premium_amount'])} ({p['premium_frequency']})")
                        st.markdown(f"**DOC:** {format_date(p['doc'])}")
                        st.markdown(f"**Maturity:** {format_date(p['maturity_date'])}")
                        st.markdown(f"**Status:** {get_status_badge(db.get_policy_status(p))}")

                        st.markdown("---")
                        if st.button(f"Record Payment", key=f"pay_{p['policy_number']}"):
                            db.record_premium_payment(p['policy_number'], date.today().strftime("%Y-%m-%d"))
                            st.success(f"Payment recorded!")
                            st.rerun()

                        if st.button(f"Delete Policy", key=f"del_pol_{p['policy_number']}"):
                            db.delete_policy(p['policy_number'])
                            st.success("Policy deleted!")
                            st.rerun()
            else:
                st.info("No policies found!")

    st.markdown("---")

    # Filter section
    st.markdown('<h3>🎯 Filter by Status</h3>', unsafe_allow_html=True)

    status_filter = st.selectbox(
        "Select Status:",
        ["All", "Active", "Grace Period", "Lapsed", "Matured"]
    )

    if status_filter != "All":
        filtered_policies = db.get_policies_by_status(status_filter)
        if filtered_policies:
            st.markdown(f"**Found {len(filtered_policies)} policy/policies**")
            for p in filtered_policies:
                with st.expander(f"📋 {p['policy_number']} - {p['client_name']}"):
                    st.markdown(f"**Client:** {p['client_name']}")
                    st.markdown(f"**Plan:** {p['plan_name']}")
                    st.markdown(f"**Sum Assured:** {format_currency(p['sum_assured'])}")
                    st.markdown(f"**Premium:** {format_currency(p['premium_amount'])} ({p['premium_frequency']})")
                    st.markdown(f"**DOC:** {format_date(p['doc'])}")
                    st.markdown(f"**Maturity:** {format_date(p['maturity_date'])}")
                    st.markdown(f"**Next Premium Due:** {format_date(p['next_premium_due'])}")

                    if st.button(f"Record Payment", key=f"pay2_{p['policy_number']}"):
                        db.record_premium_payment(p['policy_number'], date.today().strftime("%Y-%m-%d"))
                        st.success("Payment recorded!")
                        st.rerun()
        else:
            st.info(f"No policies with status '{status_filter}'!")
    else:
        st.info("Select a status to filter.")

# Footer
st.markdown("---")
st.markdown(
    "<div style='text-align: center; color: rgba(255,255,255,0.3);'>"
    "<small>LIC Policy Management CRM | Modern Interface</small>"
    "</div>",
    unsafe_allow_html=True
)