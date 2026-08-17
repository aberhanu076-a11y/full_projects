#!/bin/bash

while true; do
    echo "***********************"
    echo " SYSTEM MONITOR SCRIPT "
    echo "***********************"
    echo "1, show cpu status"
    echo "2, show ram status"
    echo "3, show disk status"
    echo "4, exit"
    echo "***********************"
    echo "***********************"

    read -p "enter your choice(1-4): " choice
    echo "***********************"

    case $choice in
        1)
            cpu_usage=$(ps -A -o pcpu | tail -n+2 | paste -sd+ | bc)
            echo "cpu status : $cpu_usage%"
            ;;
        2)  
            used_ram=$(free -h | awk 'NR==2{print $3}')
            free_ram=$(free -h | awk 'NR==2{print $4}')
            echo "free ram: $free_ram and used ram $used_ram"
            ;;
        3)
            free_disc=$(df -h | awk 'NR==4{print $4}')
            echo "free disc: $free_disc"
            ;;
        4)
            echo "TNX FOR USING THIS SCRIPT. GOOD DAY!"
            break 
            ;;
        *)
            echo "thats wrong choice only enter(1-4)"
            ;;
    esac
    echo "" 
done
           