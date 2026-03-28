"""Diagnostic test — verifies all 3 bug fixes"""
import os, sys, uuid
from datetime import datetime

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ["EXCEL_FILE_PATH"] = "excel/appointments.xlsx"

from dotenv import load_dotenv
load_dotenv()

# Force reimport with correct env
import importlib
import excel.manager as mgr
importlib.reload(mgr)

from excel.manager import write_appointment, is_slot_taken, EXCEL_PATH
import openpyxl

print(f"EXCEL_PATH = {EXCEL_PATH}")

# Delete old file for a clean test
if os.path.exists(EXCEL_PATH):
    os.remove(EXCEL_PATH)
    print("Old file deleted for clean test")

# Write 3 appointments back-to-back
for i in range(3):
    write_appointment({
        "appointment_id": str(uuid.uuid4()),
        "security_token": str(uuid.uuid4()),
        "patient_name": f"Patient {i+1}",
        "patient_age": "30",
        "patient_phone": "9876543210",
        "telegram_chat_id": 123456789,
        "preferred_date": "01-01-2026",
        "preferred_time": f"{10+i}:00",
        "symptoms": "Test",
        "status": "Pending",
        "confirmed_date": "",
        "confirmed_time": "",
        "doctor_notes": "",
        "created_at": datetime.now().isoformat(timespec="seconds"),
        "updated_at": datetime.now().isoformat(timespec="seconds"),
    })
    print(f"Write {i+1} OK")

# Verify
wb = openpyxl.load_workbook(EXCEL_PATH)
rows = wb.active.max_row
print(f"Total rows: {rows} (expect 4)")

slot_taken = is_slot_taken("01-01-2026", "10:00")
slot_free = not is_slot_taken("01-01-2026", "15:00")
print(f"10:00 taken? {slot_taken} (expect True)")
print(f"15:00 free?  {slot_free} (expect True)")

if rows == 4 and slot_taken and slot_free:
    print("\n✅ ALL TESTS PASSED")
else:
    print("\n❌ SOME TESTS FAILED")
