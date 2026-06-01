package com.agencia.inmobiliaria.erp.controller;

import com.agencia.inmobiliaria.erp.context.TenantContext;
import com.agencia.inmobiliaria.erp.dto.InmuebleRequest;
import com.agencia.inmobiliaria.erp.dto.InmuebleResponse;
import com.agencia.inmobiliaria.erp.model.EstadoInmueble;
import com.agencia.inmobiliaria.erp.service.InmuebleService;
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
@RequestMapping("/api/v1/inmuebles")
@RequiredArgsConstructor
@Tag(name = "Inmuebles", description = "Gestión del inventario de inmuebles por ciudad y sede")
public class InmuebleController {

    private final InmuebleService inmuebleService;

    @GetMapping
    @Operation(
        summary = "Listar inmuebles",
        description = "Retorna todos los inmuebles de la ciudad y sede indicadas en los headers. Permite filtrar por estado."
    )
    public ResponseEntity<List<InmuebleResponse>> listar(
            @Parameter(description = "Filtrar por estado del inmueble")
            @RequestParam(required = false) EstadoInmueble estado) {
        String ciudad = TenantContext.getCiudad();
        String sede = TenantContext.getSede();
        List<InmuebleResponse> resultado = estado != null
                ? inmuebleService.listarPorTenantYEstado(ciudad, sede, estado)
                : inmuebleService.listarPorTenant(ciudad, sede);
        return ResponseEntity.ok(resultado);
    }

    @GetMapping("/{id}")
    @Operation(summary = "Obtener inmueble por ID")
    public ResponseEntity<InmuebleResponse> obtenerPorId(
            @Parameter(description = "ID del inmueble") @PathVariable Long id) {
        return ResponseEntity.ok(inmuebleService.obtenerPorId(id));
    }

    @PostMapping
    @Operation(
        summary = "Crear inmueble",
        description = "Crea un nuevo inmueble. La ciudad y sede se toman automáticamente de los headers de la petición."
    )
    public ResponseEntity<InmuebleResponse> crear(@Valid @RequestBody InmuebleRequest request) {
        InmuebleResponse response = inmuebleService.crear(request, TenantContext.getCiudad(), TenantContext.getSede());
        return ResponseEntity.status(HttpStatus.CREATED).body(response);
    }

    @PutMapping("/{id}")
    @Operation(summary = "Actualizar inmueble")
    public ResponseEntity<InmuebleResponse> actualizar(
            @Parameter(description = "ID del inmueble") @PathVariable Long id,
            @Valid @RequestBody InmuebleRequest request) {
        return ResponseEntity.ok(inmuebleService.actualizar(id, request));
    }

    @DeleteMapping("/{id}")
    @Operation(summary = "Eliminar inmueble")
    public ResponseEntity<Void> eliminar(
            @Parameter(description = "ID del inmueble") @PathVariable Long id) {
        inmuebleService.eliminar(id);
        return ResponseEntity.noContent().build();
    }
}
