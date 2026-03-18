import pandas as pd

def load_dataset(file):
    try:
        df = pd.read_csv(file)

        # 🔥 SMART Month detection (supports short + full names)
        month_col = None

        for col in df.columns:
            if "month" in col.lower():
                month_col = col
                break

        if month_col:
            month_map = {
                # Short names
                'jan': 1, 'feb': 2, 'mar': 3, 'apr': 4,
                'may': 5, 'jun': 6, 'jul': 7, 'aug': 8,
                'sep': 9, 'oct': 10, 'nov': 11, 'dec': 12,

                # Full names
                'january': 1, 'february': 2, 'march': 3, 'april': 4,
                'may': 5, 'june': 6, 'july': 7, 'august': 8,
                'september': 9, 'october': 10, 'november': 11, 'december': 12
            }

            # Convert values to lowercase and map
            df['Month_num'] = (
                df[month_col]
                .astype(str)
                .str.lower()
                .map(month_map)
                .fillna(0)
            )

        return df

    except Exception as e:
        print("Error loading dataset:", e)
        return None