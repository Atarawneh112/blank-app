#!/bin/bash

echo "--- Starting Easy-Maintenance Application ---"

# Exit on any error
set -e

# Start Backend Server
echo "[Backend] Starting Django server..."
cd backend
python manage.py migrate
python manage.py runserver > ../django.log 2>&1 &
BACKEND_PID=$!
echo "[Backend] Server started with PID: $BACKEND_PID"
cd ..

# Start Frontend Server
echo "[Frontend] Starting React server..."
cd frontend
# Using the workaround for the environment issue
./node_modules/.bin/react-scripts start > ../react.log 2>&1 &
FRONTEND_PID=$!
echo "[Frontend] Server started with PID: $FRONTEND_PID"
cd ..

echo ""
echo "Application is running."
echo "Backend API on http://localhost:8000"
echo "Frontend App on http://localhost:3000"
echo ""
echo "Logs are being written to django.log and react.log"
echo "Press Ctrl+C to stop both servers."

# Function to clean up background processes on exit
cleanup() {
    echo ""
    echo "--- Shutting down servers ---"
    kill $BACKEND_PID
    kill $FRONTEND_PID
    echo "Servers stopped."
    exit 0
}

# Trap Ctrl+C and call cleanup
trap cleanup SIGINT

# Wait indefinitely until the script is interrupted
while true; do
    sleep 1
done
