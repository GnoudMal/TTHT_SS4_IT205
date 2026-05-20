# Quy tắc 1 (Giới hạn lượt chơi): Mỗi khách hàng chỉ có tối đa 5 lần cơ hội để đưa ra dự đoán của mình.
# Quy tắc 2 (Gợi ý thông minh): Sau mỗi lần khách hàng nhập một số và đoán sai,
#  máy tính phải thông báo cho khách hàng biết số họ
#  vừa nhập đang lớn hơn hay nhỏ hơn mã số may mắn của hệ thống để họ có cơ sở điều chỉnh ở lần đoán tiếp theo.
# Quy tắc 3 (Điểm dừng trò chơi): Trò chơi phải kết thúc lập tức ngay khi xảy ra một
#  trong hai trường hợp: hoặc khách hàng đã đoán chính xác mã số, hoặc khách hàng đã
#  sử dụng hết cả 5 lượt đoán của mình.
# Quy tắc 4 (Thông báo kết quả): Khi trò chơi kết thúc, hệ thống dựa vào
#  kết quả đoán của khách để đưa ra lời chào phù hợp: Hoặc chúc mừng họ
#  trúng thưởng quà đặc biệt, hoặc thông báo họ đã hết lượt và chúc may mắn lần sau.

max_attemps = 5
correct_number = 69
status = False

for i in range(1,6,1):
    input_number = int(input("Mời nhập vào số cần đoán:"))
    if(input_number > correct_number):
        print("GỢi ý: Số của bạn đang lớn hơn số may mắn")
    elif (input_number < correct_number):
        print("GỢi ý: Số của bạn đang nhỏ hơn số may mắn")
    else:
        status = True
        print("Chúc mừng bạn đã đoán chính xác số may mắn!!")
        break

if(status == False):
    print("Bạn đã hết lượt") 

print("Trò Chơi Kết Thúc")
