#include <iostream>
#include <fstream>
#include <string>
#include <limits>
#include <thread>
#include <chrono>

using namespace std;

void enviarComando(const string& comando) {
    // Esperar brevemente si Python aun no ha leido el comando anterior
    for (int i = 0; i < 20; ++i) {
        ifstream verificar("comando.txt");
        if (!verificar.good()) {
            break;
        }
        verificar.close();
        this_thread::sleep_for(chrono::milliseconds(100));
    }

    ofstream archivo("comando.txt");
    if (archivo.is_open()) {
        archivo << comando;
        archivo.close();
    } else {
        cout << "[ERROR] No se pudo escribir comando.txt\n";
    }
}

int leerNumeroValido(const string& mensaje) {
    int valor;
    while (true) {
        cout << mensaje;
        if (cin >> valor) {
            return valor;
        }
        cout << "Entrada invalida. Por favor ingresa un numero entero.\n";
        cin.clear();
        cin.ignore(numeric_limits<streamsize>::max(), '\n');
    }
}

int main() {
    cout << "==========================================\n";
    cout << "   JUEGO DE MEMORIA - CONTROLES (C++)     \n";
    cout << "==========================================\n\n";

    string nombre;
    cout << "Ingresa tu nombre de jugador: ";
    getline(cin, nombre);
    if (nombre.empty()) {
        nombre = "Jugador";
    }

    enviarComando("NOMBRE:" + nombre);
    cout << "\nHola, " << nombre << "! Mira la ventana grafica de Java.\n";

    while (true) {
        cout << "\n------------------------------------------\n";
        cout << "Elige dos cartas del 1 al 16 para voltear\n";
        cout << "(Escribe 0 para reiniciar o -1 para salir)\n";

        int c1 = leerNumeroValido("Primera carta (1-16): ");

        if (c1 == -1) {
            enviarComando("SALIR");
            cout << "Saliendo del juego. Hasta luego!\n";
            break;
        }
        if (c1 == 0) {
            enviarComando("REINICIAR");
            cout << "Tablero reiniciado.\n";
            continue;
        }
        if (c1 < 1 || c1 > 16) {
            cout << "Numero fuera de rango. Debe ser entre 1 y 16.\n";
            continue;
        }

        int c2 = leerNumeroValido("Segunda carta (1-16): ");
        if (c2 < 1 || c2 > 16 || c1 == c2) {
            cout << "Jugada invalida. Deben ser dos cartas diferentes entre 1 y 16.\n";
            continue;
        }

        enviarComando("JUGAR:" + to_string(c1) + "," + to_string(c2));
        cout << "Jugada enviada (" << c1 << " y " << c2 << "). Observa el tablero en Java...\n";
    }

    return 0;
}