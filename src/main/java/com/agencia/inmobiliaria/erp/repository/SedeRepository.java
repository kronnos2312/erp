package com.agencia.inmobiliaria.erp.repository;

import com.agencia.inmobiliaria.erp.model.Sede;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.Query;
import org.springframework.data.repository.query.Param;

import java.util.List;
import java.util.Optional;

public interface SedeRepository extends JpaRepository<Sede, Long> {

    @Query("SELECT s FROM Sede s JOIN FETCH s.ciudad WHERE s.nombre = :sede AND s.ciudad.nombre = :ciudad")
    Optional<Sede> findByNombreAndCiudadNombre(@Param("sede") String sede, @Param("ciudad") String ciudad);

    @Query("SELECT s FROM Sede s JOIN FETCH s.ciudad WHERE s.ciudad.nombre = :ciudad")
    List<Sede> findByCiudadNombre(@Param("ciudad") String ciudad);
}
