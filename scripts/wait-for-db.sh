#!/bin/bash

HOST="${MYSQL_HOST:-db}"
PORT="${MYSQL_PORT:-3306}"
MAX=30

echo "Waiting for MySQL at $HOST:$PORT..."
for i in $(seq 1 $MAX); do
