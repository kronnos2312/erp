-- ================================================================
-- ERP Agencia Inmobiliaria - Datos de ejemplo
-- Todos los INSERT son idempotentes (ON CONFLICT DO NOTHING)
-- ================================================================

SET search_path TO inmob;

-- ========================
-- Ciudades
-- ========================
INSERT INTO ciudades (nombre) VALUES ('Bogotá')   ON CONFLICT (nombre) DO NOTHING;
INSERT INTO ciudades (nombre) VALUES ('Medellín') ON CONFLICT (nombre) DO NOTHING;
INSERT INTO ciudades (nombre) VALUES ('Cali')     ON CONFLICT (nombre) DO NOTHING;

-- ========================
-- Sedes
-- ========================
INSERT INTO sedes (nombre, ciudad_id)
    SELECT 'Norte', id FROM ciudades WHERE nombre = 'Bogotá'
    ON CONFLICT ON CONSTRAINT uk_sede_nombre_ciudad DO NOTHING;

INSERT INTO sedes (nombre, ciudad_id)
    SELECT 'Chapinero', id FROM ciudades WHERE nombre = 'Bogotá'
    ON CONFLICT ON CONSTRAINT uk_sede_nombre_ciudad DO NOTHING;

INSERT INTO sedes (nombre, ciudad_id)
    SELECT 'Laureles', id FROM ciudades WHERE nombre = 'Medellín'
    ON CONFLICT ON CONSTRAINT uk_sede_nombre_ciudad DO NOTHING;

INSERT INTO sedes (nombre, ciudad_id)
    SELECT 'El Poblado', id FROM ciudades WHERE nombre = 'Medellín'
    ON CONFLICT ON CONSTRAINT uk_sede_nombre_ciudad DO NOTHING;

INSERT INTO sedes (nombre, ciudad_id)
    SELECT 'Norte', id FROM ciudades WHERE nombre = 'Cali'
    ON CONFLICT ON CONSTRAINT uk_sede_nombre_ciudad DO NOTHING;

INSERT INTO sedes (nombre, ciudad_id)
    SELECT 'Ciudad Jardín', id FROM ciudades WHERE nombre = 'Cali'
    ON CONFLICT ON CONSTRAINT uk_sede_nombre_ciudad DO NOTHING;

-- ========================
-- Vendedores
-- ========================
INSERT INTO vendedores (nombre, apellido, tipo_documento, numero_documento, telefono, email, sede_id, activo, fecha_ingreso, fecha_creacion)
    SELECT 'Carlos', 'Rodríguez', 'CC', '79856123', '3001234567', 'carlos.rodriguez@agencia.com',
           (SELECT s.id FROM sedes s JOIN ciudades c ON s.ciudad_id = c.id WHERE s.nombre = 'Norte'        AND c.nombre = 'Bogotá'),
           TRUE, '2021-03-15', NOW()
    ON CONFLICT ON CONSTRAINT uk_vendedor_documento DO NOTHING;

INSERT INTO vendedores (nombre, apellido, tipo_documento, numero_documento, telefono, email, sede_id, activo, fecha_ingreso, fecha_creacion)
    SELECT 'Ana', 'Martínez', 'CC', '52741089', '3112345678', 'ana.martinez@agencia.com',
           (SELECT s.id FROM sedes s JOIN ciudades c ON s.ciudad_id = c.id WHERE s.nombre = 'Chapinero'   AND c.nombre = 'Bogotá'),
           TRUE, '2022-06-01', NOW()
    ON CONFLICT ON CONSTRAINT uk_vendedor_documento DO NOTHING;

INSERT INTO vendedores (nombre, apellido, tipo_documento, numero_documento, telefono, email, sede_id, activo, fecha_ingreso, fecha_creacion)
    SELECT 'Luis', 'García', 'CC', '71234567', '3203456789', 'luis.garcia@agencia.com',
           (SELECT s.id FROM sedes s JOIN ciudades c ON s.ciudad_id = c.id WHERE s.nombre = 'Laureles'    AND c.nombre = 'Medellín'),
           TRUE, '2020-09-10', NOW()
    ON CONFLICT ON CONSTRAINT uk_vendedor_documento DO NOTHING;

