<?php
function procesarDonacion($nombre, $correo, $monto) {
    if (!empty($nombre) && filter_var($correo, FILTER_VALIDATE_EMAIL) && is_numeric($monto)) {
        // Simulación
        return "Gracias, $nombre. Tu donación de $$monto ha sido registrada exitosamente.";
    } else {
        return "Error: Verifica los datos ingresados.";
    }
}

if ($_SERVER['REQUEST_METHOD'] == 'POST') {
    $mensaje = procesarDonacion($_POST['nombre'], $_POST['correo'], $_POST['monto']);
}
?>
