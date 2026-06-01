package com.agencia.inmobiliaria.erp.context;

public final class TenantContext {

    private static final ThreadLocal<String> ciudad = new ThreadLocal<>();
    private static final ThreadLocal<String> sede = new ThreadLocal<>();

    private TenantContext() {}

    public static String getCiudad() { return ciudad.get(); }
    public static void setCiudad(String value) { ciudad.set(value); }

    public static String getSede() { return sede.get(); }
    public static void setSede(String value) { sede.set(value); }

    public static void clear() {
        ciudad.remove();
        sede.remove();
    }
}
