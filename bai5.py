
print("==============================================")
print("   HE THONG KIOSK KHAI BAO TU PHUC VU")
print("        BENH VIEN SUC KHOE VANG")
print("==============================================")
print("Vui long nhap thong tin theo huong dan.\n")



patient_id = input(
    "Nhap ma benh nhan (Vi du: BN001): "
)

patient_name = input(
    "Nhap ho va ten day du (Vi du: Nguyen Van A): "
)

patient_age = input(
    "Nhap tuoi benh nhan bang so nguyen (Vi du: 25): "
)

gender = input(
    "Nhap gioi tinh (Nam/Nu/Khac): "
)

phone_number = input(
    "Nhap so dien thoai (Vi du: 0988123456): "
)


body_temperature = input(
    "Nhap nhiet do co the theo do C (Vi du: 36.5): "
)

heart_rate = input(
    "Nhap nhip tim BPM (Vi du: 72): "
)

body_weight = input(
    "Nhap can nang theo kg (Vi du: 60.5): "
)


patient_age = int(patient_age)

body_temperature = float(body_temperature)

heart_rate = int(heart_rate)

body_weight = float(body_weight)



print("\n")
print("==================================================")
print("         PHIEU KHAM BENH DIEN TU")
print("==================================================")

print(f"Ma benh nhan      : {patient_id}")
print(f"Ho va ten         : {patient_name}")
print(f"Tuoi              : {patient_age}")
print(f"Gioi tinh         : {gender}")
print(f"So dien thoai     : {phone_number}")

print("--------------------------------------------------")

print(f"Nhiet do co the   : {body_temperature} do C")
print(f"Nhip tim          : {heart_rate} BPM")
print(f"Can nang          : {body_weight} kg")

print("==================================================")



print("\n")
print("==================================================")
print("              SYSTEM LOG")
print("==================================================")

print(f"patient_id        = {type(patient_id)}")
print(f"patient_name      = {type(patient_name)}")
print(f"patient_age       = {type(patient_age)}")
print(f"gender            = {type(gender)}")
print(f"phone_number      = {type(phone_number)}")
print(f"body_temperature  = {type(body_temperature)}")
print(f"heart_rate        = {type(heart_rate)}")
print(f"body_weight       = {type(body_weight)}")

print("==================================================")
