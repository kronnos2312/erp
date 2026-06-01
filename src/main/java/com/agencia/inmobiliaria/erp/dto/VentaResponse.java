package com.agencia.inmobiliaria.erp.dto;

import com.agencia.inmobiliaria.erp.model.EstadoVenta;
import com.agencia.inmobiliaria.erp.model.TipoOperacion;
import lombok.Builder;
import lombok.Data;

import java.math.BigDecimal;
import java.time.LocalDateTime;

@Data
@Builder
public class VentaResponse {

    private Long id;
    private Long vendedorId;
    private String vendedorNombre;
    private Long clienteId;
    private String clienteNombre;
    private Long inmuebleId;
    private String inmuebleTitulo;
    private String sede;
    private String ciudad;
    private TipoOperacion tipoOperacion;
    private BigDecimal valor;
    private BigDecimal comision;
    private EstadoVenta estado;
    private String observaciones;
    private LocalDateTime fechaVenta;
}
