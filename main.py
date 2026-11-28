#Jeffrey Axel Orellana Ramirez
from datetime import date

from producto import Producto
from producto_digital import ProductoDigital
from producto_perecible import ProductoPerecible

arroz = Producto(codigo='A001', nombre='Arroz 2Kg', precio=2.30, stock=5)
yogourt = ProductoPerecible(codigo='Y001', nombre='Yogourt 15ml'
                                , precio=2, stock=15, fecha_vencimiento=date(2026,12,12))
pd1 = ProductoDigital(codigo='R002', nombre='Depositos de Banco del Barrio',
                      precio=0.50, url='https://www.bbarrio.fin.ec')
print(arroz)
print(yogourt)
print('*'.center(50,'*'))
print(pd1)

yogourt.precio = 3.00
print(yogourt)
yogourt.reponer(8)
print(f'El nuevo stock es {yogourt.stock}')

#Taller 13/11/2026
from empleado import Empleado
from cajero import Cajero
from bodeguero import Bodeguero

if __name__ == "__main__":
    # Crear empleados
    cajero1 = Cajero("Ana Gómez", 450.0, 3)
    bodeguero1 = Bodeguero("Luis Soto", 400.0, "Matutino") # Nombre, sueldo, turno

    print(cajero1)
    print(bodeguero1)

    # Intentamos poner un sueldo inválido
    cajero1.sueldo = -150.0

    # Asignamos un sueldo válido
    cajero1.sueldo = 500.0
    print(cajero1)