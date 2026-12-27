class coffeeMachine:
    def make_coffee(self):
        self._boilWater()
        self._grindBean()
        self._brew()
    print('Coffee Prepared ...')

    def _boilWater(self):
        print('Water boiled')

    def _grindBean(self):
        print('Bean Grinded')

    def _brew(self):
        print('Brewing Coffeee ..')
machine = coffeeMachine()
machine.make_coffee()