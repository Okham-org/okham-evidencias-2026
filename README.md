# Evidencias de OKHAM · diciembre de 2026

Este repositorio reúne los resultados archivados de los ensayos de memoria, reglas y proyecciones espaciales de OKHAM junto con su cronología y la comparación con los trabajos de OpenAI.

- [Historia y fuentes](HISTORIA.md)
- [Procedencia de cada archivo y huellas SHA-256](evidencias/PROCEDENCIA.md)
- [Resultados del 12 de diciembre](evidencias/12-diciembre/)
- [Resultados de E4.2 del 13 de diciembre](evidencias/13-diciembre-e42/)
- [Cronología breve](cronologia/timeline-x.png)

Desde la raíz, `sha256sum -c evidencias/SHA256SUMS` comprueba la integridad de las copias. `python3 verificar-e42.py` recalcula las medianas de los lotes archivados y contrasta sus huellas de respuesta y recuentos con el informe. Para volver a ejecutar los bancos originales se requiere el runtime privado. Los tiempos de cada banco son mediciones históricas.

La historia identifica las fuentes internas por proyecto, ruta relativa o ID de Memoria. Los archivos con la etiqueta «extracto» tienen una huella propia y conservan la huella del archivo original.
