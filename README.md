<div align="center">

# 🎨 StyleHub

### Entorno de desarrollo Odoo con Docker

[![Odoo](https://img.shields.io/badge/Odoo-18-714B67?style=for-the-badge&logo=odoo&logoColor=white)](https://www.odoo.com/)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-15-316192?style=for-the-badge&logo=postgresql&logoColor=white)](https://www.postgresql.org/)
[![Docker](https://img.shields.io/badge/Docker-Compose-2496ED?style=for-the-badge&logo=docker&logoColor=white)](https://www.docker.com/)

</div>

---

## 📋 Descripción

**StyleHub** es un entorno de desarrollo completo para Odoo 18 utilizando Docker Compose. Este proyecto proporciona una configuración lista para usar que incluye Odoo y PostgreSQL, permitiéndote comenzar a desarrollar módulos personalizados en minutos.

## ✨ Características

- 🚀 Odoo 18 preconfigurado
- 🗄️ PostgreSQL 15 como base de datos
- 📦 Volúmenes persistentes para addons y datos
- 🔧 Fácil de configurar y usar
- 🐳 Completamente contenerizado con Docker

## 🛠️ Requisitos Previos

Antes de comenzar, asegúrate de tener instalado:

- [Docker](https://www.docker.com/get-started)
- [Docker Compose](https://docs.docker.com/compose/install/)

## 🚀 Inicio Rápido

1. **Clona el repositorio**
   ```bash
   git clone https://github.com/Yonderus/StyleHub.git
   cd StyleHub
   ```

2. **Inicia los contenedores**
   ```bash
   docker-compose up -d
   ```

3. **Accede a Odoo**
   
   Abre tu navegador y visita: [http://localhost:8069](http://localhost:8069)

   **Credenciales por defecto:**
   - Usuario: `odoo`
   - Contraseña: `odoo`

## 📁 Estructura del Proyecto

```
StyleHub/
├── docker-compose.yml          # Configuración de Docker Compose
└── volumesOdoo/
    ├── addons/                 # Módulos personalizados de Odoo
    └── dataPostgreSQL/         # Datos persistentes de PostgreSQL
```

## 🔧 Configuración

### Variables de Entorno

El proyecto utiliza las siguientes variables de entorno configuradas en `docker-compose.yml`:

**Odoo:**
- `HOST`: db
- `USER`: odoo
- `PASSWORD`: odoo

**PostgreSQL:**
- `POSTGRES_USER`: odoo
- `POSTGRES_PASSWORD`: odoo
- `POSTGRES_DB`: postgres

### Puertos

- **8069**: Puerto de Odoo (HTTP)

## 📦 Agregar Módulos Personalizados

Para agregar tus propios módulos de Odoo:

1. Coloca tus módulos en la carpeta `./volumesOdoo/addons/`
2. Reinicia el contenedor:
   ```bash
   docker-compose restart web
   ```
3. Actualiza la lista de aplicaciones en Odoo

## 🛑 Comandos Útiles

```bash
# Iniciar los contenedores
docker-compose up -d

# Detener los contenedores
docker-compose down

# Ver logs
docker-compose logs -f web

# Reiniciar Odoo
docker-compose restart web

# Acceder a la consola de Odoo
docker-compose exec web odoo shell
```

## 🤝 Contribuciones

Las contribuciones son bienvenidas. Si tienes alguna sugerencia o mejora, siéntete libre de:

1. Hacer un Fork del proyecto
2. Crear una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abrir un Pull Request

## 📝 Licencia

Este proyecto está disponible como código abierto.

## 📧 Contacto

**Yonderus** - [@Yonderus](https://github.com/Yonderus)

---

<div align="center">
  
⭐ Si este proyecto te ha sido útil, considera darle una estrella

</div>
