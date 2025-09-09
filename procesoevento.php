<?php
require_once 'eventos.php';

if ($_SERVER['REQUEST_METHOD'] == 'POST') {
    $descripcion = $_POST['descripcion'];
    $tipo = $_POST['tipo'];
    $lugar = $_POST['lugar'];
    $fecha = $_POST['fecha'];
    $hora = $_POST['hora'];

    $evento = new Evento($descripcion, $tipo, $lugar, $fecha, $hora);
}
?>

<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <title>Evento Registrado</title>
</head>
<body>
    <h2>Evento Registrado Exitosamente</h2>
    <p><?php echo isset($evento) ? $evento->mostrarEvento() : "No se pudo registrar el evento."; ?></p>
    <a href="registro.html">Registrar otro evento</a>
</body>
</html>
