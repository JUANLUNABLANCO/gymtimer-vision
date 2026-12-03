# Evidencias del taller

## Propósito

`evidences/` conserva resultados verificables y publicables del taller. No sustituye a las pruebas ejecutables ni debe utilizarse como
almacén de fotografías privadas, material audiovisual o documentos internos.

```text
tests/       → define y ejecuta comprobaciones
evidences/   → conserva resultados observados y su trazabilidad
private/     → conserva material local no publicable
```

La existencia de un archivo en esta carpeta no demuestra por sí sola que un criterio esté satisfecho. Cada evidencia debe identificar qué
se esperaba, qué se obtuvo y cómo puede comprobarse.

## Tipos de evidencia previstos

- **OCR:** comparación entre imagen autorizada, texto esperado y texto reconocido.
- **Intérprete:** texto controlado, JSON esperado y JSON obtenido.
- **Integración:** recorrido completo desde una fotografía hasta el JSON.
- **Dispositivo:** funcionamiento manual en el teléfono y navegador de referencia.
- **Privacidad:** observación del tráfico y ausencia de envío de la fotografía.
- **Rendimiento:** descarga inicial, latencia y memoria razonablemente observables.

No se crearán subcarpetas hasta que exista una evidencia real que justifique su ubicación.

## Registro mínimo

Cada evidencia deberá indicar como mínimo:

```markdown
# Evidencia <identificador breve>

- Slice:
- Fecha:
- Tipo de comprobación: automática | manual
- Entorno:
- Entrada o muestra:
- Resultado esperado:
- Resultado obtenido:
- Estado: correcto | incorrecto | parcial | bloqueado
- Procedimiento de reproducción:
- Prueba o documento relacionado:
- Revisión de privacidad:
```

Los campos no observados se marcarán como pendientes o no aplicables. No se completarán mediante suposiciones.

## Resultados esperados y obtenidos

- El resultado esperado debe definirse antes de interpretar el resultado real cuando la prueba lo permita.
- El resultado obtenido debe conservar errores, diferencias y limitaciones relevantes.
- Una evidencia parcial no se presentará como correcta.
- Un JSON válido se contrastará también por significado.
- Un fallo de OCR se distinguirá de un fallo del intérprete o de integración.
- Las correcciones posteriores deberán conservar la relación con el resultado que motivó el cambio.

## Trazabilidad

Cada evidencia deberá poder relacionarse con:

- El slice que la produjo.
- El criterio de aceptación comprobado.
- La versión o commit probado, cuando exista.
- La entrada utilizada.
- El procedimiento ejecutado.
- La persona que revisó manualmente el resultado, cuando corresponda.

No se duplicará una misma evidencia en varios documentos. Los informes y slices deberán enlazar a su ubicación canónica.

## Privacidad y publicación

- Solo se versionarán muestras sintéticas, anonimizadas o expresamente autorizadas.
- Las fotografías reales no autorizadas permanecerán en `private/`.
- Las capturas deberán revisarse para retirar rutas personales, credenciales, notificaciones y otros datos sensibles.
- Los documentos internos y el material audiovisual de preparación no pertenecen a esta carpeta.
- Antes de cada commit se comprobará que `private/` continúa ignorada y que ningún archivo privado está versionado o staged.
- `.gitignore` no protege un archivo que ya haya sido añadido al repositorio.

Si existe duda sobre la publicación de una muestra, se tratará como privada hasta recibir una decisión expresa.

## Reproducibilidad

Una evidencia reproducible deberá indicar:

- Dispositivo, navegador y versiones relevantes.
- Configuración o condiciones que puedan afectar al resultado.
- Comando o recorrido manual utilizado.
- Entrada exacta o identificador de la muestra privada.
- Resultado observado y momento de la observación.
- Limitaciones que impidan repetir la prueba de forma equivalente.

Las mediciones de rendimiento se presentarán como observaciones del entorno probado, no como garantías generales.

## Estado actual

Todavía no existen evidencias funcionales porque la aplicación no se ha implementado. Este documento define únicamente cómo registrarlas
cuando comiencen los slices autorizados.

## Referencias

- [Especificación del proyecto](../docs/01_Gobernance/01_project-specifications.md)
- [Visión general](../README.md)
