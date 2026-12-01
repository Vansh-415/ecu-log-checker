import csv

# standard engine fault codes
DTC_CODES = {
    "P0217": "Engine Coolant Overheat",
    "P0219": "Engine Overspeed",
    "P0562": "System Voltage Low",
}


def check_row(rpm, temp, volt, dtc):
    issues = []

    # catch impossible or broken sensor readings first
    if rpm < 0 or temp < -40 or volt < 0:
        issues.append("Corrupted CAN frame")
        return issues

    if temp > 100:
        issues.append("High Coolant Temp")
    if rpm > 2500:
        issues.append("Overspeed Warning")
    if volt < 22.0:
        issues.append("Low 24V Battery")

    if dtc != "NONE" and dtc != "":
        desc = DTC_CODES.get(dtc, "Unknown Fault")
        issues.append(f"DTC {dtc} ({desc})")

    return issues


def analyze_file(file_name):
    total = 0
    faults = []

    with open(file_name, "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            total += 1
            rpm = int(row["rpm"])
            temp = float(row["coolant_temp"])
            volt = float(row["voltage"])
            dtc = row["dtc"].strip()

            found = check_row(rpm, temp, volt, dtc)
            if found:
                faults.append({
                    "time": row["time_sec"],
                    "can_id": row["can_id"],
                    "issues": found
                })

    return total, faults


if __name__ == "__main__":
    total_frames, fault_list = analyze_file("engine_logs.csv")

    lines = []
    lines.append("ECU / CAN Diagnostic Report")
    lines.append("---------------------------")
    lines.append(f"Total frames checked: {total_frames}")
    lines.append(f"Frames with faults  : {len(fault_list)}")
    lines.append("")

    for item in fault_list:
        msg = ", ".join(item["issues"])
        lines.append(f"t={item['time']}s | {item['can_id']} -> {msg}")

    report = "\n".join(lines)
    print(report)

    with open("fault_report.txt", "w") as out:
        out.write(report + "\n")

    print("\nSaved to fault_report.txt")