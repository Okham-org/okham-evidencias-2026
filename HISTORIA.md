# De las reglas sobre memoria a las proyecciones del 24‑celda

Fechas de 2026 en CET. Las horas de la madrugada del 12 proceden de las marcas de modificación de los informes conservados. Las horas de tareas de YouTube corresponden al cierre o actualización del registro indicado. La revisión de Memoria abarcó los 15 proyectos del catálogo y METAMATICAS. La referencia de noviembre a `cell24` en Pilum era una clave de agrupación de objetos del juego.

## Antes de los ensayos espaciales

| Fecha | Evidencia |
|---|---|
| 24 nov. | OpenAI publica su trabajo de geometría euclídea de tensores. [Historial oficial](https://github.com/openai/math/blob/main/history.md) |
| 1 dic. | Reflexive Lab ejecuta una máquina de estados que consulta memoria nativa y SPARQL. Una política decide entre continuar, pedir más evidencia o detenerse. Se conservan 13 ejecuciones. Memoria de Reflexive Lab, `dd2fa5c2-143a-4228-a9d7-ada174108fb6`, fuente `docs/investigacion-aplicada.md`. |
| 2–3 dic. | Se documenta cómo extender el flujo mediante contratos y capacidades remotas. El historial Git de OKHAM Memory registra los pilotos privados de Linux y la referencia técnica. Memoria, `2fd8752d-0d77-49a2-8967-ba862c5ddee0`. La revisión deja abierta la fecha del primer trabajo espacial durante este intervalo. |

## 12 de diciembre · de los bitmaps a las reglas espaciales

Las rutas de origen de esta tabla son relativas a `OKHAM Memory/runtime`.

| Hora | Qué se probó | Evidencia |
|---|---|---|
| 02:49–03:23 | Comparación de índices y después bitmaps adaptativos para 65.536 posiciones. | [Resultados de bitmaps](evidencias/12-diciembre/memory-bitmap-results.json) · Informe interno `memory/bitmap-results.md`. |
| 03:46 | Composición de máscaras con los mismos conjuntos de entrada. | [Resultados](evidencias/12-diciembre/memory-chain-results.json) · `memory/chain-results.md`. |
| 03:57 | Actualización diferencial de un plan tras ediciones. El recuento y las palabras de salida se contrastaron con el cálculo completo. | [Resultados](evidencias/12-diciembre/memory-delta-results.json) · `memory/delta-results.md`. |
| 04:08 | `bitmapflow` ejecuta la regla de reservas confirmadas y no canceladas sobre 65.536 registros sintéticos. | [Resultados](evidencias/12-diciembre/bitmapflow-results.json) · `bitmapflow/results.md`. |
| 04:19 | Proyección tipada de reservas a salas y de salas a edificios. Una selección de ocho salas alcanzó cuatro edificios. El recorrido inverso alcanzó 32 salas, 24 sin una reserva inicialmente seleccionada. | [Resultados](evidencias/12-diciembre/pattern-results.json) · `pattern/results.md`. |
| 04:31 | Cubo booleano de 64 × 64 × 64, máscaras por ejes, composición y actualización diferencial. | [Resultados](evidencias/12-diciembre/cube-results.json) · `cube/results.md`. |
| 04:48 | Reconstrucción con restricciones y separación de bits conocidos y valores. | [Resultados](evidencias/12-diciembre/reconstruct-results.json) · `reconstruct/results.md`. |
| 05:04 | Ensayos de hipótesis, paridad y propagación paralela sobre cubos parciales. | [Resultados](evidencias/12-diciembre/reconstruct-hypotheses.json) · `reconstruct/hypotheses.md`. |
| 05:19 | Regla espacial sobre 16 fuentes y 262.144 coordenadas. OR dentro de cada grupo, AND entre grupos y refinamiento de regiones. | [Resultados](evidencias/12-diciembre/hypercube-results.json) · `hypercube/results.md`. |
| 05:36 | Las caras del octaedro seleccionan octantes para concentrar el recálculo. Se comprobaron consultas, ediciones y combinaciones de caras contra un control escalar. | [Resultados](evidencias/12-diciembre/hypercube-octahedron.json) · `hypercube/octahedron.md`. |
| 05:55 | El 24‑celda proyecta conjuntos mediante los ocho vecinos por cara de cada celda. La comparación exhaustiva cubre todas las máscaras de 24 bits en el politopo y en un anillo de grado ocho. | [Muestras y verificación](evidencias/12-diciembre/hypercube-cell24.json) · `hypercube/cell24.md` y `hypercube/cell24_test.go`. |
| 06:35–06:55 | Planos y vistas del 24‑celda para contar discrepancias. | Informes internos `hypercube/planes.md` y `hypercube/vision.md`. |
| 14:27 | Autómata articulado que responde a «anda» y «corre», con empujones y ocho transiciones estables. | Memoria de YouTube, `1fb654ee-8ec5-4b58-a97c-f3b93b1425b3`. |
| 18:28 | Incorporación pública de *Arithmetic Tensor Geometry*, 12 h 33 min después de la marca del informe del 24‑celda. La hora se recoge en el registro `6e3f7666-fbac-42bc-b25e-15dcfaf185e1`. | [Preprint](https://github.com/openai/math/tree/main/preprints/Arithmetic-tensor-geometry-December-11-2026) · [Historial](https://github.com/openai/math/blob/main/history.md). |
| 20:12 | Proyección de descartes de 729 opciones sobre puntos compartidos en Sudoku. La variante con propietario único se comparó con copias, control lineal y referencia. | Memoria de YouTube, `90605fe0-c911-4994-bfd7-1b30ccd7e37c`. |
| 21:02 | Ensayo separado de optimización sobre 414.594 sudokus. La variante ganadora redujo el tiempo un 5,2 % y conservó la misma huella. | Memoria de YouTube, `6e9a942a-066b-45c0-abad-498448596ecd`. |

El salto a reglas espaciales tiene tres pasos documentados: proyección entre lugares a las 04:19, reglas sobre coordenadas a las 04:31 y evaluación jerárquica de regiones a las 05:19. El octaedro y la vecindad del 24‑celda se probaron después sobre esas capacidades.

## 13–27 de diciembre · vistas, kernel y comparaciones

| Fecha | Evidencia |
|---|---|
| 13 dic. | Lectura con bits borrados, léxico e iconos. Memoria `1f50ef82-ea14-44d6-8f9b-210c52af5f95`. Cuatro representaciones de referencias espaciales contrastadas en 6.894 frases, `aab319be-3a74-43ee-a730-a72661ad6ec1`. E4.2 compila 512 puntos con varias referencias y hace que distintas vistas lean los mismos bits físicos, `e20c631d-730b-444e-afab-42b58c25013b`. [Informe y rondas E4.2](evidencias/13-diciembre-e42/). |
| 14 dic. | Materia simula agua con 100.000 puntos y 32 trabajadores a 51 FPS en el ensayo archivado. Memoria `8646173c-fb6f-4d6a-9721-147e1fa6ea01`. |
| 15 dic. | El perfil C1.6 integra vistas del 24‑celda y octaedros sobre cubos compartidos. Memoria `5ad23b8e-dc7d-45b3-8ffe-8fc6ff2446c4`. Perfil de memoria espacial interno `herramientas/okham-kernel/p335/README.md`. |
| 16 dic. | `cube_reference` registra pesos tensoriales de las esquinas de referencia. Es el primer cálculo llamado explícitamente tensorial recuperado. Memoria `949ae4b7-8575-4ffe-bccf-fae32e185d5e`, código interno `herramientas/okham-kernel/r2/verify.py`. |
| 17 dic. | Primera corona de 24‑celdas y pruebas de ejecución independiente. Memoria `7a2d7013-d3f1-4807-880b-cef4f0b1b0b0`, `74e2fe2f-2fbf-4161-a45e-a74446e799b2`, `e640b0f3-c8a7-4c67-bff5-dd37b0b2d3e4`. |
| 19–20 dic. | Guía sobre atlas y propagación diferencial, y ensayos de direccionamiento, trayectorias y compresión. Memoria `a551d59a-8bce-4b93-bf21-244c7a7353b9`, `f62e482f-8809-48b2-a176-028511fe00ae`, `32361dce-42e9-4fc9-925a-667613e9c3c0`. |
| 21 dic. | OKHAM‑03 compara las vistas, la congruencia y los perfiles de caché. Memoria `ac96ccda-0ffd-4260-bf00-f3578e386bc3`, PDF interno `Youtube/output/pdf/OKHAM-03.pdf`. OKHAM comprueba una CPU experimental de 8 bits, `e3ec81c5-e7a1-4ef9-b0de-0bb80f96a162`. OpenAI presenta Ada con demostraciones de control robótico, optimización GPU y RTL RISC‑V. [Anuncio](https://openai.com/index/voyager/). |
| 27 dic. | El laboratorio de OKHAM arranca Linux en Verilator con un núcleo RV64IMAC experimental. OKHAM sintetiza el decodificador y la lógica de saltos. Fuentes internas `OkhamKernel/examples/rv64/README.md` y `out/rv64-lab/tested/boot.log`. |

## Correspondencias matemáticas

1. **Unión de vecinos.** La unión booleana devuelve un 1 aunque varios vecinos activos coincidan en un destino. Una red construida con las puertas booleanas y las copias de bits que contempla el preprint puede calcular exactamente esa función. Aplicar esas puertas a la vecindad concreta del 24‑celda es una deducción a partir del prototipo de OKHAM. [Preprint, §9](https://mathcommunity.github.io/oai-math-revised/papers/Arithmetic-tensor-geometry-December-11-2026/paper.pdf#page=35)
2. **Congruencia.** Comparar exactamente los q bits inferiores equivale a comprobar congruencia módulo 2^q. En OKHAM la máscara selecciona bits conocidos. En el preprint la divisibilidad caracteriza un término del error de aproximación. [Preprint, teorema 1.1](https://mathcommunity.github.io/oai-math-revised/papers/Arithmetic-tensor-geometry-December-11-2026/paper.pdf#page=3)
3. **Índice compartido.** Doce vistas del mismo bit admiten doce ceros o doce unos. Son las configuraciones que describe un tensor diagonal binario. El preprint estudia el coste geométrico de compartir un índice. OKHAM usa una dirección común para garantizar coherencia entre vistas. [Preprint, §1.1](https://mathcommunity.github.io/oai-math-revised/papers/Arithmetic-tensor-geometry-December-11-2026/paper.pdf#page=2)

## Comprobaciones posteriores

- Pasaron las suites funcionales de `memory`, `bitmapflow`, `pattern`, `cube`, `reconstruct` y `hypercube` con el runtime privado. El archivo `cell24_test.go` coincide con la huella registrada en sus resultados. Se repitieron la proyección exhaustiva, las lecturas con sus controles y los puntos medios.
- El informe E4.2 se regeneró idéntico byte por byte desde las rondas originales con el verificador archivado. Se reconstruyó el ejecutable privado y se repitieron las auditorías R, D y F. Coincidieron las huellas de 414.594 sudokus y 65.536 asignaciones de turnos, y todos los contadores de R. En D y F varió un contador auxiliar. El binario reconstruido tiene una huella distinta del original, cuya ruta registrada ya no contiene el archivo. Las seis rondas históricas de rendimiento no se repitieron.
