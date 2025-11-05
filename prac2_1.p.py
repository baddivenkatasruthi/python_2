class Car:
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year
    def start(self):
        print(self.make, self.model, "started")
    def stop(self):
        print(self.make, self.model, "stopped")

c = Car("Toyota", "Corolla", 2022)
c.start()
c.stop()
