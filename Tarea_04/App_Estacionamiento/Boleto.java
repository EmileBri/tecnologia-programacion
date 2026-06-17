import java.util.Date;

public class Boleto {

    private int folio;
    private Date horaEntrada;
    private Date horaSalida;
    private Vehiculo vehiculo;
    private boolean cobrado;

    public Boleto(int folio, Vehiculo vehiculo) {
        this.folio = folio;
        this.vehiculo = vehiculo;
        this.horaEntrada = new Date();
        this.horaSalida = null;
        this.cobrado = false;
    }

    public void registrarSalida() {
        if (horaSalida == null) {
            horaSalida = new Date();
        }
    }

    public void marcarComoCobrado() {
        cobrado = true;
    }

    public long getMinutosEstacionados() {
        if (horaSalida == null) return 0;
        long ms = horaSalida.getTime() - horaEntrada.getTime();
        return ms / (1000 * 60);
    }

    // Getters
    public int getFolio() {
        return folio;
    }

    public Date getHoraEntrada() {
        return horaEntrada;
    }

    public Date getHoraSalida() {
        return horaSalida;
    }

    public Vehiculo getVehiculo() {
        return vehiculo;
    }

    public boolean isCobrado() {
        return cobrado;
    }

    @Override
    public String toString() {
        return "Boleto{folio=" + folio +
                ", entrada=" + horaEntrada +
                ", salida=" + (horaSalida != null ? horaSalida : "pendiente") +
                ", cobrado=" + cobrado + "}";
    }
}