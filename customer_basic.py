import re
import customer_func as cf

custlist=[{'name':'군만두1','gender':'M','email':'b1.email.com','birthyear':1991},
          {'name':'군만두2','gender':'M','email':'b2.email.com','birthyear':1992},
          {'name':'군만두3','gender':'M','email':'b3.email.com','birthyear':1993},
          {'name':'군만두4','gender':'M','email':'b4.email.com','birthyear':1994},
          {'name':'군만두5','gender':'M','email':'b5.email.com','birthyear':1995},
          {'name':'군만두6','gender':'M','email':'b6.email.com','birthyear':1996}]

page=3

while True:
    choice=input('''
    다음 중에서 하실 일을 골라주세요 :
    I - 고객 정보 입력
    C - 현재 고객 정보 조회
    P - 이전 고객 정보 조회
    N - 다음 고객 정보 조회
    U - 고객 정보 수정
    D - 고객 정보 삭제
    Q - 프로그램 종료
    ''').upper()

    if choice=="I":        
        print("고객 정보 입력")
        page = cf.insertData(custlist, page)

    elif choice=="C":
        print("현재 고객 정보 조회")
        page = cf.curView(custlist, page)
    
    elif choice == 'P':
        print("이전 고객 정보 조회")
        page = cf.preView(custlist, page)

    elif choice == 'N':
        print("다음 고객 정보 조회")
        page = cf.nextView(custlist, page)

    elif choice=='D':
        print("고객 정보 삭제")
        page = cf.deleteData(custlist, page)

    elif choice=="U": 
        print("고객 정보 수정")
        page = cf.updateData(custlist, page)

    elif choice=="Q":
        print("프로그램 종료")
        break

    else:
        print("잘못된 입력입니다. 다시 시도해주세요.")






