import sys
import os
import shutil
import time
import random

commands = {}

def command(name):
    def decorator(func):
        commands[name] = func
        return func
    return decorator

# ---------------------------
# Useful commands
# ---------------------------

@command("list")
def list_cmd(args, flags):
    path = flags.get("--path", ".")
    try:
        items = os.listdir(path)
        print(f"Contents of {path}:")
        for item in items:
            print(" -", item)
    except Exception as e:
        print("Error:", e)

@command("read")
def read_cmd(args, flags):
    file = flags.get("--file")
    lines = int(flags.get("--lines", 0))
    if not file or not os.path.isfile(file):
        print("File not found!")
        return
    with open(file, "r") as f:
        content = f.readlines()
        if lines > 0:
            content = content[:lines]
        print("".join(content))

@command("copy")
def copy_cmd(args, flags):
    src = flags.get("--src")
    dest = flags.get("--dest")
    if not src or not dest:
        print("Missing source or destination!")
        return
    try:
        shutil.copy(src, dest)
        print(f"Copied {src} → {dest}")
    except Exception as e:
        print("Error:", e)

@command("delete")
def delete_cmd(args, flags):
    target = flags.get("--target")
    if not target:
        print("Specify --target")
        return
    try:
        if os.path.isdir(target):
            shutil.rmtree(target)
        else:
            os.remove(target)
        print(f"Deleted {target}")
    except Exception as e:
        print("Error:", e)

@command("random")
def random_cmd(args, flags):
    min_val = int(flags.get("--min", 0))
    max_val = int(flags.get("--max", 100))
    print("Random number:", random.randint(min_val, max_val))

@command("timer")
def timer_cmd(args, flags):
    seconds = int(flags.get("--seconds", 1))
    print(f"Waiting for {seconds} seconds...")
    time.sleep(seconds)
    print("Done!")

@command("disk")
def disk_cmd(args, flags):
    path = flags.get("--path", ".")
    total, used, free = shutil.disk_usage(path)
    print(f"Disk usage for {path}: Total={total//(1024*1024)}MB, Used={used//(1024*1024)}MB, Free={free//(1024*1024)}MB")

@command("echo")
def echo_cmd(args, flags):
    text = args
    if flags.get("--upper"):
        text = text.upper()
    print(text)

@command("backup")
def backup_cmd(args, flags):
    src = flags.get("--src")
    dest = flags.get("--dest")
    if not src or not dest:
        print("Missing --src or --dest")
        return
    shutil.make_archive(dest, 'zip', src)
    print(f"Backed up {src} → {dest}.zip")

@command("greet")
def greet_cmd(args, flags):
    print("Hello! Bark Bash CLI is running.")

# ---------------------------
# Parse flags
# ---------------------------
def parse_flags(args_str):
    args = args_str.split() if args_str else []
    flags = {}
    new_args = []
    i = 0
    while i < len(args):
        if args[i].startswith("--"):
            if i+1 < len(args) and not args[i+1].startswith("-"):
                flags[args[i]] = args[i+1]
                i += 1
            else:
                flags[args[i]] = True
        elif args[i].startswith("-"):
            flags[args[i]] = True
        else:
            new_args.append(args[i])
        i += 1
    return " ".join(new_args), flags

# ---------------------------
# Execute with chaining
# ---------------------------
def execute_command(line):
    for cmd_full in [c.strip() for c in line.split("&&")]:
        cmd_args, cmd_flags = parse_flags(cmd_full)
        if not cmd_args:
            continue
        cmd_name = cmd_args.split()[0]
        cmd_args_only = " ".join(cmd_args.split()[1:])
        if cmd_name in commands:
            commands[cmd_name](cmd_args_only, cmd_flags)
        else:
            print(f"Unknown command: {cmd_name}")

# ---------------------------
# Entry point
# ---------------------------
if len(sys.argv) > 1:
    execute_command(" ".join(sys.argv[1:]))
else:
    while True:
        execute_command(input("bark> "))
