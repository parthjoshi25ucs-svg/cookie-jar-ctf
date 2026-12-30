@echo off
REM Quick start script for Cookie Jar CTF Challenge (Windows)

echo.
echo 🍪 Starting Cookie Jar CTF Challenge...
echo.

REM Check if Docker is installed
docker --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Docker is not installed. Please install Docker Desktop first.
    pause
    exit /b 1
)

REM Check if Docker Compose is available
docker-compose --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Docker Compose is not installed. Please install Docker Compose first.
    pause
    exit /b 1
)

REM Build and start the challenge
echo 🔨 Building Docker image...
docker-compose build

echo.
echo 🚀 Starting the challenge...
docker-compose up -d

echo.
echo ✅ Challenge is running!
echo.
echo 📍 Access the challenge at: http://localhost:5000
echo.
echo To view logs:    docker-compose logs -f
echo To stop:         docker-compose down
echo To solve:        python solve.py http://localhost:5000
echo.
echo Happy hacking! 🍪
echo.
pause
