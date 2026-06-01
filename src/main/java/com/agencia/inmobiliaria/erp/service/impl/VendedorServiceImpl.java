package com.agencia.inmobiliaria.erp.service.impl;

import com.agencia.inmobiliaria.erp.dto.VendedorRequest;
import com.agencia.inmobiliaria.erp.dto.VendedorResponse;
import com.agencia.inmobiliaria.erp.model.Sede;
import com.agencia.inmobiliaria.erp.model.Vendedor;
import com.agencia.inmobiliaria.erp.repository.SedeRepository;
import com.agencia.inmobiliaria.erp.repository.VendedorRepository;
import com.agencia.inmobiliaria.erp.service.VendedorService;
import lombok.RequiredArgsConstructor;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.util.List;
import java.util.NoSuchElementException;

@Service
@RequiredArgsConstructor
@Transactional(readOnly = true)
public class VendedorServiceImpl implements VendedorService {

    private final VendedorRepository vendedorRepository;
    private final SedeRepository sedeRepository;

    @Override
    public List<VendedorResponse> listarPorTenant(String ciudad, String sede, Boolean activo) {
        Sede sedeEntity = resolverSede(ciudad, sede);
        List<Vendedor> vendedores = activo != null
                ? vendedorRepository.findBySedeAndActivo(sedeEntity, activo)
                : vendedorRepository.findBySede(sedeEntity);
        return vendedores.stream().map(this::toResponse).toList();
    }

    @Override
    public VendedorResponse obtenerPorId(Long id) {
        return vendedorRepository.findById(id)
                .map(this::toResponse)
                .orElseThrow(() -> new NoSuchElementException("Vendedor no encontrado con id: " + id));
    }

    @Override
    @Transactional
    public VendedorResponse crear(VendedorRequest request, String ciudad, String sede) {
        Vendedor vendedor = Vendedor.builder()
                .nombre(request.getNombre())
                .apellido(request.getApellido())
                .tipoDocumento(request.getTipoDocumento())
                .numeroDocumento(request.getNumeroDocumento())
                .telefono(request.getTelefono())
                .email(request.getEmail())
                .fechaIngreso(request.getFechaIngreso())
                .sede(resolverSede(ciudad, sede))
                .build();
        return toResponse(vendedorRepository.save(vendedor));
    }

    @Override
    @Transactional
    public VendedorResponse actualizar(Long id, VendedorRequest request) {
        Vendedor vendedor = vendedorRepository.findById(id)
                .orElseThrow(() -> new NoSuchElementException("Vendedor no encontrado con id: " + id));
        vendedor.setNombre(request.getNombre());
        vendedor.setApellido(request.getApellido());
        vendedor.setTipoDocumento(request.getTipoDocumento());
        vendedor.setNumeroDocumento(request.getNumeroDocumento());
        vendedor.setTelefono(request.getTelefono());
        vendedor.setEmail(request.getEmail());
        vendedor.setFechaIngreso(request.getFechaIngreso());
        return toResponse(vendedorRepository.save(vendedor));
    }

    @Override
    @Transactional
    public void eliminar(Long id) {
        if (!vendedorRepository.existsById(id)) {
            throw new NoSuchElementException("Vendedor no encontrado con id: " + id);
        }
        vendedorRepository.deleteById(id);
    }

    private Sede resolverSede(String ciudad, String sede) {
        return sedeRepository.findByNombreAndCiudadNombre(sede, ciudad)
                .orElseThrow(() -> new NoSuchElementException(
                        "Sede no encontrada: ciudad=%s, sede=%s".formatted(ciudad, sede)));
    }

    private VendedorResponse toResponse(Vendedor vendedor) {
        return VendedorResponse.builder()
                .id(vendedor.getId())
                .nombre(vendedor.getNombre())
                .apellido(vendedor.getApellido())
                .tipoDocumento(vendedor.getTipoDocumento())
                .numeroDocumento(vendedor.getNumeroDocumento())
                .telefono(vendedor.getTelefono())
                .email(vendedor.getEmail())
                .activo(vendedor.isActivo())
                .sede(vendedor.getSede().getNombre())
                .ciudad(vendedor.getSede().getCiudad().getNombre())
                .fechaIngreso(vendedor.getFechaIngreso())
                .fechaCreacion(vendedor.getFechaCreacion())
                .build();
    }
}
