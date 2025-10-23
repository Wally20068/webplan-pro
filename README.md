# 🌐 Planificación de Diseño Web — Proyecto Responsive

Proyecto completo que implementa **HTML5 semántico**, **CSS3 (Flexbox + Grid)** y **JavaScript** para interacción, accesibilidad y responsividad.  
Incluye estructura organizada, animaciones suaves, puntos de quiebre para móviles/tablets/escritorio y documentación técnica para entrega académica.

---

## 🗺️ Planificación del diseño

- **Estructura general:** encabezado, contenido principal, secciones laterales (dos asides) y pie de página.  
- **Navegación:** menú principal (desktop) + menú móvil accesible (botón hamburguesa).  
- **Contenido visual:** sección *Hero*, tarjetas informativas, rejillas (cards) y galería responsiva.

---

## 🧱 Estructura HTML5

Se emplean elementos semánticos y jerarquía correcta:
- `<header>`, `<nav>`, `<main>`, `<section>`, `<article>`, `<aside>`, `<footer>`.
- Títulos escalonados (`h1` > `h2` > `h3`), listas, enlaces descriptivos e imágenes con `alt` y `loading="lazy"`.

---

## 🎨 Estilos CSS3

- **Variables/Tokens:** paleta, radios, sombras, tipografía y espacios.  
- **Globales:** reset suave, tipografía *Inter*, colores, utilidades (`.btn`, `.card`, `.badge`, `.grid`).  
- **Específicos:** header y nav con **Flexbox**; main, cards y galería con **CSS Grid** (12 columnas y auto-fit).  
- **Animaciones:** aparición por scroll con clases `.reveal`.

---

## 📐 Diseño con Flexbox y Grid

- **Flexbox:** barra superior (marca + navegación), acciones del hero.  
- **Grid:** layout principal de tres columnas (aside – content – aside), rejillas de tarjetas y galería responsiva.

---

## 📱 Adaptabilidad / Responsividad

Media queries para **1200 / 992 / 768 / 480 px**:
- 💻 **Desktop:** tres columnas (layout completo).  
- 💻 **Laptop / Tablet:** dos columnas, hero ajustado.  
- 📱 **Móvil:** una columna, menú hamburguesa accesible y rejillas fluidas.

---

## 🧪 Pruebas y ajustes finales

- Consistencia de estilos y espaciados.  
- Validación de enlaces (`rel="noopener"`) e imágenes (`alt`, `loading="lazy"`).  
- Navegación por teclado: foco visible y `skip-link` operativo.  
- Interacciones: botón **Probar interacción** (actualiza `role="status"`) y **Volver arriba** (>600px de scroll).

> Revisa `docs/PRUEBAS.md` para checklist detallado.

---

## 🧰 Estructura de archivos

WebPlan-Pro/
├─ assets/
│ ├─ css/
│ │ └─ styles.css # Variables, Flexbox, Grid, media queries, animaciones
│ ├─ js/
│ │ └─ script.js # Menú móvil, IntersectionObserver, scroll-to-top, validaciones
│ ├─ img/ # Ilustraciones y galería (SVG)
│ └─ icons/logo.svg
│
├─ docs/
│ ├─ ENTREGA.md # Documentación de decisiones y técnicas
│ └─ PRUEBAS.md # Checklist de validación
│
├─ index.html # HTML5 semántico y secciones
├─ package.json # Script npm para live-server
└─ README.md # Este archivo



---

## 🚀 Ejecución local

### Requisitos
- [Node.js](https://nodejs.org) instalado.

### Pasos
```bash
npm install
npm run start
