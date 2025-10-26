# run composer
docker-compose up -d

# check containers
docker ps

# Access Hadoop Web UI
NameNode UI: http://localhost:9870
ResourceManager UI: http://localhost:8088


docker exec -it hive-metastore bash
schematool -dbType postgres -info
schematool -dbType postgres -initSchema
hive --service hiveserver2 &

beeline -u jdbc:hive2://localhost:10000


# down composer
docker-compose down