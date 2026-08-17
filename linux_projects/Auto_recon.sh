#!/bin/bash
echo "********************************"
echo "  AUTOMATED RECONAISSANCE TOOL  "
echo "********************************"

read -p "enter the domain name or ipadress to test: " target
if [ -z "$target" ]; then
    echo "Target can't be empty!!!"
    exit 1
fi

output="${targer}_recon_report.txt"
echo "Target: $target" | tee -a "$output"
echo "started: $(date)" | tee -a "$OUTPUT"
echo "───────────────────────────────────────────────" | tee -a "$OUTPUT"

echo "scanning common ports..." | tee -a "$output"