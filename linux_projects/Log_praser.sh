#!/bin/bash

echo "**********************"
echo "      LOG PARSER      "
echo "**********************"

read -p "please enter ur fiel (e.g:- auth.log) " log_file

if [ ! -f "$log_file" ]; then
    echo "error!!! there is no '$log_file' found"
    exit 1
fi

echo "**********************"
echo " that is on finding wrong password"
echo "**********************"

grep -i "failed password" "$log_file" > failed_attempts.txt

attack_count=$(wc -l < failed_attempts.txt)

echo "Analysis completed:"
echo "-> Total failed login attempts found: $attack_count"
echo "-> Detailed logs saved in 'failed_attempts.txt'!"
echo "********************************"
