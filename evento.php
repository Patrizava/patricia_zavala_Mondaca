<?php
class Evento {
    public $descripcion;
    public $tipo;
    public $lugar;
    public $fecha;
    public $hora;

    public function __construct($descripcion, $tipo, $lugar, $fecha, $hora) {
        $this->descripcion = $descripcion;
        $this->tipo = $tipo;
        $this->lugar = $lugar;
        $this->fecha = $fecha;
        $this->hora = $hora;
    }

    public function mostrarEvento() {
        return "{$this->descripcion} - {$this->tipo} - {$this->lugar} - {$this->fecha} a las {$this->hora}<br>";
    }

    public static function filtrarEventos($eventos, $criterio) {
        $resultado = [];
        foreach ($eventos as $evento) {
            if (stripos($evento->tipo, $criterio) !== false || stripos($evento->lugar, $criterio) !== false) {
                $resultado[] = $evento;
            }
        }
        return $resultado;
    }
}
?>
