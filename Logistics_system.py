print("KHASIS EXPRESS!")
print("Enjoy seamless and hassle deliveries with us!!")


# List of locations:
Locations = ["Abule egba", "Agege", "Iyana ipaja", "Ikeja", "Oshodi","Maryland", 
             "Dopemu", "Ikotun", "Idimu", "Shasha", "Bariga","Jakande","Surulere",
             "Ejigbo", "Gbagada", "Ajoa estate", "Fagba", "Yaba", "Okota", "Festac town",
             "Ogba",  "Shomolu", "Lekki phase 1", "Agungi", "Ikorodu", "Ebute metta", "Surulere",
             "Ikate", "Ologolo", "Victoria island", "Oniru", "Ajah", "Kola", "Ipaja", "Idumota", "Apapa"
             ]



#Sort locations alphabetically:
Arranged_locations = sorted(Locations)
print(Arranged_locations)


#Loop through locations:
print("LOCATIONS IN LAGOS WE DELIVER TO")
for lt in Arranged_locations:
    print(f"- {lt}")



#Get customer's  necessary details:
Name = input("Enter your name: ").upper()
print(f"Hello!,{Name} Welcome to KHASIS EXPRESS.")
Pick_address = input("Enter your prefarred pick-up location: ")
Drop_address = input("Enter your prefarred drop-off location: ")
Content = input("Content of the item: ")
Number_items = input("Numbers of item: ")
Reciever_name = input("Enter  recipient name: ").upper()
Phone_number = int(input("Enter recipient  phone number: "))
Time = input("Enter your prefarred pick-up time (e.g 9am, 2pm etc): ")




#Categorizing delivery cost based on pick-up and drop-off locations:
if Pick_address == "Agege" and Drop_address == "Ejigbo":
    print(f"THE FEE IS: 5,500.00 Naira")
elif Pick_address == "Ogba" and  Drop_address == "Ajoa estate":
    print(f"THE FEE IS: 6,000.00 Naira")
elif Pick_address == "Iyana ipaja" and Drop_address == "Ejigbo":
    print(f"THE FEE IS: 5,000.00 Naira")
elif Pick_address == "Ikeja" and Drop_address == "Ejigbo":
    print(f"THE FEE IS: 6,500.00 Naira")
elif Pick_address == "Ikeja" and  Drop_address == "Idimu":
    print(f"THE FEE IS: 6,000.00 Naira")
elif Pick_address == "Oshodi" and Drop_address == "Ejigbo":
    print(f"THE FEE IS: 7,000.00 Naira")
elif Pick_address == "Oshodi" and Drop_address == "Shomolu":
    print(f"THE FEE IS: 6,000.00 Naira")
elif Pick_address == "Fagba" and Drop_address == "Oshodi": 
    print(f"THE FEE IS: 5,500.00 Naira")
elif Pick_address == "Abule egba" and Drop_address == "Shasha":
    print(f"THE FEE IS: 5,000.00 Naira")
elif Pick_address == "Abule egba" and Drop_address == "Iyana ipaja":
    print(f"THE FEE IS: 3,500.00 Naira")
elif Pick_address == "Abule egba" and Drop_address == "Ikotun":
    print(f"THE FEE IS: 5,000.00 Naira")
elif Pick_address == "Abule egba" and Drop_address == "Ejigbo":
    print(f"THE FEE IS: 5,000.00 Naira")
elif Pick_address == "Abule egba" and Drop_address == "Dopemu":
    print(f"THE FEE IS: 4,000.00 Naira")
elif Pick_address == "Abule egba" and Drop_address == "Idimu":
    print(f"THE FEE IS: 5,000.00 Naira")
elif Pick_address == "Abule egba" and Drop_address == "Ikeja":
    print(f"THE FEE IS: 5,000.00 Naira")
elif Pick_address == "Abule egba" and Drop_address == "Oshodi":
    print(f"THE FEE IS: 5,000.00 Naira")
elif Pick_address == "Abule egba" and Drop_address == "Fagba":
    print(f"THE FEE IS: 3,500.00 Naira")
elif Pick_address == "Abule egba" and Drop_address == "Ogba":
    print(f"THE FEE IS: 4,000.00 Naira")
