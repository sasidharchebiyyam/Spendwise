import streamlit as st
import pandas as pd
import plotly.express as px
import json
import os

from datetime import datetime

# ==================================================
# PAGE CONFIG
# ==================================================

st.set_page_config(
    page_title="SPEND WISE",
    page_icon="💸",
    layout="wide"
)
import streamlit.components.v1 as components

components.html("""
<!DOCTYPE html>
<html>
<head>

<script src="https://cdn.jsdelivr.net/npm/particles.js@2.0.0/particles.min.js"></script>

<style>

#particles-js{
    position:fixed;
    width:100%;
    height:100%;
    top:0;
    left:0;
    z-index:-1;
    background:#0f172a;
}

</style>

</head>

<body>

<div id="particles-js"></div>

<script>

particlesJS("particles-js", {

  particles: {

    number: {
      value: 80
    },

    color: {
      value: "#ffffff"
    },

    shape: {
      type: "circle"
    },

    opacity: {
      value: 0.4
    },

    size: {
      value: 3
    },

    line_linked: {

      enable: true,

      distance: 150,

      color: "#60a5fa",

      opacity: 0.25,

      width: 1

    },

    move: {

      enable: true,

      speed: 1.5

    }
  },

  interactivity: {

    events: {

      onhover: {
        enable: true,
        mode: "grab"
      }

    }
  }

});

</script>

</body>
</html>
""", height=0)

# ==================================================
# FILES
# ==================================================

USERS_FILE = "users.json"
DATA_FILE = "transactions.csv"
BUDGET_FILE = "budgets.json"
GOALS_FILE = "goals.json"
RECURRING_FILE = "recurring.json"
PROFILE_FILE = "profiles.json"
BADGES_FILE = "badges.json"

# ==================================================
# CREATE FILES
# ==================================================

json_files = [
    USERS_FILE,
    BUDGET_FILE,
    GOALS_FILE,
    RECURRING_FILE,
    PROFILE_FILE,
    BADGES_FILE
]

for file in json_files:

    if not os.path.exists(file):

        with open(file, "w") as f:
            json.dump({}, f)

# ==================================================
# TRANSACTION FILE
# ==================================================

if not os.path.exists(DATA_FILE):

    df = pd.DataFrame(columns=[
        "User",
        "Date",
        "Category",
        "Amount",
        "Type",
        "Description"
    ])

    df.to_csv(DATA_FILE, index=False)

# ==================================================
# LOAD DATABASES
# ==================================================

with open(USERS_FILE) as f:
    users = json.load(f)

with open(BUDGET_FILE) as f:
    budgets = json.load(f)

with open(GOALS_FILE) as f:
    goals = json.load(f)

with open(RECURRING_FILE) as f:
    recurring = json.load(f)

with open(PROFILE_FILE) as f:
    profiles = json.load(f)

with open(BADGES_FILE) as f:
    badges = json.load(f)

df = pd.read_csv(DATA_FILE)

# ==================================================
# SESSION
# ==================================================

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "user" not in st.session_state:
    st.session_state.user = ""

# ==================================================
# CATEGORIES
# ==================================================

categories = [
    "🍔 Food",
    "🏠 Rent",
    "🛒 Shopping",
    "🚕 Travel",
    "🎮 Entertainment",
    "🏥 Healthcare",
    "📚 Education",
    "💡 Bills",
    "💼 Salary",
    "📈 Investment",
    "📦 Others"
]

# ==================================================
# CURRENCIES
# ==================================================

currencies = {
    "India":"₹",
    "USA":"$",
    "Europe":"€",
    "UK":"£",
    "Japan":"¥"
}

# ==================================================
# CSS
# ==================================================

