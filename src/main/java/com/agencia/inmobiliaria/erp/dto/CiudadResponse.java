package com.agencia.inmobiliaria.erp.dto;

import lombok.Builder;
import lombok.Data;

@Data
@Builder
public class CiudadResponse {

    private Long id;
    private String nombre;
}
