#!/bin/bash

# Create archive folder if not exists
if [ ! -d "archive" ]; then
    mkdir archive
fi

# Generate timestamp
timestamp=$(date +"%Y%m%d-%H%M%S")

# Rename file
new_name="grades_$timestamp.csv"

# Move file to archive
if [ -f "grades.csv" ]; then
    mv grades.csv archive/$new_name

    # Create new empty file
    touch grades.csv

    # Log the action
    echo "$timestamp - grades.csv -> $new_name" >> organizer.log

    echo "Archive completed."
else
    echo "grades.csv not found."
fi
