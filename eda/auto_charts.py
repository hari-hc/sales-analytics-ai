import matplotlib.pyplot as plt
import pandas as pd

def sales_by_region_chart(df, detected_columns):

    if "region" in detected_columns and "sales" in detected_columns:

        region_col = detected_columns["region"]
        sales_col = detected_columns["sales"]

        data = df.groupby(region_col)[sales_col].sum()

        fig, ax = plt.subplots()

        data.plot(kind="bar", ax=ax)

        ax.set_title("Sales by Region")

        return fig

    return None



def sales_by_product_chart(df, detected_columns):

    if "product" in detected_columns and "sales" in detected_columns:

        product_col = detected_columns["product"]
        sales_col = detected_columns["sales"]

        data = df.groupby(product_col)[sales_col].sum()

        fig, ax = plt.subplots()

        data.plot(kind="bar", ax=ax)

        ax.set_title("Sales by Product")

        return fig

    return None



def sales_trend_chart(df, detected_columns):

    if "date" in detected_columns and "sales" in detected_columns:

        date_col = detected_columns["date"]
        sales_col = detected_columns["sales"]

        try:
            df[date_col] = pd.to_datetime(df[date_col], errors="coerce")
        except:
            pass

        data = df.groupby(date_col)[sales_col].sum()

        fig, ax = plt.subplots()

        data.plot(kind="line", ax=ax)

        ax.set_title("Sales Trend Over Time")

        return fig

    return None