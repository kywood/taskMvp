from libs.Collections.Collection import ICollection, abCollection


class cQueue(abCollection):

    def __init__(self) :
        super().__init__()
        self._setContainer(container=[])


    def Add(self, value):
        self.container.append(value)

    def Remove(self,  value):
        if value in self.container:
            self.container.remove(value)

    def Get(self):
        return self.container.pop(0) if not self.IsEmpty() else None

    def Pop(self):
        return self.Get()

    def Peek(self):
        return self.container[0] if not self.IsEmpty() else None

    def Clear(self):
        self.container.clear()

    def IsEmpty(self):
        if len(self.container) == 0 :
            return True
        else:
            return False


    def __contains__(self, value):
        return value in self.container


    def __iter__(self):
        return iter(self.container)


    def __len__(self):
        return len(self.container)


    def __setitem__(self,  value):
        self.container.append(value)

    def __getitem__(self, value):
        return self.container.pop(0)
#

def main():

    q = cQueue()

    q.Add('a')
    q.Add('b')
    q.Add('c')


    print(q.Pop())
    print(len(q))

    pass

if __name__ == '__main__':
    main()
