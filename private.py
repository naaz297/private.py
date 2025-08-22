class Account:
    def __init__(self,acc_no, acc_pass):
        self.acc_no=acc_no
        self.__acc_pass=acc_pass

    def reset_pass(self):
            print(self.__acc_pass)
acc_1=Account("23345","naaz")
print(acc_1.acc_no)
print(acc_1.reset_pass())
