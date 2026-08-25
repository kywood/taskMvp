from libs.Collections.Collection import ICollection, abCollection


class cDict(abCollection):

    def __init__(self) :
        super().__init__()
        self._setContainer(container={})



    def IsContainKey(self, key):
        return key in self.container

    def Put(self, key, value):
        self.container[key] = value

    def Get(self, key):
        return self.container.get(key)

    def Register(self, datas: dict):
        self.container.update(datas)

    def __iter__(self):
        return iter(self.container)

    def __setitem__(self, key, value):
        self.container[key] = value

    def __getitem__(self, key):
        return self.container[key]
#
#
# def main():
#     dict =  cDict()
#
#     dict.Put("k1", "v1")
#     dict.Put("k2", "v2")
#     dict.Put("k3", "v3")
#     dict.Put("k4", "v4")
#     dict.Put("k5", "v5")
#
#     b1= dict.IsContainKey(key="k1")
#     b2= dict.IsContainKey(key="k2")
#     b3= dict.IsContainKey(key="k3")
#
#     v1=dict.Get("k1")
#     v2=dict.Get("k2")
#     v3=dict.Get("k3")
#
#     print(v1)
#     print(v2)
#     print(v3)
#
#
#
#     pass
#
#
# if __name__ == '__main__':
#     main()

