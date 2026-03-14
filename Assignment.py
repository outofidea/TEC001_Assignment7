class Car:
    reg_num: str
    max_spd: int
    cur_spd: int
    traveled_dist: int

    def __init__(self, reg_num: str, max_spd: int):
        self.reg_num = reg_num
        self.max_spd = max_spd
        self.cur_spd = self.traveled_dist = 0

    def __str__(self):  # *slight smurfing here
        return f"Registration number: {self.reg_num} | Max speed: {self.max_spd} | Current speed: {self.cur_spd} | Traveled distance: {self.traveled_dist}"

    def accelerate(self, delta_v: int):
        new_spd = self.cur_spd + delta_v

        if new_spd > self.max_spd:
            new_spd = self.max_spd
        elif new_spd < 0:
            new_spd = 0

        self.cur_spd = new_spd

    def drive(self, time_hrs: int):
        self.traveled_dist = self.traveled_dist + self.cur_spd * time_hrs


def change_speed(car: Car):
    print("delt_v += 30")
    car.accelerate(30)
    print("delt_v += 70")
    car.accelerate(70)
    print("delt_v += 50")
    car.accelerate(50)
    print(car)

    print("delt_v -= 200")
    car.accelerate(-200)
    print(car)


import random


def main():
    new_car = Car("ABC-123", 142)
    print(new_car)
    change_speed(new_car)

    #!still dont know whether python is statically or dynamically typed (js decide on one lol)
    race_cars: list[Car] = [
        Car(reg_num=f"ABC-{i+1}", max_spd=random.randint(150, 200)) for i in range(10)
    ]

    race_done = False
    while not race_done:  # * race till the integer overflows (maybe) lol
        for car in race_cars:
            if car.traveled_dist >= 10000:
                race_done = True
                break
            car.accelerate(random.randint(-10, 15))
            car.drive(1)

    print("--------------RACE IS DONE--------------")
    [print(car) for car in race_cars]


main()
