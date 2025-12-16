from pyspark.sql.types import StructType, StructField, StringType, IntegerType, TimestampType, DoubleType

schema = StructType([
    StructField('event_id', StringType(), False),
    StructField('user_id', IntegerType(), False),
    StructField('page', StringType(), False),
    StructField('ts', TimestampType(), False),
    StructField('value', DoubleType(), True)
])
