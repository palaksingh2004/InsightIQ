# Data dictionary
Source: Olist Brazilian E-Commerce Public Dataset (Kaggle).

| File | Column | Type | Meaning |
|---|---|---|---|
| orders | order_id | text | Order ID |
| orders | customer_id | text | Customer ID for this order |
| orders | order_status | text | delivered, canceled, etc. |
| orders | order_purchase_timestamp | datetime | When ordered |
| orders | order_approved_at | datetime | When payment was approved |
| orders | order_delivered_carrier_date | datetime | Handed to carrier |
| orders | order_delivered_customer_date | datetime | Delivered to customer |
| orders | order_estimated_delivery_date | datetime | Promised delivery date |
| items | order_id | text | Order ID |
| items | order_item_id | integer | Item number within the order |
| items | product_id | text | Product ID |
| items | seller_id | text | Seller ID |
| items | shipping_limit_date | datetime | Seller's shipping deadline |
| items | price | decimal | Item price (BRL) |
| items | freight_value | decimal | Shipping charge (BRL) |
| customers | customer_id | text | Links to orders |
| customers | customer_unique_id | text | Identifies the real customer |
| customers | customer_zip_code_prefix | integer | Start of ZIP code |
| customers | customer_city | text | City |
| customers | customer_state | text | State code |
| products | product_id | text | Product ID |
| products | product_category_name | text | Category (Portuguese) |
| products | product_name_lenght | decimal | Characters in name (source spelling) |
| products | product_description_lenght | decimal | Characters in description |
| products | product_photos_qty | decimal | Number of photos |
| products | product_weight_g | decimal | Weight in grams |
| products | product_length_cm | decimal | Length in cm |
| products | product_height_cm | decimal | Height in cm |
| products | product_width_cm | decimal | Width in cm |
| translation | product_category_name | text | Portuguese category |
| translation | product_category_name_english | text | English category |
