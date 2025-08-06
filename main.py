import time
import string
import re
import os # i will use this to clear the terminal
class MOMO:
    

    @classmethod
    def main_menu(cls):
            
        print('***************************************************************************'.center(100))

        print("Hello Welcome to Vodafone Cash Menu".center(100))
        print('***************************************************************************'.center(100))
        print("1.send money".center(100)+ "\n" +"2.Withdraw payments".center(100) +"\n"+ "3.Financial services".center(100) +"\n"+"4.My account".center(100)+"\n"+"5.Self service".center(100)+"\n")
        
        try:
            user_input=int(input())
            if user_input==1:
                time.sleep(0.5)
                os.system('cls')
                MOMO.sendMoney()
                    
            elif user_input==2:
                time.sleep(0.5)
                os.system('cls')
            elif user_input==3:
                time.sleep(0.5)
                os.system('cls')
            elif user_input==4:
                time.sleep(0.5)
                os.system('cls')
            else:
                print('selection out of range'.center(100))
                cls.main_menu()

        except ValueError:
            print('invalid input'.center(100))
            cls.main_menu()
       
       
       

            

    
    def __init__(self,name='Samuel Ebbah Boadi Junior',balance=190,limit=190,pin=2002):
        self.acc_holder=name
        self.acc_balance=balance
        self.daily_limit=limit
        self.acc_pin=pin
        
    

    @classmethod
    def update_daily_limit(cls,number):
        pass


    @classmethod
    def is_valid_vodafone(cls,number):
        return len(number)==10
        
    @classmethod
    def finalize_payment(cls):
        obj=MOMO()
        os.sys('cls')
        amount=input('Enter amount')
        reference=input('Enter reference')
        user_pin=input('Enter Pin')
        if obj.acc_pin==user_pin:
            os.system('cls')
            print('')
        else:
            print('Wrong pin')





            

    @classmethod
    def is_valid_mtn(cls,number):
        pass

    @classmethod
    def is_valid_airtel(cls,number):
        pass
        
    @classmethod
    def sendMoney(cls):
            print('***************************************************************************'.center(100))
            print("1.Telecel cash user".center(100)+ "\n" +"2.Other Networks".center(100) +"\n"+ "3.To other account".center(100) +"\n"+"4.To my favorites".center(100)+"\n")
            user_input=int(input('Select an option\t'))
            if user_input==1:
                os.system('cls')
                initial_receipient_number=input("Enter number\n")
                if MOMO.is_valid_vodafone(initial_receipient_number):
                    final_receipient_number=input('confirm number\n')
                    if initial_receipient_number==final_receipient_number:
                        cls.finalize_payment()
                    else:
                        os.system('cls')
                        print("Number mismatch".center(100))
                    
                else:
                    os.system('cls')
                    print("Sorry number is invalid".center(100))
                    
                   
                
    def withdrawMoney():
        pass
    
    def BuyAirtime():
        pass

    
if __name__=='__main__':
    MOMO.main_menu()
    # name=input("Provide name of account holder\t")
   
    pattern=r'^(\d{3})\d{7}'
    # print(re.match(pattern,number))
    

