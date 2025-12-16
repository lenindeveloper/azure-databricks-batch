from pyspark.sql import SparkSession, functions as F
from schema import schema

spark = SparkSession.builder.appName('clickstream-batch').getOrCreate()

spark.conf.set('fs.azure.account.auth.type','SharedKey')
spark.conf.set('fs.azure.account.key.storageaccount.dfs.core.windows.net','<ACCOUNT_KEY>')

df = spark.read.schema(schema).json('abfss://raw@storageaccount.dfs.core.windows.net/clicks/*.json')

w1h = F.window('ts', '1 hour')
metrics = df.groupBy('page', w1h).agg(
    F.count('*').alias('cnt'),
    F.avg('value').alias('avg_value')
).withColumn('window_start', F.col('window').start).drop('window')

metrics.write.mode('overwrite').partitionBy('page').parquet('abfss://curated@storageaccount.dfs.core.windows.net/metrics')
