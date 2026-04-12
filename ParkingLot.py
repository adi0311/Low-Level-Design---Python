from abc import ABC, abstractmethod
from enum import Enum
from datetime import datetime
import threading

class VehicleType(Enum):
    Bike = 1
    Car = 2
    Truck = 3


class Vehicle:
    def __init__(self, vehicle_number: int, vehicle_type: VehicleType):
        self.vehicle_number = vehicle_number
        self.vehicle_type = vehicle_type
    
    def get_type(self) -> str:
        return self.vehicle_type


class ParkingSlot:
    def __init__(self, slot_number: int, slot_type: VehicleType):
        self.slot_number = slot_number
        self.slot_type = slot_type
        self.is_occupied = False
    
    def mark_occupied(self):
        self.is_occupied = True
    
    def mark_unoccupied(self):
        self.is_occupied = False


class Floor:
    def __init__(self, floor_number: int, slots: list):
        self.floor_number = floor_number
        self.unoccupied_slots = slots
        self.occupied_slots = set()

    def occupy_slot(self, slot):
        if slot not in self.unoccupied_slots:
            raise Exception("Slot not available")

        self.unoccupied_slots.remove(slot)
        self.occupied_slots.add(slot)
        slot.mark_occupied()

    def release_slot(self, slot):
        if slot not in self.occupied_slots:
            raise Exception("Slot not occupied")

        self.occupied_slots.remove(slot)
        self.unoccupied_slots.add(slot)
        slot.mark_unoccupied()


class Ticket:
    def __init__(self, vehicle: Vehicle, floor: Floor, slot: ParkingSlot):
        self.vehicle = vehicle
        self.floor = floor
        self.slot = slot
        self.check_in = datetime.now()


class FindSlotStrategy(ABC):
    @abstractmethod
    def find_slot(self, floors: list[Floor], vehicle: Vehicle):
        pass


class FindNearestSlotStrategy(FindSlotStrategy):
    def find_slot(self, floors: list[Floor], vehicle: Vehicle):
        best_floor, best_slot = None, None
        for floor in floors:
            for slot in floor.unoccupied_slots:
                if slot.slot_type.value < vehicle.get_type().value:
                    continue
                if not best_floor:
                    best_floor, best_slot = floor, slot
                    continue
                if best_floor.floor_number > floor.floor_number:
                    best_floor, best_slot = floor, slot
                    continue
                if best_slot.slot_number > slot.slot_number: best_floor, best_slot = floor, slot
        return best_floor, best_slot


class PricingStrategy(ABC):
    @abstractmethod
    def calculate_price(self, ticket: Ticket):
        pass


class HourlyPricingStrategy(PricingStrategy):
    def __init__(self, hourly_rate):
        self.hourly_rate = hourly_rate

    def calculate_price(self, ticket: Ticket):
        check_out_time = datetime.now()
        check_in_time = ticket.check_in
        return (check_out_time - check_in_time).total_seconds() / 3600 * self.hourly_rate


class ParkingLot:
    def __init__(self, floors: list[Floor], parking_strategy: FindSlotStrategy, pricing_strategy: PricingStrategy):
        self.floors = floors
        self.parking_strategy = parking_strategy
        self.pricing_strategy = pricing_strategy
        self.lock = threading.Lock()

    def assign_slot(self, vehicle: Vehicle):
        with self.lock:
            floor, slot = self.parking_strategy.find_slot(self.floors, vehicle)
            if not slot:
                raise Exception("Parking Full")
            floor.occupy_slot(slot)
            return Ticket(vehicle, floor, slot)
    
    def release_slot(self, ticket: Ticket):
        with self.lock:
            ticket.floor.release_slot(ticket.slot)
            return self.pricing_strategy.calculate_price(ticket)


class EntryService:
    def generateTicket(self, vehicle: Vehicle, parking_lot: ParkingLot) -> Ticket:
        ticket = parking_lot.assign_slot(vehicle)
        return ticket

class ExitService:
    def generatePayslip(self, ticket: Ticket, parking_lot: ParkingLot) -> float:
        price = parking_lot.release_slot(ticket)
        return price
