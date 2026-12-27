def count_log_messages(log_lines):
    info_count = 0
    warning_count = 0
    error_count = 0

    for line in log_lines:
        if "[INFO]" in line:
            info_count += 1

        elif "[WARNING]" in line:
            warning_count += 1

        elif "[ERROR]" in line:
            error_count += 1

    print("Total INFO messages:", info_count)
    print("Total WARNING messages:", warning_count)
    print("Total ERROR messages:", error_count)


logs = [
    "[INFO] System boot started",
    "[WARNING] Temperature is high",
    "[ERROR] Power rail voltage low",
    "[INFO] Clock initialized",
    "[ERROR] Device reset detected",
    "[WARNING] Voltage fluctuation"
]

count_log_messages(logs)