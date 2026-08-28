




def main():
    from libs.CallBack.Delegate import Action
    a=Action( lambda x : print(x) )

    a.Invoke(10)
    pass


if __name__ == '__main__':
    main()