st.markdown("""
<style>

/* LIVE AURORA BACKGROUND */

.stApp{
   background: linear-gradient(
    -45deg,
    #0f172a,
    #1e293b,
    #134e4a,
    #334155,
    #0f172a
);
);
    );
    background-size: 400% 400%;
    animation: aurora 18s ease infinite;
}

/* Aurora Animation */

@keyframes aurora {

    0%{
        background-position:0% 50%;
    }

    25%{
        background-position:50% 100%;
    }

    50%{
        background-position:100% 50%;
    }

    75%{
        background-position:50% 0%;
    }

    100%{
        background-position:0% 50%;
    }
}

/* Floating Light Blob 1 */

.stApp::before{
    content:"";
    position:fixed;
    width:500px;
    height:500px;
   background: rgba(20,184,166,0.12);

    border-radius:50%;
    filter:blur(120px);

    top:-150px;
    left:-150px;

    animation:float1 20s ease-in-out infinite;

    z-index:-1;
}

/* Floating Light Blob 2 */

.stApp::after{
    content:"";
    position:fixed;
    width:450px;
    height:450px;
   background: rgba(99,102,241,0.10);
    border-radius:50%;
    filter:blur(120px);

    bottom:-150px;
    right:-150px;

    animation:float2 24s ease-in-out infinite;

    z-index:-1;
}

/* Blob Animations */

@keyframes float1{

    0%{
        transform:translate(0,0);
    }

    50%{
        transform:translate(200px,120px);
    }

    100%{
        transform:translate(0,0);
    }
}

@keyframes float2{

    0%{
        transform:translate(0,0);
    }

    50%{
        transform:translate(-180px,-120px);
    }

    100%{
        transform:translate(0,0);
    }
}

/* Text */

h1,h2,h3,h4{
    color:white !important;
}

/* Premium Glass Cards */

[data-testid="stMetric"]{

    background:rgba(255,255,255,0.08);

    backdrop-filter:blur(18px);

    border:1px solid rgba(
        255,
        255,
        255,
        0.1
    );

    border-radius:20px;

    box-shadow:
    0 8px 30px rgba(
        0,
        0,
        0,
        0.25
    );

    color:white;
}

/* Sidebar */

section[data-testid="stSidebar"]{

    background:rgba(
        15,
        23,
        42,
        0.6
    );

    backdrop-filter:blur(20px);
}

</style>
""", unsafe_allow_html=True)

# ==================================================
# LOGIN PAGE
# ==================================================

if not st.session_state.logged_in:

    st.title("💸 SPENDWISE")

    mode = st.radio(
        "Choose",
        ["Login","Signup"],
        horizontal=True
    )

    username = st.text_input("Username")

    password = st.text_input(
        "Password",
        type="password"
    )

    currency = st.selectbox(
        "Currency",
        list(currencies.keys())
    )

    if mode == "Signup":

        if st.button("Create Account"):

            if username in users:

                st.error(
                    "Username Exists"
                )

            else:

                users[username] = {
                    "password":password,
                    "currency":currencies[currency]
                }

                with open(
                    USERS_FILE,
                    "w"
                ) as f:

                    json.dump(
                        users,
                        f
                    )

                st.success(
                    "Account Created"
                )

    else:

        if st.button("Login"):

            if username in users:

                if users[username]["password"] == password:

                    st.session_state.logged_in = True

                    st.session_state.user = username

                    st.rerun()

                else:

                    st.error(
                        "Wrong Password"
                    )

            else:

                st.error(
                    "User Not Found"
                )
# ==================================================
# MAIN APPLICATION
# ==================================================

