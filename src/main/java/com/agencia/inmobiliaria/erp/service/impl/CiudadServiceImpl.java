package com.agencia.inmobiliaria.erp.service.impl;

import com.agencia.inmobiliaria.erp.dto.CiudadRequest;
import com.agencia.inmobiliaria.erp.dto.CiudadResponse;
import com.agencia.inmobiliaria.erp.model.Ciudad;
import com.agencia.inmobiliaria.erp.repository.CiudadRepository;
import com.agencia.inmobiliaria.erp.service.CiudadService;
import lombok.RequiredArgsConstructor;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.util.List;
import java.util.NoSuchElementException;

@Service
@RequiredArgsConstructor
@Transactional(readOnly = true)
public class CiudadServiceImpl implements CiudadService {

    private final CiudadRepository ciudadRepository;

    @Override
    public List<CiudadResponse> listar() {
        return ciudadRepository.findAll().stream().map(this::toResponse).toList();
    }

    @Override
    public CiudadResponse obtenerPorId(Long id) {
        return ciudadRepository.findById(id)
                .map(this::toResponse)
                .orElseThrow(() -> new NoSuchElementException("Ciudad no encontrada con id: " + id));
    }

    @Override
    @Transactional
    public CiudadResponse crear(CiudadRequest request) {
        Ciudad ciudad = Ciudad.builder()
                .nombre(request.getNombre().trim())
                .build();
        return toResponse(ciudadRepository.save(ciudad));
    }

    @Override
    @Transactional
    public CiudadResponse actualizar(Long id, CiudadRequest request) {
        Ciudad ciudad = ciudadRepository.findById(id)
                .orElseThrow(() -> new NoSuchElementException("Ciudad no encontrada con id: " + id));
        ciudad.setNombre(request.getNombre().trim());
        return toResponse(ciudadRepository.save(ciudad));
    }

    @Override
    @Transactional
    public void eliminar(Long id) {
        if (!ciudadRepository.existsById(id)) {
            throw new NoSuchElementException("Ciudad no encontrada con id: " + id);
        }
        ciudadRepository.deleteById(id);
    }

    private CiudadResponse toResponse(Ciudad ciudad) {
        return CiudadResponse.builder()
                .id(ciudad.getId())
                .nombre(ciudad.getNombre())
                .build();
    }
}
