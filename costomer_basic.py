import re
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
        customer={'name':'','gender':'',"email":'',"birthyear":''}
        customer['name']=input('이름을 입력해주세요.   : ')
        while True:
            customer['gender']=input('성별을 입력해주세요.(m/M, f/F)   : ').upper()
            if customer['gender'] in ('M','F'):
                break
        while True:
            customer['email']=input('이메일을 입력해주세요.   : ')
            check = 0
            for i in custlist:
                if i['email']==customer['email']:
                    check=1
                    break
            if check==0:
                break
            else:
                print("이메일이 중복됩니다.")
        while True:
            customer['birthyear']=input('출생년도를 입력해주세요.   : ')
            if str(customer['birthyear']).isdigit() and len(str(customer['birthyear']))==4:
                customer['birthyear']=int(customer['birthyear'])
                break
            else:
                print("태어난 년도 4자리를 정확히 입력해주세요.")
        custlist.append(customer)
        print(custlist)
        page=len(custlist)-1


    elif choice=="C":
        print("현재 고객 정보 조회")
        print("현재 입력된 고객 정보는 다음과 같습니다.")
        print("지금 고객 인덱스번호는 {}입니다.".format(page))
        print(custlist[page])
    
    elif choice == 'P':
        print("이전 고객 정보 조회")
        page = page - 1
        if page < 0:
            print("첫번째 고객입니다. 이전 고객이 없습니다.")
            page = 0
            continue
        else: 
            print("지금 고객 인덱스번호는 {}입니다.".format(page))
            print(custlist[page])

    elif choice == 'N':
        print("다음 고객 정보 조회")
        page = page + 1
        if page > len(custlist)-1:
            print("마지막 고객입니다. 이전 고객이 없습니다.")
            page = len(custlist)-1
            continue
        else: 
            print("지금 고객 인덱스번호는 {}입니다.".format(page))
            print(custlist[page])

    elif choice=='D':
        print("고객 정보 삭제")
        print("지금 고객 인덱스번호는 {}입니다.".format(page))
        confirm = input("정말 삭제하시겠습니까? (y/N): ").strip().lower()
        if confirm != 'y':
            print("삭제가 취소되었습니다.")
        del custlist[page]

    elif choice=="U": 
        print("고객 정보 수정")

    elif choice=="Q":
        print("프로그램 종료")
        break
    else:
        print("잘못된 입력입니다. 다시 시도해주세요.")
