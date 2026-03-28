# Smart Real-Time Health Monitoring and Alert System

print("=== Smart Health Monitoring System ===\n")

def check_health(heart_rate, temperature):
    print("\nAnalyzing Health Data...\n")
    
    # Heart Rate Check
    if heart_rate < 60 or heart_rate > 100:
        print("⚠️ Alert: Abnormal Heart Rate!")
    else:
        print("✅ Heart Rate is Normal")

    # Temperature Check
    if temperature < 36 or temperature > 37.5:
        print("⚠️ Alert: Abnormal Body Temperature!")
    else:
        print("✅ Body Temperature is Normal")

    print("\nAnalysis Complete.")


# Taking input from user
try:
    heart_rate = float(input("Enter Heart Rate (bpm): "))
    temperature = float(input("Enter Body Temperature (°C): "))

    check_health(heart_rate, temperature)

except:
    print("❌ Invalid input! Please enter numeric values.")