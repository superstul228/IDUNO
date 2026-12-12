class Variable:
    def __init__(self, name, vartype, is_const, is_bind, value):
        self.name = name
        self.vartype = vartype
        self.is_const = is_const
        self.is_bind = is_bind
        self.value = value

    def equal(self, other):
        if not self.is_const:
            if isinstance(other, Variable):
                if self.vartype == other.vartype:
                    self.value = other.value
                    return True
                else:
                    if not self.is_bind:
                        self.vartype = other.vartype
                        self.value = other.value



class Integrer(Variable):
    def __init__(self, name, vartype, is_const, is_bind, value):
        super().self.__init__(self, name, vartype, is_const, is_bind, value)
        if isinstance(int, self.value):
            raise TypeError(f"{self.value} is not an int")

    def __add__(self, other):
        if isinstance(other, Variable):
            if self.vartype == other.vartype:
                return self.value + other.value

    def __radd__(self, other):
        return self.__add__(other)
        
    def __iadd__(self, other):
        self.equal(self.__add__(other))
        return self

    def __sub__(self, other):
        if isinstance(other, Variable):
            if self.vartype == other.vartype:
                return self.value + other.value

    def __rsub__(self, other):
        return (self.__sub__(other))

    def __isub__(self, other):
        self.equal(self.__sub__(other))
        return self

    def __mul__(self, other):
        if isinstance(other, Variable):
            if self.vartype == other.vartype:
                return self.value * other.value

    def __rmul__(self, other):
        return self.__mul__(other)

    def __imul__(self, other):
        self.equal(self.__mul__(other))
        return self

    def __truediv__(self, other):
        if isinstance(other, Variable):
            if self.vartype == other.vartype:
                return self.value / other.value
    
    def __rtruediv__(self, other):
        return self.__truediv__(other)

    def __itruediv__(self, other):
        self.equal(self.__truediv__(other))
        return self

    def __floordiv__(self, other):
        if isinstance(other, Variable):
            if self.vartype == other.vartype:
                return self.value // other.value
    
    def __rfloordiv__(self, other):
        return self.__floordiv__(self, other)

    def __ifloordiv__(self, other):
        self.equal(self.__floordiv__(self, other))
        return self

    def __mod__(self, other):
        if isinstance(other, Variable):
            if self