else:

    current_user = st.session_state.user

    currency_symbol = users[current_user]["currency"]

    user_df = df[
        df["User"] == current_user
    ]

    # ==============================================
    # HEADER
    # ==============================================

    c1,c2 = st.columns([5,1])

    with c1:

        st.title(
            "💸 BudgetFlow Pro"
        )

        st.caption(
            f"Welcome {current_user}"
        )

    with c2:

        st.write("")

        if st.button("Logout"):

            st.session_state.logged_in = False

            st.rerun()

    # ==============================================
    # TABS
    # ==============================================

      # ==============================================
    # TABS
    # ==============================================

    tab1, tab2, tab3, tab4, tab6, tab7 = st.tabs([
        "🏠 Dashboard",
        "➕ Transactions",
        "📊 Analytics",
        "📅 Reports",
        
        "💰 Budgets",
        "⚙ Settings"
    ])

    # ==============================================
    # DASHBOARD
    # ==============================================

    with tab1:

        income = user_df[
            user_df["Type"] == "Income"
        ]["Amount"].sum()

        expense = user_df[
            user_df["Type"] == "Expense"
        ]["Amount"].sum()

        balance = income - expense

        m1,m2,m3 = st.columns(3)

        with m1:

            st.metric(
                "Income",
                f"{currency_symbol}{income:,.0f}"
            )

        with m2:

            st.metric(
                "Expense",
                f"{currency_symbol}{expense:,.0f}"
            )

        with m3:

            st.metric(
                "Balance",
                f"{currency_symbol}{balance:,.0f}"
            )

        # ==========================================
        # EXTRA KPI
        # ==========================================

        total_transactions = len(user_df)

        expense_df = user_df[
            user_df["Type"] == "Expense"
        ]

        avg_expense = 0

        if len(expense_df) > 0:

            avg_expense = (
                expense /
                len(expense_df)
            )

        highest_category = "N/A"

        if not expense_df.empty:

            highest_category = (
                expense_df
                .groupby("Category")
                ["Amount"]
                .sum()
                .idxmax()
            )

        k1,k2,k3 = st.columns(3)

        with k1:

            st.metric(
                "Transactions",
                total_transactions
            )

        with k2:

            st.metric(
                "Avg Expense",
                f"{currency_symbol}{avg_expense:,.0f}"
            )

        with k3:

            st.metric(
                "Top Category",
                highest_category
            )

        st.divider()

        # ==========================================
        # AI INSIGHTS
        # ==========================================

        st.subheader(
            "🤖 AI Insights"
        )

        if not expense_df.empty:

            top_amount = (
                expense_df
                .groupby("Category")
                ["Amount"]
                .sum()
                .max()
            )

            st.success(
                f"Highest spending category: "
                f"{highest_category}"
            )

            st.info(
                f"Spent "
                f"{currency_symbol}"
                f"{top_amount:,.0f}"
            )

            if balance > 0:

                st.success(
                    f"Current savings "
                    f"{currency_symbol}"
                    f"{balance:,.0f}"
                )

            else:

                st.warning(
                    "Expenses exceed income"
                )

        # ==========================================
        # FINANCIAL HEALTH
        # ==========================================

        st.subheader(
            "❤️ Financial Health"
        )

        health = 100

        if income > 0:

            ratio = expense / income

            if ratio > 1:

                health = 20

            elif ratio > 0.9:

                health = 40

            elif ratio > 0.8:

                health = 60

            elif ratio > 0.7:

                health = 80

        st.progress(
            health / 100
        )

        st.metric(
            "Score",
            f"{health}/100"
        )

        # ==========================================
        # PIE CHART
        # ==========================================

        if not expense_df.empty:

            category_sum = (
                expense_df
                .groupby("Category")
                ["Amount"]
                .sum()
                .reset_index()
            )

            fig = px.pie(
                category_sum,
                names="Category",
                values="Amount",
                hole=0.6
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

    # ==============================================
    # TRANSACTIONS TAB
    # ==============================================

    with tab2:

        st.subheader("➕ Add Transaction")

        transaction_date = st.date_input("Date")

        transaction_type = st.radio(
        "Type",
        ["Expense", "Income"],
        horizontal=True
    )

    selected_category = st.selectbox(
        "Category",
        categories + ["➕ Add New Category"]
    )

    if selected_category == "➕ Add New Category":
        category = st.text_input(
            "Enter New Category"
        )
    else:
        category = selected_category

    amount = st.number_input(
        "Amount",
        min_value=0.0
    )

    description = st.text_input(
        "Description"
    )

    if st.button("Save Transaction"):

        if category:

            new_row = pd.DataFrame({

                "User": [current_user],

                "Date": [
                    transaction_date.strftime(
                        "%Y-%m-%d"
                    )
                ],

                "Category": [category],

                "Amount": [amount],

                "Type": [transaction_type],

                "Description": [description]

            })

            df = pd.concat(
                [df, new_row],
                ignore_index=True
            )

            df.to_csv(
                DATA_FILE,
                index=False
            )

            st.success(
                "Transaction Added"
            )

            st.rerun()

    st.divider()

    st.subheader(
        "📋 Manage Transactions"
    )

    search_text = st.text_input(
        "🔍 Search Description"
    )

    filtered = user_df.copy()

    if search_text:

        filtered = filtered[
            filtered["Description"]
            .astype(str)
            .str.contains(
                search_text,
                case=False,
                na=False
            )
        ]

    transaction_filter = st.selectbox(
        "Filter Type",
        ["All", "Expense", "Income"]
    )

    if transaction_filter != "All":

        filtered = filtered[
            filtered["Type"]
            == transaction_filter
        ]

    st.dataframe(
        filtered,
        use_container_width=True
    )

    if not filtered.empty:

        st.subheader(
            "✏ Edit / Delete"
        )

        selected_index = st.selectbox(
            "Choose Transaction",
            filtered.index,
            format_func=lambda x:
            f"{filtered.loc[x,'Category']} | "
            f"{currency_symbol}"
            f"{filtered.loc[x,'Amount']} | "
            f"{filtered.loc[x,'Description']}"
        )

        row = df.loc[selected_index]

        edit_date = st.date_input(
            "Edit Date",
            pd.to_datetime(
                row["Date"]
            ).date()
        )

        edit_type = st.selectbox(
            "Edit Type",
            ["Expense", "Income"],
            index=0 if row["Type"] == "Expense" else 1
        )

        edit_category = st.text_input(
            "Edit Category",
            value=row["Category"]
        )

        edit_amount = st.number_input(
            "Edit Amount",
            value=float(
                row["Amount"]
            )
        )

        edit_description = st.text_input(
            "Edit Description",
            value=str(
                row["Description"]
            )
        )

        col1, col2 = st.columns(2)

        with col1:

            if st.button(
                "✅ Update Transaction"
            ):

                df.loc[
                    selected_index,
                    "Date"
                ] = edit_date.strftime(
                    "%Y-%m-%d"
                )

                df.loc[
                    selected_index,
                    "Type"
                ] = edit_type

                df.loc[
                    selected_index,
                    "Category"
                ] = edit_category

                df.loc[
                    selected_index,
                    "Amount"
                ] = edit_amount

                df.loc[
                    selected_index,
                    "Description"
                ] = edit_description

                df.to_csv(
                    DATA_FILE,
                    index=False
                )

                st.success(
                    "Updated Successfully"
                )

                st.rerun()

        with col2:

            if st.button(
                "🗑 Delete Transaction"
            ):

                df = df.drop(
                    selected_index
                )

                df.to_csv(
                    DATA_FILE,
                    index=False
                )

                st.success(
                    "Deleted Successfully"
                )

                st.rerun()
                        # ==============================================
    # DELETE TRANSACTION
    # ==============================================

    st.divider()

    if not filtered.empty:

        st.subheader(
            "🗑 Delete Transaction"
        )

        delete_id = st.selectbox(
            "Select Transaction",
            filtered.index,
            key="delete_box"
        )

        if st.button(
            "Delete Transaction"
        ):

            df = df.drop(
                delete_id
            )

            df.to_csv(
                DATA_FILE,
                index=False
            )

            st.success(
                "Deleted Successfully"
            )

            st.rerun()

    # ==============================================
    # ANALYTICS TAB
    # ==============================================

    with tab3:

        st.subheader(
            "Expense Analytics"
        )

        expense_df = user_df[
            user_df["Type"] == "Expense"
        ]

        if not expense_df.empty:

            category_expense = (
                expense_df
                .groupby("Category")
                ["Amount"]
                .sum()
                .reset_index()
            )

            fig = px.bar(
                category_expense,
                x="Category",
                y="Amount",
                text_auto=True,
                title="Category Wise Expenses"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

            fig2 = px.pie(
                category_expense,
                names="Category",
                values="Amount",
                title="Expense Distribution"
            )

            st.plotly_chart(
                fig2,
                use_container_width=True
            )

        # ==========================================
        # MONTHLY TREND
        # ==========================================

        if not user_df.empty:

            trend_df = user_df.copy()

            trend_df["Date"] = pd.to_datetime(
                trend_df["Date"]
            )

            trend_df["Month"] = (
                trend_df["Date"]
                .dt.strftime("%Y-%m")
            )

            monthly = (
                trend_df
                .groupby(
                    ["Month","Type"]
                )
                ["Amount"]
                .sum()
                .reset_index()
            )

            fig3 = px.line(
                monthly,
                x="Month",
                y="Amount",
                color="Type",
                markers=True,
                title="Income vs Expense Trend"
            )

            st.plotly_chart(
                fig3,
                use_container_width=True
            )

    # ==============================================
    # REPORT TAB
    # ==============================================

    with tab4:

        st.subheader(
            "Reports"
        )

        if not user_df.empty:

            report_df = user_df.copy()

            report_df["Date"] = pd.to_datetime(
                report_df["Date"]
            )

            report_df["Month"] = (
                report_df["Date"]
                .dt.strftime("%B")
            )

            monthly_report = (
                report_df
                .groupby(
                    ["Month","Type"]
                )
                ["Amount"]
                .sum()
                .unstack()
                .fillna(0)
            )

            monthly_report["Savings"] = (
                monthly_report.get(
                    "Income",
                    0
                )
                -
                monthly_report.get(
                    "Expense",
                    0
                )
            )

            st.dataframe(
                monthly_report,
                use_container_width=True
            )

            csv = (
                report_df
                .to_csv(
                    index=False
                )
                .encode("utf-8")
            )

            st.download_button(
                "📥 Download CSV",
                csv,
                "budget_report.csv",
                "text/csv"
            )

   
    # ==============================================
    # BUDGET TAB
    # ==============================================

    with tab6:

        st.subheader(
            "💰 Budget Limits"
        )

        category_budget = st.selectbox(
            "Category",
            categories
        )

        budget_amount = st.number_input(
            "Budget Limit",
            min_value=0.0
        )

        if st.button(
            "Save Budget"
        ):

            if current_user not in budgets:

                budgets[current_user] = {}

            budgets[current_user][
                category_budget
            ] = budget_amount

            with open(
                BUDGET_FILE,
                "w"
            ) as f:
                json.dump(
                    budgets,
                    f
                )

            st.success(
                "Budget Saved"
            )

        st.divider()

        if current_user in budgets:

            for cat,limit in budgets[
                current_user
            ].items():

                spent = (
                    expense_df[
                        expense_df[
                            "Category"
                        ] == cat
                    ]["Amount"]
                    .sum()
                )

                st.write(
                    f"{cat}"
                )

                progress = 0

                if limit > 0:

                    progress = min(
                        spent/limit,
                        1
                    )

                st.progress(
                    progress
                )

                st.write(
                    f"Spent: "
                    f"{currency_symbol}"
                    f"{spent:,.0f}"
                )

                st.write(
                    f"Budget: "
                    f"{currency_symbol}"
                    f"{limit:,.0f}"
                )

                if spent > limit:

                    st.error(
                        "Budget Exceeded"
                    )

    # ==============================================
    # SETTINGS TAB
    # ==============================================

    with tab7:

        st.subheader(
            "🏆 Achievements"
        )

        if current_user not in badges:

            badges[current_user] = []

        if balance > 10000:

            if "Saver" not in badges[
                current_user
            ]:

                badges[
                    current_user
                ].append(
                    "Saver"
                )

        if len(user_df) >= 50:

            if "Active User" not in badges[
                current_user
            ]:

                badges[
                    current_user
                ].append(
                    "Active User"
                )

        with open(
            BADGES_FILE,
            "w"
        ) as f:

            json.dump(
                badges,
                f
            )

        for badge in badges[
            current_user
        ]:

            st.success(
                f"🏅 {badge}"
            )

        st.divider()

        st.subheader(
            "Profile"
        )

        st.write(
            f"Username : "
            f"{current_user}"
        )

        st.write(
            f"Currency : "
            f"{currency_symbol}"
        )

# ==============================================
# FOOTER
# ==============================================

st.divider()

st.caption(
    "BudgetFlow Pro v2.0 🚀"
)
