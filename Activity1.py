class vehicle:
    def __init__(self,name,speed,millage):
        self.name=name
        self.speed=speed
        self.millage=millage

class bus(vehicle):
    pass

school_bus=bus("school volvo",180,12)

print("name:",school_bus.name,"speed:",school_bus.speed,"millage:",school_bus.millage)