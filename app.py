import streamlit as st

# Configure the dashboard
st.set_page_config(
    page_title="PaymentOps Control Tower",
    page_icon="💳",
    layout="wide"
)

# Display the dashboard heading
st.title("PaymentOps Control Tower")

st.write("Payment reconciliation monitoring dashboard")

import psycopg

# Test the connection to our PostgreSQL database.
# Connect to PostgreSQL and retrieve payment records
try:
    with psycopg.connect(
        **dict(st.secrets["postgres"])
    ) as conn:

        with conn.cursor() as cur:
            cur.execute("SELECT COUNT(*) FROM payments;")
            total_payments = cur.fetchone()[0]

        st.success("Successfully connected to PostgreSQL!")

        st.metric(
            label="Total Payments",
            value=total_payments

    
        )
        # Retrieve payment counts by status
        with conn.cursor() as cur:
            cur.execute("""
                SELECT
                    COUNT(*) FILTER (WHERE status = 'SETTLED'),
                    COUNT(*) FILTER (WHERE status = 'FAILED'),
                    COUNT(*) FILTER (WHERE status = 'PENDING')
                FROM payments;
            """)

            settled, failed, pending = cur.fetchone()

        # Display payment status KPIs
        col1, col2, col3 = st.columns(3)

        col1.metric("Settled Payments", settled)
        col2.metric("Failed Payments", failed)
        col3.metric("Pending Payments", pending)
                # Calculate reconciliation performance
        with conn.cursor() as cur:
            cur.execute("""
                SELECT
                    COUNT(*) FILTER (
                        WHERE p.status = 'SETTLED'
                    ),
                    COUNT(*) FILTER (
                        WHERE p.status = 'SETTLED'
                        AND s.payment_id IS NOT NULL
                        AND p.amount_usd = s.amount_usd
                    )
                FROM payments p
                LEFT JOIN settlements s
                    ON p.payment_id = s.payment_id;
            """)

            expected, matched = cur.fetchone()

        match_rate = (
            100 * matched / expected
            if expected else 0
        )

        st.subheader("Reconciliation Performance")

        rec1, rec2, rec3 = st.columns(3)

        rec1.metric("Expected Settlements", expected)
        rec2.metric("Matched Settlements", matched)
        rec3.metric(
            "Reconciliation Match Rate",
            f"{match_rate:.2f}%"
        )
               # Retrieve reconciliation exceptions
        with conn.cursor() as cur:
            cur.execute("""
                SELECT
                    payment_id,
                    exception_type,
                    payment_amount,
                    settlement_amount,
                    difference
                FROM vw_reconciliation_exceptions
                ORDER BY exception_type;
            """)

            columns = [column.name for column in cur.description]
            rows = cur.fetchall()

        # Convert database results into dashboard records
        exceptions = [
            dict(zip(columns, row))
            for row in rows
        ]

        # Display reconciliation exception table
        st.subheader("Reconciliation Exceptions")

                # Filter exceptions by type
        exception_types = ["All"] + sorted(
            set(item["exception_type"] for item in exceptions)
        )

        selected_type = st.selectbox(
            "Filter by Exception Type",
            exception_types
        )

        filtered_exceptions = [
            item for item in exceptions
            if selected_type == "All"
            or item["exception_type"] == selected_type
        ]

        st.dataframe(
            filtered_exceptions,
            use_container_width=True,
            hide_index=True
        )

        st.caption(
            f"{len(exceptions)} exceptions detected"
        ) 
except psycopg.Error as e:
    st.error("Could not retrieve payment data.")
    st.write(type(e).__name__)

