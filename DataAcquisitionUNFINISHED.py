import requests
from pathlib import Path

#New folder for raw data
output_folder = Path("raw_data")
output_folder.mkdir(exist_ok=True)

urls = {
    "neighborhood_boundaries.csv":"https://data.cityofchicago.org/api/v3/views/y6yq-dbs2/export.csv?accessType=DOWNLOAD",
    "Grocery_Stores.csv":"https://data.cityofchicago.org/resource/53t8-wyrc.csv",
    #"chicago_health.csv": INSERT,
    #"CTA_RailLines.csv": INSERT,
    #"CTA_train.csv": INSERT
}


for filename, url in urls.items():
    response = requests.get(url)
    response.raise_for_status()

    file_path = output_folder / filename

    with open(file_path, "wb") as f:
        f.write(response.content)

    print(f"Downloaded {filename}")

print("Data acquisition finished.")
