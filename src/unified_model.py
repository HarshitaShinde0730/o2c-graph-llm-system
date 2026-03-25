def build_unified_model(data):

    df = data['orders'].merge(
        data['order_items'],
        on="salesOrder",
        how="left",
        suffixes=('', '_item')
    )

    df = df.merge(
        data['delivery_items'],
        left_on="salesOrder",
        right_on="referenceSdDocument",
        how="left",
        suffixes=('', '_delivery')
    )

    df = df.merge(
        data['invoice_items'],
        left_on="deliveryDocument",
        right_on="referenceSdDocument",
        how="left",
        suffixes=('', '_invoiceItem')
    )

    df = df.merge(
        data['invoices'],
        on="billingDocument",
        how="left",
        suffixes=('', '_invoice')
    )

    df = df.merge(
        data['payments'],
        on="accountingDocument",
        how="left",
        suffixes=('', '_payment')
    )

    # product
    df = df.merge(
        data['products'],
        left_on="material",
        right_on="product",
        how="left",
        suffixes=('', '_product')
    )

    df = df.merge(
        data['product_description'],
        on="product",
        how="left",
        suffixes=('', '_desc')
    )

    # customer
    df = df.merge(
        data['customers'],
        left_on="soldToParty",
        right_on="customer",
        how="left",
        suffixes=('', '_cust')
    )

    # 🔥 IMPORTANT CLEAN
    df = df.drop_duplicates()

    return df