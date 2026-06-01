package com.agencia.inmobiliaria.erp.controller;

import com.agencia.inmobiliaria.erp.context.TenantContext;
import com.agencia.inmobiliaria.erp.dto.VentaRequest;
import com.agencia.inmobiliaria.erp.dto.VentaResponse;
import com.agencia.inmobiliaria.erp.model.EstadoVenta;
import com.agencia.inmobiliaria.erp.service.VentaService;
import io.swagger.v3.oas.annotations.Operation;
import io.swagger.v3.oas.annotations.Parameter;
import io.swagger.v3.oas.annotations.tags.Tag;
import jakarta.validation.Valid;
import lombok.RequiredArgsConstructor;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

import java.util.List;

@RestController
@RequestMapping("/api/v1/ventas")
@RequiredArgsConstructor
@Tag(name = "Ventas", description = "Gestión de ventas y arrendamientos por ciudad y sede")
public class VentaController {

    private final VentaService ventaService;

    @GetMapping
    @Operation(summary = "Listar ventas", description = "Retorna todas las ventas de la ciudad y sede indicadas en los headers. Permite filtrar por estado.")
    public ResponseEntity<List<VentaResponse>> listar(
            @Parameter(description = "Filtrar por estado de la venta") @RequestParam(required = false) EstadoVenta estado) {
        return ResponseEntity.ok(ventaService.listarPorTenant(TenantContext.getCiudad(), TenantContext.getSede(), estado));
    }

    @GetMapping("/vendedor/{vendedorId}")
    @Operation(summary = "Listar ventas por vendedor")
    public ResponseEntity<List<VentaResponse>> listarPorVendedor(
            @Parameter(description = "ID del vendedor") @PathVariable Long vendedorId) {
        return ResponseEntity.ok(ventaService.listarPorVendedor(vendedorId, TenantContext.getCiudad(), TenantContext.getSede()));
    }

    @GetMapping("/cliente/{clienteId}")
    @Operation(summary = "Listar ventas por cliente")
    public ResponseEntity<List<VentaResponse>> listarPorCliente(
            @Parameter(description = "ID del cliente") @PathVariable Long clienteId) {
        return ResponseEntity.ok(ventaService.listarPorCliente(clienteId, TenantContext.getCiudad(), TenantContext.getSede()));
    }

    @GetMapping("/{id}")
    @Operation(summary = "Obtener venta por ID")
    public ResponseEntity<VentaResponse> obtenerPorId(
            @Parameter(description = "ID de la venta") @PathVariable Long id) {
        return ResponseEntity.ok(ventaService.obtenerPorId(id));
    }

    @PostMapping
    @Operation(summary = "Crear venta", description = "La ciudad y sede se toman automáticamente de los headers")
    public ResponseEntity<VentaResponse> crear(@Valid @RequestBody VentaRequest request) {
        VentaResponse response = ventaService.crear(request, TenantContext.getCiudad(), TenantContext.getSede());
        return ResponseEntity.status(HttpStatus.CREATED).body(response);
    }

    @PutMapping("/{id}")
    @Operation(summary = "Actualizar venta")
    public ResponseEntity<VentaResponse> actualizar(
            @Parameter(description = "ID de la venta") @PathVariable Long id,
            @Valid @RequestBody VentaRequest request) {
        return ResponseEntity.ok(ventaService.actualizar(id, request));
    }

    @DeleteMapping("/{id}")
    @Operation(summary = "Eliminar venta")
    public ResponseEntity<Void> eliminar(
            @Parameter(description = "ID de la venta") @PathVariable Long id) {
        ventaService.eliminar(id);
        return ResponseEntity.noContent().build();
    }
}
