<div align="center">

# <img src="https://raw.githubusercontent.com/Tarikul-Islam-Anik/Animated-Fluent-Emojis/master/Emojis/Objects/Artist%20Palette.png" alt="Palette" width="40" height="40" /> StyleHub

### ✨ Entorno de desarrollo Odoo con Docker ✨

[![Odoo](https://img.shields.io/badge/Odoo-18-714B67?style=for-the-badge&logo=odoo&logoColor=white)](https://www.odoo.com/)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-15-316192?style=for-the-badge&logo=postgresql&logoColor=white)](https://www.postgresql.org/)
[![Docker](https://img.shields.io/badge/Docker-Compose-2496ED?style=for-the-badge&logo=docker&logoColor=white)](https://www.docker.com/)
[![License](https://img.shields.io/badge/License-Open%20Source-success?style=for-the-badge)](LICENSE)

<img src="https://capsule-render.vercel.app/api?type=waving&color=gradient&customColorList=12&height=100&section=header" width="100%"/>

</div>

## <img src="https://raw.githubusercontent.com/Tarikul-Islam-Anik/Animated-Fluent-Emojis/master/Emojis/Objects/Page%20with%20Curl.png" alt="Page" width="25" height="25" /> Descripción

**StyleHub** es un entorno de desarrollo completo para **Odoo 18** utilizando Docker Compose. Este proyecto proporciona una configuración lista para usar que incluye Odoo y PostgreSQL, permitiéndote comenzar a desarrollar módulos personalizados en minutos.

## <img src="https://raw.githubusercontent.com/Tarikul-Islam-Anik/Animated-Fluent-Emojis/master/Emojis/Travel%20and%20places/Sparkles.png" alt="Sparkles" width="25" height="25" /> Características

<div align="center">

| Característica | Descripción |
|:-------------:|:------------|
| <img src="https://raw.githubusercontent.com/Tarikul-Islam-Anik/Animated-Fluent-Emojis/master/Emojis/Travel%20and%20places/Rocket.png" alt="Rocket" width="25" height="25" /> | **Odoo 18 preconfigurado** y listo para usar |
| <img src="https://raw.githubusercontent.com/Tarikul-Islam-Anik/Animated-Fluent-Emojis/master/Emojis/Objects/Card%20File%20Box.png" alt="Database" width="25" height="25" /> | **PostgreSQL 15** como base de datos robusta |
| <img src="https://raw.githubusercontent.com/Tarikul-Islam-Anik/Animated-Fluent-Emojis/master/Emojis/Objects/Package.png" alt="Package" width="25" height="25" /> | **Volúmenes persistentes** para addons y datos |
| <img src="https://raw.githubusercontent.com/Tarikul-Islam-Anik/Animated-Fluent-Emojis/master/Emojis/Objects/Gear.png" alt="Gear" width="25" height="25" /> | **Fácil de configurar** y usar |
| <img src="https://raw.githubusercontent.com/Tarikul-Islam-Anik/Animated-Fluent-Emojis/master/Emojis/Objects/Whale.png" alt="Whale" width="25" height="25" /> | **Completamente contenerizado** con Docker |

</div>

<img src="https://capsule-render.vercel.app/api?type=rect&color=87CEEB&height=2" width="100%"/>

## <img src="https://raw.githubusercontent.com/Tarikul-Islam-Anik/Animated-Fluent-Emojis/master/Emojis/Objects/Hammer%20and%20Wrench.png" alt="Tools" width="25" height="25" /> Requisitos Previos

<div align="center">

Antes de comenzar, asegúrate de tener instalado:

| <img src="https://raw.githubusercontent.com/devicons/devicon/master/icons/docker/docker-original.svg" width="40"/> | <img src="https://raw.githubusercontent.com/devicons/devicon/master/icons/docker/docker-original.svg" width="40"/> |
|:---:|:---:|
| **Docker** | **Docker Compose** |

</div>

## <img src="https://raw.githubusercontent.com/Tarikul-Islam-Anik/Animated-Fluent-Emojis/master/Emojis/Travel%20and%20places/Fire.png" alt="Fire" width="25" height="25" /> Inicio Rápido

### 1️⃣ Clona el repositorio

```bash
git clone https://github.com/Yonderus/StyleHub.git
cd StyleHub
```

### 2️⃣ Inicia los contenedores

```bash
docker-compose up -d
```

### 3️⃣ Accede a Odoo

<div align="center">
  
🌐 Abre tu navegador y visita: **[http://localhost:8069](http://localhost:8069)**

<img src="https://raw.githubusercontent.com/Tarikul-Islam-Anik/Animated-Fluent-Emojis/master/Emojis/Objects/Locked%20with%20Key.png" alt="Lock" width="25" height="25" /> **Credenciales por defecto:**

| Campo | Valor |
|:-----:|:-----:|
| 👤 Usuario | `odoo` |
| 🔑 Contraseña | `odoo` |

</div>

<img src="https://capsule-render.vercel.app/api?type=rect&color=B0C4DE&height=2" width="100%"/>

## <img src="https://raw.githubusercontent.com/Tarikul-Islam-Anik/Animated-Fluent-Emojis/master/Emojis/Objects/File%20Folder.png" alt="Folder" width="25" height="25" /> Estructura del Proyecto

```
StyleHub/
├── 📄 docker-compose.yml          # Configuración de Docker Compose
└── 📁 volumesOdoo/
    ├── 📦 addons/                 # Módulos personalizados de Odoo
    └── 💾 dataPostgreSQL/         # Datos persistentes de PostgreSQL
```

## <img src="https://raw.githubusercontent.com/Tarikul-Islam-Anik/Animated-Fluent-Emojis/master/Emojis/Objects/Control%20Knobs.png" alt="Knobs" width="25" height="25" /> Configuración

### Variables de Entorno

<div align="center">

#### <img src="https://raw.githubusercontent.com/Tarikul-Islam-Anik/Animated-Fluent-Emojis/master/Emojis/Smilies/Purple%20Heart.png" alt="Odoo" width="20" height="20" /> Odoo

| Variable | Valor |
|:--------:|:-----:|
| HOST | `db` |
| USER | `odoo` |
| PASSWORD | `odoo` |

#### <img src="https://raw.githubusercontent.com/Tarikul-Islam-Anik/Animated-Fluent-Emojis/master/Emojis/Smilies/Blue%20Heart.png" alt="PostgreSQL" width="20" height="20" /> PostgreSQL

| Variable | Valor |
|:--------:|:-----:|
| POSTGRES_USER | `odoo` |
| POSTGRES_PASSWORD | `odoo` |
| POSTGRES_DB | `postgres` |

</div>

### <img src="https://raw.githubusercontent.com/Tarikul-Islam-Anik/Animated-Fluent-Emojis/master/Emojis/Objects/Door.png" alt="Door" width="20" height="20" /> Puertos

- **8069**: Puerto de Odoo (HTTP)

<img src="https://capsule-render.vercel.app/api?type=rect&color=98D8C8&height=2" width="100%"/>

## <img src="https://raw.githubusercontent.com/Tarikul-Islam-Anik/Animated-Fluent-Emojis/master/Emojis/Objects/Puzzle%20Piece.png" alt="Puzzle" width="25" height="25" /> Agregar Módulos Personalizados

Para agregar tus propios módulos de Odoo:

1. **Coloca** tus módulos en la carpeta `./volumesOdoo/addons/`
2. **Reinicia** el contenedor:
   ```bash
   docker-compose restart web
   ```
3. **Actualiza** la lista de aplicaciones en Odoo

## <img src="https://raw.githubusercontent.com/Tarikul-Islam-Anik/Animated-Fluent-Emojis/master/Emojis/Objects/Keyboard.png" alt="Keyboard" width="25" height="25" /> Comandos Útiles

```bash
# 🚀 Iniciar los contenedores
docker-compose up -d

# 🛑 Detener los contenedores
docker-compose down

# 📋 Ver logs
docker-compose logs -f web

# 🔄 Reiniciar Odoo
docker-compose restart web

# 💻 Acceder a la consola de Odoo
docker-compose exec web odoo shell
```

<img src="https://capsule-render.vercel.app/api?type=rect&color=F6AD55&height=2" width="100%"/>

## <img src="https://raw.githubusercontent.com/Tarikul-Islam-Anik/Animated-Fluent-Emojis/master/Emojis/Hand%20gestures/Handshake.png" alt="Handshake" width="25" height="25" /> Contribuciones

Las contribuciones son bienvenidas. Si tienes alguna sugerencia o mejora, siéntete libre de:

1. <img src="https://raw.githubusercontent.com/Tarikul-Islam-Anik/Animated-Fluent-Emojis/master/Emojis/Objects/Fork%20and%20Knife.png" alt="Fork" width="20" height="20" /> Hacer un **Fork** del proyecto
2. <img src="https://raw.githubusercontent.com/Tarikul-Islam-Anik/Animated-Fluent-Emojis/master/Emojis/Objects/Evergreen%20Tree.png" alt="Branch" width="20" height="20" /> Crear una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. <img src="https://raw.githubusercontent.com/Tarikul-Islam-Anik/Animated-Fluent-Emojis/master/Emojis/Objects/Memo.png" alt="Commit" width="20" height="20" /> Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. <img src="https://raw.githubusercontent.com/Tarikul-Islam-Anik/Animated-Fluent-Emojis/master/Emojis/Objects/Outbox%20Tray.png" alt="Push" width="20" height="20" /> Push a la rama (`git push origin feature/AmazingFeature`)
5. <img src="https://raw.githubusercontent.com/Tarikul-Islam-Anik/Animated-Fluent-Emojis/master/Emojis/Objects/Inbox%20Tray.png" alt="PR" width="20" height="20" /> Abrir un **Pull Request**

<img src="https://capsule-render.vercel.app/api?type=rect&color=D8BFD8&height=2" width="100%"/>

## <img src="https://raw.githubusercontent.com/Tarikul-Islam-Anik/Animated-Fluent-Emojis/master/Emojis/Objects/Page%20Facing%20Up.png" alt="License" width="25" height="25" /> Licencia

Este proyecto está disponible como código abierto.

## <img src="https://raw.githubusercontent.com/Tarikul-Islam-Anik/Animated-Fluent-Emojis/master/Emojis/Objects/Envelope.png" alt="Contact" width="25" height="25" /> Contacto

<div align="center">
  
**Yonderus** - [@Yonderus](https://github.com/Yonderus)

</div>

---

<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=gradient&customColorList=12&height=100&section=footer" width="100%"/>
  
### <img src="https://raw.githubusercontent.com/Tarikul-Islam-Anik/Animated-Fluent-Emojis/master/Emojis/Smilies/Star-Struck.png" alt="Star" width="25" height="25" /> Si este proyecto te ha sido útil, considera darle una estrella <img src="https://raw.githubusercontent.com/Tarikul-Islam-Anik/Animated-Fluent-Emojis/master/Emojis/Smilies/Star-Struck.png" alt="Star" width="25" height="25" />

**Made with** <img src="https://raw.githubusercontent.com/Tarikul-Islam-Anik/Animated-Fluent-Emojis/master/Emojis/Smilies/Beating%20Heart.png" alt="Heart" width="15" height="15" /> **by Yonderus**

</div>
