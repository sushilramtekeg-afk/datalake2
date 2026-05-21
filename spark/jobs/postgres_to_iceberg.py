
from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("PostgresToIceberg") \
    .config(
        "spark.jars.packages",
        ",".join([
            "org.postgresql:postgresql:42.7.3",
            "org.apache.iceberg:iceberg-spark-runtime-3.5_2.12:1.5.2",
            "org.apache.iceberg:iceberg-aws-bundle:1.5.2",
            "org.projectnessie.nessie-integrations:nessie-spark-extensions-3.5_2.12:0.77.1",
            "software.amazon.awssdk:bundle:2.20.160",
            "software.amazon.awssdk:url-connection-client:2.20.160"
        ])
    ) \
    .config(
        "spark.sql.extensions",
        "org.apache.iceberg.spark.extensions.IcebergSparkSessionExtensions,"
        "org.projectnessie.spark.extensions.NessieSparkSessionExtensions"
    ) \
    .config(
        "spark.sql.catalog.iceberg",
        "org.apache.iceberg.spark.SparkCatalog"
    ) \
    .config(
        "spark.sql.catalog.iceberg.catalog-impl",
        "org.apache.iceberg.nessie.NessieCatalog"
    ) \
    .config(
        "spark.sql.catalog.iceberg.uri",
        "http://nessie:19120/api/v2"
    ) \
    .config(
        "spark.sql.catalog.iceberg.ref",
        "main"
    ) \
    .config(
        "spark.sql.catalog.iceberg.authentication.type",
        "NONE"
    ) \
    .config(
        "spark.sql.catalog.iceberg.warehouse",
        "s3://warehouse/"
    ) \
    .config(
        "spark.sql.catalog.iceberg.io-impl",
        "org.apache.iceberg.aws.s3.S3FileIO"
    ) \
    .config(
        "spark.hadoop.fs.s3a.endpoint",
        "http://minio:9000"
    ) \
    .config(
        "spark.hadoop.fs.s3a.access.key",
        "admin"
    ) \
    .config(
        "spark.hadoop.fs.s3a.secret.key",
        "password123"
    ) \
    .config(
        "spark.hadoop.fs.s3a.path.style.access",
        "true"
    ) \
    .config(
        "spark.hadoop.fs.s3a.connection.ssl.enabled",
        "false"
    ) \
    .getOrCreate()

# Verify catalog
spark.sql("SHOW CATALOGS").show()

# Create namespace
spark.sql("CREATE NAMESPACE IF NOT EXISTS iceberg.demo")

# Read PostgreSQL table
df = spark.read.format("jdbc") \
    .option("url", "jdbc:postgresql://postgres:5432/warehouse") \
    .option("dbtable", "customers") \
    .option("user", "admin") \
    .option("password", "password123") \
    .option("driver", "org.postgresql.Driver") \
    .load()

print("Postgres Data:")
df.show()

# Write to Iceberg
df.writeTo("iceberg.demo.customers") \
    .createOrReplace()

print("SUCCESS: Data written to Iceberg")

# Validate Iceberg read
spark.sql("SELECT * FROM iceberg.demo.customers").show()