import requests
import pandas as pd
import numpy as np
from bs4 import BeautifulSoup
from datetime import datetime
import sqlite3

# Declaring file paths and variables
log_file = 'code_log.txt'
url = 'https://web.archive.org/web/20230908091635/https://en.wikipedia.org/wiki/List_of_largest_banks'
db_name = 'Banks.db'
table_name = 'Largest_banks'
csv_path = './Largest_banks_data.csv'
table_attribs = ["Bank name", "Market cap (US$ billion)"]
 
def log_progress(message):
    ''' This function logs the mentioned message of a given stage of the
    code execution to a log file. Function returns nothing'''
   
    timestamp_format = "%Y-%m-%d %H:%M:%S"
    now = datetime.now()
    timestamp = now.strftime(timestamp_format)
    log_entry = f"{timestamp} : {message}\n"
    with open(log_file, "a") as f:
        f.write(log_entry)
 
def extract(url, table_attribs, limit=25):
    """
    Extracts the required table from the webpage and returns a cleaned DataFrame.
    """

    data_list = []
    try:
        html_page = requests.get(url).text
    except requests.exceptions.RequestException as e:
        print(f"Error fetching the page: {e}")
        return pd.DataFrame()

    data = BeautifulSoup(html_page, 'html.parser')
    tables = data.find_all('tbody')
    rows = tables[0].find_all('tr')

    for row in rows[:limit]:
        col = row.find_all('td')
        if len(col) != 0:
            data_dict = {
                "Bank Name": str(col[1].get_text(strip=True)),
                "MC_USD_Billion": float(col[2].contents[0])
            }
            data_list.append(data_dict)
    
    df = pd.DataFrame(data_list)
    return df
 
def transform(df, csv_path):
    ''' Placeholder: This will add currency conversion columns
    after accessing the exchange rate CSV file. '''
 
    # Read exchange rate csv
    exchange_df = pd.read_csv(csv_path)
 
    # Convert to dictionary
    exchange_rate = exchange_df.set_index('Currency').to_dict()['Rate']
 
    # Add new columns
    df['MC_GBP_Billion'] = [np.round(x * exchange_rate['GBP'], 2) for x in df ['MC_USD_Billion']]
    df['MC_EUR_Billion'] = [np.round(x * exchange_rate['EUR'], 2) for x in df ['MC_USD_Billion']]
    df['MC_INR_Billion'] = [np.round(x * exchange_rate['INR'], 2) for x in df ['MC_USD_Billion']]
   
    # Log progress
    log_progress("Data transformation complete. Initiating Loading process")
    return df
 
def load_to_csv(df, output_path):
    df.to_csv(output_path, index = False)
    log_progress("Data saved to CSV file")

    return
 
def load_to_db(df, sql_connection, table_name):
    df.to_sql(table_name, sql_connection, if_exists = 'replace', index = False)
    log_progress("Data loaded to Database as a table")

    return
 
def run_query(query_statement, sql_connection):
    print(f"\nExecuting Query:\n{query_statement}")
    df = pd.read_sql_query(query_statement, sql_connection)
    print("Query Output:")
    print(df)
    log_progress("Query executed successfully")

    return
 
# ========== Main execution ==========
log_progress("Preliminaries complete. Initiating ETL process")

# Extract the data
df_extracted = extract(url, table_attribs)

# Transform the data
transformed_df = transform(df_extracted, "exchange_rate.csv")

# Load transformed data to CSV
load_to_csv(transformed_df, csv_path)

#Initiate SQL connection
conn = sqlite3.connect(db_name)
log_progress("SQL Connection initiated")

# Load to Database
load_to_db(transformed_df, conn, table_name)

# Close connection
conn.close()
log_progress("Server Connection closed")

# Reconnect to the database
conn = sqlite3.connect(db_name)
log_progress("SQL Connection re-initiated for queries")

# Query 1: Print entire table
run_query("SELECT * FROM Largest_banks", conn)

# Query 2: Average market cap in GBP
run_query("SELECT AVG(MC_GBP_Billion) FROM Largest_banks", conn)

# Query 3: Top 5 bank names
run_query('SELECT "Bank Name" FROM Largest_banks LIMIT 5', conn)

# Close connection
conn.close()
log_progress("Query execution complete and connection closed")

 # Print the contents of the transformed dataframe
print("Transformed DataFrame:")
print(transformed_df)
print()

# Print the market cap of the 5th largest bank in billion EUR (index 4)
print(f"Market cap of 5th largest bank in EUR: {transformed_df['MC_EUR_Billion'][4]} billion")