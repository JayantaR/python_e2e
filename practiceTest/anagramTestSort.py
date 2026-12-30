class anagramTest:
    def isAnagramSort(self, s: str, t:str) -> bool:
        if len(s) != len(t):
            return False

        return sorted(s)==sorted(t)

anaTest= anagramTest()
print(anaTest.isAnagramSort('racecar','carrace'))
print(anaTest.isAnagramSort('racecar','car'))



