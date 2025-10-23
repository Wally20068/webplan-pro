# ENTREGRA: Planificación de Diseño Web

## 1) Estructura general
- **Header** (Flexbox): marca + navegación principal + menú móvil.
- **Hero**: copy + ilustración.
- **Main (Grid 12)**: artículos (#planificacion, #estructura, #estilos, #layout, #responsive, #pruebas, #documentacion).
- **Sidebars** (izq./der.): recursos, paleta, estado y contacto.
- **Footer** (Grid): información + legales.

## 2) Decisiones de diseño
- Tokens: variables de color, radios, sombras y escala tipográfica.
- Contraste accesible; focus visible; skip-link.
- Componentes: .card, .block, .badge, .btn, .grid, .grid-gallery.

## 3) Técnicas aplicadas
- **HTML5 semántico** con jerarquía correcta de títulos.
- **Flexbox** en header/nav; **CSS Grid** en main, cards y galería.
- **Responsive**: 1200 / 992 / 768 / 480 px.
- **JS**: menú móvil accesible, animación por IntersectionObserver, botón volver arriba, validación simple de enlaces externos.
- **Rendimiento**: imágenes SVG optimizadas, loading="lazy".

## 4) Cómo ejecutar
\\\ash
npm install
npm run start  # abre index.html en http://127.0.0.1:5173
\\\

## 5) Capturas a incluir
Coloca en \docs/\: **captura-mobile.jpg**, **captura-tablet.jpg**, **captura-desktop.jpg**.

