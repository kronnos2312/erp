package com.agencia.inmobiliaria.erp.repository;

import com.agencia.inmobiliaria.erp.model.Cliente;
import com.agencia.inmobiliaria.erp.model.Sede;
import com.agencia.inmobiliaria.erp.model.TipoDocumento;
import org.springframework.data.jpa.repository.JpaRepository;

import java.util.List;
import java.util.Optional;

public interface ClienteRepository extends JpaRepository<Cliente, Long> {

    List<Cliente> findBySede(Sede sede);

    Optional<Cliente> findByTipoDocumentoAndNumeroDocumento(TipoDocumento tipoDocumento, String numeroDocumento);
}
