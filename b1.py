# trong dieu kien if else se xet tu tren xuong duoi neu thoa man 1 dieu kien cac dieu kien ben duoi se bo qua
# sua 120 len tren theo dung thu tu
print("=== EMERGENCY TRIAGE SYSTEM ===")
heart_rate = int(input("Enter patient's heart rate (bpm): "))
if heart_rate > 120:
    print("Priority: RED - Critical condition! Immediate action required.")
elif heart_rate > 100:
    print("Priority: YELLOW - Abnormal. Monitor closely.")
elif heart_rate < 60:
    print("Priority: BLUE - Bradycardia. Require ultrasound.")
else:
    print("Priority: GREEN - Stable. Please wait in the lobby.")
print("Triage process completed.")