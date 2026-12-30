#!/bin/bash
# Quick start script for Cookie Jar CTF Challenge

echo "🍪 Starting Cookie Jar CTF Challenge..."
echo ""

# Check if Docker is installed
if ! command -v docker &> /dev/null; then
    echo "❌ Docker is not installed. Please install Docker first."
    exit 1
fi

# Check if Docker Compose is installed
if ! command -v docker-compose &> /dev/null; then
    echo "❌ Docker Compose is not installed. Please install Docker Compose first."
    exit 1
fi

# Build and start the challenge
echo "🔨 Building Docker image..."
docker-compose build

echo ""
echo "🚀 Starting the challenge..."
docker-compose up -d

echo ""
echo "✅ Challenge is running!"
echo ""
echo "📍 Access the challenge at: http://localhost:5000"
echo ""
echo "To view logs:    docker-compose logs -f"
echo "To stop:         docker-compose down"
echo "To solve:        python solve.py http://localhost:5000"
echo ""
echo "Happy hacking! 🍪"
