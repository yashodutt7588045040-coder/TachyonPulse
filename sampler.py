import argparse
import subprocess
import sys


def main():
    parser = argparse.ArgumentParser(description="Profile a running Python app.")
    parser.add_argument("pid", type=int, help="Process ID of the running app")
    parser.add_argument("mode", choices=["threads", "async"])
    parser.add_argument("--seconds", type=int, default=30)
    parser.add_argument("--output", help="Name of the HTML report")
    args = parser.parse_args()

    if args.pid <= 0 or args.seconds <= 0:
        parser.error("PID and duration must be positive.")

    output = args.output or f"{args.mode}_profile.html"
    capture_flags = (
        ["--all-threads"]
        if args.mode == "threads"
        else ["--async-aware", "--async-mode", "all"]
    )

    command = [
        sys.executable, "-m", "profiling.sampling", "attach",
        *capture_flags,
        "--flamegraph", "-d", str(args.seconds), "-o", output,
        str(args.pid),
    ]
    return subprocess.run(command).returncode


if __name__ == "__main__":
    sys.exit(main())