INSERT INTO vendedores (nombre, apellido, tipo_documento, numero_documento, telefono, email, sede_id, activo, fecha_ingreso, fecha_creacion)
    SELECT 'María', 'López', 'CC', '43567890', '3154567890', 'maria.lopez@agencia.com',
           (SELECT s.id FROM sedes s JOIN ciudades c ON s.ciudad_id = c.id WHERE s.nombre = 'El Poblado'  AND c.nombre = 'Medellín'),
           TRUE, '2023-01-20', NOW()
    ON CONFLICT ON CONSTRAINT uk_vendedor_documento DO NOTHING;

INSERT INTO vendedores (nombre, apellido, tipo_documento, numero_documento, telefono, email, sede_id, activo, fecha_ingreso, fecha_creacion)
    SELECT 'Jorge', 'Pérez', 'CC', '94123456', '3165678901', 'jorge.perez@agencia.com',
           (SELECT s.id FROM sedes s JOIN ciudades c ON s.ciudad_id = c.id WHERE s.nombre = 'Norte'       AND c.nombre = 'Cali'),
           TRUE, '2021-11-05', NOW()
    ON CONFLICT ON CONSTRAINT uk_vendedor_documento DO NOTHING;

INSERT INTO vendedores (nombre, apellido, tipo_documento, numero_documento, telefono, email, sede_id, activo, fecha_ingreso, fecha_creacion)
    SELECT 'Sandra', 'Torres', 'CC', '66789012', '3176789012', 'sandra.torres@agencia.com',
           (SELECT s.id FROM sedes s JOIN ciudades c ON s.ciudad_id = c.id WHERE s.nombre = 'Ciudad Jardín' AND c.nombre = 'Cali'),
           TRUE, '2022-04-18', NOW()
    ON CONFLICT ON CONSTRAINT uk_vendedor_documento DO NOTHING;

-- ========================
-- Clientes
-- ========================
INSERT INTO clientes (nombre, apellido, tipo_documento, numero_documento, telefono, email, sede_id, fecha_registro)
    SELECT 'Andrés', 'Gómez', 'CC', '80123456', '3001112222', 'andres.gomez@email.com',
           (SELECT s.id FROM sedes s JOIN ciudades c ON s.ciudad_id = c.id WHERE s.nombre = 'Norte'        AND c.nombre = 'Bogotá'),
           NOW()
    ON CONFLICT ON CONSTRAINT uk_cliente_documento DO NOTHING;

INSERT INTO clientes (nombre, apellido, tipo_documento, numero_documento, telefono, email, sede_id, fecha_registro)
    SELECT 'Patricia', 'Silva', 'CC', '51234567', '3012223333', 'patricia.silva@email.com',
           (SELECT s.id FROM sedes s JOIN ciudades c ON s.ciudad_id = c.id WHERE s.nombre = 'Chapinero'   AND c.nombre = 'Bogotá'),
           NOW()
    ON CONFLICT ON CONSTRAINT uk_cliente_documento DO NOTHING;

INSERT INTO clientes (nombre, apellido, tipo_documento, numero_documento, telefono, email, sede_id, fecha_registro)
    SELECT 'Roberto', 'Díaz', 'CC', '70987654', '3023334444', 'roberto.diaz@email.com',
           (SELECT s.id FROM sedes s JOIN ciudades c ON s.ciudad_id = c.id WHERE s.nombre = 'Laureles'    AND c.nombre = 'Medellín'),
           NOW()
    ON CONFLICT ON CONSTRAINT uk_cliente_documento DO NOTHING;

INSERT INTO clientes (nombre, apellido, tipo_documento, numero_documento, telefono, email, sede_id, fecha_registro)
    SELECT 'Carmen', 'Vargas', 'CC', '42345678', '3034445555', 'carmen.vargas@email.com',
           (SELECT s.id FROM sedes s JOIN ciudades c ON s.ciudad_id = c.id WHERE s.nombre = 'El Poblado'  AND c.nombre = 'Medellín'),
           NOW()
    ON CONFLICT ON CONSTRAINT uk_cliente_documento DO NOTHING;

