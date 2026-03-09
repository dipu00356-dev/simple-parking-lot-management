#Parking Lot Management

class ParkingLot:
    def __init__(self, total_spots):
        self.total_spots = total_spots
        self.occupied_spots = 0
        self.parking_records = {}
    def vehicle_entry(self, license_plate):
        if self.occupied_spots < self.total_spots:
            self.occupied_spots += 1
            self.parking_records[license_plate] = "Parked"
            print(f"Vehicle {license_plate} entered. Available spots: {self.total_spots - self.occupied_spots}")
        else:
            print("Parking lot is full. Cannot accommodate more vehicles.")
    def vehicle_exit(self, license_plate):
        if license_plate in self.parking_records and self.parking_records[license_plate] == "Parked":
            self.occupied_spots -= 1
            self.parking_records[license_plate] = "Exited"
            print(f"Vehicle {license_plate} exited. Available spots: {self.total_spots - self.occupied_spots}")
        else:
            print(f"Vehicle {license_plate} not found in parking records.")

# Example usage
parking_lot = ParkingLot(5)
parking_lot.vehicle_entry("ABC123")
parking_lot.vehicle_entry("XYZ789")
parking_lot.vehicle_exit("ABC123")
parking_lot.vehicle_exit("XYZ789")




        