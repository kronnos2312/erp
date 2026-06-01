package com.agencia.inmobiliaria.erp.service.impl;

import com.agencia.inmobiliaria.erp.dto.ClienteRequest;
import com.agencia.inmobiliaria.erp.dto.ClienteResponse;
import com.agencia.inmobiliaria.erp.model.Cliente;
import com.agencia.inmobiliaria.erp.model.Sede;
import com.agencia.inmobiliaria.erp.repository.ClienteRepository;
import com.agencia.inmobiliaria.erp.repository.SedeRepository;
import com.agencia.inmobiliaria.erp.service.ClienteService;
import lombok.RequiredArgsConstructor;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.util.List;
import java.util.NoSuchElementException;

@Service
@RequiredArgsConstructor
@Transactional(readOnly = true)
public class ClienteServiceImpl implements ClienteService {

    private final ClienteRepository clienteRepository;
    private final SedeRepository sedeRepository;

    @Override
    public List<ClienteResponse> listarPorTenant(String ciudad, String sede) {
        return clienteRepository.findBySede(resolverSede(ciudad, sede))
                .stream().map(this::toResponse).toList();
    }

    @Override
    public ClienteResponse obtenerPorId(Long id) {
        return clienteRepository.findById(id)
                .map(this::toResponse)
                .orElseThrow(() -> new NoSuchElementException("Cliente no encontrado con id: " + id));
    }

    @Override
    @Transactional
    public ClienteResponse crear(ClienteRequest request, String ciudad, String sede) {
        Cliente cliente = Cliente.builder()
                .nombre(request.getNombre())
                .apellido(request.getApellido())
                .tipoDocumento(request.getTipoDocumento())
                .numeroDocumento(request.getNumeroDocumento())
                .telefono(request.getTelefono())
                .email(request.getEmail())
                .sede(resolverSede(ciudad, sede))
                .build();
        return toResponse(clienteRepository.save(cliente));
    }

    @Override
    @Transactional
    public ClienteResponse actualizar(Long id, ClienteRequest request) {
        Cliente cliente = clienteRepository.findById(id)
                .orElseThrow(() -> new NoSuchElementException("Cliente no encontrado con id: " + id));
        cliente.setNombre(request.getNombre());
        cliente.setApellido(request.getApellido());
        cliente.setTipoDocumento(request.getTipoDocumento());
        cliente.setNumeroDocumento(request.getNumeroDocumento());
        cliente.setTelefono(request.getTelefono());
        cliente.setEmail(request.getEmail());
        return toResponse(clienteRepository.save(cliente));
    }

    @Override
    @Transactional
    public void eliminar(Long id) {
        if (!clienteRepository.existsById(id)) {
            throw new NoSuchElementException("Cliente no encontrado con id: " + id);
        }
        clienteRepository.deleteById(id);
    }

    private Sede resolverSede(String ciudad, String sede) {
        return sedeRepository.findByNombreAndCiudadNombre(sede, ciudad)
                .orElseThrow(() -> new NoSuchElementException(
                        "Sede no encontrada: ciudad=%s, sede=%s".formatted(ciudad, sede)));
    }

    private ClienteResponse toResponse(Cliente cliente) {
        return ClienteResponse.builder()
                .id(cliente.getId())
                .nombre(cliente.getNombre())
                .apellido(cliente.getApellido())
                .tipoDocumento(cliente.getTipoDocumento())
                .numeroDocumento(cliente.getNumeroDocumento())
                .telefono(cliente.getTelefono())
                .email(cliente.getEmail())
                .sede(cliente.getSede().getNombre())
                .ciudad(cliente.getSede().getCiudad().getNombre())
                .fechaRegistro(cliente.getFechaRegistro())
                .build();
    }
}
