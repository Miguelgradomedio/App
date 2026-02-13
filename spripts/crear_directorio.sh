#!/bin/bash

ruta="/tiendas/mYm"
nombre=$2
archivo=$3

#echo -e "\n Hola,haspasado como argumentos: \n"
#echo -e "Ruta: $ruta"
#echo -e "Nombre: $nombre"
#echo -e "Archivo: $archivo"
clear
#capturar el nombre del directorio
read -p "Indica la marca para la categoria"directorio

if [[ $directorio != null ]]
#Crear el directorio en la ruta
mkdir -p "$ruta/$directorio"


exit 75

