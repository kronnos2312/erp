package com.agencia.inmobiliaria.erp.dto;

import com.agencia.inmobiliaria.erp.model.TipoDocumento;
import lombok.Builder;
import lombok.Data;

import java.time.LocalDateTime;

@Data
@Builder
public class ClienteResponse {

    private Long id;
    private String nombre;
    private String apellido;
    private TipoDocumento tipoDocumento;
    private String numeroDocumento;
    private String telefono;
    private String email;
    private String sede;
    private String ciudad;
    private LocalDateTime fechaRegistro;
}
