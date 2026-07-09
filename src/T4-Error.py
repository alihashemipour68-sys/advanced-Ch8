# define Python user-defined exceptions
class Error(Exception):
   """Base class for other exceptions"""
   pass

class ValueTooSmallError(Error):
   """Raised when the input value is too small"""
   pass

class ValueTooLargeError(Error):
   """Raised when the input value is too large"""
   pass
class ValueSmallError(Error):
       """Raised when the input value is small"""
       pass

class ValueLargeError(Error):
   """Raised when the input value is large"""
   pass


number = 10

while True:
   try:
       i_num = int(input("Enter a number: "))
       if   (number-i_num)>2:
           raise ValueTooSmallError
       elif (i_num - number)>2:
           raise ValueTooLargeError
       elif   0<(number-i_num)<=2:
           raise ValueSmallError
       elif 0<(i_num - number)<=2:
           raise ValueLargeError
       break
   except ValueTooSmallError:
       print("This value is too small, try again!")
       print()
   except ValueTooLargeError:
       print("This value is too large, try again!")
       print()
   except ValueSmallError:
       print("This value is little small, try again!")
       print()
   except ValueLargeError:
       print("This value is little large, try again!")
       print()

print("Congratulations! You guessed it correctly.")