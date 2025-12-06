#!/bin/bash

# --- Configuration: Define Colors for "Matrix" Style Output ---
GREEN='\033[0;32m'
RED='\033[0;31m'
NC='\033[0m' # No Color
BOLD='\033[1m'

echo -e "${BOLD}--- SERVER HEALTH REPORT ---${NC}"
echo -e "Date: $(date)"
echo "------------------------------"

# 1. CPU LOAD
# Get the 1-minute load average
CPU_LOAD=$(top -bn1 | grep load | awk '{printf "%.2f%%", $(NF-2)}')
echo -e "CPU Load: ${GREEN}$CPU_LOAD${NC}"

# 2. MEMORY USAGE
# Get Total and Used RAM in MB
MEM_TOTAL=$(free -m | grep Mem | awk '{print $2}')
MEM_USED=$(free -m | grep Mem | awk '{print $3}')
# Calculate percentage
MEM_PERCENT=$(( 100 * MEM_USED / MEM_TOTAL ))

echo -ne "Memory:   ${GREEN}${MEM_USED}MB / ${MEM_TOTAL}MB${NC} "
if [ $MEM_PERCENT -gt 80 ]; then
    echo -e "(${RED}${MEM_PERCENT}% - CRITICAL${NC})"
else
    echo -e "(${GREEN}${MEM_PERCENT}% - NORMAL${NC})"
fi

# 3. DISK USAGE
# Get usage of the root directory (/)
DISK_USAGE=$(df -h / | tail -1 | awk '{print $5}')
echo -e "Disk:     ${GREEN}$DISK_USAGE used${NC}"

echo "------------------------------"
echo -e "${BOLD}System Check Complete.${NC}"
