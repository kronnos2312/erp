package com.agencia.inmobiliaria.erp.service.impl;

import com.agencia.inmobiliaria.erp.dto.SedeRequest;
import com.agencia.inmobiliaria.erp.dto.SedeResponse;
import com.agencia.inmobiliaria.erp.model.Ciudad;
import com.agencia.inmobiliaria.erp.model.Sede;
import com.agencia.inmobiliaria.erp.repository.CiudadRepository;
import com.agencia.inmobiliaria.erp.repository.SedeRepository;
import com.agencia.inmobiliaria.erp.service.SedeService;
import lombok.RequiredArgsConstructor;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.util.List;
import java.util.NoSuchElementException;

@Service
@RequiredArgsConstructor
@Transactional(readOnly = true)
public class SedeServiceImpl implements SedeService {

    private final SedeRepository sedeRepository;
    private final CiudadRepository ciudadRepository;

    @Override
    public List<SedeResponse> listar() {
        return sedeRepository.findAll().stream().map(this::toResponse).toList();
    }

    @Override
    public List<SedeResponse> listarPorCiudad(String ciudad) {
        return sedeRepository.findByCiudadNombre(ciudad).stream().map(this::toResponse).toList();
    }

    @Override
    public SedeResponse obtenerPorId(Long id) {
        return sedeRepository.findById(id)
                .map(this::toResponse)
                .orElseThrow(() -> new NoSuchElementException("Sede no encontrada con id: " + id));
    }

    @Override
    @Transactional
    public SedeResponse crear(SedeRequest request) {
        Ciudad ciudad = ciudadRepository.findById(request.getCiudadId())
                .orElseThrow(() -> new NoSuchElementException("Ciudad no encontrada con id: " + request.getCiudadId()));
        Sede sede = Sede.builder()
                .nombre(request.getNombre().trim())
                .ciudad(ciudad)
                .build();
        return toResponse(sedeRepository.save(sede));
    }

    @Override
    @Transactional
    public SedeResponse actualizar(Long id, SedeRequest request) {
        Sede sede = sedeRepository.findById(id)
                .orElseThrow(() -> new NoSuchElementException("Sede no encontrada con id: " + id));
        Ciudad ciudad = ciudadRepository.findById(request.getCiudadId())
                .orElseThrow(() -> new NoSuchElementException("Ciudad no encontrada con id: " + request.getCiudadId()));
        sede.setNombre(request.getNombre().trim());
        sede.setCiudad(ciudad);
        return toResponse(sedeRepository.save(sede));
    }

    @Override
    @Transactional
    public void eliminar(Long id) {
        if (!sedeRepository.existsById(id)) {
            throw new NoSuchElementException("Sede no encontrada con id: " + id);
        }
        sedeRepository.deleteById(id);
    }

    private SedeResponse toResponse(Sede sede) {
        return SedeResponse.builder()
                .id(sede.getId())
                .nombre(sede.getNombre())
                .ciudadId(sede.getCiudad().getId())
                .ciudad(sede.getCiudad().getNombre())
                .build();
    }
}
