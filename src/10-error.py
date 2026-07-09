while True:
    try:
        x,y=eval(input("enter numbers: "))

        temp=x/y
        print(f"result: {temp}")
    except NameError:
        print("NameError")
    except ZeroDivisionError:
        print("ZeroDivisionError")


    except:
        print("except")
    else:
        print('The End.')
        break
    finally:
        print('finally')

#-------------
# NameError:a
# ValueError:10,5,100
# ZeroDivisionError:100,0
# SyntaxError:10 2
# TypeError:10

#------------