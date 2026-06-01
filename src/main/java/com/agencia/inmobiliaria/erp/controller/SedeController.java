package com.agencia.inmobiliaria.erp.controller;

import com.agencia.inmobiliaria.erp.dto.SedeRequest;
import com.agencia.inmobiliaria.erp.dto.SedeResponse;
import com.agencia.inmobiliaria.erp.service.SedeService;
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
@RequestMapping("/api/v1/sedes")
@RequiredArgsConstructor
@Tag(name = "Sedes", description = "Gestión de sedes por ciudad (datos maestros)")
public class SedeController {

    private final SedeService sedeService;

    @GetMapping
    @Operation(summary = "Listar sedes", description = "Retorna todas las sedes. Filtra por ciudad si se indica el parámetro.")
    public ResponseEntity<List<SedeResponse>> listar(
            @Parameter(description = "Nombre de la ciudad para filtrar") @RequestParam(required = false) String ciudad) {
        List<SedeResponse> resultado = ciudad != null && !ciudad.isBlank()
                ? sedeService.listarPorCiudad(ciudad)
                : sedeService.listar();
        return ResponseEntity.ok(resultado);
    }

    @GetMapping("/{id}")
    @Operation(summary = "Obtener sede por ID")
    public ResponseEntity<SedeResponse> obtenerPorId(
            @Parameter(description = "ID de la sede") @PathVariable Long id) {
        return ResponseEntity.ok(sedeService.obtenerPorId(id));
    }

    @PostMapping
    @Operation(summary = "Crear sede")
    public ResponseEntity<SedeResponse> crear(@Valid @RequestBody SedeRequest request) {
        return ResponseEntity.status(HttpStatus.CREATED).body(sedeService.crear(request));
    }

    @PutMapping("/{id}")
    @Operation(summary = "Actualizar sede")
    public ResponseEntity<SedeResponse> actualizar(
            @Parameter(description = "ID de la sede") @PathVariable Long id,
            @Valid @RequestBody SedeRequest request) {
        return ResponseEntity.ok(sedeService.actualizar(id, request));
    }

    @DeleteMapping("/{id}")
    @Operation(summary = "Eliminar sede")
    public ResponseEntity<Void> eliminar(
            @Parameter(description = "ID de la sede") @PathVariable Long id) {
        sedeService.eliminar(id);
        return ResponseEntity.noContent().build();
    }
}
