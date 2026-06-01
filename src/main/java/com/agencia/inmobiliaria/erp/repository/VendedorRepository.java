package com.agencia.inmobiliaria.erp.repository;

import com.agencia.inmobiliaria.erp.model.Sede;
import com.agencia.inmobiliaria.erp.model.TipoDocumento;
import com.agencia.inmobiliaria.erp.model.Vendedor;
import org.springframework.data.jpa.repository.JpaRepository;

import java.util.List;
import java.util.Optional;

public interface VendedorRepository extends JpaRepository<Vendedor, Long> {

    List<Vendedor> findBySede(Sede sede);

    List<Vendedor> findBySedeAndActivo(Sede sede, boolean activo);

    Optional<Vendedor> findByTipoDocumentoAndNumeroDocumento(TipoDocumento tipoDocumento, String numeroDocumento);
}
