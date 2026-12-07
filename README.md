
# Proyecto DevOps – Sistema de Gestión de Documentos

## 1. Descripción del proyecto

El proyecto consiste en implementar una solución web multicomponente para la gestión y consulta de documentos, aplicando prácticas DevOps mediante Docker, Docker Compose y GitHub Actions.

La solución está compuesta por un frontend web y una API REST que permite consultar información de documentos.

## 2. Arquitectura de la solución

La solución considera los siguientes componentes:

- **Frontend:** Interfaz web desarrollada en HTML y servida mediante Nginx.
- **API:** Servicio backend desarrollado en Python con Flask.
- **Docker:** Contenedores independientes para frontend y API.
- **Docker Compose:** Orquestación de los servicios y comunicación mediante una red interna.
- **GitHub Actions:** Automatización del proceso de integración continua.

## 3. Estructura del proyecto

```text
s6-proyecto-devops/
├── .github/
│   └── workflows/
│       └── ci-pipeline.yml
├── api/
│   ├── src/
│   │   ├── app.py
│   │   └── requirements.txt
│   ├── tests/
│   └── Dockerfile
├── config/
├── evidencias/
├── frontend/
│   ├── src/
│   │   └── index.html
│   ├── Dockerfile
│   └── nginx.conf
├── .env
├── .env.example
├── .gitignore
└── compose.yaml
```

## 4. Requisitos previos

Para ejecutar el proyecto se requiere:

- Docker Desktop.
- Docker Compose.
- Git.
- Visual Studio Code (recomendado).

## 5. Configuración del entorno

Clonar el repositorio:

```bash
git clone https://github.com/valitapt-design/S6-Proyecto-DevOps.git
cd S6-Proyecto-DevOps
```

Configurar las variables de entorno utilizando como referencia el archivo `.env.example`.

Crear el archivo `.env` con los valores correspondientes a la configuración local.

## 6. Ejecución de la solución

Construir e iniciar los servicios:

```bash
docker compose up -d --build
```

Verificar el estado de los contenedores:

```bash
docker compose ps
```

Acceder al frontend desde:

http://localhost:8080

## 7. Verificación y pruebas

Verificar el estado de la API:

```bash
curl http://localhost:8080/health
```

Consultar los documentos:

```bash
curl http://localhost:8080/api/documentos
```

Las pruebas permiten verificar la disponibilidad del servicio y la respuesta del endpoint contextual correspondiente al sistema de gestión de documentos.

## 8. Integración continua con GitHub Actions

Se implementó un workflow en:

`.github/workflows/ci-pipeline.yml`

El pipeline se activa mediante eventos `push` y `pull_request` hacia la rama `main`.

Las etapas implementadas consideran:

1. Checkout del repositorio.
2. Validación de `compose.yaml`.
3. Construcción de imágenes Docker.
4. Inicio de los contenedores.
5. Verificación de disponibilidad del servicio.
6. Prueba del endpoint `/health`.
7. Prueba del endpoint `/api/documentos`.
8. Simulación del despliegue.
9. Detención de los contenedores.

La ejecución satisfactoria del workflow permite comprobar la automatización de las validaciones principales del proyecto.

## 9. Seguridad y protección de información sensible

Se incorporaron medidas para evitar la publicación accidental de credenciales y datos sensibles:

- Uso de `.env` para almacenar variables de configuración locales.
- Uso de `.env.example` como plantilla sin credenciales reales.
- Configuración de `.gitignore` para excluir archivos `.env`, logs y archivos temporales.
- Separación de la configuración del código fuente.
- Verificación de los archivos antes de realizar commits y publicaciones en GitHub.

Estas medidas contribuyen a reducir el riesgo de exposición de información sensible.

## 10. Análisis de resultados

La implementación permitió integrar los principales componentes de una solución DevOps.

Se logró desplegar una aplicación multicomponente mediante Docker Compose, estableciendo comunicación entre frontend y API a través de la infraestructura de contenedores.

Además, se implementó un pipeline de integración continua utilizando GitHub Actions, que automatiza la validación de la configuración, construcción de imágenes y ejecución de pruebas.

Las pruebas realizadas permitieron comprobar la disponibilidad del servicio y la respuesta de los endpoints definidos.

## 11. Mejoras propuestas

Como oportunidades de mejora se identifican:

- Incorporar análisis automatizado de vulnerabilidades en las imágenes Docker.
- Implementar una estrategia de despliegue continuo en un entorno productivo.
- Incorporar monitoreo y centralización de logs.
- Mejorar la cobertura de pruebas automatizadas de la API.
- Gestionar credenciales mediante GitHub Secrets.
- Incorporar controles adicionales de seguridad en los contenedores.

## 12. Conclusión

El proyecto permitió aplicar conocimientos y herramientas del enfoque DevOps, integrando automatización, contenerización, pruebas y despliegue simulado.

La solución desarrollada demuestra la importancia de integrar los procesos de desarrollo y operaciones mediante herramientas que facilitan la repetibilidad, trazabilidad y confiabilidad de las aplicaciones.
