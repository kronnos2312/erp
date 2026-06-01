package com.agencia.inmobiliaria.erp.repository;

import com.agencia.inmobiliaria.erp.model.EstadoVenta;
import com.agencia.inmobiliaria.erp.model.Sede;
import com.agencia.inmobiliaria.erp.model.Venta;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.Query;
import org.springframework.data.repository.query.Param;

import java.time.LocalDateTime;
import java.util.List;

public interface VentaRepository extends JpaRepository<Venta, Long> {

    @Query("""
            SELECT v FROM Venta v
            JOIN FETCH v.vendedor
            JOIN FETCH v.cliente
            JOIN FETCH v.inmueble
            WHERE v.sede = :sede
            """)
    List<Venta> findAllConDetallesBySede(@Param("sede") Sede sede);

    @Query("""
            SELECT v FROM Venta v
            JOIN FETCH v.cliente
            JOIN FETCH v.inmueble
            WHERE v.vendedor.id = :vendedorId AND v.sede = :sede
            """)
    List<Venta> findByVendedorConDetalles(@Param("vendedorId") Long vendedorId, @Param("sede") Sede sede);

    @Query("""
            SELECT v FROM Venta v
            JOIN FETCH v.vendedor
            JOIN FETCH v.inmueble
            WHERE v.cliente.id = :clienteId AND v.sede = :sede
            """)
    List<Venta> findByClienteConDetalles(@Param("clienteId") Long clienteId, @Param("sede") Sede sede);

    List<Venta> findBySedeAndEstado(Sede sede, EstadoVenta estado);

    @Query("""
            SELECT v FROM Venta v
            JOIN FETCH v.vendedor
            JOIN FETCH v.cliente
            JOIN FETCH v.inmueble
            WHERE v.sede = :sede AND v.fechaVenta BETWEEN :desde AND :hasta
            """)
    List<Venta> findBySedePeriodo(@Param("sede") Sede sede,
                                  @Param("desde") LocalDateTime desde,
                                  @Param("hasta") LocalDateTime hasta);
}
