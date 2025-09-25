OGzombies = int(input("starting zombies"))
infDay = int(input("how many do they infect per day"))
days = int(input("how many days do you wanna calc"))

for i in range (days):
    print("day:",(i+1))
    OGzombies = OGzombies * infDay
    print("Zombies:",OGzombies)