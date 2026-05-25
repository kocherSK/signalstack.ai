from pathlib import Path


def load_all_logs(log_directory):

    logs_data = []

    for log_file in Path(log_directory).glob("*.log"):

        with open(log_file, "r", encoding="utf-8", errors="ignore") as file:

            logs_data.append({
                "file_name": log_file.name,
                "content": file.read()
            })

    return logs_data