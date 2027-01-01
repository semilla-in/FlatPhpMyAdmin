<p align="center">
  <img src="extension/img/icon_128.png" alt="Logo de FlatPhpMyAdmin" width="128">
</p>

<h1 align="center">FlatPhpMyAdmin</h1>

<p align="center">
  <b>Un phpMyAdmin plano y moderno, que te muestra en qué servidor estás.</b>
</p>

<p align="center">
  <a href="https://github.com/semilla-in/FlatPhpMyAdmin/releases/latest"><b>Versión 1.0.0</b></a> · 29 de diciembre de 2026
</p>

<p align="center">
  <a href="https://github.com/topics/addon"><code>addon</code></a>
  <a href="https://github.com/topics/browser-extension"><code>browser-extension</code></a>
  <a href="https://github.com/topics/chrome-addon"><code>chrome-addon</code></a>
  <a href="https://github.com/topics/edge-addon"><code>edge-addon</code></a>
  <a href="https://github.com/topics/firefox-addon"><code>firefox-addon</code></a>
  <a href="https://github.com/topics/php"><code>php</code></a>
  <a href="https://github.com/topics/phpmyadmin"><code>phpmyadmin</code></a>
</p>

FlatPhpMyAdmin es una extensión para Chrome, Edge y Firefox. Rediseña phpMyAdmin con un tema claro y uno oscuro, y le pone un nombre y un color a cada servidor para que no confundas producción con pruebas.

<p align="center">
  <img src="docs/oscuro.png" alt="Datos de una tabla con el tema oscuro y el servidor de producción marcado en rojo" width="800">
</p>

## Descarga

<p align="center">
  <a href="https://github.com/semilla-in/FlatPhpMyAdmin/releases/latest/download/FlatPhpMyAdmin-chrome-edge.zip"><img src="docs/descargar_chrome_edge.png" alt="Descargar FlatPhpMyAdmin para Chrome y Edge" width="320"></a>
  <a href="https://github.com/semilla-in/FlatPhpMyAdmin/releases/latest/download/FlatPhpMyAdmin-firefox.zip"><img src="docs/descargar_firefox.png" alt="Descargar FlatPhpMyAdmin para Firefox" width="320"></a>
</p>

<p align="center">
  <a href="NOVEDADES.md"><img src="docs/enlace_novedades.png" alt="Novedades de cada versión" width="320"></a>
  <a href="https://github.com/semilla-in/FlatPhpMyAdmin/releases"><img src="docs/enlace_versiones.png" alt="Versiones anteriores" width="320"></a>
</p>

## Características

- **Nombre y color por servidor:** marca producción en rojo y pruebas en verde. La barra superior te lo recuerda antes de borrar algo donde no era.
- **Tema claro, oscuro o automático:** el automático sigue el modo de tu sistema.
- **Acciones peligrosas a la vista:** vaciar, borrar y eliminar aparecen en rojo.
- **Encendido y apagado:** un interruptor devuelve el phpMyAdmin original al instante.
- **Solo donde tú digas:** recién instalada no actúa en ningún sitio. La activas en cada phpMyAdmin y le quitas el permiso cuando quieras.

<p align="center">
  <img src="docs/claro.png" alt="Estructura de una base de datos con el tema claro y el servidor de pruebas marcado en verde" width="800">
</p>

## Instalación

### Chrome y Edge

