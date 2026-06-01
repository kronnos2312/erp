package com.agencia.inmobiliaria.erp.service.impl;

import com.agencia.inmobiliaria.erp.dto.InmuebleRequest;
import com.agencia.inmobiliaria.erp.dto.InmuebleResponse;
import com.agencia.inmobiliaria.erp.model.EstadoInmueble;
import com.agencia.inmobiliaria.erp.model.Inmueble;
import com.agencia.inmobiliaria.erp.model.Sede;
import com.agencia.inmobiliaria.erp.repository.InmuebleRepository;
import com.agencia.inmobiliaria.erp.repository.SedeRepository;
import com.agencia.inmobiliaria.erp.service.InmuebleService;
import lombok.RequiredArgsConstructor;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.util.List;
import java.util.NoSuchElementException;

@Service
@RequiredArgsConstructor
@Transactional(readOnly = true)
public class InmuebleServiceImpl implements InmuebleService {

    private final InmuebleRepository inmuebleRepository;
    private final SedeRepository sedeRepository;

    @Override
    public List<InmuebleResponse> listarPorTenant(String ciudad, String sede) {
        return inmuebleRepository.findBySede(resolverSede(ciudad, sede))
                .stream().map(this::toResponse).toList();
    }

    @Override
    public List<InmuebleResponse> listarPorTenantYEstado(String ciudad, String sede, EstadoInmueble estado) {
        return inmuebleRepository.findBySedeAndEstado(resolverSede(ciudad, sede), estado)
                .stream().map(this::toResponse).toList();
    }

    @Override
    public InmuebleResponse obtenerPorId(Long id) {
        return inmuebleRepository.findById(id)
                .map(this::toResponse)
                .orElseThrow(() -> new NoSuchElementException("Inmueble no encontrado con id: " + id));
    }

    @Override
    @Transactional
    public InmuebleResponse crear(InmuebleRequest request, String ciudad, String sede) {
        Inmueble inmueble = Inmueble.builder()
                .titulo(request.getTitulo())
                .descripcion(request.getDescripcion())
                .tipo(request.getTipo())
                .precio(request.getPrecio())
                .estado(request.getEstado())
                .sede(resolverSede(ciudad, sede))
                .build();
        return toResponse(inmuebleRepository.save(inmueble));
    }

    @Override
    @Transactional
    public InmuebleResponse actualizar(Long id, InmuebleRequest request) {
        Inmueble inmueble = inmuebleRepository.findById(id)
                .orElseThrow(() -> new NoSuchElementException("Inmueble no encontrado con id: " + id));
        inmueble.setTitulo(request.getTitulo());
        inmueble.setDescripcion(request.getDescripcion());
        inmueble.setTipo(request.getTipo());
        inmueble.setPrecio(request.getPrecio());
        inmueble.setEstado(request.getEstado());
        return toResponse(inmuebleRepository.save(inmueble));
    }

    @Override
    @Transactional
    public void eliminar(Long id) {
        if (!inmuebleRepository.existsById(id)) {
            throw new NoSuchElementException("Inmueble no encontrado con id: " + id);
        }
        inmuebleRepository.deleteById(id);
    }

    private Sede resolverSede(String ciudad, String sede) {
        return sedeRepository.findByNombreAndCiudadNombre(sede, ciudad)
                .orElseThrow(() -> new NoSuchElementException(
                        "Sede no encontrada: ciudad=%s, sede=%s".formatted(ciudad, sede)));
    }

    private InmuebleResponse toResponse(Inmueble inmueble) {
        return InmuebleResponse.builder()
                .id(inmueble.getId())
                .titulo(inmueble.getTitulo())
                .descripcion(inmueble.getDescripcion())
                .tipo(inmueble.getTipo())
                .precio(inmueble.getPrecio())
                .estado(inmueble.getEstado())
                .ciudad(inmueble.getSede().getCiudad().getNombre())
                .sede(inmueble.getSede().getNombre())
                .fechaCreacion(inmueble.getFechaCreacion())
                .build();
    }
}
