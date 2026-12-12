class Variable:
    def __init__(self, is_bind, vartype, is_const, name, value=None):
        self.is_bind = is_bind
        self.vartype = vartype
        self.is_const = is_const
        self.name = name
        if not value == None:
            self.value = value
            self.is_init = True
        else:
            self.is_init = False

    def __repr__(self):
        return f"{"inited" if self.is_init else "uninited"}{"const " if self.is_const else "var "}{"binded " if self.is_bind else ""}{self.vartype} {self.name} = {self.value}"

    def equal(self, other):
        if other.is_init:
            if not self.is_const:
                if isinstance(other, Variable):
                    if self.vartype == other.vartype:
                        self.value = other.value
                        return True
                    else:
                        if not self.is_bind:
                            self.is_init = True
                            self.vartype = other.vartype
                            self.value = other.value
                        else:
                            raise Exception(f"{self.name} is type-binded, and {other.name} is another type")
                else:
                    raise Exception(f"{other} is not a variable")
            else:
                raise Exception(f"{self.name} is const")

    def __add__(self, other):
        if isinstance(other, Variable):
            match (self.vartype, other.vartype):
                #===  INT  ===
                case ("Int", "Int"):    return self.value + int(other.value)
                case ("Int", "Trit"):   return self.value + int(other.value.value)
                case ("Int", "Float"):  return self.value + int(other.value)
                case ("Int", "Char"):   return self.value + ord(other.value)
                #=== FLOAT ===
                case ("Float", "Int"):  return self.value + float(other.value)
                case ("Float", "Trit"): return self.value + float(other.value.value)
                case ("Float", "Float"):return self.value + float(other.value)
                case ("Float", "Char"): return self.value + float(ord(other.value))
                #===  CHAR ===
                case ("Char", "Trit"):          return chr(ord(self.value) + int(other.value.value))
                case ("Char", "Int" | "Float"): return chr(ord(self.value) + int(other.value))
                case ("Char", "Char"):          return chr(ord(self.value) + ord(other.value))
                #===  TRIT ===
                case ("Trit", "Trit"):          return Trit((self.value.value + other.value.value) > 0 if not self.value.is_iduno and not other.value.is_iduno else -1)
                case ("Trit", "Int" | "Float"): return Trit((self.value.value + int(other.value)) > 0 if not self.value.is_iduno else -1)
                case ("Trit", "Char"):          return Trit((self.value.value + ord(other.value)) > 0 if not self.value.is_iduno else -1)
                #===  LIST ===
                case ("List", "Int" | "Trit" | "Float" | "Char" | "List"): return self.value + [other.value]
                #=== ERROR ===
                case _:
                    raise Exception(f"You cant add {other.name} to {self.name}")

    def __iadd__(self, other):
        self.equal(Variable(self.is_bind, self.vartype, self.is_const, self.name, self.__add__(other)))
        return self


if __name__ == "__main__":
    num1 = Variable(False, "Int", False, "num1", 12)
    print(num1)
    num2 = Variable(False, "Int", False, "num2", 12)
    print(num2)
    num1 += num2
    print("num1 += num2")
    print(num1)

