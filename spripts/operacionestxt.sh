#!/bin/bash

clear

echo -e "Hola, gracias por entrar\n"


# Mostrar contenido de un archivo

cat ../archivo.txt

totalLineas=$(wc -l < ../archivo.txt)
echo -e "\n El total de lineas es: $totalLineas"

contenido=$(sed -n "$linea"'1p' ../archivo.txt)
echo -e "\n El contenido de la primera linea $linea es: $contenido"

read -p "Indica el nuevo contenido dela linea $linea:" nuevoContenido
sed -i "$linea"'s/'"$contenido"'/'"$nuevoContenido"'/' ../archivo.txt

read -p "Indica texto para añadir al final: " texto
echo "$texto" >> ../archivo.txt
cat ../archivo.txt

#Eliminar linea en concreto
read -p "indica la linea a borrar: " linea
sed -i "$linea"'d' ../archivo.txt

#Eliminar linea en blanco ()
sed -i '/^$/d' ../archivo.txt

cat ../archivo.txt

# Obtener coincidencias de busqueda
read -p "Indica la palabra a buscar: " palabra
grep -n "$palabra" ../archivo.txt

#Capturar el numero delineas donde aparece
lineas=$(grep -n "final" ../archivo.txt | cut -d 'd' -f1)

for l in $lineas; do
  echo "La linea $l esta presente"
  done

