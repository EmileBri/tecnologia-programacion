public class MaquinaCobro {

    private double tarifaPorMediaHora = 17.0;
    private double tarifaMinima = 10.0;

    public double calcularMonto(Boleto boleto) {
        long minutos = boleto.getMinutosEstacionados();

        if (minutos < 15) return tarifaMinima;
        if (minutos < 30) return tarifaPorMediaHora;

        int bloques = (int) Math.ceil(minutos / 30.0);
        return bloques * tarifaPorMediaHora;
    }

    public void procesarPago(double monto) {
        System.out.printf("Procesando pago de: $%.2f%n", monto);
        System.out.println("Pago exitoso! Gracias :)");
    }
}