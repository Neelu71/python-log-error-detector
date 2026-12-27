def detect_errors(log_lines):
    errors = []

    for line in log_lines:
        if "ERROR" in line:
            errors.append(line.strip())

    print("Total log lines:", len(log_lines))
    print("Total errors:", len(errors))

    print("\nErrors found:")
    for error in errors:
        print(error)


logs = [
    "[INFO] System boot started",
    "[INFO] Clock initialized",
    "[ERROR] Power rail voltage low",
    "[INFO] UART communication started",
    "[ERROR] Device reset detected",
    "[INFO] Test completed"
]

detect_errors(logs)