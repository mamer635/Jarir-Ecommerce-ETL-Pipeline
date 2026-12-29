# Jarir E-Commerce ETL Pipeline

An end-to-end Data Engineering project designed to collect, clean, transform, analyze, and store e-commerce product data from Jarir using Python and PostgreSQL.

## Project Overview

This project implements an ETL (Extract, Transform, Load) pipeline to process product data collected from Jarir's online store.

The pipeline extracts product information through API requests, performs data cleaning and transformation using Pandas, analyzes product prices and categories, and loads the processed data into a PostgreSQL database.

## Architecture

```text
          Jarir Online Store
                  |
                  v
             Jarir API
                  |
                  v
        1. EXTRACT
       Python + Requests
                  |
                  v
           raw_products.csv
                  |
                  v
       2. TRANSFORM
        Pandas + Python
                  |
          +-------+-------+
          |               |
      Data Cleaning   Data Analysis
          |               |
          +-------+-------+
                  |
                  v
          clean_products.csv
                  |
                  v
           3. LOAD
       SQLAlchemy + PostgreSQL
                  |
                  v
          Products Database
                  |
                  v
           Data Validation
```

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Requests | API communication |
| BeautifulSoup | HTML parsing |
| Pandas | Data cleaning and transformation |
| Matplotlib | Data visualization |
| SQLAlchemy | Database integration |
| PostgreSQL | Data storage |
| Jupyter Notebook | Data exploration and analysis |
| pgAdmin | Database management |

## ETL Pipeline

### 1. Extract

Product data is collected from Jarir's online store using its catalog API.

The extraction process includes:

- Discovering active product categories.
- Retrieving product information.
- Extracting configurable product variants.
- Avoiding duplicate products using SKU identifiers.
- Collecting product attributes.

**Extracted fields:**

- Product Name
- Brand
- Current Price
- Old Price
- Discount
- Category
- Rating
- Availability
- SKU
- Product URL

Output: `raw_products.csv`

### 2. Transform

The transformation stage uses Pandas to improve data quality and prepare the dataset for analysis.

Key operations include:

- Handling missing values.
- Removing records with missing essential fields.
- Filling missing old prices with current prices.
- Replacing missing discount values with zero.
- Removing the rating column.
- Standardizing product categories.
- Detecting price outliers using the Interquartile Range (IQR) method.
- Removing detected price outliers within each category.
- Resetting the dataset index.

Output: `clean_products.csv`

### 3. Data Analysis & Visualization

Matplotlib is used to explore the processed dataset and generate visual insights.

Visualizations include:

- Product distribution across categories.
- Total product prices by category.
- Box plots for price distribution and outlier detection.

### 4. Load

The cleaned dataset is loaded into PostgreSQL using Pandas and SQLAlchemy.

The loading process includes:

- Connecting to the PostgreSQL database.
- Creating or replacing the `products` table.
- Inserting the cleaned records.
- Verifying the number of records stored in the database.

Database: `ecommerce_db`

Table: `products`

## Project Results

| Metric | Result |
|---|---:|
| Raw Products | 27,689 |
| Cleaned Products | 18,134 |
| Removed Records | 9,555 |

The cleaning process reduced the dataset while improving its consistency and removing incomplete records and price outliers.

## Project Structure

```text
Jarir-Ecommerce-ETL-Pipeline/
│
├── jarir_scraper.py
├── Cleaning data.ipynb
├── Load_data.py
│
├── raw_products.csv
├── clean_products.csv
│
├── README.md
├── requirements.txt
└── .gitignore
```

## Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/mamer635/Jarir-Ecommerce-ETL-Pipeline.git

cd Jarir-Ecommerce-ETL-Pipeline
```

### 2. Install Dependencies

```bash
pip install requests beautifulsoup4 pandas matplotlib sqlalchemy psycopg2-binary jupyter
```

### 3. Run Data Extraction

```bash
python jarir_scraper.py
```

This generates `raw_products.csv`.

### 4. Run Data Cleaning

Open the Jupyter Notebook:

```bash
jupyter notebook
```

Run `Cleaning data.ipynb` to clean and transform the dataset.

### 5. Configure PostgreSQL

Create a PostgreSQL database named:

```sql
CREATE DATABASE ecommerce_db;
```

Configure your database connection credentials in `Load_data.py` before running the loading script.

### 6. Load Data into PostgreSQL

```bash
python Load_data.py
```

The script loads the cleaned dataset into the `products` table and verifies the total number of records.

## Future Improvements

- Implement complete API pagination.
- Add automated pipeline scheduling.
- Introduce logging and error handling.
- Store database credentials securely using environment variables.
- Automate the entire ETL workflow.
- Add data quality checks and monitoring.

## Author

**Mohamed Yasser**

GitHub: [@mamer635](https://github.com/mamer635)

Email: mamer635@yahoo.com

---

*This project demonstrates practical experience in API integration, data engineering, ETL development, data quality, and relational database management.*
