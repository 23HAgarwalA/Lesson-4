Amount = int(input("Please enter amount for withdrawal:"))
note_1 = Amount//50
note_2 = (Amount%50)//20
note_3 = ((Amount%50)%20)//10
note_4 = (((Amount%50)%20)%10)//5
coin_1 = ((((Amount%50)%20)%10)%5)//2
coin_2 = (((((Amount%50)%20)%10)%5)%2)//1
print ("notes of 50 pounds", note_1)
print ("notes of 20 pounds", note_2)
print ("notes of 10 pounds", note_3)
print ("notes of 5 pounds", note_4)
print ("coins of 2 pounds", coin_1)
print ("coins of 1 pound", coin_2)