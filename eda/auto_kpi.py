def generate_kpis(df, detected_columns):

    kpis = {}

    if "sales" in detected_columns:

        sales_col = detected_columns["sales"]

        kpis["Total Sales"] = df[sales_col].sum()

        kpis["Average Sales"] = df[sales_col].mean()

    if "quantity" in detected_columns:

        qty_col = detected_columns["quantity"]

        kpis["Total Quantity"] = df[qty_col].sum()

    return kpis