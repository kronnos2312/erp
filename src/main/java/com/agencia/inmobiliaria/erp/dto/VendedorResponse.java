package com.agencia.inmobiliaria.erp.dto;

import com.agencia.inmobiliaria.erp.model.TipoDocumento;
import lombok.Builder;
import lombok.Data;

import java.time.LocalDate;
import java.time.LocalDateTime;

@Data
@Builder
public class VendedorResponse {

    private Long id;
    private String nombre;
    private String apellido;
    private TipoDocumento tipoDocumento;
    private String numeroDocumento;
    private String telefono;
    private String email;
    private boolean activo;
    private String sede;
    private String ciudad;
    private LocalDate fechaIngreso;
    private LocalDateTime fechaCreacion;
}
