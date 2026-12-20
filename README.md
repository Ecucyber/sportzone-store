# SportZone Store API (v1.4.0)

Servicio backend de comercio electrónico deportivo y logística navideña de **SportZone Store**.

## Endpoints Documentados
1. `GET /api/v1/orders/{order_id}/invoice` - Descarga de factura del pedido
2. `GET /api/v1/returns/{rma_id}` - Gestión de cambios de talla y garantías (RMA)
3. `PATCH /api/v1/cart/{cart_id}/items` - Actualización de artículos en carrito
4. `GET /api/v1/users/me/loyalty` - Puntos de cliente frecuente ligados a sesión
5. `POST /api/v1/drops/{product_id}/reserve` - Reserva de lanzamientos limitados
6. `GET /api/v1/products/{sku}/stock?store_id={id}` - Disponibilidad por sucursal
7. `GET /api/v1/catalog/products` - Catálogo público filtrable por deporte y talla

## Ejecución
```bash
export SPORTZONE_API_TOKEN="<token_operativo>"
python3 app/server.py
```
