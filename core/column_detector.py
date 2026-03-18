from config.column_map import COLUMN_MAP


def detect_columns(df):

    detected = {}

    for standard_name, possible_names in COLUMN_MAP.items():

        for col in df.columns:

            if col.lower() in possible_names:

                detected[standard_name] = col

    return detected