elif Pick_address == "Abule egba" and Drop_address == "Yaba":
    print(f"THE FEE IS: 6,000.00 Naira")
elif Pick_address == "Abule egba" and Drop_address == "Ikorodu":
    print(f"THE FEE IS: 7,500.00 Naira")
elif Pick_address == "Abule egba" and Drop_address == "Shomolu":
    print(f"THE FEE IS: 6,000.00 Naira")
elif Pick_address == "Abule egba" and Drop_address == "Gbagada":
    print(f"THE FEE IS: 6,000.00 Naira")
elif Pick_address == "Abule egba" and Drop_address == "Bariga":
    print(f"THE FEE IS: 6,000.00 Naira")
elif Pick_address == "Abule egba" and Drop_address == "Agege":
    print(f"THE FEE IS: 4,000.00 Naira")
elif Pick_address == "Abule egba" and Drop_address == "Ajah":
    print(f"THE FEE IS: 8,500.00 Naira")
elif Pick_address == "Abule egba" and Drop_address == "Agungi":
    print(f"THE FEE IS: 7,500.00 Naira")
elif Pick_address == "Abule egba" and Drop_address == "Ikate":
    print(f"THE FEE IS: 7,500.00 Naira")
elif Pick_address == "Abule egba" and Drop_address == "Lekki phase 1":
    print(f"THE FEE IS: 7,500.00 Naira")
elif Pick_address == "Abule egba" and Drop_address == "Ologolo":
    print(f"THE FEE IS: 7,500.00 Naira")
elif Pick_address == "Abule egba" and Drop_address == "Oniru":
    print(f"THE FEE IS: 9,000.00 Naira")
elif Pick_address == "Abule egba" and Drop_address == "Victoria island":
    print(f"THE FEE IS: 8,000.00 Naira")
elif Pick_address == "Abule egba" and Drop_address == "Maryland":
    print(f"THE FEE IS: 6,000.00 Naira")
elif Pick_address == "Abule egba" and Drop_address == "Jakande":
    print(f"THE FEE IS: 7,500.00 Naira")
elif Pick_address == "Abule egba" and Drop_address == "Ebute metta":
    print(f"THE FEE IS: 6,500.00 Naira")
elif Pick_address == "Abule egba" and Drop_address == "Kola":
    print(f"THE FEE IS: 4,000.00 Naira")
elif Pick_address == "Abule egba" and Drop_address == "Okota":
    print(f"THE FEE IS: 5,500.00 Naira")
elif Pick_address == "Abule egba" and Drop_address == "Ajoa estate":
    print(f"THE FEE IS: 5,000.00 Naira")
elif Pick_address == "Abule egba"  and Drop_address == "Surulere":
    print(f"The FEE IS: 6,000.00 Naira")
elif Pick_address == "Abule egba"  and Drop_address == "Ipaja":
    print(f"The FEE IS: 5,000.00 Naira")
elif Pick_address == "Abule egba"  and Drop_address == "Festac town":
    print(f"The FEE IS: 7,000.00 Naira") 
elif Pick_address == "Abule egba" and Drop_address =="Apapa":
    print(f"THE FEE IS: 8,000.OO Naira")
elif Pick_address == "Abule egba" and Drop_address == "Surulere":
    print(f"THE FEE IS: 6,500.00 Naira") 
elif Pick_address == "Abule egba" and  Drop_address == "Idumota":
    print(f"THE FEE IS: 7,000.00 Naira")   
else:
    print("Delivery to the selected location is not available at the moment. Please enter a valid location from  the list above.")
    
    
    
#Customer delivery details summary:
print("-----DELIVERY DETAILS-----")
print(f"SENDER'S NAME: {Name}")
print(f"PICK-UP LOCATION: {Pick_address}")
print(f"DROP-OFF LOCATION: {Drop_address}")
print(f"CONTENT OF ITEM: {Content}")        
print(f"NUMBER OF ITEMS: {Number_items}")
print(f"RECIPIENT NAME: {Reciever_name}")
print(f"RECIPIENT PHONE NUMBER: {Phone_number}")
print(f"PICK-UP TIME: {Time}")
print("-----THANK YOU FOR CHOOSING KHASIS EXPRESS DELIVERY SERVICE-----")








































