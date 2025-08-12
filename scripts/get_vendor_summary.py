import pandas as pd
from sqlalchemy import create_engine, Table, Column, Integer, String, DECIMAL, MetaData, PrimaryKeyConstraint,insert
from urllib.parse import quote_plus
import numpy as np 
import  logging
from ingestion_db import ingest_db

logging.basicConfig(
    filename=r"C:\Users\HP\Documents\Projects\Data Analytics\Vendor_inventyory\logs\get_vendor_summary.log",
    level = logging.DEBUG,
    format= "%(asctime)s - %(levelname)s - %(message)s",
    filemode ="a"
)

def create_vendor_summary(engine):
    '''This function will merge the different tables to get the overall vendor summary and adding new columns in the resultant data'''
    df_vendor_sales_summary = pd.read_sql_query("""WITH FreightSummary AS (
    SELECT 
        VendorNumber,
        SUM(Freight) AS FreightCost
        FROM vendor_invoice
        GROUP BY VendorNumber
    ),
    PurchaseSummary AS (
    SELECT
        p.VendorNumber,
        p.VendorName,
        p.Brand,
        p.Description,
        p.PurchasePrice,
        pp.Price AS ActualPrice,
        pp.Volume,
        SUM(p.Quantity) AS TotalPurchaseQuantity,
        SUM(p.Dollars) AS TotalPurchaseDollars
        FROM purchases p
        JOIN purchase_prices pp
        ON p.Brand = pp.Brand
        WHERE p.PurchasePrice > 0
        GROUP BY p.VendorNumber, p.VendorName, p.Brand, p.Description, p.PurchasePrice, pp.Price, pp.Volume
    ),
                                            
    SalesSummary AS (
    SELECT
        VendorNo,
        Brand,
        SUM(SalesQuantity) AS TotalSalesQuantity,
        SUM(SalesDollars) AS TotalSalesDollars,
        SUM(SalesPrice) AS TotalSalesPrice,
        SUM(ExciseTax) AS TotalEXciseTax
        FROM sales
        GROUP BY VendorNo, Brand
    )
    SELECT
        ps.VendorNumber,
        ps.VendorName,
        ps.Brand,
        ps.Description,
        ps.PurchasePrice,
        ps.ActualPrice,
        ps.Volume,
        ps.TotalPurchaseQuantity,
        ps.TotalPurchaseDollars,
        ss.TotalSalesQuantity,
        ss.TotalSalesDollars,
        ss.TotalSalesPrice,
        ss.TotalExciseTax,
        fs.FreightCost
        FROM PurchaseSummary ps
        LEFT JOIN SalesSummary ss
        ON ps.VendorNumber = ss.VendorNo
        AND ps.Brand = ss.Brand
        LEFT JOIN FreightSummary fs
        ON ps.VendorNumber = fs.VendorNumber
        ORDER BY ps.TotalPurchaseDollars DESC
    """,con=engine)
    return df_vendor_sales_summary

def clean_data(df):
    '''This function will clean the data'''
    # Changing data types 
    df['Volume'] = df['Volume'].astype('float64')
    df['Brand'] = df['Brand'].astype('int32')
    df['VendorNumber'] = df['VendorNumber'].astype('int32')


    # removing spaces from categorical columns
    df['VendorName'] = df['VendorName'].str.strip()
    df['Description'] = df['Description'].str.strip()

    # creating new columns for better analysis
    df['GrossProfit'] = df['TotalSalesDollars'] - df['TotalPurchaseDollars']
    df['ProfitMargin']=(df['GrossProfit'] / df['TotalSalesDollars'])*100
    df['StockTurnover'] = df['TotalSalesQuantity'] / df['TotalPurchaseQuantity']
    df['SalesToPurchaseRatio'] = df['TotalSalesDollars'] / df['TotalPurchaseDollars']

    # filling missing values with 0
    df.fillna(0,inplace=True)

    return df

if __name__ == '__main__':
    # creating connection 
    password = quote_plus("Moksha@24_jain")  # URL-encode special chars in password
    engine = create_engine(f'mysql+mysqlconnector://root:{password}@localhost/inventory')

    logging.info('Creating Summary table......')
    summary_df = create_vendor_summary(engine)
    logging.info(summary_df.head())

    logging.info('Cleaning Data......')
    clean_df = clean_data(summary_df)
    logging.info(clean_df.head())

    logging.info('Ingestion Data......')
    ingest_db(clean_df,'vendor_sales_summary',engine)
    logging.info('Completed')


