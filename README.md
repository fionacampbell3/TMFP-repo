# TMFP-repo
# Milestone 4: Final Project Submission

## Title:

## Contributors: Fiona, Magdalena, Panth and Tina

## Summary:

## Data Profile:

## Data Quality:

## Data Cleaning:

## Findings:

## Future Work:

## Challenges:

## Reproducing:

## Licenses:

## References:



# Artifact Groups

## Data Acquisition and Integrity:

- The script for data acquisition can be found [here](https://github.com/fionacampbell3/TMFP-repo/blob/3def9f40ac194ee4e743325e5bf44abdaa727f3a/data_acquisition_and_integrity/DataAcquisition.py)
- The script for data integrity checksum can be found [here](https://github.com/fionacampbell3/TMFP-repo/blob/3def9f40ac194ee4e743325e5bf44abdaa727f3a/data_acquisition_and_integrity/DataIntegrityChecksum.py)
- The script for data integrity hash SHA_256 can be found [here](https://github.com/fionacampbell3/TMFP-repo/blob/3def9f40ac194ee4e743325e5bf44abdaa727f3a/data_acquisition_and_integrity/DataIntegrityHashSHA256.py) along with the hashes text file [here](https://github.com/fionacampbell3/TMFP-repo/blob/3def9f40ac194ee4e743325e5bf44abdaa727f3a/data_acquisition_and_integrity/hashes.txt)
- All scripts mentioned above can be found in the [data_acquisition_and_integrity](https://github.com/fionacampbell3/TMFP-repo/tree/15947f4ba3a4c37ba5ed964d522a3933c51e2788/data_acquisition_and_integrity) folder

1. The Chicago Health Dataset was accessed from the [Chicago Health Atlas site](https://chicagohealthatlas.org/). To obtain the data, we went to the “Download” tab at the lower left hand side of the home page, selected the "Community areas” layer, clicked continue, and selected the indicators (attributes) we wished to analyze. For the purpose of our analysis, we chose the following attributes: Overall health status rate, Routine checkup rate (% of adults), Uninsured rate (% of residents), Walkability Index, Grocery stores (stores), Low food access (% of residents), Worried about running out of food rate (% of adults), Per capita income, Poverty rate (% of residents), Life expectancy (years), and People of color (% of residents). We saved the file as [chicago_health.csv](https://github.com/fionacampbell3/TMFP-repo/blob/93725a522feb933f22835707799c9cc9a767749d/raw_data/chicago_health.csv).

2. The Grocery Stores dataset was accessed from the [City of Chicago Data Portal site](https://data.cityofchicago.org/Community-Economic-Development/Number-of-Grocery-Stores-per-Neighborhood-Area/693r-hjdi). To obtain this data, we selected the blue ‘Export’ button at the top right corner of the page and then selected ‘Download file,' with ‘CSV’ as the file type from the drop-down menu and saved it as [Grocery_Stores.csv](https://github.com/fionacampbell3/TMFP-repo/blob/93725a522feb933f22835707799c9cc9a767749d/raw_data/Grocery_Stores.csv). Once downloaded, we had the following attributes to choose from to analyze: ‘STORE NAME,' ‘LICENSE ID,' ‘ACCOUNT NUMBER,' ‘SQUARE FEET,' ‘BUFFER SIZE,' 'ADDRESS,' ‘ZIP CODE,' ‘COMMUNITY AREA NAME,' 'COMMUNITY AREA,' 'WARD,' ‘CENSUS TRACT,' ‘CENSUS BLOCK,' 'X COORDINATE,' 'Y COORDINATE,' 'LATITUDE,' 'LONGITUDE,' and 'LOCATION.' 

3. The Neighborhood Boundaries data set was obtained from the [official data.gov website](https://catalog.data.gov/dataset/neighborhoods_2012b), which is home to the government’s open data in the U.S. We selected the third download button titled ‘Resource 3’, to download this dataset as a CSV file and saved it as [neighborhood_boundaries.csv](https://github.com/fionacampbell3/TMFP-repo/blob/93725a522feb933f22835707799c9cc9a767749d/raw_data/neighborhood_boundaries.csv). Once exported, this dataset had the following attributes: ‘the geom’ (area map coordinates), ‘PRI_NEIGH’ (primary neighborhood name), ‘SEC_NEIGH’ (secondary neighborhood name), ‘SHAPE_AREA’ (area in square feet), and ‘SHAPE_LEN’ (length of area in feet). 

4. The CTA ‘L’ Stops dataset was accessed from the [City of Chicago Data Portal site](https://data.cityofchicago.org/d/8pix-ypme). To obtain this data, we selected the blue 'Export' button at the top right corner of the page and then selected 'Download file,' with 'CSV' as the file type from the drop-down menu, saving it as [CTA_train.csv](https://github.com/fionacampbell3/TMFP-repo/blob/93725a522feb933f22835707799c9cc9a767749d/raw_data/CTA_train.csv). Once downloaded we had the following attributes to choose from to analyze: 'STOP_ID,' 'DIRECTION_ID,' 'STOP_NAME,' 'STATION_NAME,' 'STATION_DESCRIPTIVE_NAME,' 'MAP_ID,' 'ADA,' 'RED,' 'BLUE,' 'G,' 'BRN,' 'P,' 'Y,' 'Pnk,' 'O,' and 'Location.'

5. The CTA ‘L’ Rail Lines dataset was accessed from the [City of Chicago Data Portal site](https://data.cityofchicago.org/d/xbyr-jnvx). To obtain this data, we downloaded the file and converted it to CSV, saving it as [CTA_RailLines.csv](https://github.com/fionacampbell3/TMFP-repo/blob/93725a522feb933f22835707799c9cc9a767749d/raw_data/CTA_RailLines.csv). Once exported, this dataset had the following attributes: 'X' and 'Y' (coordinates of each segment's label point), 'Z,' 'Name' (lines on the segment), 'ALT_LEGEND,' 'BRANCH,' 'DESCRIPTION' (segment description), 'Field_1,' 'LEGEND,' 'LINES,' 'OWL' (24-hour service), 'SHAPE,' 'SHAPE.LEN' (length in feet), and 'TYPE' (subway or elevated).

6. The Community Area Boundaries dataset was accessed from the [City of Chicago Data Portal site](https://data.cityofchicago.org/d/igwz-8jzy). We downloaded it as a GeoJSON file and saved it as [chicago_community_areas.geojson](https://github.com/fionacampbell3/TMFP-repo/blob/93725a522feb933f22835707799c9cc9a767749d/raw_data/chicago_community_areas.geojson). The copy in our repository came from a [GitHub mirror of the same City of Chicago file](https://raw.githubusercontent.com/RandomFractals/ChicagoCrimes/master/data/chicago-community-areas.geojson). Once downloaded, this dataset had the following attributes: 'community' (community area name), 'area_numbe' (community area number), 'shape_area' (area in square feet), 'shape_len,' and the boundary polygon of each of the 77 community areas.

## Storage and Organization:

4 folders were created in relation to the artifact groups [data acquisition & integrity](https://github.com/fionacampbell3/TMFP-repo/tree/b50faf3b3a0cf77465192f5b2db43ffedfd52383/data_acquisition_and_integrity), [data analysis and visualizations](https://github.com/fionacampbell3/TMFP-repo/tree/b50faf3b3a0cf77465192f5b2db43ffedfd52383/data_analysis_and_visualizations), [data quality and cleaning](https://github.com/fionacampbell3/TMFP-repo/tree/b50faf3b3a0cf77465192f5b2db43ffedfd52383/data_quality_and_cleaning), and [metadata and data documentation](https://github.com/fionacampbell3/TMFP-repo/tree/b50faf3b3a0cf77465192f5b2db43ffedfd52383/metadata_and_data_documentation). Aside from these, 3 other folders were created for [raw data](https://github.com/fionacampbell3/TMFP-repo/tree/b50faf3b3a0cf77465192f5b2db43ffedfd52383/raw_data), [cleaned data](https://github.com/fionacampbell3/TMFP-repo/tree/b50faf3b3a0cf77465192f5b2db43ffedfd52383/cleaned_data), and [merged data](https://github.com/fionacampbell3/TMFP-repo/tree/b50faf3b3a0cf77465192f5b2db43ffedfd52383/merged_data). Folder names were kept all lowercase with underscores represented as spaces for consistency. The merged folder includes every merged dataset version and json histories we built upon, both numbered in order starting from 1 to 4, to complete the final integrated dataset: [4_food_deserts.csv](https://github.com/fionacampbell3/TMFP-repo/blob/b50faf3b3a0cf77465192f5b2db43ffedfd52383/merged_data/4_food_deserts.csv). All 4 milestones along with the MIT license were left in the main branch of the repository for primary access.
## Data Integration Merging:

## Data Analysis and Visualization:

## Workflow Automation and Provenance:

## Metadata and Data Documentation:

