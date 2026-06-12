# Code for ETL operations on Country-GDP data

# Importing the required libraries
import glob 
import pandas as pd 
import xml.etree.ElementTree as ET 
from datetime import datetime 
from bs4 import BeautifulSoup
import requests
import numpy as np
import sqlite3

log_file="code_log.txt"
url="https://web.archive.org/web/20230908091635/https://en.wikipedia.org/wiki/List_of_largest_banks"
table_attribs= ["Name", "Market cap (US$ billion)"]
csv_path="exchange_rate.csv"
load_to_csv_path="./Largest_banks_data.csv"
table_name="Largest_banks"
db_name="Banks.db"

def log_progress(message):
    ''' This function logs the mentioned message of a given stage of the
    code execution to a log file. Function returns nothing'''
    timestamp_format = '%Y-%h-%d-%H:%M:%S' # Year-Monthname-Day-Hour-Minute-Second 
    now = datetime.now() # get current timestamp 
    timestamp = now.strftime(timestamp_format) 
    with open(log_file,"a") as f: 
        f.write(timestamp + ',' + message + '\n')

def extract(url, table_attribs):
    ''' This function aims to extract the required
    information from the website and save it to a data frame. The
    function returns the data frame for further processing. '''
    html_page = requests.get(url).text
    data = BeautifulSoup(html_page, 'html.parser')
    tables = data.find_all('tbody')
    rows = tables[0].find_all('tr')
    # Lista para acumular todos los registros
    all_data = []
    
    count = 0
    for row in rows:
        if count < 10:
            col = row.find_all('td')
            if len(col) != 0:
                # Limpiar y convertir Market Cap
                market_cap_raw = col[2].get_text(strip=True)
                market_cap_clean = market_cap_raw.replace('\n', '').replace(' ', '').replace(',', '').replace('$', '').replace('B', '')
                market_cap_float = float(market_cap_clean)
                
                # Crear diccionario y agregar a la lista
                data_dict = {
                    table_attribs[0]: col[1].get_text(strip=True),
                    table_attribs[1]: market_cap_float
                }
                all_data.append(data_dict)
                count += 1
        else:
            break
    
    # Crear DataFrame a partir de la lista de diccionarios
    df = pd.DataFrame(all_data)
    # Renombrar la columna (una sola vez al final)
    df.rename(columns={'Market cap (US$ billion)': 'MC_USD_Billion'}, inplace=True)
    
    return df

def transform(df, csv_path):
    ''' This function accesses the CSV file for exchange rate
	information, and adds three columns to the data frame, each
	containing the transformed version of Market Cap column to
	respective currencies'''
    dataframe = pd.read_csv(csv_path) 
    exchange_rate = dataframe.set_index('Currency').to_dict()['Rate']
    # Ensure exchange_rate['GBP'] is always a float
    gbp_rate = float(exchange_rate['GBP'])
    df['MC_GBP_Billion'] = [np.round(x * gbp_rate, 2) for x in df['MC_USD_Billion']]

    eur_rate = float(exchange_rate['EUR'])
    df['MC_EUR_Billion'] = [np.round(x * eur_rate, 2) for x in df['MC_USD_Billion']]

    inr_rate = float(exchange_rate['INR'])
    df['MC_INR_Billion'] = [np.round(x * inr_rate, 2) for x in df['MC_USD_Billion']]
    return df

def load_to_csv(df, output_path):
    ''' This function saves the final data frame as a CSV file in
	the provided path. Function returns nothing.'''
    df.to_csv(output_path)

def load_to_db(df, sql_connection, table_name):
    ''' This function saves the final data frame to a database
	table with the provided name. Function returns nothing.'''
    df.to_sql(table_name, sql_connection, if_exists='replace', index=False)

def run_query(query_statement, sql_connection):
    ''' This function runs the query on the database table and
    prints the output on the terminal. Function returns nothing. '''
    print(pd.read_sql(query_statement, sql_connection))

''' Here, you define the required entities and call the relevant
functions in the correct order to complete the project. Note that this
portion is not inside any function.'''

#  	Preliminaries complete. Initiating ETL process 
log_progress("Preliminaries complete. Initiating ETL process") 
 
#  	Data extraction complete. Initiating Transformation process 
extracted_data = extract(url,table_attribs)
extracted_data.info()
print(extracted_data)
log_progress("Data extraction complete. Initiating Transformation process") 

#  	Data transformation complete. Initiating Loading process 
transform_data = transform(extracted_data,csv_path)
print(transform_data['MC_EUR_Billion'][4])
print(transform_data)
log_progress("Data transformation complete. Initiating Loading process") 

#  	Data saved to CSV file
load_to_csv(transform_data,load_to_csv_path)
log_progress("Data saved to CSV file")

#  	SQL Connection initiated
log_progress("SQL Connection initiated")
conn = sqlite3.connect(db_name)
transform_data.to_sql(table_name, conn, if_exists='replace', index=False)

#  	Data loaded to Database as a table, Executing queries
load_to_db(transform_data,conn,table_name)
#
log_progress("Data loaded to Database as a table, Executing queries")
print("Imprimiendo Queries")
run_query("SELECT * FROM Largest_banks",conn)
run_query("SELECT AVG(MC_GBP_Billion) FROM Largest_banks",conn)
run_query("SELECT Name name from Largest_banks LIMIT 5",conn)
#  	Process Complete
log_progress("Process Complete")

#  	Server Connection closed
conn.close()conn.close()
log_progress("Server Connection closed")
