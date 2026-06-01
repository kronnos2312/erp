package com.agencia.inmobiliaria.erp.repository;

import com.agencia.inmobiliaria.erp.model.EstadoInmueble;
import com.agencia.inmobiliaria.erp.model.Inmueble;
import com.agencia.inmobiliaria.erp.model.Sede;
import org.springframework.data.jpa.repository.JpaRepository;

import java.util.List;

public interface InmuebleRepository extends JpaRepository<Inmueble, Long> {

    List<Inmueble> findBySede(Sede sede);

    List<Inmueble> findBySedeAndEstado(Sede sede, EstadoInmueble estado);
}
