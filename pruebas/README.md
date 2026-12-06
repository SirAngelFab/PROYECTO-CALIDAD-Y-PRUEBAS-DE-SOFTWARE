# Pruebas de calidad de PeruShop

Las evidencias de esta carpeta se generaron con el código de GitHub en el commit `46314ac` y con la aplicación en modo producción local en el puerto `3002`.

Desde la raíz del proyecto, compila e inicia la aplicación con PowerShell.

```powershell
npm.cmd run build
npm.cmd run start -- --hostname 127.0.0.1 --port 3002
```

## Selenium

En otra ventana de PowerShell, desde la raíz del proyecto, ejecuta lo siguiente con Chrome y `uv` instalados.

```powershell
$env:PERUSHOP_URL = 'http://127.0.0.1:3002'
uv run --no-project --with selenium==4.54.0 python pruebas/selenium_perushop.py
```

| Caso | Resultado esperado | Resultado |
| --- | --- | --- |
| Seleccionar Arena en Sobrecamisa Olivo | Cambia el archivo de imagen y se marca el color seleccionado. | Aprobado |
| Confirmar un pedido con campos vacíos | Se muestra un mensaje de campo obligatorio. | Aprobado |
| Comprar con Yape de demostración | Se genera un QR de prueba y el pedido aparece con el mismo código en el historial. | Aprobado |

Consulta la [salida de Selenium](evidencias/selenium-resultados.txt) y las capturas de [variante](evidencias/selenium-01-variante.png), [validación](evidencias/selenium-02-validacion.png), [QR simulado](evidencias/selenium-03-qr-demo.png) e [historial](evidencias/selenium-04-historial.png). Los datos del comprador son ficticios y el historial se verifica en el mismo navegador.

## Lighthouse

Ejecuta la auditoría del catálogo con Chrome instalado.

```powershell
npx.cmd --yes lighthouse@13.7.0 http://127.0.0.1:3002/productos --only-categories=performance,accessibility --chrome-flags=--headless --output=html --output=json --output-path=pruebas/evidencias/lighthouse-catalogo
```

El catálogo obtuvo **75/100 en rendimiento** y **90/100 en accesibilidad** con la configuración móvil. La auditoría señaló problemas de contraste y un selector sin nombre accesible. Están disponibles los reportes en [HTML](evidencias/lighthouse-catalogo.report.html) y [JSON](evidencias/lighthouse-catalogo.report.json).

## SonarQube

El análisis de código usa [sonar-project.properties](../sonar-project.properties). Crea un proyecto de clave `perushop` en tu instancia local de SonarQube y genera un token de análisis para ese proyecto. Asigna el token como variable de entorno `SONAR_TOKEN` en la terminal antes de ejecutar el comando. Si usas otra instancia, ajusta la URL.

```powershell
$env:SONAR_HOST_URL = 'http://127.0.0.1:9000'
npx.cmd --yes @sonar/scan@5.1.0
```

El [resultado del análisis](evidencias/sonarqube-resultados.json) registra 6 hallazgos de mantenibilidad y 1 hallazgo de seguridad pendiente de revisión. SonarQube devolvió Quality Gate OK sin condiciones evaluadas en esta ejecución. No se importó un reporte de cobertura, por lo que el 0 % del panel no mide la cobertura de las pruebas de Selenium.
