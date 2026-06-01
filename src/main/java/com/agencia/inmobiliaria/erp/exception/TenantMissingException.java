package com.agencia.inmobiliaria.erp.exception;

public class TenantMissingException extends RuntimeException {

    public TenantMissingException(String header) {
        super("Header requerido ausente: " + header);
    }
}
