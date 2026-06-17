public class Vehiculo {

    private String placa, modelo, marca;
    private int lugarAsignado;

    public Vehiculo(String placa, String modelo, String marca) {
        this.placa = placa;
        this.modelo = modelo;
        this.marca = marca;
        System.out.println("Vehículo creado: " + this);
    }

    // Getters
    public String getPlaca() {
        return placa;
    }

    public String getModelo() {
        return modelo;
    }

    public String getMarca() {
        return marca;
    }

    public int getLugarAsignado() {
        return lugarAsignado;
    }

    // Setters
    public void setPlaca(String placa) {
        this.placa = placa;
    }

    public void setMarca(String marca) {
        this.marca = marca;
    }

    public void setModelo(String modelo) {
        this.modelo = modelo;
    }

    public void setLugarAsignado(int lugarAsignado) {
        this.lugarAsignado = lugarAsignado;
    }

    @Override
    public String toString() {
        return "Vehiculo{placa='" + placa + "', marca='" + marca + "', modelo='" + modelo + "'}";
    }
}