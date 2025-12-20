from ZaawansowaneProgramowanie.Klasy.Properties.Property import Property


class House(Property):
  def __init__(self, area, rooms: int, price, address, plot: int):
    super().__init__(area, rooms, price, address)
    self.plot = plot
  def __str__(self):
    return(f'Property: {self.area} m2, {self.rooms} rooms, {self.price}, {self.address}; House: {self.plot} m2')