import java.util.LinkedList;
import java.util.List;

public class Estacionamiento {

    private int capacidad = 50;
    private List<Vehiculo> listaAutos = new LinkedList<>();
    private List<Boleto> listaBoletos = new LinkedList<>();
    private int folio = 1;

    public Estacionamiento() {
        System.out.println("Estacionamiento creado con capacidad: " + capacidad);
    }

    public void registrarEntrada(Vehiculo vehiculo) {
        if (listaAutos.size() >= capacidad) {
            System.out.println("Estacionamiento lleno.");
            return;
        }
        listaAutos.add(vehiculo);
        Boleto boleto = new Boleto(folio++, vehiculo);
        listaBoletos.add(boleto);
        System.out.println("Entrada registrada: " + boleto);
        System.out.println("Vehículo: " + vehiculo);
    }

    public Boleto registrarSalida(int folio) {
        for (Boleto b : listaBoletos) {
            if (b.getFolio() == folio && b.getHoraSalida() == null) {
                b.registrarSalida();
                System.out.println("Salida registrada (folio " + folio + "). Diríjase a cobrar.");
                return b;
            }
        }
        System.out.println("Boleto no encontrado o ya cobrado.");
        return null;
    }

    public Boleto obtenerBoleto(int folio) {
        for (Boleto b : listaBoletos) {
            if (b.getFolio() == folio) return b;
        }
        return null;
    }

    public void mostrarAutosEstacionados() {
        System.out.println("\n- AUTOS ESTACIONADOS -");
        boolean hay = false;
        for (Boleto b : listaBoletos) {
            if (b.getHoraSalida() == null) {
                System.out.println("Folio " + b.getFolio() + " | " + b.getVehiculo());
                hay = true;
            }
        }
        if (!hay) System.out.println("No hay vehículos estacionados.");
    }


    public void mostrarBoletosPendientes() {
        System.out.println("\n- BOLETOS PENDIENTES DE COBRO -");
        boolean hay = false;
        for (Boleto b : listaBoletos) {
            if (b.getHoraSalida() != null && !b.isCobrado()) {
                long min = b.getMinutosEstacionados();
                System.out.println("Folio " + b.getFolio() + " | " + b.getVehiculo() +
                        " | Tiempo: " + min + " min");
                hay = true;
            }
        }
        if (!hay) System.out.println("No hay boletos pendientes.");
    }

    public void eliminarBoletoYCoche(int folio) {
        Boleto aEliminar = null;
        for (Boleto b : listaBoletos) {
            if (b.getFolio() == folio) {
                aEliminar = b;
                break;
            }
        }
        if (aEliminar != null) {
            listaBoletos.remove(aEliminar);
            listaAutos.remove(aEliminar.getVehiculo());
            System.out.println("Boleto " + folio + " y vehículo eliminados.");
        }
    }
}