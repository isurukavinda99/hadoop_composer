#!/bin/bash
set -e

# Initialize schema if not already initialized
schematool -dbType postgres -info || schematool -dbType postgres -initSchema

# Start HiveServer2
hive --service hiveserver2