INSERT INTO clientes (nombre, apellido, tipo_documento, numero_documento, telefono, email, sede_id, fecha_registro)
    SELECT 'Felipe', 'Morales', 'CC', '93456789', '3045556666', 'felipe.morales@email.com',
           (SELECT s.id FROM sedes s JOIN ciudades c ON s.ciudad_id = c.id WHERE s.nombre = 'Norte'       AND c.nombre = 'Cali'),
           NOW()
    ON CONFLICT ON CONSTRAINT uk_cliente_documento DO NOTHING;

INSERT INTO clientes (nombre, apellido, tipo_documento, numero_documento, telefono, email, sede_id, fecha_registro)
    SELECT 'Diana', 'Castro', 'CC', '65678901', '3056667777', 'diana.castro@email.com',
           (SELECT s.id FROM sedes s JOIN ciudades c ON s.ciudad_id = c.id WHERE s.nombre = 'Ciudad Jardín' AND c.nombre = 'Cali'),
           NOW()
    ON CONFLICT ON CONSTRAINT uk_cliente_documento DO NOTHING;

-- ========================
-- Inmuebles
-- ========================
INSERT INTO inmuebles (titulo, descripcion, tipo, precio, estado, sede_id, fecha_creacion)
    SELECT 'Casa Campestre Norte Bogotá', 'Amplia casa de dos pisos con jardín, 4 habitaciones, 3 baños y garaje doble.',
           'CASA', 850000000, 'DISPONIBLE',
           (SELECT s.id FROM sedes s JOIN ciudades c ON s.ciudad_id = c.id WHERE s.nombre = 'Norte' AND c.nombre = 'Bogotá'),
           NOW()
    WHERE NOT EXISTS (SELECT 1 FROM inmuebles WHERE titulo = 'Casa Campestre Norte Bogotá');

INSERT INTO inmuebles (titulo, descripcion, tipo, precio, estado, sede_id, fecha_creacion)
    SELECT 'Apartamento Moderno Norte Bogotá', 'Apartamento de 80 m2, 2 habitaciones, cocina integral, vista panorámica.',
           'APARTAMENTO', 380000000, 'DISPONIBLE',
           (SELECT s.id FROM sedes s JOIN ciudades c ON s.ciudad_id = c.id WHERE s.nombre = 'Norte' AND c.nombre = 'Bogotá'),
           NOW()
    WHERE NOT EXISTS (SELECT 1 FROM inmuebles WHERE titulo = 'Apartamento Moderno Norte Bogotá');

INSERT INTO inmuebles (titulo, descripcion, tipo, precio, estado, sede_id, fecha_creacion)
    SELECT 'Local Comercial Chapinero', 'Local de 120 m2 en zona de alto tráfico peatonal, ideal para comercio.',
           'LOCAL_COMERCIAL', 1200000000, 'ARRENDADO',
           (SELECT s.id FROM sedes s JOIN ciudades c ON s.ciudad_id = c.id WHERE s.nombre = 'Chapinero' AND c.nombre = 'Bogotá'),
           NOW()
    WHERE NOT EXISTS (SELECT 1 FROM inmuebles WHERE titulo = 'Local Comercial Chapinero');

INSERT INTO inmuebles (titulo, descripcion, tipo, precio, estado, sede_id, fecha_creacion)
    SELECT 'Apartamento Laureles Medellín', 'Apartamento nuevo de 90 m2, 3 habitaciones, zona residencial tranquila.',
           'APARTAMENTO', 420000000, 'DISPONIBLE',
           (SELECT s.id FROM sedes s JOIN ciudades c ON s.ciudad_id = c.id WHERE s.nombre = 'Laureles' AND c.nombre = 'Medellín'),
           NOW()
    WHERE NOT EXISTS (SELECT 1 FROM inmuebles WHERE titulo = 'Apartamento Laureles Medellín');

INSERT INTO inmuebles (titulo, descripcion, tipo, precio, estado, sede_id, fecha_creacion)
    SELECT 'Casa Laureles Medellín', 'Casa esquinera de 3 pisos, 5 habitaciones, piscina y cuarto de servicio.',
           'CASA', 1100000000, 'VENDIDO',
           (SELECT s.id FROM sedes s JOIN ciudades c ON s.ciudad_id = c.id WHERE s.nombre = 'Laureles' AND c.nombre = 'Medellín'),
           NOW()
    WHERE NOT EXISTS (SELECT 1 FROM inmuebles WHERE titulo = 'Casa Laureles Medellín');

