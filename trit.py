FALSE = 0
IDUNO = -1
TRUE  = 1

class Trit:
    def __init__(self, value):
        self.value = value

    def _coerce(self, other):
        return other if isinstance(other, Trit) else Trit(other)

    @property
    def is_iduno(self):
        return self.value == IDUNO

    def __and__(self, other):
        other = self._coerce(other) 
        if self.is_iduno or other.is_iduno:
            return Trit(IDUNO)
        else:
            return Trit(self.value and other.value)

    def __rand__(self, other):
        return self.__and__(other)

    def __or__(self, other):
        other = self._coerse(other)
        if self.is_iduno or other.is_iduno:
            return Trit(IDUNO)
        else:
            return Trit(self.value or other.value)

    def __ror__(self, other):
        return self.__or__(other)
    
    def __xor__(self, other):
        other = self._coerce(other)
        if self.is_iduno or other.is_iduno:
            return Trit(IDUNO)
        else:
            return Trit(self.value ^ other.value)

    def __rxor__(self, other):
        return self.__xor__(other)

    def __invert__(self):
        if self.is_iduno:
            return Trit(IDUNO)  
        else:
            return Trit(not self.value)

    def __bool__(self):
        raise TypeError("Use (==True) instead") 

    def __eq__(self, other):
        other = self._coerce(other)
        if self.value != IDUNO or other.value != IDUNO:
            try:
                return Trit(self.value == self._coerce(other).value)
            except ValueError:
                return False
        else: return Trit(IDUNO)

    def __repr__(self):
        names = {FALSE:"FALSE", TRUE:"TRUE", IDUNO:"IDUNO"}
        return 'trit.'+names[self.value]

if __name__ == "__main__":
    for i in range(-1, 2, 1): print(Trit(i)^IDUNO)

