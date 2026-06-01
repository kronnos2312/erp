-- ================================================================
-- ERP Agencia Inmobiliaria - DDL
-- Schema: vivo
--
-- Para cambiar el schema, reemplazar 'vivo' en:
--   1. Este archivo (todas las ocurrencias)
--   2. application.properties -> spring.jpa.properties.hibernate.default_schema
--   3. application.properties -> spring.datasource.hikari.connectionInitSql
-- ================================================================

CREATE SCHEMA IF NOT EXISTS inmob;

SET search_path TO vivo;

-- ========================
-- ciudades
-- ========================
CREATE TABLE IF NOT EXISTS ciudades (
    id     BIGSERIAL    PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    CONSTRAINT uk_ciudad_nombre UNIQUE (nombre)
);

-- ========================
-- sedes
-- ========================
CREATE TABLE IF NOT EXISTS sedes (
    id        BIGSERIAL    PRIMARY KEY,
    nombre    VARCHAR(100) NOT NULL,
    ciudad_id BIGINT       NOT NULL REFERENCES ciudades (id),
    CONSTRAINT uk_sede_nombre_ciudad UNIQUE (nombre, ciudad_id)
);

-- ========================
-- vendedores
-- ========================
CREATE TABLE IF NOT EXISTS vendedores (
    id               BIGSERIAL    PRIMARY KEY,
    nombre           VARCHAR(100) NOT NULL,
    apellido         VARCHAR(100) NOT NULL,
    tipo_documento   VARCHAR(5)   NOT NULL,
    numero_documento VARCHAR(20)  NOT NULL,
    telefono         VARCHAR(20),
    email            VARCHAR(100),
    sede_id          BIGINT       NOT NULL REFERENCES sedes (id),
    activo           BOOLEAN      NOT NULL DEFAULT TRUE,
    fecha_ingreso    DATE         NOT NULL,
    fecha_creacion   TIMESTAMP    NOT NULL DEFAULT NOW(),
    CONSTRAINT uk_vendedor_documento UNIQUE (tipo_documento, numero_documento)
);

-- ========================
-- clientes
-- ========================
CREATE TABLE IF NOT EXISTS clientes (
    id               BIGSERIAL    PRIMARY KEY,
    nombre           VARCHAR(100) NOT NULL,
    apellido         VARCHAR(100) NOT NULL,
    tipo_documento   VARCHAR(5)   NOT NULL,
    numero_documento VARCHAR(20)  NOT NULL,
    telefono         VARCHAR(20),
    email            VARCHAR(100),
    sede_id          BIGINT       NOT NULL REFERENCES sedes (id),
    fecha_registro   TIMESTAMP    NOT NULL DEFAULT NOW(),
    CONSTRAINT uk_cliente_documento UNIQUE (tipo_documento, numero_documento)
);

-- ========================
-- inmuebles
-- ========================
CREATE TABLE IF NOT EXISTS inmuebles (
    id             BIGSERIAL       PRIMARY KEY,
    titulo         VARCHAR(255)    NOT NULL,
    descripcion    VARCHAR(1000),
    tipo           VARCHAR(30)     NOT NULL,
    precio         NUMERIC(15, 2)  NOT NULL,
    estado         VARCHAR(20)     NOT NULL,
    sede_id        BIGINT          NOT NULL REFERENCES sedes (id),
    fecha_creacion TIMESTAMP       NOT NULL DEFAULT NOW()
);

-- ========================
-- ventas
-- ========================
CREATE TABLE IF NOT EXISTS ventas (
    id             BIGSERIAL       PRIMARY KEY,
    vendedor_id    BIGINT          NOT NULL REFERENCES vendedores (id),
    cliente_id     BIGINT          NOT NULL REFERENCES clientes (id),
    inmueble_id    BIGINT          NOT NULL REFERENCES inmuebles (id),
    sede_id        BIGINT          NOT NULL REFERENCES sedes (id),
    tipo_operacion VARCHAR(20)     NOT NULL,
    valor          NUMERIC(15, 2)  NOT NULL,
    comision       NUMERIC(10, 2),
    estado         VARCHAR(20)     NOT NULL DEFAULT 'EN_PROCESO',
    observaciones  VARCHAR(500),
    fecha_venta    TIMESTAMP       NOT NULL DEFAULT NOW()
);
