import javax.swing.*;
import java.awt.*;
import java.nio.charset.StandardCharsets;
import java.nio.file.*;
import java.util.List;

public class InterfazMemoria extends JFrame {
    private final JLabel lblJugador = new JLabel("Jugador: -");
    private final JLabel lblIntentos = new JLabel("Intentos: 0");
    private final JLabel lblParejas = new JLabel("Parejas: 0 / 8");
    private final JLabel lblMensaje = new JLabel("Iniciando interfaz...", SwingConstants.CENTER);
    private final JButton[] botones = new JButton[16];

    public InterfazMemoria() {
        setTitle("Juego de Memoria - Interfaz Grafica (Java)");
        setSize(540, 620);
        setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);
        setLocationRelativeTo(null);
        setLayout(new BorderLayout(10, 10));

        // Panel superior de estadisticas
        JPanel panelSuperior = new JPanel(new GridLayout(1, 3, 10, 10));
        panelSuperior.setBorder(BorderFactory.createEmptyBorder(12, 15, 5, 15));
        Font fuenteInfo = new Font("SansSerif", Font.BOLD, 15);
        lblJugador.setFont(fuenteInfo);
        lblIntentos.setFont(fuenteInfo);
        lblParejas.setFont(fuenteInfo);
        panelSuperior.add(lblJugador);
        panelSuperior.add(lblIntentos);
        panelSuperior.add(lblParejas);
        add(panelSuperior, BorderLayout.NORTH);

        // Panel central con la cuadricula 4x4 de cartas
        JPanel panelTablero = new JPanel(new GridLayout(4, 4, 10, 10));
        panelTablero.setBorder(BorderFactory.createEmptyBorder(10, 15, 10, 15));
        Font fuenteCarta = new Font("SansSerif", Font.BOLD, 26);

        for (int i = 0; i < 16; i++) {
            JButton btn = new JButton((i + 1) + " [?]");
            btn.setFont(fuenteCarta);
            btn.setFocusPainted(false);
            btn.setBackground(new Color(45, 62, 80));
            btn.setForeground(Color.WHITE);
            botones[i] = btn;
            panelTablero.add(btn);
        }
        add(panelTablero, BorderLayout.CENTER);

        // Panel inferior de mensajes
        lblMensaje.setFont(new Font("SansSerif", Font.BOLD, 14));
        lblMensaje.setBorder(BorderFactory.createEmptyBorder(5, 15, 15, 15));
        add(lblMensaje, BorderLayout.SOUTH);

        // Temporizador que lee estado.txt cada 250 ms
        Timer timer = new Timer(250, e -> actualizarDesdeArchivo());
        timer.start();
    }

    private void actualizarDesdeArchivo() {
        Path ruta = Paths.get("estado.txt");
        if (!Files.exists(ruta)) {
            return;
        }

        try {
            List<String> lineas = Files.readAllLines(ruta, StandardCharsets.UTF_8);
            if (lineas.size() < 6) {
                return;
            }

            String[] tablero = null;
            String[] estados = null;

            for (String linea : lineas) {
                if (linea.startsWith("JUGADOR:")) {
                    lblJugador.setText("Jugador: " + linea.substring(8));
                } else if (linea.startsWith("INTENTOS:")) {
                    lblIntentos.setText("Intentos: " + linea.substring(9));
                } else if (linea.startsWith("PAREJAS:")) {
                    lblParejas.setText("Parejas: " + linea.substring(8) + " / 8");
                } else if (linea.startsWith("MENSAJE:")) {
                    lblMensaje.setText(linea.substring(8));
                } else if (linea.startsWith("TABLERO:")) {
                    tablero = linea.substring(8).split(",");
                } else if (linea.startsWith("ESTADOS:")) {
                    estados = linea.substring(8).split(",");
                }
            }

            if (tablero != null && estados != null && tablero.length == 16 && estados.length == 16) {
                for (int i = 0; i < 16; i++) {
                    String est = estados[i].trim();
                    String sim = tablero[i].trim();

                    if ("EMPAREJADA".equals(est)) {
                        botones[i].setText(sim);
                        botones[i].setBackground(new Color(39, 174, 96)); // Verde
                        botones[i].setForeground(Color.WHITE);
                    } else if ("VISIBLE".equals(est)) {
                        botones[i].setText(sim);
                        botones[i].setBackground(new Color(241, 196, 15)); // Amarillo
                        botones[i].setForeground(Color.BLACK);
                    } else {
                        botones[i].setText((i + 1) + " [?]");
                        botones[i].setBackground(new Color(45, 62, 80)); // Azul oscuro
                        botones[i].setForeground(Color.WHITE);
                    }
                }
            }
        } catch (Exception ignored) {
            // Reintenta en el siguiente ciclo si el archivo esta ocupado
        }
    }

    public static void main(String[] args) {
        SwingUtilities.invokeLater(() -> {
            new InterfazMemoria().setVisible(true);
        });
    }
}