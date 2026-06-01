package com.agencia.inmobiliaria.erp.interceptor;

import com.agencia.inmobiliaria.erp.context.TenantContext;
import com.agencia.inmobiliaria.erp.exception.TenantMissingException;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;
import org.springframework.stereotype.Component;
import org.springframework.web.servlet.HandlerInterceptor;

@Component
public class TenantInterceptor implements HandlerInterceptor {

    public static final String HEADER_CIUDAD = "X-Ciudad";
    public static final String HEADER_SEDE = "X-Sede";

    @Override
    public boolean preHandle(HttpServletRequest request, HttpServletResponse response, Object handler) {
        String ciudad = request.getHeader(HEADER_CIUDAD);
        String sede = request.getHeader(HEADER_SEDE);

        if (ciudad == null || ciudad.isBlank()) {
            throw new TenantMissingException(HEADER_CIUDAD);
        }
        if (sede == null || sede.isBlank()) {
            throw new TenantMissingException(HEADER_SEDE);
        }

        TenantContext.setCiudad(ciudad.trim());
        TenantContext.setSede(sede.trim());
        return true;
    }

    @Override
    public void afterCompletion(HttpServletRequest request, HttpServletResponse response,
                                Object handler, Exception ex) {
        TenantContext.clear();
    }
}
