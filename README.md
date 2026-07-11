# ETL Pipeline Project

This is an ETL pipeline project created for the i2i Academy Internship Program. It extracts and cleans basic book data using Python and Pandas, and connects to a Dockerized PostgreSQL database.

---

## 📌 Project Overview

The pipeline follows three main steps:
* **Extract:** Scrapes book information (Title, Price, Availability) from `books.toscrape.com` using `BeautifulSoup` and `Requests`.
* **Transform:** Cleans the raw data using `Pandas`. It converts string prices to float values, transforms availability text to boolean, and adds an execution timestamp.
* **Load:** Inserts the cleaned data into a PostgreSQL database. It uses an **idempotent** approach (UPSERT logic via `SQLAlchemy`) to prevent duplicate records if the script is executed multiple times.

---

## 🚀 How to Run

### 1. Prerequisites
* Python 3.x
* Docker and Docker Compose

### 2. Setup the Environment
Clone the repository and create a virtual environment.

    python -m venv venv
    .\venv\Scripts\activate
    pip install -r requirements.txt



### 3. Start the Database
Start the PostgreSQL database container in the background:
    
    docker-compose up -d

### 4. Run the Pipeline
Execute the main script to start the ETL process:
    
    python main.py

At the end of the execution, a summary log will be printed to the terminal showing the number of extracted, transformed, and successfully loaded rows.
