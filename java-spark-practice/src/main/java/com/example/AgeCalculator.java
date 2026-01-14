package com.example;

import org.apache.spark.sql.Dataset;
import org.apache.spark.sql.Row;
import org.apache.spark.sql.SparkSession;
import org.apache.spark.sql.functions;
import org.apache.spark.sql.types.DataTypes;

import java.time.LocalDate;

import static org.apache.spark.sql.functions.*;

/**
 * Spark application that reads JSON files from S3, computes age from date_of_birth,
 * and writes the results to a destination S3 bucket.
 */
public class AgeCalculator {

  public static void main(String[] args) {
    if (args.length < 2) {
      System.err.println("Usage: AgeCalculator <source-s3-path> <destination-s3-path>");
      System.err.println("Example: AgeCalculator s3a://my-bucket/input/ s3a://my-bucket/output/");
      System.exit(1);
    }

    String sourcePath = args[0];
    String destinationPath = args[1];

    // Create Spark session with S3 configuration
    SparkSession spark = SparkSession.builder()
        .appName("AgeCalculator")
        .config("spark.hadoop.fs.s3a.impl", "org.apache.hadoop.fs.s3a.S3AFileSystem")
        .config("spark.hadoop.fs.s3a.aws.credentials.provider",
            "com.amazonaws.auth.DefaultAWSCredentialsProviderChain")
        .getOrCreate();

    try {
      System.out.println("Reading JSON files from: " + sourcePath);

      // Read JSON files from S3
      Dataset<Row> df = spark.read()
          .option("multiLine", true)
          .json(sourcePath);

      System.out.println("Input schema:");
      df.printSchema();
      System.out.println("Input data:");
      df.show();

      // Calculate age from date_of_birth
      // Assumes date_of_birth is in format "yyyy-MM-dd"
      Dataset<Row> withAge = df
          .withColumn("date_of_birth_parsed", to_date(col("date_of_birth"), "yyyy-MM-dd"))
          .withColumn("age",
              floor(
                  datediff(current_date(), col("date_of_birth_parsed"))
                      .divide(365.25)
              ).cast(DataTypes.IntegerType)
          )
          .drop("date_of_birth_parsed");

      System.out.println("Output schema:");
      withAge.printSchema();
      System.out.println("Output data with age:");
      withAge.show();

      // Write results to destination S3 bucket
      System.out.println("Writing results to: " + destinationPath);
      withAge.write()
          .mode("overwrite")
          .json(destinationPath);

      System.out.println("Successfully wrote results to: " + destinationPath);

    } finally {
      spark.stop();
    }
  }
}
