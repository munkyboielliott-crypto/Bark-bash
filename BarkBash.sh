#!/bin/bash
echo "Bark CLI Active"

declare -A combos
combos[greet]="hello && date && random"

while true; do
    read -p "bark> " input_line
    IFS='&&' read -ra commands <<< "$input_line"
    
    for cmd_full in "${commands[@]}"; do
        cmd_full=$(echo $cmd_full | xargs) # trim spaces
        
        # Check if command is a combo
        if [[ ${combos[$cmd_full]} ]]; then
            # Expand combo and re-run loop
            input_line=${combos[$cmd_full]}
            IFS='&&' read -ra commands <<< "$input_line"
            continue
        fi

        cmd=$(echo $cmd_full | awk '{print $1}')
        args=$(echo $cmd_full | cut -d' ' -f2-)

        case $cmd in
            help) echo "Commands: help, hello, date, random, greet" ;;
            hello) echo "Hello from Bash!" ;;
            date) date ;;
            random) echo $((RANDOM)) ;;
            exit) exit ;;
            *) echo "Unknown command: $cmd" ;;
        esac
    done
done
