from enum import Enum
from datetime import datetime, timedelta
from abc import ABC, abstractmethod
from threading import lock

class Size(Enum):
    Small = 1
    Medium = 2
    Large = 3

class State(Enum):
    ACTIVE = 1
    FREE = 2
    EXPIRED = 3

class CompartmentFindingStrategy(ABC):
    @abstractmethod
    def find_compartment(self, package: Package, lockers: list[Locker]):
        pass

class SizeBasedCompartmentFindingStrategy(CompartmentFindingStrategy):
    def find_compartment(self, package: Package, lockers: list[Locker]) -> [Locker, Compartment]:
        for locker in lockers:
            for compartment in locker.compartments:
                if compartment.status == State.FREE and compartment.size >= package.size:
                    return locker, compartment
        raise Exception("No compartment present.")


class Compartment:
    def __init__(self, compartment_id: int, size: Size):
        self.id = compartment_id
        self.size = size
        self.status = State.FREE
    
    def mark_compartment_free(self):
        self.status = State.FREE
        
    def mark_compartment_occupied(self):
        self.status = State.ACTIVE

class Locker:
    def __init__(self, locker_id: int, compartments: list[Compartment]):
        self.id = locker_id
        self.compartments = compartments

class Customer:
    def __init__(self, customer_id: int, phone: str):
        self.id = customer_id
        self.phone = phone

class Package:
    def __init__(self, package_size: Size, package_id: int):
        self.id = package_id
        self.size = package_size

class PackageAssignment:
    def __init__(self, assignment_id: int, package_id: int, customer_id: int, compartment: Compartment, generated_otp: int, state: State):
        self.id = assignment_id
        self.package_id = package_id
        self.customer_id = customer_id
        self.otp = generated_otp
        self.expiry = datetime.now() + timedelta(days=7)
        self.compartment = compartment
        self.state = state
    
    def mark_package_assignment_free(self):
        self.state = State.FREE
        
    def mark_package_assignment_occupied(self):
        self.state = State.ACTIVE

class PackageAssignmentManager:
    def __init__(self):
        self.assignments: list[PackageAssignment] = []
    
    def create_package_assignment(self, package_assignment_id: int, package_id: int, customer_id: int, compartment: Compartment, otp: int) -> PackageAssignment:
        package_assignment = PackageAssignment(
            package_assignment_id, # keeping it constant for now but we will have unique id here
            package_id,
            customer_id,
            compartment,
            otp
        )
        self.assignments.append(package_assignment)
        return package_assignment
    
    def find_package_assignment(self, order_id: int, customer_id: int, otp: int) -> PackageAssignment:
        for package_assignment in self.assignments:
            if package_assignment.package_id == order_id:
                if otp != package_assignment.otp:
                    raise Exception("Wrong OTP!")
                if package_assignment.expiry < datetime.now():
                    raise Exception("Pickup expired. Please contact support.")
                return package_assignment
        raise Exception("Package not found")


class OTPService:
    def generate_otp(self) -> int:
        return 123456 # hardcoded for now since details aren't important

class LockerManager:
    def __init__(self, lockers: list[Locker]):
        self.lockers = lockers
        self.compartment_finding_strategy = compartment_finding_strategy
        self.lock = threading.Lock()
    
    def find_compartment(self, package: Package):
        with self.lock:
            try:
                locker, compartment = self.compartment_finding_strategy.find_compartment(package, self.lockers)
                compartment.mark_compartment_occupied()
                return locker, compartment
            except:
                raise Exception("No compartment present.")

class LockerService:
    def __init__(self, otp_service: OTPService, locker_manager: LockerManager, package_assignment_manager: PackageAssignmentManager):
        self.otp_service = otp_service # 3rd party client
        self.locker_manager = locker_manager
        self.package_assignment_manager = package_assignment_manager

    def generate_assignment(self, package: Package, customer: Customer) -> PackageAssignment:
        # find the compartment
        locker, compartment = locker_manager.find_compartment(package)
        # generate the otp
        otp = self.otp_service.generate_otp()
        # create package assignment
        package_assignment = package_assignment_manager.create_package_assignment(123, package.id, customer.id, compartment, otp)
        return package_assignment

class RetrievalService:
    def __init__(self, locker_manager: LockerManager, package_assignment_manager: PackageAssignmentManager):
        self.locker_manager = locker_manager
        self.package_assignment_manager = package_assignment_manager
    
    def retrieve_package(self, customer: Customer, order_id: int, otp: int) -> bool:
        # Find the package
        package_assignment = self.package_assignment_manager.find_package_assignment(order_id, customer.id, otp)
        # Mark locker cleaned up.
        package_assignment.compartment.mark_compartment_free()
        return True
