import java.util.Scanner;

public class AppEstacionamiento {
    private Estacionamiento estacionamiento;
    private Scanner scanner;
    private double ingresosDelDia;
    private MaquinaCobro maquinaCobro;

    public static void main(String[] args) {
        new AppEstacionamiento().iniciar();
    }

    public void iniciar() {
        estacionamiento = new Estacionamiento();
        scanner = new Scanner(System.in);
        ingresosDelDia = 0.0;
        maquinaCobro = new MaquinaCobro();
        mostrarMenu();
    }

    private void mostrarMenu() {
        int opcion;
        do {
            System.out.println("\n| ESTACIONAMIENTO |");
            System.out.println("1. Entrada de vehículo");
            System.out.println("2. Salida de vehículo");
            System.out.println("3. Cobrar boleto");
            System.out.println("4. Ver autos estacionados");
            System.out.println("5. Ver boletos por cobrar");
            System.out.println("6. Ver ingresos del día");
            System.out.println("0. Salir");
            System.out.print("Opción: ");
            opcion = scanner.nextInt();
            scanner.nextLine();

            switch (opcion) {
                case 1 -> registrarEntrada();
                case 2 -> registrarSalida();
                case 3 -> cobrarBoleto();
                case 4 -> estacionamiento.mostrarAutosEstacionados();
                case 5 -> estacionamiento.mostrarBoletosPendientes();
                case 6 -> System.out.printf("Ingresos del día: $%.2f%n", ingresosDelDia);
                case 0 -> System.out.println("Saliendo...");
                default -> System.out.println("Opción inválida.");
            }
        } while (opcion != 0);
        scanner.close();
    }

    private void registrarEntrada() {
        System.out.println("\n- ENTRADA -");
        System.out.print("Placa: ");
        String placa = scanner.nextLine();
        System.out.print("Marca: ");
        String marca = scanner.nextLine();
        System.out.print("Modelo: ");
        String modelo = scanner.nextLine();
        Vehiculo v = new Vehiculo(placa, modelo, marca);
        estacionamiento.registrarEntrada(v);
    }

    private void registrarSalida() {
        System.out.println("\n- SALIDA -");
                System.out.print("Folio: "); int folio = scanner.nextInt();
        scanner.nextLine();
        estacionamiento.registrarSalida(folio);
    }

    private void cobrarBoleto() {
        System.out.println("\n- COBRAR -");
        System.out.print("Folio: ");
        int folio = scanner.nextInt();
        scanner.nextLine();

        Boleto boleto = estacionamiento.obtenerBoleto(folio);
        if (boleto == null) {
            System.out.println("Boleto no existe.");
            return;
        }
        if (boleto.getHoraSalida() == null) {
            System.out.println("Primero registre la salida.");
            return;
        }
        if (boleto.isCobrado()) {
            System.out.println("Ya fue cobrado.");
            return;
        }

        double monto = maquinaCobro.calcularMonto(boleto);
        maquinaCobro.procesarPago(monto);
        boleto.marcarComoCobrado();
        ingresosDelDia += monto;
        estacionamiento.eliminarBoletoYCoche(folio);

        System.out.printf("Cobrado: $%.2f%n", monto);
    }
}