package com.agencia.inmobiliaria.erp.exception;

import java.time.LocalDateTime;
import java.util.Map;

public record ApiError(int status, String mensaje, LocalDateTime timestamp, Map<String, String> errores) {

    public static ApiError of(int status, String mensaje) {
        return new ApiError(status, mensaje, LocalDateTime.now(), null);
    }

    public static ApiError ofValidation(Map<String, String> errores) {
        return new ApiError(422, "Error de validación", LocalDateTime.now(), errores);
    }
}
