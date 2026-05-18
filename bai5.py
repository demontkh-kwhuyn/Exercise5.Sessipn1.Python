name_patient = input ('Nhập tên bệnh nhân: ');
id_patient = input('Mã bệnh nhân: ')
age = int(input('Mời bạn nhập tuổi: '));
symptom = input ('Mời bạn nhập triệu chứng bênh: ');
body_temperature = float(input('Nhập nhiệt độ cơ thể: '))
heart_rate = int(input('Nhập nhịp tim: '))
weight = float(input ("Nhập cân nặng bệnh nhân : "))

print("=" *45)
print(' --- PHIẾU KHÁM BỆNH ĐIỆN TỬ --- ')
print(f"Bệnh nhân: {name_patient}" )
print(f"Mã bệnh nhân: {id_patient}")
print(f"Tuổi: {age}")
print(f"Triệu chứng: {symptom}")
print(f"Nhiệt độ cơ thể: {body_temperature}°C")
print(f"Nhịp tim: {heart_rate} nhịp/phút")
print(f"Cân nặng: {weight} kg")
print("=" *45)
 
print("\n" + "="*45)
print("================ [ LOG Hệ Thống ] ================")
print(f" [LOG] Biến `name_patient`      | Giá trị: {name_patient:<12} | Kiểu dữ liệu: {type(name_patient)}")
print(f" [LOG] Biến `id_patient`        | Giá trị: {id_patient:<12} | Kiểu dữ liệu: {type(id_patient)}")
print(f" [LOG] Biến `body_temperature` | Giá trị: {body_temperature:<12} | Kiểu dữ liệu: {type(body_temperature)}")
print(f" [LOG] Biến `heart_rate`        | Giá trị: {heart_rate:<12} | Kiểu dữ liệu: {type(heart_rate)}")
print(f" [LOG] Biến `weight`    | Giá trị: {weight:<12} | Kiểu dữ liệu: {type(weight)}")
print("===========================================================")