# TMFP-repo
# Milestone 4: Final Project Submission

## Title: Chicago Neighborhoods Food Deserts Accessibility Project

## Contributors: 

### Magdalena Trzupek
- Found research topic and external sources
- Mobilized team for regular meetings regarding project
- Developed all research questions for dataset
- Found Chicago Health dataset, Grocery Stores by Neighborhood dataset, and Neighborhood Boundaries dataset
- Chose columns and exported Chicago Health dataset
- Fully responsible for dataset profile section, describing and summarizing all datasets and their relevancy to the project
- Fully responsible for data quality (accuracy, timeliness, completeness, and consistency) sections of Chicago Health dataset, Grocery Stores by Neighborhood, and Neighborhoods Boundaries dataset
- Included links to README wherever file was references in data profile, data quality, cleaning, and merging sections
- Cleaned Chicago Health dataset via OpenRefine, fixing column titles and clarifying information
- Cleaned Neighborhood Boundaries dataset via OpenRefine, handing missing values and clarifying information
- Merged Chicago Health Dataset with merged Grocery Stores and Neighborhood Boundary dataset
- Renamed all OpenRefine history, data merge, and data cleaning file for standardization and clarity
- Cleaning final food_deserts dataset and changing all column titles to uppercase for standardization and clarity
- Fully responsible for Data Analysis and Visualization coding section, creating all visualizations and writing out all significant statistical information
- Assisted in rewriting Data Cleaning section for clarity and additional context

### Fiona Campbell
- Added MIT license to project: open-source software licensing, solidifying original copyright and permission notices for anyone that wants to use or distribute our code 
- Found and cited all licensing terms for all 4 major dataset entities used in the project 
- Cleaned grocery store dataset via OpenRefine by adding neighborhood square footage, removing unnecessary columns, cleaning title case, adding grocery store count per neighborhood, and merging conflicts
- Assisted in merging the grocery stores dataset with the Chicago Health Dataset, filling in null values with trusted sources for neighborhood square foot area
- In charge of the timeline for the project plan and status report; made sure each team had clear responsibilities and created due dates for each task to be completed  
- Created a group GitHub repository and staged all releases for submissions 
- Created a data dictionary for the final food deserts data set, containing a description of each attribute, its data type, and its original data source
- Created the metadata.json file, outlining a DCAT-US schema for metadata documentation 
- Added a future work section regarding food desert exploration in other major US cities
- Wrote reproducibility steps following how to use both 'run all' scripts to replicate the project on your local device 
- Aided in troubleshooting scripts

### Tina Huang
- Created and finalized all 4 data acquisition and integrity scripts/artifacts
- Fully responsible for organization and storage section
- Assisted in attaching and creating all 6 data visualization scripts/artifacts
- Added a future work section regarding CTA train transportation representation
- Helped with markdown formatting
- Fully responsible for the challenges section 
- Fully responsible for the pip freeze and requirement.txt for reproducibility
- Fully responsible for the run-all python script and completing workflow automation and provenance section
- Fully wrote the Data Analysis/Visualization section
- Fully wrote the Data Acquisition and Integrity programmable primary guide steps section

### Panth Shah
- Obtained the CTA datasets used throughout project
- Cleaned the CTA datasets used throughout project
- Parsed coordinates, collapsed 302 platform rows into 144 stations, and placed each station in its community area and neighborhood with point-in-polygon matching
- Merged the ‘L’ stops and ‘L’ rail lines datasets by joining them on line color (24-hour service) and on community area
- Joined the CTA table onto the combined food-deserts dataset
- Wrote the CTA parts of the data profile, quality assessment, cleaning, reproduction, data dictionary and references

## Summary:

One of the most persistent challenges surrounding America, both in urban and rural areas, is food deserts. Food deserts are geographical locations where residents have little or no access to affordable and nutritious food, often due to a lack of grocery stores and fresh produce in the neighborhood. In urban areas, this is defined as living areas where there are no groceries within a mile of the area. These food deserts often contribute to other issues such as food insecurity, health issues, and lower life expectancy and are often correlated to other socioeconomic inequalities. The city of Chicago is one of many cities that have food deserts, as food access varies dramatically across community areas. 

Our group is interested in investigating food accessibility across all 77 neighborhoods, also known as community areas, of Chicago. We intend to identify which community areas are considered to be low-food-access areas and explore the correlation between Chicago food deserts and other socioeconomic factors within those same areas. In particular, we are interested in food insecurity rates, poverty, life expectancy, routine doctor checkup rate, and percentage of residents who are POC (people of color). Socioeconomic issues in America often surround wealth inequality and race, so exploring these factors and forming connections can inform policymakers of future decisions to mitigate these gaps. Having better knowledge of these issues makes it easier to combat future, similar trends and may move us forward to coming up with solutions. 

Given this information, we have decided to deepen our understanding of the food deserts in Chicago through the following research questions: 

*1. Which specific Chicago community areas have the lowest access to grocery stores relative to population?*

*2. Are food desert community areas correlated to community areas with poorer health?*

*3. What demographic factors are similar across all food desert community areas?*

*4. How does wealth affect grocery store density?*

*5. Is there a correlation between access to public transportation and grocery store access?*

During our analysis we found many important results. First, Edison Park, the Loop, Mount Greenwood, Lake View, and Norwood Park have the lowest grocery store access of Chicago's 77 community areas. Geographically, these neighborhoods are spread across Chicago, letting us compare how food access differs between car-oriented neighborhoods on the city's edge and dense, walkable neighborhoods near downtown. We found that higher-income community areas, like Edison Park, tend to have fewer grocery stores per 10,000 residents than lower-income areas (correlation of -0.310). This could be due to greater car access, which lets residents more easily reach stores in other neighborhoods. CTA rail station density and grocery store density showed only a weak negative correlation (-0.176). There were also several relationships between low food access and health outcomes. The clearest was life expectancy (75.89 vs. 79.58 years), with a negative correlation of -0.412. Low-food-access community areas also had a higher poverty rate (23.97% vs. 17.14%), a higher percentage of people of color (80.21% vs. 71.22%), and lower income ($33,605 vs. $48,093).

Overall, there seem to be many correlations between health, income, percentage of people of color, and grocery store density. It is important to note these results are correlations, which do not necessarily imply causation. Additionally, our dataset's low food access calculation does not officially classify community areas as food deserts; instead, it serves as an indicator based on health and socioeconomic conditions.

## Data Profile:

