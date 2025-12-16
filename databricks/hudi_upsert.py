from pyspark.sql import SparkSession

spark = SparkSession.builder.config('spark.serializer','org.apache.spark.serializer.KryoSerializer').getOrCreate()

spark.conf.set('fs.azure.account.auth.type','SharedKey')
spark.conf.set('fs.azure.account.key.storageaccount.dfs.core.windows.net','<ACCOUNT_KEY>')

df = spark.read.parquet('abfss://curated@storageaccount.dfs.core.windows.net/metrics')

df.write.format('hudi')\
  .option('hoodie.table.name','metrics_hudi')\
  .option('hoodie.datasource.write.recordkey.field','page,window_start')\
  .option('hoodie.datasource.write.precombine.field','window_start')\
  .mode('append')\
  .save('abfss://hudi@storageaccount.dfs.core.windows.net/metrics_hudi')
