import streamlit as st
from core.data_loader import load_dataset
from core.column_detector import detect_columns
from eda.auto_kpi import generate_kpis
from eda.auto_charts import sales_by_region_chart, sales_by_product_chart, sales_trend_chart
from ai.insight_engine import generate_insights
from ai.query_engine import generate_code, execute_code
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image
from reportlab.lib.styles import getSampleStyleSheet
import tempfile

st.sidebar.title("Sales Analystics AI")

st.sidebar.markdown("### Upload Data")

# STEP 3 — Upload CSV file
uploaded_file = st.sidebar.file_uploader("Upload CSV", type=["csv"])

st.sidebar.markdown("---")
st.sidebar.markdown("### About")
st.sidebar.write("AI-powered sales analysis tool")

st.markdown("<h1 style='text-align: center;'>Sales Analytics AI</h1>", unsafe_allow_html=True)
st.markdown("---")




if uploaded_file:

    # STEP 3 — Load dataset
    df = load_dataset(uploaded_file)

    if df is not None:

        st.subheader("Dataset Preview")
        st.dataframe(df.head())
       

    #STEP 4 — Column Detection
        detected_columns = detect_columns(df)

        #st.subheader("Detected Columns")
        #st.write(detected_columns)
        st.markdown("---")

    # STEP 5 — KPI Generator
        kpis = generate_kpis(df, detected_columns)

        st.subheader("Key Metrics")

        # 🔥 convert KPIs to list
        kpi_items = list(kpis.items())

        # 🔥 create columns
        col1, col2, col3 = st.columns(3)

        # assign values safely
        if len(kpi_items) > 0:
            col1.metric(kpi_items[0][0], kpi_items[0][1])

        if len(kpi_items) > 1:
            col2.metric(kpi_items[1][0], kpi_items[1][1])

        if len(kpi_items) > 2:
            col3.metric(kpi_items[2][0], kpi_items[2][1])
    
    # STEP 6 — Charts
        st.subheader("Charts")
    # STEP 6.1 — Sales by Region Chart
        region_chart = sales_by_region_chart(df, detected_columns)

        if region_chart is not None:
            st.pyplot(region_chart)
    # STEP 6.1 — Sales by Product Chart
        product_chart = sales_by_product_chart(df, detected_columns)

        if product_chart is not None:
            st.pyplot(product_chart)
    # STEP 6.2 — Sales Trend Chart
        trend_chart = sales_trend_chart(df, detected_columns)

        if trend_chart is not None:
            st.pyplot(trend_chart)
        st.markdown("---")

    # STEP 7 — AI Insights

        st.subheader("AI Insights")

        if st.button("Generate Insights"):

            insights = generate_insights(kpis, detected_columns)

            st.write(insights)
        st.markdown("---")

    # STEP 8 — AI Query System
        st.subheader("Ask Questions (AI)")

        st.write("Try questions like:")
        st.write("- Which region has highest sales?")
        st.write("- Show sales by product")
        st.write("- Compare TV and radio advertising")

        user_question = st.text_input("Ask anything about your data")

        if user_question:

            code = generate_code(user_question, df.columns)

            with st.spinner("Analyzing your data..."):
                #time.sleep(2)
                result = execute_code(code, df)

            if isinstance(result, str) and ("Error" in result or "No data" in result):

                st.warning("AI struggled, showing fallback result")

                if "region" in user_question.lower():
                    result = df.groupby(detected_columns["region"])[detected_columns["sales"]].sum()

                elif "product" in user_question.lower():
                    result = df.groupby(detected_columns["product"])[detected_columns["sales"]].sum()

            st.subheader("Analysis Result")
            st.write(result)
        st.markdown("---")
            
    # 🔥 STEP 9 — AUTO CHART FROM RESULT

    # 🔥 SMART AUTO CHART

        import matplotlib.pyplot as plt

        try:
            if hasattr(result, "plot"):

             fig, ax = plt.subplots()

                # 🔥 Detect chart type
            if "month" in user_question.lower() or "date" in user_question.lower():
                result.plot(kind="line", ax=ax)   # 📈 line chart

            elif hasattr(result, "index") and len(result) > 1:
                result.plot(kind="bar", ax=ax)    # 📊 bar chart

            else:
                result.plot(ax=ax)

            st.pyplot(fig)

        except:
            pass
      

    # STEP 10 — PDF REPORT WITH CHARTS

        if st.button("Download PDF Report"):
                
            with st.spinner("Generating report..."):

                # Create temp file
                temp_pdf = tempfile.NamedTemporaryFile(delete=False, suffix=".pdf")

                doc = SimpleDocTemplate(temp_pdf.name)
                styles = getSampleStyleSheet()

                elements = []

                # Title
                elements.append(Paragraph("AI SALES ANALYSIS REPORT", styles["Title"]))
                elements.append(Spacer(1, 10))

                # Dataset info
                elements.append(Paragraph(f"Rows: {df.shape[0]}", styles["Normal"]))
                elements.append(Paragraph(f"Columns: {df.shape[1]}", styles["Normal"]))
                elements.append(Spacer(1, 10))

                # AI Insights
                try:
                    insights_text = generate_insights(kpis, detected_columns)
                except:
                    insights_text = "Insights not available"

                elements.append(Paragraph("AI INSIGHTS", styles["Heading2"]))
                # 🔥 CLEAN AI INSIGHTS FORMATTING

            import re

            # 🔥 clean markdown
            insights_text = re.sub(r"\*\*|\*|#", "", insights_text)

            elements.append(Paragraph("AI INSIGHTS", styles["Heading2"]))
            elements.append(Spacer(1, 10))

            for line in insights_text.split("\n"):
                line = line.strip()

                if line:
                    # 🔥 add bullet
                    bullet_line = f"• {line}"
                    elements.append(Paragraph(bullet_line, styles["Normal"]))
                    elements.append(Spacer(1, 6))

            elements.append(Spacer(1, 20))
                

            # 🔥 Add charts
            import matplotlib.pyplot as plt

            charts = []

            region_chart = sales_by_region_chart(df, detected_columns)
            product_chart = sales_by_product_chart(df, detected_columns)

            charts.append(region_chart)
            charts.append(product_chart)

            for chart in charts:
                if chart is not None:
                    img_path = tempfile.NamedTemporaryFile(delete=False, suffix=".png").name
                    chart.savefig(img_path)
                    elements.append(Image(img_path, width=400, height=250))
                    elements.append(Spacer(1, 15))

            # Build PDF
            doc.build(elements)

            # Download button
            with open(temp_pdf.name, "rb") as f:
                st.download_button(
                    "Download PDF",
                    f,
                    file_name="sales_report.pdf",
                    mime="application/pdf"
                )