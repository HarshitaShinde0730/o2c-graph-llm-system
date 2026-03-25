import pandas as pd
import os
import json

BASE_PATH = "data/sap-o2c-data"

# 🔥 CLEAN FUNCTION (IMPORTANT FIX)
def clean_dataframe(df):
    for col in df.columns:
        # agar column me dict hai → string bana do
        if df[col].apply(lambda x: isinstance(x, dict)).any():
            df[col] = df[col].astype(str)
    return df


# 🔹 Function to load JSONL files from a folder
def load_json_folder(folder_name):
    folder_path = os.path.join(BASE_PATH, folder_name)
    all_data = []

    if not os.path.exists(folder_path):
        print(f"Folder not found: {folder_path}")
        return pd.DataFrame()

    for file in os.listdir(folder_path):
        if file.endswith(".jsonl"):
            file_path = os.path.join(folder_path, file)

            with open(file_path, 'r') as f:
                for line in f:
                    try:
                        data = json.loads(line.strip())
                        all_data.append(data)
                    except:
                        continue

    df = pd.DataFrame(all_data)

    # 🔥 FIX APPLY HERE
    df = clean_dataframe(df)

    return df


# 🔹 Load all tables
def load_data():
    data = {}

    data['billing_cancellations'] = load_json_folder("billing_document_cancellations")
    data['orders'] = load_json_folder("sales_order_headers")
    data['order_items'] = load_json_folder("sales_order_items")
    data['order_schedule_line'] = load_json_folder("sales_order_schedule_lines")
    data['deliveries'] = load_json_folder("outbound_delivery_headers")
    data['delivery_items'] = load_json_folder("outbound_delivery_items")
    data['invoices'] = load_json_folder("billing_document_headers")
    data['invoice_items'] = load_json_folder("billing_document_items")
    data['payments'] = load_json_folder("payments_accounts_receivable")
    data['plant'] = load_json_folder("plants")
    data['product_description'] = load_json_folder("product_descriptions")
    data['product_plant'] = load_json_folder("product_plants")
    data['product_storage'] = load_json_folder("product_storage_locations")
    data['products'] = load_json_folder("products")
    data['customers'] = load_json_folder("business_partners")
    data['customers_address'] = load_json_folder("business_partner_addresses")
    data['customers_company'] = load_json_folder("customer_company_assignments")
    data['customers_sales'] = load_json_folder("customer_sales_area_assignments")
    data['journal'] = load_json_folder("journal_entry_items_accounts_receivable")

    return data