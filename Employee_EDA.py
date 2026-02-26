
# For Employee Data EDA (/Users/binishabraham/Technologies/Data/Employee.csv)  https://www.kaggle.com/datasets/tawfikelmetwally/employee-dataset

from pyspark.sql import SparkSession
from pyspark.sql.functions import avg,max,col

spark = SparkSession.builder.appName("Employee EDA Job").getOrCreate()

employee_df = spark.read.csv("/Users/binishabraham/Technologies/Data/Employee.csv",inferSchema=True, header=True)

print(employee_df.show(3))
print(employee_df.dtypes)

# Find following
# Average years of experience at gender level
avg_gender_exp_df = employee_df.groupBy("Gender").agg(avg("ExperienceInCurrentDomain").alias("Average_Experience"))
#avg_gender_exp_df.show()
# Average years of experience at city level
avg_city_exp_df = employee_df.groupBy("City").agg(avg("ExperienceInCurrentDomain").alias("Avg_Experience"))
#avg_city_exp_df.show()

# Average and max years of experience at gender level for PaymentTier order by PaymentTier
avg_exp_gender_pay_tier_df = employee_df.groupBy("Gender","PaymentTier") \
.agg(avg("ExperienceInCurrentDomain").alias("Avg_Experience"),max("ExperienceInCurrentDomain").alias("Max_Experience")) \
.orderBy("PaymentTier")
#avg_exp_gender_pay_tier_df.show()

# Show average experience of all employees having age>30 and >=6 years of experience in current domain but without masters
#employee_df.filter(col("Education")=="Masters").show(3)
employee_df.filter((col("Education")!="Masters") & (col("ExperienceInCurrentDomain") >= 6)).show(3)

spark.stop()