- The raw neighborhood boundaries dataset can be found in the following box file, as it's form is too large for standard opening procedures [here](https://uofi.box.com/s/ztyjg59qzduqcerpap55h9hi6sbb62od)
- The raw grocery stores dataset can be found [here](https://github.com/fionacampbell3/TMFP-repo/blob/f718390aa919aaa37b73699f9c951f5f4a600697/raw_data/Grocery_Stores.csv) 
- The raw Chicago health dataset can be found [here](https://github.com/fionacampbell3/TMFP-repo/blob/f718390aa919aaa37b73699f9c951f5f4a600697/raw_data/chicago_health.csv) 
- The raw CTA ‘L’ stops dataset can be found [here](https://github.com/fionacampbell3/TMFP-repo/blob/f718390aa919aaa37b73699f9c951f5f4a600697/raw_data/CTA_train.csv) 
- The raw CTA Rail lines dataset can be found [here](https://github.com/fionacampbell3/TMFP-repo/blob/f718390aa919aaa37b73699f9c951f5f4a600697/raw_data/CTA_RailLines.csv) 
- The raw Chicago community areas geojson dataset can be found [here](https://github.com/fionacampbell3/TMFP-repo/blob/f718390aa919aaa37b73699f9c951f5f4a600697/raw_data/chicago_community_areas.geojson) 
- All datasets mentioned above can be found in the folder [raw_data](https://github.com/fionacampbell3/TMFP-repo/tree/b50faf3b3a0cf77465192f5b2db43ffedfd52383/raw_data)
  
### Neighborhood Boundaries
This [neighborhood boundaries dataset](https://uofi.box.com/s/ztyjg59qzduqcerpap55h9hi6sbb62od), published by data.cityofchicago.org, is a geographic dataset that includes the coordinate boundaries of 98 neighborhoods in Chicago. It is formatted in CSV, meaning it is simple, tabular data. Specific attributes include the primary neighborhood name, alternative or secondary name, the area coordinates, and the size of the neighborhood. Additionally, we are able to see when the record was last updated, allowing us to use the most relevant information as possible. This dataset provides us with the geographic foundation for comparing grocery store accessibility across various neighborhoods. While it is dated to 2012, the size and boundaries of the neighborhoods have remained the same, ensuring the dataset is still relevant. We have used this dataset to gather information on the primary 77 community areas that are located within Chicago boundaries. This dataset is found in the cleaned_data folder in the repository, named neighborhood_boundaries_cleaned.csv. However, due to large size, the accessible link is stored in a Box file. The dataset, in full form, can be easily dowloaded from the Box site by pressing the 'download' icon. The City of Chicago website permits use of this data and does not contain personal information. The website also provides a disclaimer that the information may not represent every resident in the area and may contain inaccurate or outdated information, which results in the same being true for our complete dataset. 

Citation: Neighborhoods_2012 b. (2012, December 18). Data.Gov; data.cityofchicago.org. http://catalog.data.gov/dataset/neighborhoods_2012b 

Link to raw file in repo (stored in Box file due to large size) : ‌https://uofi.box.com/s/ztyjg59qzduqcerpap55h9hi6sbb62od

Link to cleaned file in repo (stored in Box file due to large size): https://uofi.box.com/s/k7ixjrrto12gwaktpa593weq0etbfi2q

Licenses: https://www.chicago.gov/city/en/narr/foia/data_disclaimer.html

### Grocery Stores

This dataset, [Number of Grocery Stores per Neighborhood Area](https://github.com/fionacampbell3/TMFP-repo/blob/main/raw_data/Grocery_Stores.csv) by the City of Chicago database, is a geographic dataset that shows each grocery store within Chicago, as well as the community area number, address, and other location information about the store. It is presented in CSV format, a simple tabular form allowing for easy manipulation. It has 506 rows, each row representing a single grocery store in Chicago, alongside its location, license number, and community area it resides in. This dataset was last updated in 2019, so its timeliness is slightly dated, though it is still relatively accurate. This dataset was used to provide a count of all grocery stores in one particular community area, resulting in a list of community areas as well as the number of grocery stores within the area listed in the dataset. The dataset is present in the cleaned_data folder in the repository, titled grocery_stores_cleaned.csv. The City of Chicago website permits use of this data and does not contain personal information. The website also provides a disclaimer that the information may not represent every resident in the area and may contain inaccurate or outdated information, which results in the same being true for our complete dataset.

Citation: Number of Grocery Stores per Neighborhood Area | City of Chicago | Data Portal. (2018). Cityofchicago.Org. https://data.cityofchicago.org/Community-Economic-Development/Number-of-Grocery-Stores-per-Neighborhood-Area/693r-hjdi

Link to raw file in repo: https://github.com/fionacampbell3/TMFP-repo/blob/main/raw_data/Grocery_Stores.csv

Link to cleaned file in repo: https://github.com/fionacampbell3/TMFP-repo/blob/main/cleaned_data/grocery_stores_cleaned.csv

Licenses: https://www.chicago.gov/city/en/narr/foia/data_disclaimer.html

### Chicago Health Atlas

The Chicago Health Atlas is a publicly accessible data platform developed through a collaboration between the Chicago Department of Public Health and the University of Illinois Chicago School of Public Health. The platform allows users to compare health-related data across different time periods and communities throughout Chicago. The [Chicago Health](https://github.com/fionacampbell3/TMFP-repo/blob/main/raw_data/chicago_health.csv) dataset is organized into categories such as clinical care, physical environment, socioeconomic factors, health behaviors, and demographics. This information can be visualized through scatterplots, maps, charts, and tables, allowing for comparisons across various indicators. Through the platform's "Places" tab, we can specifically look into Chicago neighborhoods, providing an opportunity to integrate this information with our City of Chicago Neighborhoods dataset. This would allow us to identify neighborhoods negatively affected by health and socioeconomic factors that may contribute to limited food accessibility. Additionally, the platform features a "Chicago Neighborhood Dashboard," organized into eight pillars with indicators like neighborhood safety and life expectancy. These measures provide further insight into broader patterns of public health and community well-being over time. This data is being used according to the licensing terms provided in the Chicago Health Atlas website.

Citation: Chicago Health Atlas. (2023). Chicagohealthatlas.Org. https://chicagohealthatlas.org/

Link to raw file in repo: https://github.com/fionacampbell3/TMFP-repo/blob/main/raw_data/chicago_health.csv

Link to cleaned file in repo: https://github.com/fionacampbell3/TMFP-repo/blob/main/cleaned_data/chicago_health_cleaned.csv

Licenses: https://chicagohealthatlas.org/manage/terms/

### Transit Chicago Data (CTA) System Information List of 'L' Stops

We used two Chicago Transit Authority (CTA) datasets, both published on the City of Chicago Data Portal. They cover the 'L' rail system, which is Chicago's elevated and subway trains. One of the two are CTA – System Information – List of ‘L’ Stops [CTA_train.csv](https://github.com/fionacampbell3/TMFP-repo/blob/main/raw_data/CTA_train.csv). It is a CSV with 302 rows and 16 columns. Each row is one stop: a single platform and direction at a station, so most stations appear twice and transfer stations appear four times. Columns include a stop ID, a direction, three versions of the station name, a station ID (MAP_ID), an ADA accessibility flag, and eight true/false columns for which lines stop there (Red, Blue, Green, Brown, Purple, Yellow, Pink, Orange), and a Location column holding the latitude and longitude as text. In total it covers 144 stations.

Citation: Chicago Transit Authority. (n.d.). Open Data from the CTA. Chicago Transit Authority. https://www.transitchicago.com/data/

Link to raw file in repo: https://github.com/fionacampbell3/TMFP-repo/blob/main/raw_data/CTA_train.csv

Link to cleaned file in repo: https://github.com/fionacampbell3/TMFP-repo/blob/main/cleaned_data/cta_stations_cleaned.csv 

Licenses: https://lapi.transitchicago.com/developers/terms/

### Transit Chicago Data (CTA) 'L' Rail Lines

The 2nd CTA dataset is CTA – ‘L’ (Rail) Lines [CTA_RailLines.csv](https://github.com/fionacampbell3/TMFP-repo/blob/main/raw_data/CTA_RailLines.csv). It is a CSV with 153 rows and 14 columns. Each row is one segment of track between two stations (for example, "Fullerton to Armitage"). Columns give the lines running on the segment, the branch, whether it is subway or elevated, its length in feet, whether it has 24-hour "owl" service, and one X/Y coordinate point that labels the segment.

Citation: Chicago Transit Authority. (n.d.). Open Data from the CTA. Chicago Transit Authority. https://www.transitchicago.com/data/

Link to raw file in repo: https://github.com/fionacampbell3/TMFP-repo/blob/main/raw_data/CTA_RailLines.csv

Link to cleaned file in repo: https://github.com/fionacampbell3/TMFP-repo/blob/main/cleaned_data/cta_raillines_cleaned.csv

Licenses: https://lapi.transitchicago.com/developers/terms/

### City of Chicago – Boundaries – Community Areas

[chicago_community_areas.geojson]( https://github.com/fionacampbell3/TMFP-repo/blob/main/raw_data/chicago_community_areas.geojson) is a GeoJSON file with the boundary polygons of Chicago's 77 community areas, along with each area's number, name, and size. We added it because the Health Atlas and Grocery Stores datasets are both organized by community area, while neither CTA file says which area a station is in. With these polygons, we could place every station in its community area by its coordinates.

On the topic of ethical constraints, the CTA data describes public infrastructure and contains no personal information. Both CTA datasets and the community area boundaries are published by the City of Chicago under the Data Portal Terms of Use. These allow public use and redistribution with attribution and provide the data "as is" with no warranty. The data covers rail only, so it understates transit access in areas served mainly by buses. This data is being used according to the licensing terms provided in the CTA website, as this is a derivative work of the data provided.

Citation: Chicago Transit Authority. (n.d.). Open Data from the CTA. Chicago Transit Authority. https://www.transitchicago.com/data/

Link to raw file in repo: https://github.com/fionacampbell3/TMFP-repo/blob/main/raw_data/chicago_community_areas.geojson

Link to cleaned file in repo: https://github.com/fionacampbell3/TMFP-repo/blob/f718390aa919aaa37b73699f9c951f5f4a600697/cleaned_data/chicago_community_areas_cleaned.geojson

Licenses: https://lapi.transitchicago.com/developers/terms/

## Data Quality:

### Neighborhood Boundaries

*Accuracy:* This dataset is accurate and was tested by cross-referencing the geographic area of each neighborhood with the information available on the Chicago Cityscape website, as well as checking for missing values, data types, ranges, and consistency.

*Completeness:* The neighborhood boundaries dataset was relatively complete, with some columns having missing values and having to be filled in with another source. In particular, the dataset had 9 rows that were NULL in the “NEIGH_SHAPE” columns, resulting in our team single inputting the points from a different trusted source, Chicago Cityscape, before merging, rounding to the nearest hundred thousand. 

*Timeliness:* This dataset was relatively timely, being produced and published in 2012. The neighborhood boundaries do not change, considering they do not have legal significance and serve more as cultural boundaries, so they all remain relevant to this day.

*Consistency:* The boundaries described in this dataset are consistent with other relevant, trustworthy sources describing neighborhood boundaries in Chicago, including Chicagocityscapes.com. Cross referencing ensured the data was consistent across sources. Not all rows in this dataset were used because they fell outside of Chicago city borders, which explains why this dataset has 98 rows but our final dataset has 77.

### Grocery Stores

*Accuracy:* This dataset was accurate and tested by checking for missing values, data types, ranges, and consistency. The count did differ with the number of grocery stores per neighborhood column present in the Chicago Health dataset; however, this is due to the timeliness differences. Different reporting periods count for this discrepancy. 

*Completeness:* The Grocery Stores per Neighborhood Dataset was complete, with no explicitly or implicitly missing values in the relevant columns used in this project. 

*Timeliness:*  This dataset has some timeliness issues. This dataset is originally from 2013, which is over a decade before we found and analyzed this dataset. However, it has since been updated, last being updated in 2019. This is still 7 years old data, which may no longer reflect grocery store counts present in Chicago. This is a significant limitation, and the results in this dataset serve as a point of reference. 

*Consistency:* This dataset was tested for consistency by cross-referencing with other datasets, including the Chicago Health Atlas dataset that included a column showing the number of grocery stores in 2026 as well. While there were some differences in the number of grocery stores, they were attributed to the timelines of the dataset. Not all the data would be relevant anymore, and it more so serves as a point of reference for the number of grocery stores during this time period.


### Chicago Health
*Accuracy:* This dataset was accurate. This dataset was sourced from the Health Atlas Website, which is run by the Chicago Department of Public Health (CDPH), the Cook County Department of Public Health, the PHAME Center at UIC, and Metopio, all very highly regarded data sources known for accuracy and ethical collection methods.

*Completeness:* The Chicago Health Atlas dataset was very complete, with 100% of the rows being complete, with no explicitly or implicitly missing values in the relevant columns used in this project.

*Timeliness:* The Health Atlas Dataset has varying timeliness, all from the past decade. The most dated column in this dataset was 2019 data regarding low food access. Most data were collected between 2020 and 2024. The data points chosen are not expected to change drastically over the years, so they are still considered valuable, with the understanding that small changes can exist. The exact data collection years of each column are provided in the data dictionary.

*Consistency:* The consistency of this dataset is slightly varied, though not significantly, because several columns of data were collected at different times; they are presented underneath the same data, which may result in slight variations in the relevance of data. Things may have changed in the several-year difference of the data being collected.

### CTA
*Accuracy:* This dataset was accurate and tested by cross-referencing the coordinates as to whether they fall within the Chicago area. After matching stations to community areas, we spot-checked well-known stations to check for correctness. Both CTA datasets come straight from the CTA through the City of Chicago Data Portal, so they are an authoritative source for station locations and line service.

*Completeness:* Neither CTA file has any blank values. The data has three gaps in coverage. First, neither file has a community area or neighborhood column, so it cannot be joined to the other datasets as downloaded. We derived the key from the station coordinates. Second, the data covers the ‘L’ system but not CTA buses. 35 of the 77 community areas have no ‘L’ station, but they are not without public transit. This limits what we can conclude for those areas. Lastly, 20 stations are outside Chicago, so they have no community area. They are kept in the station file but left out of the area counts.

*Timeliness:* The ‘L’ Stops dataset was last updated on November 19, 2025, so it is current. It includes the newest station, Damen on the Green Line, which opened in 2024. The rail lines file was last updated in 2022. Rail lines rarely change, so this has little effect on our analysis. Stations planned for the future, such as the Red Line Extension, are not in either file. Of all our sources, the CTA data is among the most recent. It is newer than the 2019 grocery store data, so transit access is measured at a later point in time than grocery access.

*Consistency:* The CTA data had several consistency problems, both within the files and across our datasets. The stops file has one row per platform and direction rather than one per station, so counting rows would double-count stations. Station names are not unique either, so only the station ID (MAP_ID) reliably identifies a station. Across datasets, the Health Atlas and Grocery Stores files are organized by Chicago's 77 community areas, while the boundaries file uses 98 neighborhoods. Joining on names also fails for O’Hare due to spelling variations, so we join the CTA data on the community area number, which is the same in all three datasets. One part of the data was consistent: the 24-hour service flags in the rail-lines file agreed with each other, since every segment shared by several lines was marked 24 hours exactly when at least one of its lines ran 24 hours.

## Data Cleaning:

- The cleaned neighborhood boundaries dataset can be found [here](https://uofi.box.com/s/k7ixjrrto12gwaktpa593weq0etbfi2q) as a box file due to large size.
- The cleaned grocery stores dataset can be found [here](https://github.com/fionacampbell3/TMFP-repo/blob/f718390aa919aaa37b73699f9c951f5f4a600697/cleaned_data/grocery_stores_cleaned.csv)  
- The cleaned Chicago health dataset can be found [here](https://github.com/fionacampbell3/TMFP-repo/blob/1985f846929c053edc60d0f5f9d8cd676eb207a8/cleaned_data/chicago_health_cleaned.csv)  
- The cleaned CTA ‘L’ stops dataset can be found [here](https://github.com/fionacampbell3/TMFP-repo/blob/f718390aa919aaa37b73699f9c951f5f4a600697/cleaned_data/cta_stations_cleaned.csv)  
- The cleaned CTA Rail lines dataset can be found [here](https://github.com/fionacampbell3/TMFP-repo/blob/main/cleaned_data/cta_raillines_cleaned.csv) 
- The Chicago community areas geojson dataset can be found [here](https://github.com/fionacampbell3/TMFP-repo/blob/f718390aa919aaa37b73699f9c951f5f4a600697/cleaned_data/chicago_community_areas_cleaned.geojson)   
- All datasets mentioned above can be found in the folder [cleaned_data](https://github.com/fionacampbell3/TMFP-repo/tree/f718390aa919aaa37b73699f9c951f5f4a600697/cleaned_data) 
- The Chicago Cityscapes source can be found [here](https://www.chicagocityscape.com/maps/index.php?) 
- The JSON history file for neighborhood boundaries dataset can be found [here](https://github.com/fionacampbell3/TMFP-repo/blob/1985f846929c053edc60d0f5f9d8cd676eb207a8/data_quality_and_cleaning/history_neighborhood_cleaning.json) 
- The JSON history file for grocery stores dataset can be found [here](https://github.com/fionacampbell3/TMFP-repo/blob/1985f846929c053edc60d0f5f9d8cd676eb207a8/data_quality_and_cleaning/history_grocery_store_cleaning.json) 
- The JSON history file for Chicago health dataset can be found [here](https://github.com/fionacampbell3/TMFP-repo/blob/1985f846929c053edc60d0f5f9d8cd676eb207a8/data_quality_and_cleaning/history_health_cleaning.json) 
- The JSON history file for CTA ‘L’ stops dataset can be found [here](https://github.com/fionacampbell3/TMFP-repo/blob/1985f846929c053edc60d0f5f9d8cd676eb207a8/data_quality_and_cleaning/history_cta_stops_cleaning.json) 
- The JSON history file for CTA Rail lines dataset can be found [here](https://github.com/fionacampbell3/TMFP-repo/blob/1985f846929c053edc60d0f5f9d8cd676eb207a8/data_quality_and_cleaning/history_cta_raillines_cleaning.json) 
- The Python history file for Chicago community areas dataset can be found [here](https://github.com/fionacampbell3/TMFP-repo/blob/1985f846929c053edc60d0f5f9d8cd676eb207a8/data_quality_and_cleaning/history_cta_cleaning.py) 
- All files mentioned below the Chicago Cityscapes source can be found in the folder [data_quality_and_cleaning](https://github.com/fionacampbell3/TMFP-repo/tree/1985f846929c053edc60d0f5f9d8cd676eb207a8/data_quality_and_cleaning)

### Neighborhood Boundaries
When performing data cleaning, we started with a form of feature selection and decided that ‘the_geom’ column was not necessary. It provided longitude and latitude coordinates for each individual boundary, and we were not doing any geographical analysis that required it. The dataset also had two similar columns, called PRI_NEIGH (primary neighborhood name) and SEC_NEIGH (secondary neighborhood name). These two both had the neighborhood names; however, the secondary name had included comma-delimited qualifiers (such as “Wicker Park, West” rather than just “Wicker Park”). We decided to implement rule-based cleaning, reflecting standard domain knowledge for Chicago neighborhood naming conventions, and chose the primary neighborhood name. This column did not include redundant information, as we wanted to work with the plain neighborhood names, which ensured schema aligned with the other datasets intended to be merged with this one. Additionally, the dataset had 9 rows that were NULL in the “NEIGH_SHAPE” columns, resulting in our team single imputing the points from a different trusted source, Chicago Cityscape, before merging, rounding to the nearest hundred thousand. History of the cleaning can be found in the repo, under data_quality_and_cleaning folder, titled [history_neighborhood_cleaning.json](https://github.com/fionacampbell3/TMFP-repo/blob/main/data_quality_and_cleaning/history_neighborhood_cleaning.json)

### Grocery Stores
To clean the dataset, we did feature selection and dropped attributes not relevant to our research question: ‘Buffer Size,’ 'Ward,' ‘Census Tract,' ‘Census Block,' and ‘Account Number.' By clearing these attributes, we could put an emphasis on location- and store-title-based columns. Removing these columns reduced dimensionality and left us with the location and store-name attributes our analysis needed. Thus, we then created a ‘STORE_COUNT’ column, showing the community area name and count of grocery stores per neighborhood. This allowed us to easily see how many grocery stores existed per community and allowed for a clear calculation to be present in the final, merged dataset. This prepared us for a straightforward methodology to explore this count with visualizations as well for the overall findings. We found no semantic errors, such as invalid or contradictory values. After addressing the syntactic issues (structure and formatting), the dataset was ready for integration. The history of the cleaning can be found in the repo, under the data_quality_and_cleaning folder, titled [history_grocery_store_cleaning.json](https://github.com/fionacampbell3/TMFP-repo/blob/f718390aa919aaa37b73699f9c951f5f4a600697/data_quality_and_cleaning/history_grocery_store_cleaning.json) 

### Chicago Health Atlas
Most of the cleaning for this dataset was data type conversion. Using OpenRefine, we transformed columns, such as poverty rates and percentages, to numeric columns for easier computation for calculations and aggregations. We also performed case normalization, where we changed the ‘Name’ column to uppercase. Then we renamed column names for interpretability. Some of the column names were abbreviated, like 'LFA_2019,' so renaming this column to ‘Low food access (% of residents 2019)' allows for any user of this data to understand what the contents of the column are described in plain terms. There were no major outliers in any of these columns, nor rows that were not able to be transformed. Quality checks ensured the accuracy of the dataset, so we are able to say with confidence this source likely cleaned the data before exporting. There were no semantic errors present in the dataset from our observations. The history of the cleaning can be found in the repo, under the data_quality_and_cleaning folder, titled [history_health_cleaning.json](https://github.com/fionacampbell3/TMFP-repo/blob/1ee4102d04cea7606680a1313f0e288dd78f37d3/data_quality_and_cleaning/history_health_cleaning.json)

### CTA 
We cleaned both CTA datasets in OpenRefine. In the ‘L’ Stops dataset, we performed methods of data standardization, like transforming the location text into numeric latitude and longitude, trimming extra whitespace, and renaming unclear line columns (such as ‘Pnk’ to ‘pink’). Since each row was a platform rather than a station, we used the blank down technique to group platforms by station ID and combined their line and ADA flags, reducing 302 rows to 144 stations. We then added each station's community area and neighborhood by sending its coordinates to the City of Chicago API, which was in alignment with the sources being drawn in the other datasets, for locations of neighborhoods and grocery stores. In the ‘L’ Rail Lines dataset, we removed four redundant columns that were not adding relevant, new information to our data. For example, both of the original ‘Field_1’ and ‘LINES’ columns were reiterations of the ‘NAME’ column, so they were not needed. Then, for clarity and syntactic formatting purposes, we renamed the remaining columns and performed unit conversion to change segment lengths to miles for easier interpretation of distances. The history of the cleaning can be found in the repo, under the data_quality_and_cleaning folder, titled [history_cta_raillines_cleaning.json](https://github.com/fionacampbell3/TMFP-repo/blob/main/data_quality_and_cleaning/history_cta_raillines_cleaning.json) and [history_cta_stops_cleaning.json](https://github.com/fionacampbell3/TMFP-repo/blob/main/data_quality_and_cleaning/history_cta_stops_cleaning.json) 

## Findings:

- The python script to create all visualizations and analyses can be found [here](https://github.com/fionacampbell3/TMFP-repo/blob/cc921a6231c1018de19c5aa242b5e699af779b33/data_analysis_and_visualizations/VisualizationsFindingsScript.py)
- Visualization 1 can be found [here](https://github.com/fionacampbell3/TMFP-repo/blob/6d34c35a310c782304f5ad149d0a216c8251277b/data_analysis_and_visualizations/Visualization1.png)
- Visualization 2 can be found [here](https://github.com/fionacampbell3/TMFP-repo/blob/6d34c35a310c782304f5ad149d0a216c8251277b/data_analysis_and_visualizations/Visualization2.png)
- Visualization 3 can be found [here](https://github.com/fionacampbell3/TMFP-repo/blob/6d34c35a310c782304f5ad149d0a216c8251277b/data_analysis_and_visualizations/Visualization3.png)
- Visualization 4 can be found [here](https://github.com/fionacampbell3/TMFP-repo/blob/6d34c35a310c782304f5ad149d0a216c8251277b/data_analysis_and_visualizations/Visualization4.png)
- Visualization 5 can be found [here](https://github.com/fionacampbell3/TMFP-repo/blob/6d34c35a310c782304f5ad149d0a216c8251277b/data_analysis_and_visualizations/Visualization5.png)
- All artifacts mentioned above can be found in the folder [data_analysis_and_visualizations](https://github.com/fionacampbell3/TMFP-repo/tree/168755ad635e7c951458aed09bb13ea94cd6c12f/data_analysis_and_visualizations) 

### Research Question 1: Which specific Chicago neighborhoods have the lowest access to grocery stores relative to population?

The analysis found that Edison Park has the lowest grocery store access among the 77 Chicago community areas, with zero grocery stores recorded in 2026 despite a population of 11,521 residents. The STORE_COUNT column, which reflects 2019 data, shows it had one grocery store then, meaning access has declined. However, Edison Park is a smaller, more car-oriented neighborhood, so residents may easily drive to grocery stores in other neighborhoods. Other neighborhoods with few grocery stores relative to population include the Loop, Mount Greenwood, Lake View, and Norwood Park. Note that we compared the number of grocery stores to population rather than land area, which may also be a factor.

![Visualization 1](data_analysis_and_visualizations/Visualization1.png)

### Research Question 2: Are food desert neighborhoods correlated with neighborhoods that have poorer health?

Our analysis found several relationships between low food access and health. The strongest was with life expectancy, with a negative correlation of about -0.412, suggesting that community areas with higher low-food-access rates tended to have lower life expectancies. Low food access also had a slight negative correlation with the rate of residents reporting good overall health (-0.263). However, it had a positive correlation with routine checkup rates (0.278) and with the percentage of residents worried about running out of food (0.303), suggesting that limited food access may be correlated with greater food insecurity in these community areas.

![Visualization 2](data_analysis_and_visualizations/Visualization2.png)

### Research Question 3: What demographic factors are similar across all food desert neighborhoods?

Our team grouped the 20 community areas with the highest low-food-access rate and compared them to the other 57. The low-food-access group had a higher average poverty rate (23.97% vs. 17.14%) and a higher percentage of people of color (80.21% vs. 71.22%). These patterns suggest that areas with higher low-food-access rates also tend to face greater economic hardship, pointing to socioeconomic inequalities across Chicago neighborhoods, as shown in Figure 1 below.

![Visualization 3](data_analysis_and_visualizations/Visualization3.png)

### Research Question 4: How does wealth affect grocery store density?

The analysis found a negative correlation between per capita income and grocery store density, about -0.310. This suggests that higher-income neighborhoods tend to have fewer grocery stores per 10,000 residents than lower-income areas, so wealthier neighborhoods do not necessarily have greater grocery store density. Car access could play a role in this finding. However, this says nothing about the quality, size, affordability, or variety of the grocery stores available.

![Visualization 4](data_analysis_and_visualizations/Visualization4.png)

### Research Question 5: What is the correlation between access to public transportation and grocery store access?

The analysis found a weak negative correlation between CTA rail stations and grocery store density (about -0.176) and between CTA stations and low food access rates (about -0.254). These results suggest that community areas with more CTA stations have a slight tendency toward lower grocery store density and lower low-food-access rates. However, these correlations are weak, so transit access is not a strong indicator of food deserts in Chicago.

![Visualization 5](data_analysis_and_visualizations/Visualization5.png)

## Future Work:

The findings on Chicago's food deserts open the door to similar analysis in other major U.S. cities. By looking into cities across the country, like New York City, Los Angeles, and Houston, we can evaluate how the correlations found in Chicago hold when assessed across larger geographical spaces and what load factors are the most influential in each space. Transportation is one clear avenue that could be further explored. For example, Los Angeles and Houston are both more robustly built around cars, while New York City and Chicago have more densely walkable areas and more public transit, which contributes to higher urban living trends. We could compare how this correlates to grocery store accessibility and see the effects on the health and living standards of a range of residents to gain a more comprehensive understanding of where food deserts may exist and the demographic of people most affected. 

Another way we would want to expand this project into other areas would be to modify and build a dataset within a rural town. As mentioned previously, food deserts are classified slightly differently within rural areas, being described as areas with no grocery store access within 10 miles of a location, rather than 1 mile. This metric changes how food deserts are classified, which would be interesting to study. Additionally, this expansion would focus more on communities that do not get as much attention, as small towns do not get as much research and media coverage as larger cities, such as Chicago. In fact, there is seldom any research on food deserts within rural communities and how they affect the residents living in them. This is a relatively untapped area that would certainly benefit from study and assistance. Being able to reproduce something similar to rural areas would bring more attention to them, allowing more discussion to be had on food deserts in rural areas, and have the potential of beginning work to close these gaps all across America, not just the most densely populated areas.

In addition, subway transit and walking were the main forms of transportation represented in this project for the sake of simplicity. Many other forms of transportation such as bus transit, taxis, and biking would be a great opportunity for future research and result in a much better representation of accessibility. CTA train transit only covers around a little bit over half of the total 77 community areas of Chicago. Only using data on CTA train stops with rail lines does not capture the full picture of grocery accessibility. Our research and findings are most likely heavily underestimating accessibility levels in community areas that do not have any CTA train transit or areas that do not rely much on CTA train transit. Possible factors that are worth further analyzing for a better representation on transportation could include bike paths, car ownership rates, bus stops, public transportation usage rates, quality of public roads, Metra train stations, commute times, traffic congestion, and pedestrian safety.

## Challenges:

One of the challenges we encountered throughout the beginning of this project has been finding a more relevant grocery store dataset for Chicago. As mentioned in the “Datasets” section from Milestone 2’s Project Plan, after looking into the dataset we chose, we found that it is much more focused than products over grocery store locations and is not relevant to our project. Therefore, we found a much more relevant dataset on the number of Chicago grocery stores per neighborhood area.
Another challenge we had was the grocery store dataset not having a clear way to count the number of stores in the same neighborhood. We decided to add another column to be able to match this to the neighborhood boundary dataset and get an accurate count of how many grocery store options people have, given they are in a certain neighborhood. 

Another challenge was data acquisition with the Chicago Health Atlas dataset. All other datasets were easily acquired through GET requests or direct HTTPS CSV links. The Chicago Health Atlas dataset had neither of these. It needed a POST request with a JSON body and more extensive manual acquisition using the inspect element on the source. In addition, this dataset’s attributes were chosen customarily through the website. This made it difficult coordinating with multiple versions of the dataset that were saved and used in the shared repository for reproducibility. 

Another challenge we faced was the timeliness of the grocery store dataset. This is the most recent dataset available with this information, but it is from 2019. This means that the dataset is 7 years old, much older than the usual 5-year timeliness standard and older than the other datasets we combined. Because of this, we decided to make our first point of reference for grocery store counts be accessed from the Chicago Health Atlas dataset, as it had the same data, but from 2026, and left the grocery store count from 2019 to serve as a point of reference for past store counts vs. current. This is a more major limitation of the project, and we wish to make a disclaimer to not use the column “STORE_COUNT_2019” for current analysis, but rather compare food desert status in 2019 vs. 2026. 

Another challenge we realized was how neighborhood boundaries may differ across multiple datasets, possibly making comparisons more difficult. These differences in geographic definitions can result in mismatched boundaries, making it challenging to accurately integrate datasets and compare variables across neighborhoods. In addition, neighborhood-level analysis may hide differences in accessibility to healthy nutritious food among highly segregated areas included in a single neighborhood. We did not have a solution for this challenge other than to acknowledge the issue while moving forward with our data integration and analyses.

Another challenge we encountered was reproducibility of our project with programmed data acquisition vs. manual data acquisition. The manual way was much easier to understand, but the programmable way was crucial to understand and document for reproducibility.

## Reproducing:

### System Requirements
- MacOS/Linux/Windows
- Python 3.13 or higher
- about 100 MB of disk space
- Internet Access
- VS Code with the Python and Jupyter extensions

### Clone the Repository
- Enter **'git clone https://github.com/fionacampbell3/TMFP-repo.git'** in your terminal
- Enter **'cd TMFP-repo'** in your terminal

### Requirements
- Enter: **'python -m venv venv'** in your terminal if using Windows device
- Enter: **'python3 -m venv venv'** in your terminal if using MacOS device
- Enter: **'source venv/bin/activate'** in your terminal
- Enter: **'pip install -r requirements.txt'** in your terminal

### Run-All Scripts
Run both scripts from the main **TMFP-repo** folder. Choose one of the following options: 
### OPTION A: From Your Terminal
- Enter: **'python workflow_automation_and_provenance/1_run_all.py'** into your terminal
- Enter: **'python workflow_automation_and_provenance/2_run_all.py'** into your terminal 
- *Charts from script #2 open in separate windows*
### OPTION B: Jupyter Notebook in VS Code
- In VS Code, go to **File** → **Open Folder…** → and open the **TMFP-repo** folder
- Create a new Jupyter notebook (**File** → **New File…** → **Jupyter Notebook**) and save it inside the **TMFP-repo** folder
- Click **Select Kernel** (top right) → **Python Environments** → choose **venv** (**venv/bin/python**).
- Click the **+Code** button and run the following command: **'%run workflow_automation_and_provenance/1_run_all.py'**
- Open a new cell and run: **'%run workflow_automation_and_provenance/2_run_all.py'**
- *Charts from script #2 appear directly below the cell*

### Script Descriptions
- Run-all script #1 (**1_run_all.py**) covers data acquisition, data integrity, and data cleaning.
- Run-all script #2 (**2_run_all.py**) runs the data analysis and visualizations on the OpenRefine-cleaned output.
- More information can be found in the Workflow Automation and Provenance section below. 

### Troubleshooting
- **command not found: python**: (macOS): use **python3** to create the venv. After activating it, "python" works.
- **503 Service Unavailable** or **400 Bad Request** from data.cityofchicago.org: the City of Chicago data portal is temporarily unavailable. Wait a few minutes and run script #1 again.
- Running cells with **'venv'** requires the ipykernel package: run **pip install ipykernel** with the venv active, or click **Install** when VS Code prompts you



### Licenses:

*GitHub Code License:* 
- The code is released under the MIT license in the GitHub repository. Click the [LICENSE](https://github.com/fionacampbell3/TMFP-repo/blob/da2335ecfdbd4ca1710306935fa0b042814e210c/LICENSE) file in the main branch of the repository to see further details.

*Neighborhoods Dataset:*
- License: City of Chicago Data Portal Terms of Use (no open license specified).
- Source: City of Chicago, Neighborhoods 2012 (y6yq-dbs2), https://data.cityofchicago.org/

*Grocery Stores Dataset:*
- License: Grocery Stores-2013 (53t8-wyrc), City of Chicago Data Portal. License: unspecified; use is subject to the City of Chicago Data Portal [Terms of Use](https://www.chicago.gov/city/en/narr/foia/data_disclaimer.html)

*Chicago Health Atlas Data:*
- License: Chicago Health Atlas [Terms of Use](https://chicagohealthatlas.org/manage/terms/) (User Access Agreement, last updated May 25, 2024), Metopio Inc. / Chicago Department of Public Health. Personal and internal use only; no redistribution without permission, 

*Transit Chicago Data:* 
- License: NITA Data Hub [Terms and Conditions](https://www.transitchicago.com/terms/). May be copied and distributed; no sale or commercial use 

*Open Refine:* 
- License: [BSD 3-Clause "New" or "Revised" & CC BY 4.0](https://github.com/OpenRefine/OpenRefine/blob/master/LICENSE.txt)

*Google Colab:*
- License: [Free Tier](https://research.google.com/colaboratory/faq.html)

*VS Code:*
- Microsoft Software License: https://code.visualstudio.com/license

## References:

#### Datasets

Chicago Department of Public Health. (2023). *Chicago Health Atlas* [Data set]. https://chicagohealthatlas.org/

Chicago Transit Authority. (n.d.). *Open data from the CTA*. https://www.transitchicago.com/data/

Chicago Transit Authority. (2022). *CTA – 'L' (rail) lines* [Data set]. City of Chicago Data Portal. https://data.cityofchicago.org/d/xbyr-jnvx

Chicago Transit Authority. (2025). *CTA – System information – List of 'L' stops* [Data set]. City of Chicago Data Portal. https://data.cityofchicago.org/d/8pix-ypme

City of Chicago. (n.d.). *Boundaries – Community areas* [Data set]. City of Chicago Data Portal. https://data.cityofchicago.org/d/igwz-8jzy

City of Chicago. (2012). *Neighborhoods_2012b* [Data set]. Data.gov. https://catalog.data.gov/dataset/neighborhoods_2012b

City of Chicago. (2018). *Number of grocery stores per neighborhood area* [Data set]. City of Chicago Data Portal. https://data.cityofchicago.org/d/693r-hjdi

#### Software

Google. (n.d.). *Google Colaboratory* [Computer software]. https://colab.research.google.com/

Microsoft. (2026). *Visual Studio Code* [Computer software]. https://code.visualstudio.com/

OpenRefine. (2012). *OpenRefine* (Version 3.10.0) [Computer software]. https://openrefine.org/

# Artifact Groups

## Data Acquisition and Integrity:

- The script for data acquisition can be found [here](https://github.com/fionacampbell3/TMFP-repo/blob/3def9f40ac194ee4e743325e5bf44abdaa727f3a/data_acquisition_and_integrity/DataAcquisition.py)
- The script for data integrity checksum can be found [here](https://github.com/fionacampbell3/TMFP-repo/blob/3def9f40ac194ee4e743325e5bf44abdaa727f3a/data_acquisition_and_integrity/DataIntegrityChecksum.py)
- The script for data integrity hash SHA_256 can be found [here](https://github.com/fionacampbell3/TMFP-repo/blob/3def9f40ac194ee4e743325e5bf44abdaa727f3a/data_acquisition_and_integrity/DataIntegrityHashSHA256.py) along with the hashes text file [here](https://github.com/fionacampbell3/TMFP-repo/blob/3def9f40ac194ee4e743325e5bf44abdaa727f3a/data_acquisition_and_integrity/hashes.txt)
- All scripts mentioned above can be found in the folder [data_acquisition_and_integrity](https://github.com/fionacampbell3/TMFP-repo/tree/15947f4ba3a4c37ba5ed964d522a3933c51e2788/data_acquisition_and_integrity) 

### Programmable Steps (Primary Guide)
1. All 6 datasets are acquired through the [DataAcquisition.py](https://github.com/fionacampbell3/TMFP-repo/blob/3def9f40ac194ee4e743325e5bf44abdaa727f3a/data_acquisition_and_integrity/DataAcquisition.py) script. 5 of the datasets are easily retrievable with GET requests. The 6th dataset, chicago_health.csv, required a more complicated POST request.
2. Next, the [DataIntegrityHashSHA256.py](https://github.com/fionacampbell3/TMFP-repo/blob/3def9f40ac194ee4e743325e5bf44abdaa727f3a/data_acquisition_and_integrity/DataIntegrityHashSHA256.py) script created SHA-256 hashes for all 6 datasets. The hashes are saved in [hashes.txt](https://github.com/fionacampbell3/TMFP-repo/blob/3def9f40ac194ee4e743325e5bf44abdaa727f3a/data_acquisition_and_integrity/hashes.txt).
3. Data checksum verification is performed through the [DataIntegrityChecksum.py](https://github.com/fionacampbell3/TMFP-repo/blob/3def9f40ac194ee4e743325e5bf44abdaa727f3a/data_acquisition_and_integrity/DataIntegrityChecksum.py) script. 


### Manual Steps (Backup Guide)
1. The Chicago Health Dataset was accessed from the [Chicago Health Atlas site](https://chicagohealthatlas.org/). To obtain the data, we went to the “Download” tab at the lower left hand side of the home page, selected the "Community areas” layer, clicked continue, and selected the indicators (attributes) we wished to analyze. For the purpose of our analysis, we chose the following attributes: Overall health status rate, Routine checkup rate (% of adults), Uninsured rate (% of residents), Walkability Index, Grocery stores (stores), Low food access (% of residents), Worried about running out of food rate (% of adults), Per capita income, Poverty rate (% of residents), Life expectancy (years), and People of color (% of residents). We saved the file as [chicago_health.csv](https://github.com/fionacampbell3/TMFP-repo/blob/93725a522feb933f22835707799c9cc9a767749d/raw_data/chicago_health.csv).

2. The Grocery Stores dataset was accessed from the [City of Chicago Data Portal site](https://data.cityofchicago.org/Community-Economic-Development/Number-of-Grocery-Stores-per-Neighborhood-Area/693r-hjdi). To obtain this data, we selected the blue ‘Export’ button at the top right corner of the page and then selected ‘Download file,' with ‘CSV’ as the file type from the drop-down menu and saved it as [Grocery_Stores.csv](https://github.com/fionacampbell3/TMFP-repo/blob/93725a522feb933f22835707799c9cc9a767749d/raw_data/Grocery_Stores.csv). Once downloaded, we had the following attributes to choose from to analyze: ‘STORE NAME,' ‘LICENSE ID,' ‘ACCOUNT NUMBER,' ‘SQUARE FEET,' ‘BUFFER SIZE,' 'ADDRESS,' ‘ZIP CODE,' ‘COMMUNITY AREA NAME,' 'COMMUNITY AREA,' 'WARD,' ‘CENSUS TRACT,' ‘CENSUS BLOCK,' 'X COORDINATE,' 'Y COORDINATE,' 'LATITUDE,' 'LONGITUDE,' and 'LOCATION.' 

3. The Neighborhood Boundaries data set was obtained from the [official data.gov website](https://catalog.data.gov/dataset/neighborhoods_2012b), which is home to the government’s open data in the U.S. We selected the third download button titled ‘Resource 3’, to download this dataset as a CSV file and saved it as [neighborhood_boundaries.csv](https://github.com/fionacampbell3/TMFP-repo/blob/93725a522feb933f22835707799c9cc9a767749d/raw_data/neighborhood_boundaries.csv). Once exported, this dataset had the following attributes: ‘the geom’ (area map coordinates), ‘PRI_NEIGH’ (primary neighborhood name), ‘SEC_NEIGH’ (secondary neighborhood name), ‘SHAPE_AREA’ (area in square feet), and ‘SHAPE_LEN’ (length of area in feet). 

4. The CTA ‘L’ Stops dataset was accessed from the [City of Chicago Data Portal site](https://data.cityofchicago.org/d/8pix-ypme). To obtain this data, we selected the blue 'Export' button at the top right corner of the page and then selected 'Download file,' with 'CSV' as the file type from the drop-down menu, saving it as [CTA_train.csv](https://github.com/fionacampbell3/TMFP-repo/blob/93725a522feb933f22835707799c9cc9a767749d/raw_data/CTA_train.csv). Once downloaded we had the following attributes to choose from to analyze: 'STOP_ID,' 'DIRECTION_ID,' 'STOP_NAME,' 'STATION_NAME,' 'STATION_DESCRIPTIVE_NAME,' 'MAP_ID,' 'ADA,' 'RED,' 'BLUE,' 'G,' 'BRN,' 'P,' 'Y,' 'Pnk,' 'O,' and 'Location.'

5. The CTA ‘L’ Rail Lines dataset was accessed from the [City of Chicago Data Portal site](https://data.cityofchicago.org/d/xbyr-jnvx). To obtain this data, we downloaded the file and converted it to CSV, saving it as [CTA_RailLines.csv](https://github.com/fionacampbell3/TMFP-repo/blob/93725a522feb933f22835707799c9cc9a767749d/raw_data/CTA_RailLines.csv). Once exported, this dataset had the following attributes: 'X' and 'Y' (coordinates of each segment's label point), 'Z,' 'Name' (lines on the segment), 'ALT_LEGEND,' 'BRANCH,' 'DESCRIPTION' (segment description), 'Field_1,' 'LEGEND,' 'LINES,' 'OWL' (24-hour service), 'SHAPE,' 'SHAPE.LEN' (length in feet), and 'TYPE' (subway or elevated).

6. The Community Area Boundaries dataset was accessed from the [City of Chicago Data Portal site](https://data.cityofchicago.org/d/igwz-8jzy). We downloaded it as a GeoJSON file and saved it as [chicago_community_areas.geojson](https://github.com/fionacampbell3/TMFP-repo/blob/93725a522feb933f22835707799c9cc9a767749d/raw_data/chicago_community_areas.geojson). The copy in our repository came from a [GitHub mirror of the same City of Chicago file](https://raw.githubusercontent.com/RandomFractals/ChicagoCrimes/master/data/chicago-community-areas.geojson). Once downloaded, this dataset had the following attributes: 'community' (community area name), 'area_numbe' (community area number), 'shape_area' (area in square feet), 'shape_len,' and the boundary polygon of each of the 77 community areas.

## Storage and Organization:
- The data acquisition and integrity folder can be found [here](https://github.com/fionacampbell3/TMFP-repo/tree/b50faf3b3a0cf77465192f5b2db43ffedfd52383/data_acquisition_and_integrity)
- The data analysis and visualization folder can be found [here](https://github.com/fionacampbell3/TMFP-repo/tree/b50faf3b3a0cf77465192f5b2db43ffedfd52383/data_analysis_and_visualizations)
- The data quality and cleaning folder can be found [here](https://github.com/fionacampbell3/TMFP-repo/tree/b50faf3b3a0cf77465192f5b2db43ffedfd52383/data_quality_and_cleaning)
- The metadata and data documentation folder can be found [here](https://github.com/fionacampbell3/TMFP-repo/tree/b50faf3b3a0cf77465192f5b2db43ffedfd52383/metadata_and_data_documentation)
- The workflow automation and provenance folder can be found [here](https://github.com/fionacampbell3/TMFP-repo/tree/8717807faa554cf65037bb15f10e28ce3398a2d1/workflow_automation_and_provenance)
- The raw data folder can be found [here](https://github.com/fionacampbell3/TMFP-repo/tree/b50faf3b3a0cf77465192f5b2db43ffedfd52383/raw_data)
- The cleaned data folder can be found [here](https://github.com/fionacampbell3/TMFP-repo/tree/b50faf3b3a0cf77465192f5b2db43ffedfd52383/cleaned_data)
- The merged data folder can be found [here](https://github.com/fionacampbell3/TMFP-repo/tree/b50faf3b3a0cf77465192f5b2db43ffedfd52383/merged_data)
- The MIT license can be found [here](https://github.com/fionacampbell3/TMFP-repo/blob/5e222d47b277e8cdfdbbc4977fa5504305759634/LICENSE)
- The requirements.txt can be found [here](https://github.com/fionacampbell3/TMFP-repo/blob/6482df9e974c09c5c2edb9beb001d7797d2f0853/requirements.txt)
  
5 folders were created in relation to the artifact groups [data acquisition and integrity](https://github.com/fionacampbell3/TMFP-repo/tree/b50faf3b3a0cf77465192f5b2db43ffedfd52383/data_acquisition_and_integrity), [data analysis and visualizations](https://github.com/fionacampbell3/TMFP-repo/tree/b50faf3b3a0cf77465192f5b2db43ffedfd52383/data_analysis_and_visualizations), [data quality and cleaning](https://github.com/fionacampbell3/TMFP-repo/tree/b50faf3b3a0cf77465192f5b2db43ffedfd52383/data_quality_and_cleaning), [workflow automation and provenance](https://github.com/fionacampbell3/TMFP-repo/tree/8717807faa554cf65037bb15f10e28ce3398a2d1/workflow_automation_and_provenance),and [metadata and data documentation](https://github.com/fionacampbell3/TMFP-repo/tree/b50faf3b3a0cf77465192f5b2db43ffedfd52383/metadata_and_data_documentation). Aside from these, 3 other folders were created for [raw data](https://github.com/fionacampbell3/TMFP-repo/tree/b50faf3b3a0cf77465192f5b2db43ffedfd52383/raw_data), [cleaned data](https://github.com/fionacampbell3/TMFP-repo/tree/b50faf3b3a0cf77465192f5b2db43ffedfd52383/cleaned_data), and [merged data](https://github.com/fionacampbell3/TMFP-repo/tree/b50faf3b3a0cf77465192f5b2db43ffedfd52383/merged_data). Folder names were kept all lowercase with underscores represented as spaces for consistency. The merged folder includes every merged dataset version and json histories we built upon, both numbered in order starting from 1 to 4, to complete the final integrated dataset: [4_food_deserts.csv](https://github.com/fionacampbell3/TMFP-repo/blob/b50faf3b3a0cf77465192f5b2db43ffedfd52383/merged_data/4_food_deserts.csv). All past milestones along with the [MIT license](https://github.com/fionacampbell3/TMFP-repo/blob/5e222d47b277e8cdfdbbc4977fa5504305759634/LICENSE) and [requirements.txt](https://github.com/fionacampbell3/TMFP-repo/blob/5f9bb6bd4cf12162adcbf9e6e6d00b2fad0f8b5b/requirements.txt) were left in the main branch of the repository for primary access.

## Data Integration Merging:
- The 1st merged JSON history can be found [here](https://github.com/fionacampbell3/TMFP-repo/blob/main/merged_data/1_history_neighorhoods_grocery_merge.json)
- The 1st merged dataset can be found [here](https://github.com/fionacampbell3/TMFP-repo/blob/b50faf3b3a0cf77465192f5b2db43ffedfd52383/merged_data/1_neighborhood_grocery_merged.csv)
- The 2nd merged JSON history can be found [here](https://github.com/fionacampbell3/TMFP-repo/blob/main/merged_data/2_history_grocery_neighborhood_health_merge.json)
- The 2nd merged dataset can be found [here](https://github.com/fionacampbell3/TMFP-repo/blob/main/merged_data/2_neighborhood_boundaries_grocery_stores_chicago_health.csv)
- The 3rd merged JSON history can be found [here](https://github.com/fionacampbell3/TMFP-repo/blob/dbf1ef4d23620709a944c56a4a4ce75d299e8c7a/merged_data/3_history_cta_stations_merge.json)
- The 3rd merged dataset can be found [here](https://github.com/fionacampbell3/TMFP-repo/blob/dbf1ef4d23620709a944c56a4a4ce75d299e8c7a/merged_data/3_cta_stations_merged.csv)
- The 4th merged JSON history can be found [here](https://github.com/fionacampbell3/TMFP-repo/blob/main/merged_data/4_food_deserts_merge_clean.json)
- The 4th merged dataset can be found [here](https://github.com/fionacampbell3/TMFP-repo/blob/main/merged_data/4_food_deserts.csv)
- All artifacts mentioned above can be found in the folder [merged_data](https://github.com/fionacampbell3/TMFP-repo/tree/b50faf3b3a0cf77465192f5b2db43ffedfd52383/merged_data)

First, we merged the neighborhood_boundaries_cleaned and grocery_stores_cleaned datasets together on the neighborhood name key. We did this in order to add the column “SHAPE_AREA” from the neighborhood_boundaries_cleaned dataset into the grocery_stores_cleaned dataset. This would provide us with the area of the neighborhood, which we will then use to determine how many grocery stores there are per neighborhood. 9 of the neighborhoods in the neighborhood_boundaries_cleaned dataset were missing, so we manually imputed the square feet from the [Chicago CityScapes website](https://www.chicagocityscape.com/), a trusted site with shape_area that we could single impute. 

We then merged the datasets in Openrefine by adding a column to the grocery store dataset based on the neighborhood name columns, adding the “SHAPE_AREA” column from neighborhood_boundaries_cleaned and retitling it to "NEIGH_AREA" for clarity. History of this merge can be found [here](https://github.com/fionacampbell3/TMFP-repo/blob/main/merged_data/1_history_neighorhoods_grocery_merge.json) or in the folder merged_data. It is titled 1_history_neighborhoods_grocery_merge.json, in order to show this was the 1st merge step, as well as describe which two datasets were merged in this part. The merged dataset for this part can be found [here](https://github.com/fionacampbell3/TMFP-repo/blob/b50faf3b3a0cf77465192f5b2db43ffedfd52383/merged_data/1_neighborhood_grocery_merged.csv) or in the folder merged_data, titled 1_neighborhood_grocery_merged.csv. It is defined by the datasets merged, as well as the step.

We then merged the combined grocery store and neighborhood boundary dataset with the Chicago Health dataset. We added a column to the health dataset on the community name key again, and added the “STORE_COUNT” and “NEIGH_AREA” columns to this dataset in order to create a dataset that included how big the neighborhood is, how many stores it has, and the health information of citizens living in the neighborhood. History of this merge can be found [here](https://github.com/fionacampbell3/TMFP-repo/blob/main/merged_data/2_history_grocery_neighborhood_health_merge.json) or in the folder merged_data. It is titled 2_history_grocery_neighborhood_health_merge.json, in order to show this was the 2nd merge step, as well as describe which two datasets were merged in this part. The merged dataset for this part can be found [here](https://github.com/fionacampbell3/TMFP-repo/blob/main/merged_data/2_neighborhood_boundaries_grocery_stores_chicago_health.csv) or in the folder merged_data, titled 2_neighborhood_boundaries_grocery_stores_chicago_health.csv. It is defined by the datasets merged, as well as the step.

Next, we merged the two CTA datasets into one. This took two OpenRefine steps, and each has its own operation history. In the first step, we created a project named "cta_stations_merged" from [cta_stations_cleaned.csv](https://github.com/fionacampbell3/TMFP-repo/blob/ac2bcef16c1939cf5419fe10aa7932c0f82d73ce/cleaned_data/cta_stations_cleaned.csv) and applied the history "3_history_cta_stations_merge.json". This step joins each station to the rail lines dataset by line color. It uses rail segments that carry only one line to find which lines run 24 hours (Red and Blue), then adds a "has_24hr_service" column showing whether each station is served by one of those lines. The history can be found [here](https://github.com/fionacampbell3/TMFP-repo/blob/ac2bcef16c1939cf5419fe10aa7932c0f82d73ce/merged_data/3_history_cta_stations_merge.json), and the resulting dataset, can be found [here](https://github.com/fionacampbell3/TMFP-repo/blob/ac2bcef16c1939cf5419fe10aa7932c0f82d73ce/merged_data/3_cta_stations_merged.csv). In the second step, we created a project named "cta_combined_by_community_area" from the [City's list of community areas](https://data.cityofchicago.org/resource/igwz-8jzy.csv?$select=area_numbe,community,shape_area) and applied the history "3_history_cta_stations_merge.json". This step counts the stations and rail segments in each community area, producing one row for each of the 77 community areas. History of this merge can be found [here](https://github.com/fionacampbell3/TMFP-repo/blob/f718390aa919aaa37b73699f9c951f5f4a600697/merged_data/3_history_cta_stations_merge.json) or in the folder merged_data.  It is titled 3_history_food_deserts_merge_clean.json, in order to show this was the last merge step, as well as show that both merging and last minute cleaning occurred during this step. The merged dataset for this part can be found [here]((https://github.com/fionacampbell3/TMFP-repo/blob/f718390aa919aaa37b73699f9c951f5f4a600697/merged_data/3_cta_stations_merged.csv)) or in the folder merged_data, titled 3_cta_stations_merged.csv. It is defined by the step, as well as the fact that this merges the CTA station datasets together.

Finally, we joined the CTA data onto the combined grocery, boundaries, and health dataset. We matched on the community area number (“GEOID” from the health dataset, “community_area_num” in the CTA dataset) rather than the name, because names differ between sources (for example, "O'HARE" versus "OHARE"). This is the only time we needed to use our backup key in order to merge a dataset. We used a left join so all 77 community areas are kept, and the 35 areas with no “L” station receive zeros instead of being dropped. The final dataset, “food_deserts.csv,” has 77 rows with grocery, health, and transit information for every community area.  History of this merge can be found [here](https://github.com/fionacampbell3/TMFP-repo/blob/main/merged_data/4_food_deserts_merge_clean.json) or in the folder merged_data.  It is titled 4_history_food_deserts_merge_clean.json, in order to show this was the last merge step, as well as show that both merging and last minute cleaning occurred during this step. The merged dataset for this part can be found [here](https://github.com/fionacampbell3/TMFP-repo/blob/main/merged_data/4_food_deserts.csv) or in the folder merged_data, titled 4_food_deserts.csv. It is defined by the step, as well as the fact that this is our final dataset.

## Data Analysis and Visualization:

- The python script to create all visualizations and analyses can be found [here](https://github.com/fionacampbell3/TMFP-repo/blob/cc921a6231c1018de19c5aa242b5e699af779b33/data_analysis_and_visualizations/VisualizationsFindingsScript.py)
- Visualization 1 can be found [here](https://github.com/fionacampbell3/TMFP-repo/blob/6d34c35a310c782304f5ad149d0a216c8251277b/data_analysis_and_visualizations/Visualization1.png)
- Visualization 2 can be found [here](https://github.com/fionacampbell3/TMFP-repo/blob/6d34c35a310c782304f5ad149d0a216c8251277b/data_analysis_and_visualizations/Visualization2.png)
- Visualization 3 can be found [here](https://github.com/fionacampbell3/TMFP-repo/blob/6d34c35a310c782304f5ad149d0a216c8251277b/data_analysis_and_visualizations/Visualization3.png)
- Visualization 4 can be found [here](https://github.com/fionacampbell3/TMFP-repo/blob/6d34c35a310c782304f5ad149d0a216c8251277b/data_analysis_and_visualizations/Visualization4.png)
- Visualization 5 can be found [here](https://github.com/fionacampbell3/TMFP-repo/blob/6d34c35a310c782304f5ad149d0a216c8251277b/data_analysis_and_visualizations/Visualization5.png)
- All artifacts mentioned above can be found in the folder [data_analysis_and_visualizations](https://github.com/fionacampbell3/TMFP-repo/tree/168755ad635e7c951458aed09bb13ea94cd6c12f/data_analysis_and_visualizations) 

1. Data analysis of the 1st research question, began with creating 2 new columns in the final merged dataset [4_food_deserts.csv](https://github.com/fionacampbell3/TMFP-repo/blob/6d34c35a310c782304f5ad149d0a216c8251277b/merged_data/4_food_deserts.csv), the 1st being “Grocery_Rate” to represent the number of grocery stores per 10,000 residents by dividing the “NUMBER_OF_GROCERY_STORES” column by the “POPULATION” column, and the 2nd being “CTA_Station_Density” to represent the number of CTA rail stations per square mile by dividing the “CTA_STATION_COUNT” column by the “AREA_SQ_MI” columns. The final merged dataset was sorted in ascending order by “Grocery_Rate”, displaying the top 10 rows and only including columns “NAME”, “POPULATION”, “NUMBER_OF_GROCERY_STORES”, and “Grocery_Rate”. For [visualization 1](https://github.com/fionacampbell3/TMFP-repo/blob/6d34c35a310c782304f5ad149d0a216c8251277b/data_analysis_and_visualizations/Visualization1.png), a barplot was made with the top 10 rows with the “NAME” column as the x-axis labeled as “Community Area” and the “Grocery_Rate” column as the y-axis labeled as “Grocery Stores per 10,000 Residents”. Edison Park had the lowest grocery store rate, with 0 grocery stores per 10,000 residents based on the dataset’s grocery count. 

![Visualization 1](data_analysis_and_visualizations/Visualization1.png)

2. Data analysis for the 2nd research question began with creating a correlation matrix only including columns “LOW_FOOD_ACCESS_RATE”, “OVERALL_HEALTH_STATUS_GOOD_RATE”, “LIFE_EXPECTANCY”, “ROUTINE_CHECKUP_RATE”, and “WORRIED_ABOUT_FOOD_RATE”. The correlation matrix column “LOW_FOOD_ACCESS_RATE” was then sorted and displayed by ascending order. For [visualization 2](https://github.com/fionacampbell3/TMFP-repo/blob/6d34c35a310c782304f5ad149d0a216c8251277b/data_analysis_and_visualizations/Visualization2.png), a correlation heatmap was made in red and blue with the same 5 columns. Low food access and life expectancy had a negative correlation of approximately -0.412

![Visualization 2](data_analysis_and_visualizations/Visualization2.png)

3. Data analysis for the 3rd research question began with creating a new column “Food_Access_Group”, containing 2 categories: “Highest Low Food Access” and “Other Areas”. These 2 values were assigned based on whether each neighborhood’s “LOW_FOOD_ACCESS_RATE” value was below or above/equal to the 75th percentile “LOW_FOOD_ACCESS_RATE” cutoff value. If it was above or equal to the 75th percentile, the value assigned would be “Highest Low Food Access”. If it was below the 75th percentile, the value assigned would be “Other Areas”. We then grouped the data by “Food_Access_Group” and calculated the mean values of “POC_RATE”, “POVERTY_RATE”, “PER_CAPITA_INCOME”, and “LIFE_EXPECTANCY” for each group. We then rounded the values to 2 decimal places. For [visualization 3](https://github.com/fionacampbell3/TMFP-repo/blob/6d34c35a310c782304f5ad149d0a216c8251277b/data_analysis_and_visualizations/Visualization3.png), four barplots were made, each representing one of the four variables. Each barplot compared the mean value of that variable between the 2 categories “Other Areas” and “Highest Low Food Access”. The x-axis represented the 2 food access groups while the y-axis represented the mean value of the corresponding variable. The highest low food access group had an average poverty rate of 23.97%, compared with 17.14% in other areas.

![Visualization 3](data_analysis_and_visualizations/Visualization3.png)

4. Data analysis for the 4th research question began with calculating the correlation coefficient between income and grocery store density by using the “PER_CAPITA_INCOME” and “Grocery_Rate” columns. We then rounded the value to 3 decimal places. Next, we analyzed and compared the average grocery store density in lower and higher income areas by creating a new “Income_Group” column containing 2 categories: “Higher Income” and “Lower Income”. These 2 values were assigned based on whether each area’s “PER_CAPITA_INCOME” value was below or above/equal to the 50th percentile “PER_CAPITA_INCOME” cutoff value. If it was above or equal to the median (50th percentile), the value assigned would be “Higher Income”. If it was below the median, the value assigned would be “Lower Income”. We then grouped by “Income_Group” and calculated the means for “PER_CAPITA_INCOME” and “Grocery_Rate” for each group (Higher Income and Lower Income) for comparison. The lower income group’s grocery rate was 2.6 while the higher income group’s grocery rate was 1.8. For [visualization 4](https://github.com/fionacampbell3/TMFP-repo/blob/6d34c35a310c782304f5ad149d0a216c8251277b/data_analysis_and_visualizations/Visualization4.png), a scatterplot was made, showing income and grocery store density, with the x-axis as “PER_CAPITA_INCOME” and the y-axis as “Grocery_Rate”. Per capita income and grocery store density have a negative correlation of approximately -0.31. 

![Visualization 4](data_analysis_and_visualizations/Visualization4.png)

5. Data analysis for the 5th research question began with calculating the correlation coefficient between CTA station density and grocery access by using the “CTA_Station_Density” and “Grocery_Rate” columns. The correlation coefficient between CTA station density and low food access was also found by using the “CTA_Station_Density” and “LOW_FOOD_ACCESS_RATE” columns. Both correlation coefficients were rounded to 3 decimal places. The CTA grocery correlation coefficient was -0.176 while the CTA food correlation coefficient was -0.254. For [visualization 5](https://github.com/fionacampbell3/TMFP-repo/blob/6d34c35a310c782304f5ad149d0a216c8251277b/data_analysis_and_visualizations/Visualization5.png), a scatterplot was made showing CTA rail access and grocery store access, with the x-axis as “CTA_Station_Density” and the y-axis as “Grocery Rate”. 

![Visualization 5](data_analysis_and_visualizations/Visualization5.png)


## Workflow Automation and Provenance:
- The 1st run-all python script to can be found [here](https://github.com/fionacampbell3/TMFP-repo/blob/5f9bb6bd4cf12162adcbf9e6e6d00b2fad0f8b5b/workflow_automation_and_provenance/1_run_all.py)
- The 2nd run-all python script can be found [here](https://github.com/fionacampbell3/TMFP-repo/blob/5f9bb6bd4cf12162adcbf9e6e6d00b2fad0f8b5b/workflow_automation_and_provenance/2_run_all.py) 
- All scripts mentioned above can be found in the folder [workflow_automation_and_provenance](https://github.com/fionacampbell3/TMFP-repo/tree/7f63bcc9d7ab1829bc7f5688d9761d6f0c004f4b/workflow_automation_and_provenance) 

The first workflow automation script covers data acquisition through data cleaning. The following scripts are ran in order: [DataAcquisition.py](https://github.com/fionacampbell3/TMFP-repo/blob/7f63bcc9d7ab1829bc7f5688d9761d6f0c004f4b/data_acquisition_and_integrity/DataAcquisition.py), [DataIntegrityHashSHA256.py](https://github.com/fionacampbell3/TMFP-repo/blob/7f63bcc9d7ab1829bc7f5688d9761d6f0c004f4b/data_acquisition_and_integrity/DataIntegrityHashSHA256.py), [DataIntegrityChecksum.py](https://github.com/fionacampbell3/TMFP-repo/blob/7f63bcc9d7ab1829bc7f5688d9761d6f0c004f4b/data_acquisition_and_integrity/DataIntegrityChecksum.py), and [history_cta_cleaning.py](https://github.com/fionacampbell3/TMFP-repo/blob/7f63bcc9d7ab1829bc7f5688d9761d6f0c004f4b/data_quality_and_cleaning/history_cta_cleaning.py). The rest of data cleaning and merging are completely covered in the OpenRefine JSON history files. The second workflow automation script covers the cleaned OpenRefine output through data analysis. The following script is ran: [VisualizationsFindingsScript.py](https://github.com/fionacampbell3/TMFP-repo/blob/7f63bcc9d7ab1829bc7f5688d9761d6f0c004f4b/data_analysis_and_visualizations/VisualizationsFindingsScript.py)

## Metadata and Data Documentation:
- The data dictionary can be found [here](https://github.com/fionacampbell3/TMFP-repo/blob/f2c87e6ee3dca403844785f5ec35c4952bdd46d8/metadata_and_data_documentation/datadictionary.md)
- The metadata documentation following DCAT standards can be found [here](https://github.com/fionacampbell3/TMFP-repo/blob/f2c87e6ee3dca403844785f5ec35c4952bdd46d8/metadata_and_data_documentation/metadata.json)
- All artifacts mentioned above can be found in the folder [metadata_and_data_documentation](https://github.com/fionacampbell3/TMFP-repo/tree/f2c87e6ee3dca403844785f5ec35c4952bdd46d8/metadata_and_data_documentation)

| Column Name | Description | Data Type | Original Dataset |
| :---- | :---- | :---- | :---- |
| LAYER | Geographic layer | Text (String) | [Chicago Health](https://github.com/fionacampbell3/TMFP-repo/blob/main/cleaned_data/chicago_health_cleaned.csv) |
| NAME | Primary neighborhood name | Text (String) | [Chicago Health](https://github.com/fionacampbell3/TMFP-repo/blob/main/cleaned_data/chicago_health_cleaned.csv) |
| STORE\_COUNT\_2019 | Number of grocery stores in the given neighborhood | Number (Int) | [Grocery Stores](https://github.com/fionacampbell3/TMFP-repo/blob/main/cleaned_data/grocery_stores_cleaned.csv) |
| NEIGH\_AREA | Area of neighborhood in square feet | Number (Double) | [Neighborhood Boundaries](https://github.com/fionacampbell3/TMFP-repo/blob/main/cleaned_data/neighborhood_boundaries_cleaned.csv) |
| GEOID | A number representing a particular community area, serving as a backup key | Number (Int) | [Chicago Health](https://github.com/fionacampbell3/TMFP-repo/blob/main/cleaned_data/chicago_health_cleaned.csv) |
| POPULATION | Average population over the time period. | Number (Int) | [Chicago Health](https://github.com/fionacampbell3/TMFP-repo/blob/main/cleaned_data/chicago_health_cleaned.csv) |
| OVERALL\_HEALTH\_STATUS\_GOOD\_RATE | Percent of adults who reported that their overall health is good, very good, or excellent (% of adults, 2023-2024) | Number (Double) | [Chicago Health](https://github.com/fionacampbell3/TMFP-repo/blob/main/cleaned_data/chicago_health_cleaned.csv) |
| ROUTINE\_CHECKUP\_RATE | Percent of adults who visited a doctor or health care provider for a routine checkup in the past year. (% of adults, 2023-2024 edit) | Number (Double) | [Chicago Health](https://github.com/fionacampbell3/TMFP-repo/blob/main/cleaned_data/chicago_health_cleaned.csv) |
| UNINSURED\_RATE | Percent of residents without health insurance (% of residents), 2020-2024 edit | Number (Double) | [Chicago Health](https://github.com/fionacampbell3/TMFP-repo/blob/main/cleaned_data/chicago_health_cleaned.csv) |
| WALKABILITY\_INDEX | A ranking of an area's walkability, based on intersection density, proximity to transit, diversity of businesses, and density of housing. Values range from 1 to 20 with 20 being most walkable. 2024 edit | Number (Double) | [Chicago Health](https://github.com/fionacampbell3/TMFP-repo/blob/main/cleaned_data/chicago_health_cleaned.csv) |
| STORE\_COUNT\_2026 | The number of grocery stores in an area, 2026 | Number (Int) | [Chicago Health](https://github.com/fionacampbell3/TMFP-repo/blob/main/cleaned_data/chicago_health_cleaned.csv) |
| LOW\_FOOD\_ACCESS\_RATE | Percent of residents who have low access to food, defined solely by distance: further than 1/2 mile from the nearest supermarket in an urban area, or further than 10 miles in a rural area. (% of residents), 2019 | Number (Double) | [Chicago Health](https://github.com/fionacampbell3/TMFP-repo/blob/main/cleaned_data/chicago_health_cleaned.csv) |
| WORRIED\_ABOUT\_FOOD\_RATE | Percent of residents who were at least sometimes worried food would run out before able to buy more for their household in the past 12 months, reported by Healthy Chicago Survey. (% of adults), 2023-2024 | Number (Double) | [Chicago Health](https://github.com/fionacampbell3/TMFP-repo/blob/main/cleaned_data/chicago_health_cleaned.csv) |
| PER\_CAPITA\_INCOME | Income in the past 12 months. 2020-2024 | Number (Double) | [Chicago Health](https://github.com/fionacampbell3/TMFP-repo/blob/main/cleaned_data/chicago_health_cleaned.csv) |
| POVERTY\_RATE | Percent of residents in families that are in poverty (below the federal poverty level). (% of residents), 2020-2024 | Number (Double) | [Chicago Health](https://github.com/fionacampbell3/TMFP-repo/blob/main/cleaned_data/chicago_health_cleaned.csv) |
| LIFE\_EXPECTANCY | The average number of years a person may expect to live; (years), 2024 | Number (Double) | [Chicago Health](https://github.com/fionacampbell3/TMFP-repo/blob/main/cleaned_data/chicago_health_cleaned.csv) |
| POC\_RATE | Percent of residents that are not non-Hispanic white (people of color). (% of residents), 2020-2024 | Number (Double) | [Chicago Health](https://github.com/fionacampbell3/TMFP-repo/blob/main/cleaned_data/chicago_health_cleaned.csv) |
| AREA\_SQ\_MI | Area of the community area in square miles | Number (Double) | [CTA 'L' Rail Lines](https://github.com/fionacampbell3/TMFP-repo/blob/main/cleaned_data/cta_raillines_cleaned.csv) |
| CTA\_STATION\_COUNT | Number of CTA 'L' stations inside the community area | Number (Int) | [CTA 'L' Stops](https://github.com/fionacampbell3/TMFP-repo/blob/main/cleaned_data/cta_stations_cleaned.csv) |
| CTA\_ADA\_STATION\_COUNT | Number of those stations that are ADA (wheelchair) accessible | Number (Int) | [CTA 'L' Stops](https://github.com/fionacampbell3/TMFP-repo/blob/main/cleaned_data/cta_stations_cleaned.csv) |
| CTA\_24HR\_STATION\_COUNT | Number of those stations served by a 24-hour line (Red or Blue) | Number (Int) | [CTA 'L' Stops \+ 'L' Rail Lines](https://github.com/fionacampbell3/TMFP-repo/blob/main/cleaned_data/cta_stations_cleaned.csv) |
| CTA\_LINES\_SERVED | 'L' lines with a station in the area, e.g. "Red, Purple" | Text (String) | [CTA 'L' Stops](https://github.com/fionacampbell3/TMFP-repo/blob/main/cleaned_data/cta_stations_cleaned.csv) |
| CTA\_LINES\_COUNT | Number of different 'L' lines with a station in the area | Number (Int) | [CTA 'L' Stops](https://github.com/fionacampbell3/TMFP-repo/blob/main/cleaned_data/cta_stations_cleaned.csv) |
| RAIL\_SEGMENT\_COUNT | Number of rail-line segments whose label point falls in the area | Number (Int) | [CTA 'L' Rail Lines](https://github.com/fionacampbell3/TMFP-repo/blob/main/cleaned_data/cta_raillines_cleaned.csv) |
| RAIL\_MILES\_APPROX | Approximate miles of 'L' track in the area (each segment's full length is counted where its label point falls) | Number (Double) | [CTA 'L' Rail Lines](https://github.com/fionacampbell3/TMFP-repo/blob/main/cleaned_data/cta_raillines_cleaned.csv) |
| RAIL\_HAS\_SUBWAY | Whether any of the area's rail segments is subway | Boolean | [CTA 'L' Rail Lines](https://github.com/fionacampbell3/TMFP-repo/blob/main/cleaned_data/cta_raillines_cleaned.csv) |
| HAS\_CTA\_RAIL\_STATION | Whether the area has at least one 'L' station | Boolean | [CTA 'L' Stops](https://github.com/fionacampbell3/TMFP-repo/blob/main/cleaned_data/cta_stations_cleaned.csv) |
| RAIL\_PASSES\_NO\_STATION | Whether tracks run through the area but there is no station to board at | Boolean | [CTA 'L' Stops \+ 'L' Rail Lines](https://github.com/fionacampbell3/TMFP-repo/blob/main/cleaned_data/cta_stations_cleaned.csv) |


