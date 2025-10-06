
def divide_number():
    
    try:
        a = int(input("Ingresa el numerador: "))
        b= int(input("Ingresa el denominador: "))
    
        result = a / b
        print(result)
        return result
    
    
    except ValueError:
        print("Por favor ingresa solo numeros.")
    except ZeroDivisionError:
        print("No se puede dividir entre cero.")
    except Exception as error:
        print(type(error))
    else:
        pass
    finally:
        print("Gracias por usar nuestra calculadora.")
    

divide_number()