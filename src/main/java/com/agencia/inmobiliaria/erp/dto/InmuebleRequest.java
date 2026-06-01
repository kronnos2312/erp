package com.agencia.inmobiliaria.erp.dto;

import com.agencia.inmobiliaria.erp.model.EstadoInmueble;
import com.agencia.inmobiliaria.erp.model.TipoInmueble;
import jakarta.validation.constraints.DecimalMin;
import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.NotNull;
import lombok.Data;

import java.math.BigDecimal;

@Data
public class InmuebleRequest {

    @NotBlank(message = "El título es obligatorio")
    private String titulo;

    private String descripcion;

    @NotNull(message = "El tipo de inmueble es obligatorio")
    private TipoInmueble tipo;

    @NotNull(message = "El precio es obligatorio")
    @DecimalMin(value = "0.0", inclusive = false, message = "El precio debe ser mayor a 0")
    private BigDecimal precio;

    @NotNull(message = "El estado es obligatorio")
    private EstadoInmueble estado;
}
