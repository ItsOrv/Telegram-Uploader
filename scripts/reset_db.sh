#!/bin/bash
set -e

source .env

echo "WARNING: This will drop and recreate the database!"
read -p "Continue? (y/N) " confirm
if [ "$confirm" != "y" ]; then
