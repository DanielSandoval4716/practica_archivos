"""
Crear un programa que dados una lista de alumnos y sus notas separados
por comas y | (pipe), guarde en un archivo de texto el promedio de las
notas de cada estudiantes python practica.py Juan,98,87,89,90|Jose,90,43,20,40|Pedro,70,80,89,90

"""
import sys
def pr(notas):
    s = 0
    for nt in notas:
        s = s+int(nt)
    return s/len(notas)

def principal():
    plano = input("ingrese la lista en el formato: (Alumno,nota1,nota2,nota3...|Alumno2,nota1....):\n")
    als = {}
    for al in plano.split("|"):
        pt = al.split(",")
        nts = pt[1:]
        als[pt[0]] = nts
    arch = open("promedios.txt","a")
    for alumno in als:
        arch.write(f"{alumno} = {pr(als[alumno])}\n")
    arch.close()

principal()