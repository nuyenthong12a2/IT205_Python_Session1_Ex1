# Phân tích lỗi 
# Dò luồng thực thi của chương trình 
# Về cú pháp : Lệnh input , int ,gán biến = đều được viết đúng trong python 
# Nguyên nhân lỗi logic  : Nhầm lẫn thứ tự đặt tên bién trong các câu lệnh print(). Bạn đã ghép tên hãn sai với giá trị bién 

print ('------ Hệ THỐNG TIẾP NHẬN BỆNH NHÂN -----')

name_patient = input("Nhập tên bệnh nhân : ")
age = int(input("Mời bạn nhập tuổi :"));
symptom = input("Mời bạn nhập triệu chứng bệnh :");

print ("-" * 40)
print ('--- PHIẾU KHÁM BỆNH -----')
print ('Tên bệnh nhân:',name_patient)
print ('Tuổi:',age)
print ('Triệu chứng :',symptom)
print ("-" * 40)
