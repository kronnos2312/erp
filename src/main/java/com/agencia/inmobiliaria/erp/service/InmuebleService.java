package com.agencia.inmobiliaria.erp.service;

import com.agencia.inmobiliaria.erp.dto.InmuebleRequest;
import com.agencia.inmobiliaria.erp.dto.InmuebleResponse;
import com.agencia.inmobiliaria.erp.model.EstadoInmueble;

import java.util.List;

public interface InmuebleService {

    List<InmuebleResponse> listarPorTenant(String ciudad, String sede);

    List<InmuebleResponse> listarPorTenantYEstado(String ciudad, String sede, EstadoInmueble estado);

    InmuebleResponse obtenerPorId(Long id);

    InmuebleResponse crear(InmuebleRequest request, String ciudad, String sede);

    InmuebleResponse actualizar(Long id, InmuebleRequest request);

    void eliminar(Long id);
}
