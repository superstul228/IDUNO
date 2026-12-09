def _coerce(other):
    return other if isinstance(other, Fact) else Fact(other)

class Fact:
    def __init__(self, name):
        self.name = name
    
    def __hash__(self): return hash(self.name)

    def __eq__(self, other):
        return self.name == _coerce(other).name
    
    def __repr__(self):
        return f"Fact({self.name})"

class FactEnviroment:
    def __init__(self, facts=None):
        self.equality = {}
        self.reactivity = {}
        self.timer = 0
        self.journal = []
    
    def mutation(func):
        def inner(self, *args, **kwargs):
            self.timer += 1
            res = func(self, *args, **kwargs)
            self.journal.append((self.timer, *res))
            for contr, facts in self.reactivity.items():
                for fact in facts:
                    if res[0] == fact[0] and res[1] == fact[2] and res[2] == fact[3]:
                        self.equal(contr, "TRUE")
            return res
        return inner

    @mutation
    def equal(self, name, other):
        name = _coerce(name)
        other = _coerce(other)
        if name in self.equality:
            self.equality[name].append(other)
        else:
            self.equality[name] = [other]
        if name != other:
            if other in self.equality:
                self.equality[other].append(name)
            else:
                self.equality[other] = [name]
        return ["equal", name, other]
    
    @mutation
    def not_equal(self, name, other):
        name = _coerce(name)
        other = _coerce(other)
        if name in self.equality:
            self.equality[name].remove(other)
        else:
            raise Exception(f"NotEqualedError: {name} was not equaled to {other}")
        if name != other:
            if other in self.equality:
                self.equality[other].remove(name)
            else:
                raise Exception(f"NotEqualedError: {name} was not equaled to {other}")
        return ["not_equal", name, other]

    def was(self, name, other):
        name = _coerce(name)
        other = _coerce(other)
        for log in self.journal:
            log = list(log)
            if log[1] == "equal":
                if (log[2] == name and log[3] == other) or (log[2] == other and log[3] == name):
                    return True
        return False

    def will(self, name, other1, other2, willtype):
        if name in self.reactivity:
            self.reactivity[name].append([willtype, name, other1, other2])
        else:
            self.reactivity[name] = [[willtype, name, other1, other2]]

if __name__ == "__main__":
    env = FactEnviroment()
    env.will("a", "b", "c", "equal")
    print(env.reactivity)
    print(env.equality)
    env.equal("4", "a")
    print(env.reactivity)
    print(env.equality)
