# wikipedia / doc
https://en.wikipedia.org/wiki/Applesoft_BASIC
https://en.wikipedia.org/wiki/Reverse_video
https://www.retroisle.com/general/appledos.php

# extention vscode / useless?
https://github.com/maziac/DeZog
vA ZX81 BASIC to P-File Converter and a Viewer for P-Files

# java jdk 21
https://www.oracle.com/java/technologies/downloads/#java21

# applecommander pour la commande ac
https://applecommander.github.io/install/
https://github.com/AppleCommander/AppleCommander/releases

# executer des fichiers
## pour avoir une image dos 33 vide !
https://mirrors.apple2.org.za/ftp.apple.asimov.net/images/masters/
cp "./dsk/EMPTY DOS33.DSK" "./dsk/bootable.dsk"

## List
java -jar ./ac.jar -ls ./dsk/bootable.dsk

## retirer le HELLO de base
java -jar ./ac.jar -d "./dsk/bootable.dsk" HELLO

## mettre le .bas en auto exécuté
cat ./bas/helloworld.bas | java -jar ac.jar -bas ./dsk/bootable.dsk HELLO

## revenir à un .bas
java -jar ac.jar -e ./dsk/bootable.dsk HELLO > ./bas/out.bas

## mettre dans le site d'émulation
https://www.scullinsteel.com/apple2/
