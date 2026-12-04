import requests
from pathlib import Path

urls = {
    "neighborhood_boundaries.csv":"https://data.cityofchicago.org/api/v3/views/y6yq-dbs2/export.csv?accessType=DOWNLOAD",
    "Grocery_Stores.csv":"https://data.cityofchicago.org/resource/53t8-wyrc.csv",
    #"chicago_health.csv": INSERT,
    "CTA_RailLines.csv": "https://data.cityofchicago.org/api/v3/views/xbyr-jnvx/export.csv?accessType=DOWNLOAD",
    "CTA_train.csv": "https://data.cityofchicago.org/resource/8pix-ypme.csv?$limit=50000",
    #"chicago_community_areas.geojson": "https://raw.githubusercontent.com/RandomFractals/ChicagoCrimes/master/data/chicago-community-areas.geojson",
}


for filename, url in urls.items():
    response = requests.get(url)
    response.raise_for_status()

    with open(filename, "wb") as f:
        f.write(response.content)

    print(f"Downloaded {filename}")

print("Data acquisition finished.")
