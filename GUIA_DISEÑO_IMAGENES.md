# Guía Técnica: Ajuste de Imágenes y Centrado

Esta guía explica cómo ajustar visualmente las imágenes del sitio (foco, posición y alineación) utilizando las herramientas de desarrollador del navegador.

## 1. Ajuste del Foco de la Imagen (`object-position`)

Cuando una imagen se corta (crop) para llenar un contenedor (como en el Hero), puedes decidir qué parte de la imagen permanece visible (arriba, centro, abajo).

### Cómo hacerlo con DevTools:
1. Haz clic derecho sobre la imagen en la web y selecciona **Inspeccionar**.
2. Busca en el panel de estilos (Styles) la propiedad `object-position`.
3. Prueba valores como:
   - `center top`: Muestra la parte de arriba.
   - `center bottom`: Muestra la parte de abajo.
   - `center 20%`: Ajuste fino (0% es arriba de todo, 100% abajo).

### Cómo guardarlo en el Código:
En `style.css`, busca las clases específicas para cada imagen del Hero:
- `.img-hero-1`, `.img-hero-2`, etc.
- Modifica el valor de `object-position`.

---

## 2. Alineación de Contenedores (Flexbox)

Si quieres mover un bloque entero (como un título o un div) dentro de su sección.

### Propiedades Clave:
- **`items-start` / `items-center` / `items-end`**: Alineación vertical (en columnas) o horizontal (en filas).
- **`text-left` / `text-center` / `text-right`**: Alineación del texto.
- **`justify-start` / `center` / `end`**: Alineación en el eje principal del flex.

### Ejemplo - Mover el Banner de Crisis:
En `index.html`, el contenedor tiene:
`class="flex flex-col items-start text-left"` 
(Cambiando `items-start` a `items-center` se centraría de nuevo).

---

## 3. Desplazamiento de Bloques (`img-offset-block`)

Usamos la clase `img-offset-block` para dar ese estilo de "revista" donde los elementos no están perfectamente alineados en la grilla.

### Cómo ajustarlo:
1. Inspecciona el contenedor que tenga la clase `img-offset-block`.
2. En los estilos, verás propiedades como `transform: translateY(-20px)` o similar.
3. Puedes añadir márgenes negativos de Tailwind como `-mt-12` o `mt-8` para subir o bajar el bloque respecto a su posición natural.

---

## Tip Pro: Proporciones en Mobile
Si una imagen se ve bien en escritorio pero mal en celular, busca las clases que empiezan con `lg:` (escritorio).
Ejemplo: `w-full lg:w-1/2` significa:
- Celular: Ancho completo (`w-full`)
- Escritorio: Mitad de pantalla (`lg:w-1/2`)
