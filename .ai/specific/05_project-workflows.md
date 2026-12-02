# Workflow — Recepción e inicialización de proyectos

Este workflow describe cómo recibir un encargo técnico y preparar el entorno antes de planificar funcionalidades o slices. El encargo
concreto y las instrucciones vigentes prevalecen. Aplicar solo los pasos pertinentes al tipo de proyecto.

## 1. Recibir y revisar el encargo

1. Leer el encargo original y las instrucciones aplicables de AGENTS.md y .ai/.
2. Identificar objetivo, alcance, restricciones, entregables, estado existente y autorizaciones.
3. Detectar decisiones pendientes o contradicciones importantes; presentar un resumen breve a Ninja.
4. Distinguir entre proyecto nuevo, proyecto existente y proyecto ya inicializado. Preservar todo trabajo existente. Cierre: Ninja conoce el
   estado inicial y aprueba qué preparación corresponde realizar.

## 2. Proponer la inicialización mínima

Cuando se trate de un proyecto nuevo, acordar con Ninja, antes de crear nada:

- Ubicación y nombre del proyecto dentro de OLYMPUS.
- Cuenta GitHub y repositorio remoto. En los talleres, proponer la cuenta nº 1 como referencia, sin asumirla automáticamente.
- Estrategia Git: main estable, ramas de trabajo cuando proceda y commits de preparación separados y coherentes.
- Archivos necesarios: README.md, .gitignore, especificación del encargo y documentación técnica mínima.
- Directorios necesarios según alcance, como docs/, evidences/ y private/ para materiales internos locales.
- Instrucciones de agentes: verificar AGENTS.md y .ai/generic/; decidir con Ninja el contenido propio de .ai/specific/.
- Exclusiones de Git de material privado antes de incorporarlo; revisar también qué se publicaría. No copiar estructuras completas ni
  inventar archivos que el proyecto no necesita.

Cierre: propuesta de estructura, Git y adaptación de IA revisada y aprobada por Ninja.

## 3. Preparar por pasos autorizados

1. Crear la estructura mínima aprobada sin sobrescribir materiales existentes.
2. Preparar Git local y remoto en la cuenta confirmada; verificar identidad de autor y destino.
3. Crear o adaptar README.md y .gitignore, y presentar el primer commit coherente.
4. Integrar o revisar AGENTS.md y .ai/, conservando las reglas genéricas aplicables y concretando la capa específica.
5. Consultar la [organización documental](./04_documentation.md) e incorporar únicamente las especificaciones, el encargo, la
   documentación y los espacios de evidencia acordados; separar lo público de lo privado.
6. Verificar formato Markdown, enlaces, estado Git y archivos que se publicarían. Para cada comando, indicar directorio, finalidad,
   resultado esperado y riesgo relevante. Ninja ejecuta los comandos de terminal y controla commits, pushes e integraciones según lo
   acordado. Las fases y commits se ajustan al proyecto; los tres commits de GymTimer Vision son un ejemplo, no una obligación universal.

Cierre: estructura y configuración verificadas, con evidencias del estado y aprobación de Ninja para dar por terminada la preparación.

## 4. Entregar a planificación funcional

Una vez aceptada la inicialización, consultar [to-vertical-slices](./skills/to-vertical-slices/SKILL.md) cuando se solicite descomponer el
encargo, planificar features, historias o slices, o ejecutar un slice autorizado.
Registrar cada resultado en la ubicación definida por la [organización documental](./04_documentation.md), respetando sus puertas de
aprobación.

En proyectos existentes ya preparados, ir directamente a esta fase tras verificar el estado y las autorizaciones.

Cierre: el agente presenta el siguiente trabajo propuesto y espera la autorización correspondiente.

## Regla transversal

Una fase aprobada no autoriza automáticamente la siguiente. Documentar lo comprobado sin duplicar decisiones, crear gestores de tareas
adicionales ni publicar material privado.
