from kafka import KafkaConsumer
import subprocess
import time

TOPIC = "hdfs_events"
KAFKA_BROKER = "kafka:9092"

consumer = KafkaConsumer(
    TOPIC,
    bootstrap_servers=[KAFKA_BROKER],
    auto_offset_reset='latest',
    group_id='mr-trigger-group'
)

print("Listening for HDFS events...")

for message in consumer:
    event = message.value.decode('utf-8')
    print("Received event:", event)

    if "weatherData.csv" in event and ("CLOSE:" in event or "RENAME:" in event):
        input_path = "/user/hive/warehouse/weather_data/"
        output_path = "/user/hive/warehouse/weather_data_out_" + str(int(time.time()))

        print("Triggering MapReduce job: " + input_path + "->" + output_path)
        
        subprocess.run([
            "hadoop", "jar",
            "/weather/weatherAnalysis-1.0-SNAPSHOT.jar",
            "WeatherAnalysis",
            input_path,
            output_path
        ], check=True)