INSERT INTO inmuebles (titulo, descripcion, tipo, precio, estado, sede_id, fecha_creacion)
    SELECT 'Oficina El Poblado Medellín', 'Oficina de 60 m2 en edificio corporativo, parqueadero incluido.',
           'OFICINA', 550000000, 'DISPONIBLE',
           (SELECT s.id FROM sedes s JOIN ciudades c ON s.ciudad_id = c.id WHERE s.nombre = 'El Poblado' AND c.nombre = 'Medellín'),
           NOW()
    WHERE NOT EXISTS (SELECT 1 FROM inmuebles WHERE titulo = 'Oficina El Poblado Medellín');

INSERT INTO inmuebles (titulo, descripcion, tipo, precio, estado, sede_id, fecha_creacion)
    SELECT 'Lote Norte Cali', 'Lote de 300 m2 con planos aprobados, zona residencial en expansión.',
           'LOTE', 280000000, 'DISPONIBLE',
           (SELECT s.id FROM sedes s JOIN ciudades c ON s.ciudad_id = c.id WHERE s.nombre = 'Norte' AND c.nombre = 'Cali'),
           NOW()
    WHERE NOT EXISTS (SELECT 1 FROM inmuebles WHERE titulo = 'Lote Norte Cali');

INSERT INTO inmuebles (titulo, descripcion, tipo, precio, estado, sede_id, fecha_creacion)
    SELECT 'Apartamento Norte Cali', 'Apartamento en conjunto cerrado, 2 habitaciones, balcón y piscina comunal.',
           'APARTAMENTO', 310000000, 'RESERVADO',
           (SELECT s.id FROM sedes s JOIN ciudades c ON s.ciudad_id = c.id WHERE s.nombre = 'Norte' AND c.nombre = 'Cali'),
           NOW()
    WHERE NOT EXISTS (SELECT 1 FROM inmuebles WHERE titulo = 'Apartamento Norte Cali');

INSERT INTO inmuebles (titulo, descripcion, tipo, precio, estado, sede_id, fecha_creacion)
    SELECT 'Bodega Ciudad Jardín Cali', 'Bodega industrial de 500 m2 con acceso para camiones y oficina administrativa.',
           'BODEGA', 950000000, 'DISPONIBLE',
           (SELECT s.id FROM sedes s JOIN ciudades c ON s.ciudad_id = c.id WHERE s.nombre = 'Ciudad Jardín' AND c.nombre = 'Cali'),
           NOW()
    WHERE NOT EXISTS (SELECT 1 FROM inmuebles WHERE titulo = 'Bodega Ciudad Jardín Cali');

-- ========================
-- Ventas
-- ========================
INSERT INTO ventas (vendedor_id, cliente_id, inmueble_id, sede_id, tipo_operacion, valor, comision, estado, observaciones, fecha_venta)
    SELECT
        (SELECT id FROM vendedores WHERE numero_documento = '79856123'),
        (SELECT id FROM clientes   WHERE numero_documento = '80123456'),
        (SELECT id FROM inmuebles  WHERE titulo = 'Casa Campestre Norte Bogotá'),
        (SELECT s.id FROM sedes s JOIN ciudades c ON s.ciudad_id = c.id WHERE s.nombre = 'Norte' AND c.nombre = 'Bogotá'),
        'VENTA', 850000000, 25500000, 'COMPLETADA', 'Negociación directa, escrituración en notaría 42.',
        '2024-02-10 10:00:00'
    WHERE NOT EXISTS (
        SELECT 1 FROM ventas
        WHERE vendedor_id = (SELECT id FROM vendedores WHERE numero_documento = '79856123')
          AND inmueble_id = (SELECT id FROM inmuebles  WHERE titulo = 'Casa Campestre Norte Bogotá')
    );

