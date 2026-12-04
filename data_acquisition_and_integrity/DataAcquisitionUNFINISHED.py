import requests

urls = {
    "neighborhood_boundaries.csv":"https://data.cityofchicago.org/api/v3/views/y6yq-dbs2/export.csv?accessType=DOWNLOAD",
    "Grocery_Stores.csv":"https://data.cityofchicago.org/resource/53t8-wyrc.csv",
    #"chicago_health.csv": DOWN BELOW,
    "CTA_RailLines.csv": "https://data.cityofchicago.org/api/v3/views/xbyr-jnvx/export.csv?accessType=DOWNLOAD",
    "CTA_train.csv": "https://data.cityofchicago.org/resource/8pix-ypme.csv?$limit=50000",
    "chicago_community_areas.geojson": "https://raw.githubusercontent.com/RandomFractals/ChicagoCrimes/master/data/chicago-community-areas.geojson",
    #add 8 total links???

}


for filename, url in urls.items():
    response = requests.get(url)
    response.raise_for_status()

    with open(filename, "wb") as f:
        f.write(response.content)

    print(f"Downloaded {filename}")

url = "https://chicagohealthatlas.org/api/action/download/"

payload = {"layer":"neighborhood",
            "topics":"HCSOHSP-~2023-2024,HCSRCP-~2023-2024,UNS-~2020-2024,HCSNCP-~2023-2024,HCSHCP-~2023-2024,EKW-~2024,ICR-~2020,CHASBQJ-~2023-2024,PGS-~2026,LFA-~2019,CHAQUJH-~2023-2024,PCI-~2020-2024,POV-~2020-2024,PCT-W~2020-2024,VRLE-~2024,VRIMR-~2020-2024,POC-~2020-2024",
            "state":"",
            "within":"",
            "regions":"",
            "place_filters":"",
            "errors":"",
            "population":True,
            "lat_long":False,
            "counties":False,
            "documentation":False,
            "format":"csv",
            "insight":"",
            "benchmark":False}

r = requests.post(url, json=payload)
r.raise_for_status()

with open("chicago_health_atlas.csv", "wb") as f:
    f.write(r.content)
    
print("Downloaded chicago_health_atlas.csv")
print("Data acquisition finished.")
