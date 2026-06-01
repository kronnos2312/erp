package com.agencia.inmobiliaria.erp.config;

import com.agencia.inmobiliaria.erp.controller.CiudadController;
import com.agencia.inmobiliaria.erp.controller.SedeController;
import io.swagger.v3.oas.models.OpenAPI;
import io.swagger.v3.oas.models.info.Contact;
import io.swagger.v3.oas.models.info.Info;
import io.swagger.v3.oas.models.parameters.HeaderParameter;
import org.springdoc.core.customizers.OperationCustomizer;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;

@Configuration
public class OpenApiConfig {

    @Bean
    public OpenAPI openAPI() {
        return new OpenAPI()
                .info(new Info()
                        .title("ERP Agencia Inmobiliaria API")
                        .description("""
                                API REST para la gestión de la agencia inmobiliaria.

                                **Headers requeridos en toda petición:**
                                - `X-Ciudad`: Ciudad donde opera la oficina (ej: Bogotá, Medellín)
                                - `X-Sede`: Sede o sucursal dentro de la ciudad (ej: Norte, Centro)
                                """)
                        .version("1.0.0")
                        .contact(new Contact()
                                .name("Agencia Inmobiliaria")
                                .email("dev@agencia.com")));
    }

    @Bean
    public OperationCustomizer tenantHeaderCustomizer() {
        return (operation, handlerMethod) -> {
            Class<?> controllerClass = handlerMethod.getBeanType();
            if (controllerClass == CiudadController.class || controllerClass == SedeController.class) {
                return operation;
            }
            operation.addParametersItem(new HeaderParameter()
                    .name("X-Ciudad")
                    .description("Ciudad de la oficina que realiza la petición")
                    .required(true)
                    .example("Bogotá"));
            operation.addParametersItem(new HeaderParameter()
                    .name("X-Sede")
                    .description("Sede o sucursal dentro de la ciudad")
                    .required(true)
                    .example("Norte"));
            return operation;
        };
    }
}
