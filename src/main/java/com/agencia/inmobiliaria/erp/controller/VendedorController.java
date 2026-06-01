package com.agencia.inmobiliaria.erp.controller;

import com.agencia.inmobiliaria.erp.context.TenantContext;
import com.agencia.inmobiliaria.erp.dto.VendedorRequest;
import com.agencia.inmobiliaria.erp.dto.VendedorResponse;
import com.agencia.inmobiliaria.erp.service.VendedorService;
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
@RequestMapping("/api/v1/vendedores")
@RequiredArgsConstructor
@Tag(name = "Vendedores", description = "Gestión de vendedores por ciudad y sede")
public class VendedorController {

    private final VendedorService vendedorService;

    @GetMapping
    @Operation(summary = "Listar vendedores", description = "Retorna los vendedores de la ciudad y sede indicadas en los headers. Permite filtrar por estado activo.")
    public ResponseEntity<List<VendedorResponse>> listar(
            @Parameter(description = "Filtrar por estado activo") @RequestParam(required = false) Boolean activo) {
        return ResponseEntity.ok(vendedorService.listarPorTenant(TenantContext.getCiudad(), TenantContext.getSede(), activo));
    }

    @GetMapping("/{id}")
    @Operation(summary = "Obtener vendedor por ID")
    public ResponseEntity<VendedorResponse> obtenerPorId(
            @Parameter(description = "ID del vendedor") @PathVariable Long id) {
        return ResponseEntity.ok(vendedorService.obtenerPorId(id));
    }

    @PostMapping
    @Operation(summary = "Crear vendedor", description = "La ciudad y sede se toman automáticamente de los headers")
    public ResponseEntity<VendedorResponse> crear(@Valid @RequestBody VendedorRequest request) {
        VendedorResponse response = vendedorService.crear(request, TenantContext.getCiudad(), TenantContext.getSede());
        return ResponseEntity.status(HttpStatus.CREATED).body(response);
    }

    @PutMapping("/{id}")
    @Operation(summary = "Actualizar vendedor")
    public ResponseEntity<VendedorResponse> actualizar(
            @Parameter(description = "ID del vendedor") @PathVariable Long id,
            @Valid @RequestBody VendedorRequest request) {
        return ResponseEntity.ok(vendedorService.actualizar(id, request));
    }

    @DeleteMapping("/{id}")
    @Operation(summary = "Eliminar vendedor")
    public ResponseEntity<Void> eliminar(
            @Parameter(description = "ID del vendedor") @PathVariable Long id) {
        vendedorService.eliminar(id);
        return ResponseEntity.noContent().build();
    }
}
