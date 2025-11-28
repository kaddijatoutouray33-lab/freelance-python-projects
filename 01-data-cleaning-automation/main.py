import pandas as pd

def clean_file(input_file, output_file):
    try:
        # Load CSV or Excel
        if input_file.endswith(".csv"):
            df = pd.read_csv(input_file)
        else:
            df = pd.read_excel(input_file)

        print("🔄 Cleaning started...")

        # 1. Remove duplicate rows
        df = df.drop_duplicates()

        # 2. Strip extra spaces
        df = df.applymap(lambda x: x.strip() if isinstance(x, str) else x)

        # 3. Standardize text columns (capitalize properly)
        for col in df.select_dtypes(include=["object"]).columns:
            df[col] = df[col].str.title()

        # 4. Fill missing values
        df = df.fillna("N/A")

        # Save cleaned version
        if output_file.endswith(".csv"):
            df.to_csv(output_file, index=False)
        else:
            df.to_excel(output_file, index=False)

        print(f"✅ Cleaning completed! File saved as: {output_file}")

    except Exception as e:
        print("❌ Error:", e)


clean_file("example.csv", "cleaned_example.csv")
