from kafka import KafkaConsumer
import subprocess

TOPIC = "hdfs_events"
BROKER = "kafka:9092"

consumer = KafkaConsumer(
    TOPIC,
    bootstrap_servers=[BROKER],
    group_id="spark-trigger",
    auto_offset_reset='latest'
)

print("Spark Trigger Waiting for HDFS Events...")

for msg in consumer:
    event = msg.value.decode()
    print("Received:", event)

    if event.startswith("CREATE:") or event.startswith("CLOSE:"):
        file_path = event.split(":", 1)[1]

        print("Triggering Spark Job for:", file_path)

        # Run spark job
        subprocess.call([
            "/opt/spark/bin/spark-submit",
            "--master", "spark://spark-master:7077",
            "/app/job.py",
            file_path
        ])
