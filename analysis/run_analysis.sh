echo "Waiting for NameNode..."
# Simple sleep loop or netcat check could go here
sleep 30

echo "Starting Analysis Pipeline..."

# 1. Export Data from SQLite to Text
python3 /app/scripts/export_data.py

# 2. Prepare HDFS
echo "Creating HDFS directories..."
hdfs dfs -mkdir -p /input
hdfs dfs -mkdir -p /output

# 3. Upload Data
echo "Uploading data to HDFS..."
hdfs dfs -put -f /app/data/human_answers.txt /input/
hdfs dfs -put -f /app/data/llm_answers.txt /input/

# 4. Run Pig Jobs
echo "Running Pig Analysis for Human Answers..."
# Clean output if exists
hdfs dfs -rm -r -f /output/human_analysis
pig -p input=/input/human_answers.txt -p output=/output/human_analysis /app/pig_scripts/wordcount_clean.pig

echo "Running Pig Analysis for LLM Answers..."
# Clean output if exists
hdfs dfs -rm -r -f /output/llm_analysis
pig -p input=/input/llm_answers.txt -p output=/output/llm_analysis /app/pig_scripts/wordcount_clean.pig

# 5. Retrieve Results
echo "Retrieving results..."
hdfs dfs -getmerge /output/human_analysis /app/output/human_wordcount.txt
hdfs dfs -getmerge /output/llm_analysis /app/output/llm_wordcount.txt

echo "Analysis Complete! Results are in data/output/"
