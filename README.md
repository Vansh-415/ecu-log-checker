# ECU & CAN Diagnostic Log Checker

A Python tool that reads simulated 24V industrial engine CAN logs, checks sensor thresholds and DTC fault codes, catches corrupted frames, and verifies the detection rules using automated boundary tests.

## Files
- `engine_logs.csv` - sample J1939 CAN log data (RPM, coolant temp, 24V voltage, DTC codes)
- `check_logs.py` - scans logs, flags faults/bad frames, and writes `fault_report.txt`
- `test_checker.py` - automated unit and boundary-value test cases

## How to run
```bash
python check_logs.py
python test_checker.py