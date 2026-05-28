#câu1
price = int(input("Nhập đơn giá :"))
quatity = int(input("Nhập số lượng :"))

total_amount = price * quatity
print("Tổng tiền là :",total_amount)

if (total_amount >= 1000000):
    dis_total =total_amount * 0.9 
else:
    print("Số tiền bé hơn 1000000")

print("Số tiền phải trả là :",dis_total)
#câu2
passwork = "123456"
check = 0

for i in range(1,4):
    en_pass = input("Nhập mật khẩu : ")
    if (en_pass == passwork):
        print("Đăng nhập thành công")
        check = 1
        break
    else:
        print("Mật khẩu sai nhập lại")
        check = 0
if(check == 0 ):
    print("Bạn nhập quá số lần quy định , Tài khoản bị khoá")
#câu 3



