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
        self.relations = {}
        self.reactives = {}
        self.timer = 0
        self.journal = []

    def mutation(func):
        def inner(self, *args, **kwargs):
            self.timer += 1
            ret = func(self, *args, **kwargs)
            self.journal.append((self.timer, *ret))
            for name, facts in self.reactives.items():
                for fact in facts:
                    if ret[0] == "relate":
                        if ret[1] == fact[2] and ((ret[2] == fact[3] and ret[3] == fact[4]) or (ret[2] == fact[4] and ret[3] == fact[3])):
                            self.relate(fact[0], name, fact[1])
            return ret
        return inner
    
    @mutation
    def add_relation(self, name):
        if not (name in self.relations):
            self.relations[name] = {}
        return ["add_relation", name]

    @mutation
    def relate(self, relation, name, other):
        name = _coerce(name)
        other = _coerce(other)
        if name in self.relations[relation]:
            self.relations[relation][name].append(other)
        else:
            self.relations[relation][name] = [other]
        if name != other:
            if other in self.relations[relation]:
                self.relations[relation][other].append(name)
            else:
                self.relations[relation][other] = [name]
        return ["relate", relation, name, other]
    
    @mutation
    def derelate(self, relation, name, other):
        name = _coerce(name)
        other = _coerce(other)
        if other in self.relations[relation][name]:
            self.relations[relation][name].remove(other)
        else:
            raise Exception(f"{name} and {other} was\'nt related")
        if name != other:
            self.relations[relation][other].remove(name)
        else:
             raise Exception(f"{name} and {other} was\'nt related")
        return ["derelate", relation, name, other]

    @mutation
    def reactive(self, relation1, name1, name2, relation2, other1, other2):
        name1 = _coerce(name1)
        name2 = _coerce(name2)
        other1 = _coerce(other1)
        other2 = _coerce(other2)
        if name1 in self.reactives:
            self.reactives[name1].append([relation2, other1, other2])
        else:
            self.reactives[name1] = [[relation1, name2, relation2, other1, other2]]
        return ["reactive", relation1, name1, name2, relation2, other1, other2]

    @mutation
    def dereactive(self, relation1, name1, name2, relation2, other1, other2):
        name1 = _coerce(name1)
        name2 = _coerce(name2)
        other1 = _coerce(other1)
        other2 = _coerce(other2)
        if name1 in self.reactives:
            self.reactives[name1].remove([relation1, name2, relation2, other1, other2])
        return ["dereactive", relation1, name1, name2, relation2, other1, other2]

    def was(self, relation, name, other):
        name = _coerce(name)
        other = _coerce(other)
        for log in self.journal:
            log = list(log)
            if log[1] == "relation":
                if log[2] == relation and ((log[3] == name and log[4] == other) or (log[3] == other and log[4] == name)):
                    return True
        return False

if __name__ == "__main__":
    env = FactEnviroment()
    env.add_relation("equal")
    env.reactive("equal", "a", "b", "equal", "c", "d")
    env.relate("equal", "c", "d")
    print(env.reactives)
    print(env.relations["equal"])
    env.dereactive("equal", "a", "b", "equal", "c", "d")
    print(env.reactives)
