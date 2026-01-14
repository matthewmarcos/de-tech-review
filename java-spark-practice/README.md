# Java Spark Practice - Age Calculator

A simple Apache Spark application that reads JSON files from S3, computes age from `date_of_birth`, and writes the results to a destination S3 bucket.

## Prerequisites

- Java 11 or higher
- Docker and Docker Compose
- AWS credentials with S3 access

## Project Structure

```
java-spark-practice/
├── build.gradle              # Gradle build configuration
├── settings.gradle           # Gradle settings
├── docker-compose.yml        # Local Spark cluster setup
├── sample-data/              # Sample JSON files to upload to S3
│   ├── users_001.json
│   ├── users_002.json
│   └── users_003.json
└── src/main/java/com/example/
    └── AgeCalculator.java    # Main Spark application
```

## Setup

### 1. Build the Application

```bash
./gradlew build
```

This creates a fat JAR at `build/libs/age-calculator.jar`.

### 2. Upload Sample Data to S3

Upload the contents of `sample-data/` to your source S3 bucket:

```bash
aws s3 cp sample-data/ s3://your-source-bucket/input/ --recursive
```

### 3. Configure AWS Credentials

Create a `.env` file in the project root:

```bash
AWS_ACCESS_KEY_ID=your-access-key
AWS_SECRET_ACCESS_KEY=your-secret-key
AWS_REGION=us-east-1
```

### 4. Start the Spark Cluster

```bash
docker-compose up -d
```

Access the Spark Master UI at: http://localhost:8080

## Running the Application

### Option 1: Submit via Docker

```bash
docker exec spark-master spark-submit \
  --master spark://spark-master:7077 \
  --class com.example.AgeCalculator \
  /opt/spark-apps/age-calculator.jar \
  s3a://your-source-bucket/input/ \
  s3a://your-destination-bucket/output/
```

### Option 2: Run Locally (for testing)

```bash
./gradlew run --args="s3a://your-source-bucket/input/ s3a://your-destination-bucket/output/"
```

## Input Format

JSON files with at least a `date_of_birth` field in `yyyy-MM-dd` format:

```json
[
  {"id": 1, "name": "Alice Johnson", "date_of_birth": "1990-03-15"},
  {"id": 2, "name": "Bob Smith", "date_of_birth": "1985-07-22"}
]
```

## Output Format

The same JSON with an additional `age` field:

```json
{"id": 1, "name": "Alice Johnson", "date_of_birth": "1990-03-15", "age": 35}
{"id": 2, "name": "Bob Smith", "date_of_birth": "1985-07-22", "age": 40}
```

## Stopping the Cluster

```bash
docker-compose down
```

## Troubleshooting

### S3 Access Issues

Make sure your AWS credentials are correctly set in the `.env` file and have permissions to read from the source bucket and write to the destination bucket.

### Memory Issues

If you encounter memory errors, increase the worker memory in `docker-compose.yml`:

```yaml
SPARK_WORKER_MEMORY=4G
```
