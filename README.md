# PeruShop

Frontend completo de una tienda de moda construido con Next.js, TypeScript, Tailwind CSS y Lucide React. Todos los productos son datos locales; el carrito y los favoritos persisten en `localStorage`.

## Iniciar localmente

Requisitos: Node.js 20.9 o superior y npm.

```bash
npm install
npm run dev
```

Abre [http://localhost:3000](http://localhost:3000).

## Verificaciones

```bash
npm run lint
npx tsc --noEmit
npm run build
```

Los scripts y reportes de Selenium, Lighthouse y la configuración de SonarQube se explican en [Pruebas de calidad](pruebas/README.md).

## Rutas

- `/` — inicio
- `/productos` — catálogo, búsqueda, filtros y ordenamiento
- `/productos/[slug]` — detalle de producto
- `/admin/productos` — panel de demostración para registrar y editar productos. Los cambios se reflejan en el catálogo público del mismo navegador y se conservan al recargar.
- `/carrito` — carrito persistente
- `/favoritos` — productos guardados
- `/checkout` — checkout visual con confirmación simulada
- `/login` y `/registro` — pantallas de acceso demostrativas

No hay autenticación, pagos, API, base de datos ni backend real.

## Acceso del vendedor

En `/login`, usa `admin@perushop.pe` con la contraseña de demostración `PeruShop2026!`. Al ingresar se abre `/admin/productos`. El rol se guarda durante la sesión de la pestaña. El botón «Cerrar sesión» vuelve al login.
