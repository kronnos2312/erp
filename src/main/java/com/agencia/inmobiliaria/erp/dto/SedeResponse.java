package com.agencia.inmobiliaria.erp.dto;

import lombok.Builder;
import lombok.Data;

@Data
@Builder
public class SedeResponse {

    private Long id;
    private String nombre;
    private Long ciudadId;
    private String ciudad;
}
