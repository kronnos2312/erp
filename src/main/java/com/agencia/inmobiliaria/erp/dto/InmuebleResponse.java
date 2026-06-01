package com.agencia.inmobiliaria.erp.dto;

import com.agencia.inmobiliaria.erp.model.EstadoInmueble;
import com.agencia.inmobiliaria.erp.model.TipoInmueble;
import lombok.Builder;
import lombok.Data;

import java.math.BigDecimal;
import java.time.LocalDateTime;

@Data
@Builder
public class InmuebleResponse {

    private Long id;
    private String titulo;
    private String descripcion;
    private TipoInmueble tipo;
    private BigDecimal precio;
    private EstadoInmueble estado;
    private String ciudad;
    private String sede;
    private LocalDateTime fechaCreacion;
}
