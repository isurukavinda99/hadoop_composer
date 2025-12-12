docker cp kafka_mr_trigger.py namenode:/app/kafka_mr_trigger.py

echo -e "deb http://archive.debian.org/debian stretch main\ndeb http://archive.debian.org/debian-security stretch/updates main" | tee /etc/apt/sources.list
apt-get update
apt-get install python3 python3-pip

apt-get install -y python3-pip
pip3 install kafka-python


nohup python3 /app/kafka_mr_trigger.py > /app/kafka_mr_trigger.log 2>&1 &


tail -f /app/kafka_mr_trigger.log

apt-get update && apt-get install -y procps
ps aux | grep kafka_mr_trigger.py
kill <PID>
