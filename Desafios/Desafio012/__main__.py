from personagens import *

def main():
    p1 = Guerreiro("Dark Knight", 1000)
    p2 = Mago("Soul Master", 800)
    p1.atacar(p2, 500)
    p2.curar()
    p2.atacar(p1, 500)
    p1.curar()
    p1.atacar(p2, 500)
    p2.atacar(p1, 500)
    p1.atacar(p2, 1000)

if __name__ == "__main__":
    main()