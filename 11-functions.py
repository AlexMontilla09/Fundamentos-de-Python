
# Parametros
def hello(greet="Hello", name="Guest"):
   print(f"{greet}, {name}")


# Argumentos
hello("Hola", "Alex")
hello("Ciao", "Michelle")
hello()
hello(name="Alexander", greet="Hello")


def big_fuction(*args, **kwargs): 
    print(args)
    print(kwargs)
    return kwargs
    
print(big_fuction(1, 2, 3, 4, 5, 6, 7, num1=77, numw=100))