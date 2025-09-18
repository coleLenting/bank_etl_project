# Banks ETL Project

A Python-based ETL (Extract, Transform, Load) pipeline that collects and processes data about the **world’s largest banks** from a Wikipedia snapshot. The project demonstrates how to extract financial data, transform it with currency conversions, and load it into multiple storage formats for further analysis.  

## 🚀 Features
- **Extract**: Scrapes bank market capitalization data from a Wikipedia archive using `requests` and `BeautifulSoup`.  
- **Transform**: Adds new columns by converting USD market cap into **GBP, EUR, and INR** using exchange rate data from a CSV file.  
- **Load**: Saves the processed dataset into:
  - A **CSV file**  
  - A **SQLite database** with SQL queries for analysis  

## 🛠️ Technologies Used
- Python  
- Pandas & NumPy  
- BeautifulSoup (Web scraping)  
- SQLite3  

## 📊 Example Queries
The project runs SQL queries such as:  
- Displaying the entire banks dataset  
- Calculating the average market cap in GBP  
- Listing the **Top 5 banks by market cap**  

## 📂 Output
- **Largest_banks_data.csv** (cleaned dataset)  
- **Banks.db** (SQLite database with `Largest_banks` table)  
- Execution logs stored in `code_log.txt`  

---
🔹 This project showcases a simple yet practical **ETL pipeline** for financial data engineering tasks.  

<img width="690" height="709" alt="Task_6_SQL" src="https://github.com/user-attachments/assets/ce822eee-4559-4d49-9d95-a67c3ebf491a" />
