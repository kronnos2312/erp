package com.agencia.inmobiliaria.erp.service;

import com.agencia.inmobiliaria.erp.dto.CiudadRequest;
import com.agencia.inmobiliaria.erp.dto.CiudadResponse;

import java.util.List;

public interface CiudadService {

    List<CiudadResponse> listar();

    CiudadResponse obtenerPorId(Long id);

    CiudadResponse crear(CiudadRequest request);

    CiudadResponse actualizar(Long id, CiudadRequest request);

    void eliminar(Long id);
}
