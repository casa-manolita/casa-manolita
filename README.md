# Casa Manolita · Coming Soon

Página estática (HTML, CSS y un JS mínimo). No necesita build: se publica la carpeta `site/`.

    site/index.html          contenido, metadatos y composición
    site/assets/styles.css   tokens de marca (arriba del todo) y estilos, móvil primero
    site/assets/main.js      año del footer y ojos que siguen el cursor
    tools/                   scripts que generaron las imágenes; no se publican
    .github/workflows/       publica site/ en GitHub Pages con cada push a main

Verla en local: `bash tools/satoshi.sh && npx serve site`

## Piezas provisionales

La prenda, los stickers y las ilustraciones se crearon para esta página; no son los originales de la marca.

| Pieza | Dónde se cambia |
|---|---|
| Imagen protagonista | `site/assets/img/hero-600/900/1250.webp` (recorte con fondo transparente) y su `alt` en `index.html` |
| Stickers | `site/assets/img/sticker-*.webp` |
| Flores, espiral, palmera, ondas, destello, ojo | los `<symbol>` al inicio de `index.html` |
| Logotipo | `site/assets/img/logo.svg`, vectorizado desde el PNG de 696 px. Conviene cambiarlo por el vector original |

Tras cambiar la imagen protagonista, el logo o los stickers: `npm install && node tools/icons.mjs` regenera la imagen para compartir.

Colores fuera de la paleta: `#2E1A3F` (texto, por contraste) y `#FFF9EE` (borde de los stickers).

## Satoshi

La licencia de Fontshare permite alojar la fuente en la web propia, pero prohíbe redistribuirla en repositorios. Por eso los archivos no están en git: `tools/satoshi.sh` los descarga de Fontshare y el despliegue lo ejecuta solo. No los subas a mano a un repositorio público.

## Publicar en casamanolita.es

1. **GitHub.** En el repositorio: Settings > Pages > Source > **GitHub Actions**. Cada push a `main` publica la carpeta `site/`.
2. **Dominio.** Settings > Pages > Custom domain > `casamanolita.es` (sin `www`) > Save. Hazlo antes de cambiar el DNS. Con GitHub Actions no hace falta archivo `CNAME`.
3. **DNS en GoDaddy**, en la gestión de DNS de casamanolita.es. Borra los registros A actuales de `@` (el 28/12/2026 eran `3.33.130.190` y `15.197.148.33`) y deja estos:

   | Tipo | Nombre | Valor |
   |---|---|---|
   | A | `@` | `185.199.108.153` |
   | A | `@` | `185.199.109.153` |
   | A | `@` | `185.199.110.153` |
   | A | `@` | `185.199.111.153` |
   | CNAME | `www` | `casa-manolita.github.io` |

   Si ya hay un CNAME `www`, edítalo, no crees otro. Debe apuntar a la organización de GitHub para que el certificado cubra también `www`. No toques los NS.
4. **SSL.** GitHub emite el certificado. Cuando se habilite la casilla, marca **Enforce HTTPS**; puede tardar hasta 24 horas.

Fuente: https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/managing-a-custom-domain-for-your-github-pages-site
