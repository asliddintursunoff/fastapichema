from sqlalchemy.ext.asyncio import AsyncSession


class BookingRepository:
    def __init__(self,session:AsyncSession):
        self.session = session

    def get_by_id():
        pass