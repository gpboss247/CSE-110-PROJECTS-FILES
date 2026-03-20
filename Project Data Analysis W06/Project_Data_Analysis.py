"""
Author : Onaimor Godspower

class : CSE 110 W06

Program : Project Data Analysis Milestone

"""

# For Creativity i Added feature to analyze life expectancy data by country
# Users can search for a specific country and see its min, max, and average life expectancy

import csv

# open csv file
with open("life-expectancy.csv") as file:
    # skip header line of Entity,Code,Year,Life expectancy (years)
    next(file)

    # lowest and highest starts as none, empty value 

    # variables to track overall lowest and highest
    overall_lowest = None  
    overall_highest = None 
    overall_lowest_country = "" 
    overall_highest_country = ""
    overall_lowest_year = 0
    overall_highest_year = 0

    # list to store all data for processing 
    all_data = []

  
    # Year = input("Enter the Year of interest: ")

    # Read all data in file 
    for line in file:

        # splts each line into parts
        parts = line.strip()
        parts = line.split(",")

        # get information from each coloumn in the Data
        entity = parts[0]
        code = parts[1]
        year = int(parts[2])
        life_expectancy = float(parts[3]) 

        # store the data in our list
        all_data.append({"entity" : entity,
                         "code" : code,
                          "year" : year, 
                        "life_expectancy": life_expectancy, })
        
        # check if this is the first record in the data set or new one has been found
        if overall_lowest is None or life_expectancy < overall_lowest:
            overall_lowest = life_expectancy
            overall_lowest_country = entity
            overall_lowest_year = year 

            # check if a new highest has been found 
        if overall_highest is None or life_expectancy > overall_highest:
            overall_highest = life_expectancy
            overall_highest_country = entity
            overall_highest_year = year 

# Ask User for Year of interest   
year_of_interest = int(input("What is your year of interest: "))
print()

print(f"The overall maximum life expectancy is: {overall_highest} from {overall_highest_country} in {overall_highest_year} ") 
print(f"The overall minimum life expectancy is {overall_lowest} from {overall_lowest_country} in {overall_lowest_year} ")
print()

# variables for specific year analysis
year_total = 0
year_count = 0
year_minimum = None
year_maximum = None
year_minimum_country = ""
year_maximum_country = ""

# Go through all data set to find information for specific year 
for record in all_data:
    if record["year"] == year_of_interest:
        life_expect = record["life_expectancy"]
        country = record["entity"]

        # add to total for average year calculations
        year_total += life_expect
        year_count += 1

        # check for minimum in this year 
        if year_minimum is None or life_expect < year_minimum:
            year_minimum = life_expect
            year_minimum_country = country

        # check for maximum in this year 
        if year_maximum is None or life_expect > year_maximum:
            year_maximum = life_expect
            year_maximum_country = country

if year_count > 0: 
    year_average = year_total / year_count
    print(f"For the year {year_of_interest}: ")
    print(f"The average life expectancy across all countries was {year_average:.2f} ")
    print(f"The maximum life expectancy was in {year_maximum_country} with {year_maximum} ")
    print(f"The minimum life expectancy was in {year_minimum_country} with {year_minimum} ")

else:
    print(f"Sorry, No data available for the year {year_of_interest} ") 

print()

# Ask User for country of interest 
country_of_interest = input("Enter a country of interest to see its life expectancy statistics: ")

# variables for the country Analysis

country_minimum = None
country_maximum = None 
country_total = 0
country_count = 0 

# go through all data set to find information for the specific country selected 
for record in all_data:
    if record["entity"].lower() == country_of_interest.lower():
        life_expect = record["life_expectancy"]

         # add to total for average country calculations
        country_total += life_expect
        country_count += 1 


        # check for minimum 
        if country_minimum is None or life_expect < country_minimum:
            country_minimum = life_expect
            

        # check for maximum  
        if country_maximum is None or life_expect > country_maximum:
            country_maximum = life_expect
            
if country_count > 0:
    country_average = country_total / country_count 
    print()
    print(f"Life expectancy statistics for {country_of_interest}: ")
    print(f"The minimum life expectancy was: {country_minimum} ")
    print(f"The maximum life expectancy was: {country_maximum} ")
    print(f"The average life expectancy was: {country_average:.2f} ")
    print()
else:
    print(f"Sorry, No data found for {country_of_interest} ")
    print(f"Try a different country to access the records  ")
    print(f"Thank You.")



        





     


        
