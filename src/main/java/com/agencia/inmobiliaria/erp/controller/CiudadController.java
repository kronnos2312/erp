package com.agencia.inmobiliaria.erp.controller;

import com.agencia.inmobiliaria.erp.dto.CiudadRequest;
import com.agencia.inmobiliaria.erp.dto.CiudadResponse;
import com.agencia.inmobiliaria.erp.service.CiudadService;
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
@RequestMapping("/api/v1/ciudades")
@RequiredArgsConstructor
@Tag(name = "Ciudades", description = "Gestión de ciudades (datos maestros)")
public class CiudadController {

    private final CiudadService ciudadService;

    @GetMapping
    @Operation(summary = "Listar ciudades", description = "Retorna todas las ciudades registradas")
    public ResponseEntity<List<CiudadResponse>> listar() {
        return ResponseEntity.ok(ciudadService.listar());
    }

    @GetMapping("/{id}")
    @Operation(summary = "Obtener ciudad por ID")
    public ResponseEntity<CiudadResponse> obtenerPorId(
            @Parameter(description = "ID de la ciudad") @PathVariable Long id) {
        return ResponseEntity.ok(ciudadService.obtenerPorId(id));
    }

    @PostMapping
    @Operation(summary = "Crear ciudad")
    public ResponseEntity<CiudadResponse> crear(@Valid @RequestBody CiudadRequest request) {
        return ResponseEntity.status(HttpStatus.CREATED).body(ciudadService.crear(request));
    }

    @PutMapping("/{id}")
    @Operation(summary = "Actualizar ciudad")
    public ResponseEntity<CiudadResponse> actualizar(
            @Parameter(description = "ID de la ciudad") @PathVariable Long id,
            @Valid @RequestBody CiudadRequest request) {
        return ResponseEntity.ok(ciudadService.actualizar(id, request));
    }

    @DeleteMapping("/{id}")
    @Operation(summary = "Eliminar ciudad")
    public ResponseEntity<Void> eliminar(
            @Parameter(description = "ID de la ciudad") @PathVariable Long id) {
        ciudadService.eliminar(id);
        return ResponseEntity.noContent().build();
    }
}
