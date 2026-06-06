# Linux System Health Monitoring Tool

## Overview

The Linux System Health Monitoring Tool is a Python-based application designed to monitor system performance and health metrics. It provides real-time insights into CPU usage, memory utilization, disk usage, system uptime, running services, and resource-intensive processes. The tool also generates health reports and logs to support troubleshooting and system administration activities.

## Features

* CPU Usage Monitoring
* Memory Usage Monitoring
* Disk Usage Monitoring
* System Uptime Tracking
* Top 5 Memory Consuming Processes
* Service Status Monitoring
* Automated Health Report Generation
* System Log Generation
* Threshold-Based Alerts for High Memory and Disk Usage

## Technologies Used

* Python
* Linux
* Git & GitHub
* psutil Library

## Project Structure

Linux-System-Monitor/

├── monitor.py

├── requirements.txt

├── README.md

├── health_report.txt

└── system.log

## Installation

1. Clone the repository

git clone https://github.com/sanketkotabagi/Linux-System-Monitor.git

2. Navigate to the project directory

cd Linux-System-Monitor

3. Install dependencies

pip install -r requirements.txt

## Usage

Run the application using:

python monitor.py

## Output

The tool generates:

* health_report.txt (System Health Report)
* system.log (Historical Monitoring Logs)

## Sample Metrics Monitored

* CPU Utilization
* Memory Utilization
* Disk Utilization
* Hostname and IP Address
* System Uptime
* Running Services
* Top Memory Consuming Processes

## Future Enhancements

* Email Alert Notifications
* Linux Service Monitoring (Apache, MySQL, Tomcat)
* Dashboard Visualization
* Scheduled Monitoring using Cron Jobs
* Cloud Deployment Monitoring

## Author

Sanket Kotabagi