INSERT INTO ventas (vendedor_id, cliente_id, inmueble_id, sede_id, tipo_operacion, valor, comision, estado, observaciones, fecha_venta)
    SELECT
        (SELECT id FROM vendedores WHERE numero_documento = '52741089'),
        (SELECT id FROM clientes   WHERE numero_documento = '51234567'),
        (SELECT id FROM inmuebles  WHERE titulo = 'Local Comercial Chapinero'),
        (SELECT s.id FROM sedes s JOIN ciudades c ON s.ciudad_id = c.id WHERE s.nombre = 'Chapinero' AND c.nombre = 'Bogotá'),
        'ARRIENDO', 8500000, 8500000, 'COMPLETADA', 'Contrato de arrendamiento por 12 meses.',
        '2024-03-05 14:30:00'
    WHERE NOT EXISTS (
        SELECT 1 FROM ventas
        WHERE vendedor_id = (SELECT id FROM vendedores WHERE numero_documento = '52741089')
          AND inmueble_id = (SELECT id FROM inmuebles  WHERE titulo = 'Local Comercial Chapinero')
    );

INSERT INTO ventas (vendedor_id, cliente_id, inmueble_id, sede_id, tipo_operacion, valor, comision, estado, observaciones, fecha_venta)
    SELECT
        (SELECT id FROM vendedores WHERE numero_documento = '71234567'),
        (SELECT id FROM clientes   WHERE numero_documento = '70987654'),
        (SELECT id FROM inmuebles  WHERE titulo = 'Casa Laureles Medellín'),
        (SELECT s.id FROM sedes s JOIN ciudades c ON s.ciudad_id = c.id WHERE s.nombre = 'Laureles' AND c.nombre = 'Medellín'),
        'VENTA', 1100000000, 33000000, 'COMPLETADA', 'Inmueble vendido de contado. Entrega inmediata.',
        '2024-01-22 09:15:00'
    WHERE NOT EXISTS (
        SELECT 1 FROM ventas
        WHERE vendedor_id = (SELECT id FROM vendedores WHERE numero_documento = '71234567')
          AND inmueble_id = (SELECT id FROM inmuebles  WHERE titulo = 'Casa Laureles Medellín')
    );

INSERT INTO ventas (vendedor_id, cliente_id, inmueble_id, sede_id, tipo_operacion, valor, comision, estado, observaciones, fecha_venta)
    SELECT
        (SELECT id FROM vendedores WHERE numero_documento = '43567890'),
        (SELECT id FROM clientes   WHERE numero_documento = '42345678'),
        (SELECT id FROM inmuebles  WHERE titulo = 'Oficina El Poblado Medellín'),
        (SELECT s.id FROM sedes s JOIN ciudades c ON s.ciudad_id = c.id WHERE s.nombre = 'El Poblado' AND c.nombre = 'Medellín'),
        'VENTA', 550000000, 16500000, 'EN_PROCESO', 'Pendiente firma de promesa de compraventa.',
        '2024-04-18 11:00:00'
    WHERE NOT EXISTS (
        SELECT 1 FROM ventas
        WHERE vendedor_id = (SELECT id FROM vendedores WHERE numero_documento = '43567890')
          AND inmueble_id = (SELECT id FROM inmuebles  WHERE titulo = 'Oficina El Poblado Medellín')
    );

INSERT INTO ventas (vendedor_id, cliente_id, inmueble_id, sede_id, tipo_operacion, valor, comision, estado, observaciones, fecha_venta)
    SELECT
        (SELECT id FROM vendedores WHERE numero_documento = '94123456'),
        (SELECT id FROM clientes   WHERE numero_documento = '93456789'),
        (SELECT id FROM inmuebles  WHERE titulo = 'Lote Norte Cali'),
        (SELECT s.id FROM sedes s JOIN ciudades c ON s.ciudad_id = c.id WHERE s.nombre = 'Norte' AND c.nombre = 'Cali'),
        'VENTA', 280000000, 8400000, 'EN_PROCESO', 'Cliente en proceso de crédito hipotecario.',
        '2024-05-02 16:45:00'
    WHERE NOT EXISTS (
        SELECT 1 FROM ventas
        WHERE vendedor_id = (SELECT id FROM vendedores WHERE numero_documento = '94123456')
          AND inmueble_id = (SELECT id FROM inmuebles  WHERE titulo = 'Lote Norte Cali')
    );
