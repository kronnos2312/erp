package com.agencia.inmobiliaria.erp.service.impl;

import com.agencia.inmobiliaria.erp.dto.VentaRequest;
import com.agencia.inmobiliaria.erp.dto.VentaResponse;
import com.agencia.inmobiliaria.erp.model.*;
import com.agencia.inmobiliaria.erp.repository.*;
import com.agencia.inmobiliaria.erp.service.VentaService;
import lombok.RequiredArgsConstructor;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.util.List;
import java.util.NoSuchElementException;

@Service
@RequiredArgsConstructor
@Transactional(readOnly = true)
public class VentaServiceImpl implements VentaService {

    private final VentaRepository ventaRepository;
    private final SedeRepository sedeRepository;
    private final VendedorRepository vendedorRepository;
    private final ClienteRepository clienteRepository;
    private final InmuebleRepository inmuebleRepository;

    @Override
    public List<VentaResponse> listarPorTenant(String ciudad, String sede, EstadoVenta estado) {
        Sede sedeEntity = resolverSede(ciudad, sede);
        List<Venta> ventas = estado != null
                ? ventaRepository.findBySedeAndEstado(sedeEntity, estado)
                : ventaRepository.findAllConDetallesBySede(sedeEntity);
        return ventas.stream().map(this::toResponse).toList();
    }

    @Override
    public List<VentaResponse> listarPorVendedor(Long vendedorId, String ciudad, String sede) {
        return ventaRepository.findByVendedorConDetalles(vendedorId, resolverSede(ciudad, sede))
                .stream().map(this::toResponse).toList();
    }

    @Override
    public List<VentaResponse> listarPorCliente(Long clienteId, String ciudad, String sede) {
        return ventaRepository.findByClienteConDetalles(clienteId, resolverSede(ciudad, sede))
                .stream().map(this::toResponse).toList();
    }

    @Override
    public VentaResponse obtenerPorId(Long id) {
        return ventaRepository.findById(id)
                .map(this::toResponse)
                .orElseThrow(() -> new NoSuchElementException("Venta no encontrada con id: " + id));
    }

    @Override
    @Transactional
    public VentaResponse crear(VentaRequest request, String ciudad, String sede) {
        Sede sedeEntity = resolverSede(ciudad, sede);
        Vendedor vendedor = vendedorRepository.findById(request.getVendedorId())
                .orElseThrow(() -> new NoSuchElementException("Vendedor no encontrado con id: " + request.getVendedorId()));
        Cliente cliente = clienteRepository.findById(request.getClienteId())
                .orElseThrow(() -> new NoSuchElementException("Cliente no encontrado con id: " + request.getClienteId()));
        Inmueble inmueble = inmuebleRepository.findById(request.getInmuebleId())
                .orElseThrow(() -> new NoSuchElementException("Inmueble no encontrado con id: " + request.getInmuebleId()));

        Venta venta = Venta.builder()
                .vendedor(vendedor)
                .cliente(cliente)
                .inmueble(inmueble)
                .sede(sedeEntity)
                .tipoOperacion(request.getTipoOperacion())
                .valor(request.getValor())
                .comision(request.getComision())
                .estado(request.getEstado() != null ? request.getEstado() : EstadoVenta.EN_PROCESO)
                .observaciones(request.getObservaciones())
                .build();
        return toResponse(ventaRepository.save(venta));
    }

    @Override
    @Transactional
    public VentaResponse actualizar(Long id, VentaRequest request) {
        Venta venta = ventaRepository.findById(id)
                .orElseThrow(() -> new NoSuchElementException("Venta no encontrada con id: " + id));
        Vendedor vendedor = vendedorRepository.findById(request.getVendedorId())
                .orElseThrow(() -> new NoSuchElementException("Vendedor no encontrado con id: " + request.getVendedorId()));
        Cliente cliente = clienteRepository.findById(request.getClienteId())
                .orElseThrow(() -> new NoSuchElementException("Cliente no encontrado con id: " + request.getClienteId()));
        Inmueble inmueble = inmuebleRepository.findById(request.getInmuebleId())
                .orElseThrow(() -> new NoSuchElementException("Inmueble no encontrado con id: " + request.getInmuebleId()));

        venta.setVendedor(vendedor);
        venta.setCliente(cliente);
        venta.setInmueble(inmueble);
        venta.setTipoOperacion(request.getTipoOperacion());
        venta.setValor(request.getValor());
        venta.setComision(request.getComision());
        if (request.getEstado() != null) {
            venta.setEstado(request.getEstado());
        }
        venta.setObservaciones(request.getObservaciones());
        return toResponse(ventaRepository.save(venta));
    }

    @Override
    @Transactional
    public void eliminar(Long id) {
        if (!ventaRepository.existsById(id)) {
            throw new NoSuchElementException("Venta no encontrada con id: " + id);
        }
        ventaRepository.deleteById(id);
    }

    private Sede resolverSede(String ciudad, String sede) {
        return sedeRepository.findByNombreAndCiudadNombre(sede, ciudad)
                .orElseThrow(() -> new NoSuchElementException(
                        "Sede no encontrada: ciudad=%s, sede=%s".formatted(ciudad, sede)));
    }

    private VentaResponse toResponse(Venta venta) {
        Vendedor v = venta.getVendedor();
        Cliente c = venta.getCliente();
        return VentaResponse.builder()
                .id(venta.getId())
                .vendedorId(v.getId())
                .vendedorNombre(v.getNombre() + " " + v.getApellido())
                .clienteId(c.getId())
                .clienteNombre(c.getNombre() + " " + c.getApellido())
                .inmuebleId(venta.getInmueble().getId())
                .inmuebleTitulo(venta.getInmueble().getTitulo())
                .sede(venta.getSede().getNombre())
                .ciudad(venta.getSede().getCiudad().getNombre())
                .tipoOperacion(venta.getTipoOperacion())
                .valor(venta.getValor())
                .comision(venta.getComision())
                .estado(venta.getEstado())
                .observaciones(venta.getObservaciones())
                .fechaVenta(venta.getFechaVenta())
                .build();
    }
}