1. [Descarga el ZIP para Chrome y Edge](#descarga) y descomprímelo en una carpeta fija.
2. Abre `chrome://extensions` o `edge://extensions` y activa el **Modo de desarrollador**.
3. Pulsa **Cargar descomprimida** y elige esa carpeta.

Para actualizar, reemplaza el contenido de la carpeta por el nuevo y pulsa recargar en la misma página. Tus preferencias se conservan.

### Firefox

1. [Descarga el ZIP para Firefox](#descarga). No hace falta descomprimirlo.
2. Abre `about:debugging#/runtime/this-firefox`.
3. Pulsa **Cargar complemento temporal** y elige el ZIP.

Firefox quita los complementos temporales al cerrarse. La instalación permanente requiere una versión firmada por Mozilla, que aún no está disponible.

Requiere Chrome o Edge 123, o Firefox 128, o posteriores. Se ha probado con phpMyAdmin 5.2.1 y su tema predeterminado, pmahomme; con otras versiones o temas puede verse distinto.

## Primeros pasos

<img align="right" src="docs/panel.png" alt="Panel de la extensión con el interruptor, el tema, y el nombre y el color del servidor" width="260">

1. Abre tu phpMyAdmin.
2. Haz clic en el icono de FlatPhpMyAdmin, en la barra del navegador.
3. Pulsa **Activar en este sitio** y acepta el permiso.
4. Ponle un nombre y un color al servidor.

| Para… | Haz esto |
|---|---|
| Cambiar el tema | Elige **Automático**, **Claro** u **Oscuro** en el panel |
| Ver el phpMyAdmin original | Apaga **Estilo encendido** |
| Quitar el color de un servidor | Elige el cuadro **Sin color** |
| Dejar de usarla en un sitio | Pulsa **Quitar permiso** |

El permiso vale para todo el sitio, sin distinguir puertos. El nombre y el color sí se guardan aparte para cada dirección y cada servidor de phpMyAdmin.

<br clear="right">

## Privacidad

La extensión no envía datos a ningún lugar. Tus preferencias se guardan solo en tu navegador.

| Permiso | Para qué se usa |
|---|---|
| Acceso al sitio, solo si lo autorizas | Aplicar el diseño en tu phpMyAdmin |
| `activeTab` | Saber si la pestaña abierta es phpMyAdmin al hacer clic en el icono |
| `scripting` | Cargar los estilos en los sitios autorizados |
| `storage` | Recordar el tema, y los nombres y colores de tus servidores |

## Preguntas frecuentes

<details>
<summary><b>¿Puedo volver al phpMyAdmin original?</b></summary>

Sí. Un interruptor lo devuelve al instante. La extensión solo cambia cómo se ve en tu navegador, y solo en los sitios donde la actives.

</details>

<details>
<summary><b>¿Se queda instalada en Firefox?</b></summary>

Todavía no. Firefox la quita al cerrarse, porque la versión firmada por Mozilla aún no está disponible. En Chrome y Edge sí permanece.

</details>

<details>
<summary><b>¿Con qué versiones funciona?</b></summary>

Requiere Chrome o Edge 123, o Firefox 128, o posteriores. Se ha probado con phpMyAdmin 5.2.1 y su tema predeterminado; con otras versiones o temas puede verse distinto.

</details>

<details>
<summary><b>¿Cómo la actualizo sin perder mis preferencias?</b></summary>

En Chrome y Edge, reemplaza el contenido de la carpeta por el nuevo y pulsa recargar en la página de extensiones. Tus preferencias se conservan.

</details>

<details>
<summary><b>¿Qué pasa con mis datos?</b></summary>

La extensión no los envía a ningún lugar. Tus preferencias se guardan solo en tu navegador.

</details>

## Desarrollo

El código está en `extension/` y no necesita compilarse: Chrome y Edge pueden cargar esa carpeta directamente.

## Créditos y licencia

FlatPhpMyAdmin se distribuye con [licencia MIT](LICENSE), © 2018-2026 semilla.in.

Los iconos de la interfaz son de [Bootstrap Icons](https://github.com/twbs/icons), © 2019-2024 The Bootstrap Authors, con [licencia MIT](extension/icons-LICENSE.txt).

Los logos de Chrome, Edge y Firefox son marcas de Google, Microsoft y Mozilla. Aquí solo indican con qué navegadores funciona la extensión.

Es un proyecto independiente, sin relación con esas empresas ni con el equipo de phpMyAdmin.

---
<p align="center">
  <a href="https://semilla.in">
    <img src="docs/semilla_logo.png" height="32" alt="Semilla">
  </a>
<br>
  <sub>Una iniciativa en pro de la educación desde un enfoque humanista,<br>
  apoyada en la tecnología, el arte y el diseño.</sub>
<br>
  <a href="https://semilla.in"><b>semilla.in</b></a>
</p>
