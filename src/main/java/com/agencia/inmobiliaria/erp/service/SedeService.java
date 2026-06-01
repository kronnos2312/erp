package com.agencia.inmobiliaria.erp.service;

import com.agencia.inmobiliaria.erp.dto.SedeRequest;
import com.agencia.inmobiliaria.erp.dto.SedeResponse;

import java.util.List;

public interface SedeService {

    List<SedeResponse> listar();

    List<SedeResponse> listarPorCiudad(String ciudad);

    SedeResponse obtenerPorId(Long id);

    SedeResponse crear(SedeRequest request);

    SedeResponse actualizar(Long id, SedeRequest request);

    void eliminar(Long id);
}
