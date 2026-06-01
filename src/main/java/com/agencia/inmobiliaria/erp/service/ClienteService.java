package com.agencia.inmobiliaria.erp.service;

import com.agencia.inmobiliaria.erp.dto.ClienteRequest;
import com.agencia.inmobiliaria.erp.dto.ClienteResponse;

import java.util.List;

public interface ClienteService {

    List<ClienteResponse> listarPorTenant(String ciudad, String sede);

    ClienteResponse obtenerPorId(Long id);

    ClienteResponse crear(ClienteRequest request, String ciudad, String sede);

    ClienteResponse actualizar(Long id, ClienteRequest request);

    void eliminar(Long id);
}
