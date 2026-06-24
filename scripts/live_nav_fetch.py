import requests
import pandas as pd

# AMFI Scheme Codes
schemes = {
    "HDFC Top 100 Direct": 125497,
    "SBI Bluechip": 119551,
    "ICICI Bluechip": 120503,
    "Nippon Large Cap": 118632,
    "Axis Bluechip": 119092,
    "Kotak Bluechip": 120841
}

all_data = []

for name, code in schemes.items():

    url = f"https://api.mfapi.in/mf/{code}"

    response = requests.get(url)

    if response.status_code == 200:

        data = response.json()

        meta = data.get("meta", {})
        nav_data = data.get("data", [])

        df = pd.DataFrame(nav_data)

        df["scheme_name"] = meta.get("scheme_name")
        df["scheme_code"] = code

        all_data.append(df)

        # Save individual scheme data
        df.to_csv(
            f"data/raw/{code}_nav.csv",
            index=False
        )

        print(f"{name} fetched successfully")

    else:
        print(f"Failed to fetch data for {name}")

# Create master file
master_df = pd.concat(all_data, ignore_index=True)

master_df.to_csv(
    "data/processed/nav_history_master.csv",
    index=False
)

print("Master NAV file created successfully")