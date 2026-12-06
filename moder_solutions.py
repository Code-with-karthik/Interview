
filepath_list = [
    "s3://ingestion_layer/data/client1_promotions_202403.csv",
    "s3://ingestion_layer/data/client1_revenue_202403.csv",
    "s3://ingestion_layer/data/client1_other_expenses_202403.xlsx",
    "s3://ingestion_layer/data/client2_promotions_202403.json",
    "s3://ingestion_layer/data/client2_revenue_202403.xlsx",
    "s3://ingestion_layer/data/client2_other_expenses_202403.csv",
]

"""
expected_mapping = {
    "client1": ["promotions_202403.csv","revenue_202403.csv","other_expenses_202403.xlsx"],
    "client2": ["promotions_202403.csv","revenue_202403.csv","other_expenses_202403.xlsx"]
}
"""

expected_mapping = {}
for filepath in filepath_list:
    (buket,_,layer,data,actual_file) = filepath.split('/')
    file = []
    (client, file) = actual_file.split('_', 1)
    print(client, file)
    if not expected_mapping.get(client, None):
        expected_mapping[client] = [file]
    else:
        expected_mapping[client].append(file)

print(expected_mapping)
