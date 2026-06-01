package com.agencia.inmobiliaria.erp.service;

import com.agencia.inmobiliaria.erp.dto.VendedorRequest;
import com.agencia.inmobiliaria.erp.dto.VendedorResponse;

import java.util.List;

public interface VendedorService {

    List<VendedorResponse> listarPorTenant(String ciudad, String sede, Boolean activo);

    VendedorResponse obtenerPorId(Long id);

    VendedorResponse crear(VendedorRequest request, String ciudad, String sede);

    VendedorResponse actualizar(Long id, VendedorRequest request);

    void eliminar(Long id);
}
