from enum import Enum

class UserType(Enum):
    ADMIN = "admin"
    CLIENT = "client"

class RoomType(Enum):
    STANDART = "standart"
    COMFORT = "comfort"
    LUX = "lux"

class StatusType(Enum):
    CANCELLED = 'cancelled'
    CONFIRMED = 'confirmed'
    PENDING = 'pending'
    COMPLETED = 'completed'
