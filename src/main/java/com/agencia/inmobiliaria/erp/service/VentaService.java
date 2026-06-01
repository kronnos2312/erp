package com.agencia.inmobiliaria.erp.service;

import com.agencia.inmobiliaria.erp.dto.VentaRequest;
import com.agencia.inmobiliaria.erp.dto.VentaResponse;
import com.agencia.inmobiliaria.erp.model.EstadoVenta;

import java.util.List;

public interface VentaService {

    List<VentaResponse> listarPorTenant(String ciudad, String sede, EstadoVenta estado);

    List<VentaResponse> listarPorVendedor(Long vendedorId, String ciudad, String sede);

    List<VentaResponse> listarPorCliente(Long clienteId, String ciudad, String sede);

    VentaResponse obtenerPorId(Long id);

    VentaResponse crear(VentaRequest request, String ciudad, String sede);

    VentaResponse actualizar(Long id, VentaRequest request);

    void eliminar(Long id);
}
