# include required modules
from pyspark.sql import SparkSession
from pyspark.sql.functions import col, lit, current_date

import findspark
findspark.init()

# create spark session
spark = SparkSession.builder.appName("SCD Python App").getOrCreate()

# create dataframe with following details
#(101, "Alice", "New York", "2021-01-01", "9999-12-31", True)
#["Customer_ID", "Name", "City", "Start_Date", "End_Date", "Is_Current"]
existing_customer_df  = spark.createDataFrame([(101, "Alice", "New York", "2021-01-01", "9999-12-31", True),
                                               (102, "Bob", "Chicago", "2022-03-15", "9999-12-31", True)
                                               ],["Customer_ID", "Name", "City", "Start_Date", "End_Date", "Is_Current"])
print("====Existing records=====")  
existing_customer_df.show()

# Create new customer dataframe with updated customer and new customer
new_customer_df = spark.createDataFrame( [(101, "Alice", "Boston"),(102, "Bob", "Chicago",),(103,"Binish","Dallas")],
                                        ["Customer_ID", "Name", "City"])
print("====New records=====")  
new_customer_df.show()

changed_rec_df = new_customer_df.alias("src").join(existing_customer_df.alias("tgt"),on="Customer_ID")\
    .filter( (col("src.City") != col("tgt.City"))& (col("tgt.Is_Current")) == True)
#changed_rec_df.show()

# Find the expired records using tgt
expired_records_df = changed_rec_df.select(col("tgt.Customer_ID"),col("tgt.Name"),col("tgt.City"),col("tgt.Start_Date"),
                                           current_date().alias("End_Date"),lit(False).alias("Is_Current"))

print("====Old versions of records=====")                                            
expired_records_df.show()

# Find new values of the record from src
new_version_records_df = changed_rec_df.select(col("src.Customer_ID"),col("src.Name"),col("src.City"),
                                               current_date().alias("Start_Date"),lit("9999-12-31").alias("End_Date")
                                              ,lit(True).alias("Is_Current"))
print("====New versions of records=====") 
new_version_records_df.show()

# Find unchanged records
print("====Unchanged records=====")
unchanged_records_df = existing_customer_df.join(changed_rec_df,on="Customer_ID",how="left_anti")
unchanged_records_df.show()

# Create the newly added records with all columns
print("====Newly added records=====")
new_customers_df = new_customer_df.join(existing_customer_df,on="Customer_ID",how="left_anti").select(col("Customer_ID"),
                                                col("Name"),
                                                col("City"),
                                                current_date().alias("Start_Date"),
                                                lit("9999-12-31").alias("End_Date"),
                                                lit(True).alias("Is_Current"))
new_customers_df.show()

### Merge all these records using unionByName
all_readords = unchanged_records_df.unionByName(expired_records_df) \
                                   .unionByName(new_version_records_df) \
                                   .unionByName(new_customers_df)

all_readords.show()