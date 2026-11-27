from dataclasses import dataclass


class RelativeDistance:
    def __init__(self, family_tree):
        self.people = {}
        for name, children in family_tree.items():
            self.people[name] = Person(childrem = children)
            parents, siblings = self.find_family(name, family_tree)
            self.people[name].parents = parents
            self.people[name].siblings = siblings

    def find_family(self, myname, family_tree):
        parents = set()
        siblings = set()
        for name, children in family_tree:
            if myname in children:
                parents.add(name)
                children.remove(myname)
                siblings.update(children)
        return parents, siblings

    def degree_of_separation(self, person_a, person_b):
        for who in (person_a, person_b):
            if who not in self.people:
                raise ValueError(f"Person {"A" if who == person_a else "B"} not in family tree.")
        seen = {person_a}
        distance = 0
        while True:



@dataclass
class Person:
    parents: set
    siblings: set
    children: set
