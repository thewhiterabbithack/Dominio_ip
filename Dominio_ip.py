
import socket
import time
from termcolor import colored
import signal
import sys
import pyfiglet


banner = pyfiglet.figlet_format("THE WHITERABBIT")
print(banner)




# Script que saca la ip de un dominio y viceversa

def saliendo(sig, frame):
    print (colored('Adios y gracias por usar mi programa', 'yellow'))
    time.sleep(2)
    sys.exit(0)
signal.signal(signal.SIGINT, saliendo)


def convertir_dominio_ip():
    host = input('Dime el hostname: ')
    resultado = socket.gethostbyname(host)
    print (colored(f'[+] La ip del dominio es: {resultado}','red'))

def convertir_ip_dominio():
    ip = input('Dime la IP: ')
    result = socket.gethostbyaddr(ip)
    print (colored(f'[+] El dominio de la IP es: {result}', 'red'))

while True:
    print ('--- Menú ---')
    print ('1) Dominio a IP')
    print ('2) IP a dominio')
    print ('3) Salir')

    opcion = input('Dime la opción que has escogido: ')
    try:
        if opcion == '1':
            convertir_dominio_ip()
        elif opcion == '2':
            convertir_ip_dominio()
        elif opcion == '3':
            print (colored('Saliendo del programa...', 'green'))
            time.sleep (3)
            break
    except:
        print (colored('El domminio no responde', 'grey'))    
    


