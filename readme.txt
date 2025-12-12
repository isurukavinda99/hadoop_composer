# run composer
docker-compose up -d

# check containers
docker ps

# Access Hadoop Web UI
NameNode UI: http://localhost:9870
ResourceManager UI: http://localhost:8088

# down composer
docker-compose down


# upload file to name namenode



docker run --rm -v "$(pwd)/hadoop_volume/namenode:/tmp/hadoop-root/dfs/name" --name hadoop-formatter apache/hadoop:3 hdfs namenode -format -force