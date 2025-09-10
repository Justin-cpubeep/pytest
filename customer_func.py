def insertData(custlist, page):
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
    return page

def curView(custlist, page):
    print("현재 입력된 고객 정보는 다음과 같습니다.")
    print("지금 고객 인덱스번호는 {}입니다.".format(page))
    print(custlist[page])

def preView(custlist, page):
    page = page - 1
    if page < 0:
        print("첫번째 고객입니다. 이전 고객이 없습니다.")
        page = 0        
    else: 
        print("지금 고객 인덱스번호는 {}입니다.".format(page))
        print(custlist[page])
    return page

def nextView(custlist, page):
    page = page + 1
    if page > len(custlist)-1:
        print("마지막 고객입니다. 이전 고객이 없습니다.")
        page = len(custlist)-1
    else: 
        print("지금 고객 인덱스번호는 {}입니다.".format(page))
        print(custlist[page])
    return page

def updateData(custlist, page):
    while True:
        choice1=input('수정하시려는 고객 정보의 이메일을 입력하세요 : ') # 이메일 존재 여부 체크 필요
        idx=-1
        for i in range(0,len(custlist)):
            if custlist[i]['email'] == choice1:
                idx=i
        if idx==-1:
            print('등록되지 않은 이메일입니다.')       
            break
                    
        choice2=input('''
        다음 중 수정하실 정보를 골라주세요 
                name, gender, birthyear
        (수정할 정보가 없으면 'exit' 입력)
        ''')
        if choice2 in ('name','gender','birthyear'):
            custlist[idx][choice2]=input('수정할 {}을 입력하세요 :'.format(choice2))
            break
        elif choice2 =='exit':
            break
        else:
            print('존재하지 않는 정보입니다.')
            break
    return page

def deleteData(custlist, page):
    print("지금 고객 인덱스번호는 {}입니다.".format(page))
    confirm = input("정말 삭제하시겠습니까? (y/N): ").strip().lower()
    if confirm != 'y':
        print("삭제가 취소되었습니다.")
    else: 
        del custlist[page]
        print("삭제가 완료되었습니다.")
    return        
