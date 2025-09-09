import tkinter as tk

from tkinter import messagebox

def enviar_feedback():

    calificacion = var_calificacion.get()

    aspectos_destacados = [var_destacado1.get(), var_destacado2.get(), var_destacado3.get()]

    areas_mejora = [var_mejora1.get(), var_mejora2.get(), var_mejora3.get()]

    recomendacion = var_recomendacion.get()

    comentarios = text_comentarios.get("1.0", tk.END).strip()

    participacion_futura = var_participacion_futura.get()


    mensaje = f"Feedback enviado:\nCalificación: {calificacion}\nAspectos Destacados: {aspectos_destacados}\nÁreas de Mejora: {areas_mejora}\nRecomendación: {recomendacion}\nComentarios: {comentarios}\nParticipación Futura: {participacion_futura}"

    

    messagebox.showinfo("Feedback Enviado", mensaje)


def limpiar_formulario_feedback():

    var_calificacion.set(None)

    var_destacado1.set(0)

    var_destacado2.set(0)

    var_destacado3.set(0)

    var_mejora1.set(0)

    var_mejora2.set(0)

    var_mejora3.set(0)

    var_recomendacion.set(None)

    text_comentarios.delete("1.0", tk.END)

    var_participacion_futura.set(None)



ventana_feedback = tk.Tk()

ventana_feedback.title("Encuesta de Feedback de un Evento")




frame_calificacion = tk.Frame(ventana_feedback)

frame_calificacion.pack(pady=10)


frame_aspectos = tk.Frame(ventana_feedback)

frame_aspectos.pack(pady=10)


frame_mejora = tk.Frame(ventana_feedback)

frame_mejora.pack(pady=10)


frame_recomendacion = tk.Frame(ventana_feedback)

frame_recomendacion.pack(pady=10)


frame_comentarios_feedback = tk.Frame(ventana_feedback)

frame_comentarios_feedback.pack(pady=10)


frame_participacion_futura = tk.Frame(ventana_feedback)

frame_participacion_futura.pack(pady=10)




var_calificacion = tk.StringVar()

label_calificacion = tk.Label(frame_calificacion, text="Calificación General:")

label_calificacion.grid(row=0, column=0, padx=5, pady=5)

radio_calificacion1 = tk.Radiobutton(frame_calificacion, text="1", variable=var_calificacion, value="1")

radio_calificacion1.grid(row=0, column=1, padx=5, pady=5)

radio_calificacion2 = tk.Radiobutton(frame_calificacion, text="2", variable=var_calificacion, value="2")

radio_calificacion2.grid(row=0, column=2, padx=5, pady=5)

radio_calificacion3 = tk.Radiobutton(frame_calificacion, text="3", variable=var_calificacion, value="3")

radio_calificacion3.grid(row=0, column=3, padx=5, pady=5)

radio_calificacion4 = tk.Radiobutton(frame_calificacion, text="4", variable=var_calificacion, value="4")

radio_calificacion4.grid(row=0, column=4, padx=5, pady=5)

radio_calificacion5 = tk.Radiobutton(frame_calificacion, text="5", variable=var_calificacion, value="5")

radio_calificacion5.grid(row=0, column=5, padx=5, pady=5)




var_destacado1 = tk.IntVar()

var_destacado2 = tk.IntVar()

var_destacado3 = tk.IntVar()

label_destacados = tk.Label(frame_aspectos, text="Aspectos Destacados:")

label_destacados.grid(row=0, column=0, padx=5, pady=5)

check_destacado1 = tk.Checkbutton(frame_aspectos, text="Ponentes", variable=var_destacado1)

check_destacado1.grid(row=0, column=1, padx=5, pady=5)

check_destacado2 = tk.Checkbutton(frame_aspectos, text="Networking", variable=var_destacado2)

check_destacado2.grid(row=0, column=2, padx=5, pady=5)

check_destacado3 = tk.Checkbutton(frame_aspectos, text="Organización", variable=var_destacado3)

check_destacado3.grid(row=0, column=3, padx=5, pady=5)




var_mejora1 = tk.IntVar()

var_mejora2 = tk.IntVar()

var_mejora3 = tk.IntVar()

label_mejora = tk.Label(frame_mejora, text="Áreas de Mejora:")

label_mejora.grid(row=0, column=0, padx=5, pady=5)

check_mejora1 = tk.Checkbutton(frame_mejora, text="Logística", variable=var_mejora1)

check_mejora1.grid(row=0, column=1, padx=5, pady=5)

check_mejora2 = tk.Checkbutton(frame_mejora, text="Contenido", variable=var_mejora2)

check_mejora2.grid(row=0, column=2, padx=5, pady=5)

check_mejora3 = tk.Checkbutton(frame_mejora, text="Comunicación", variable=var_mejora3)

check_mejora3.grid(row=0, column=3, padx=5, pady=5)



var_recomendacion = tk.StringVar()

label_recomendacion = tk.Label(frame_recomendacion, text="¿Recomendaría el evento?")

label_recomendacion.grid(row=0, column=0, padx=5, pady=5)

radio_si = tk.Radiobutton(frame_recomendacion, text="Sí", variable=var_recomendacion, value="Sí")

radio_si.grid(row=0, column=1, padx=5, pady=5)

radio_no = tk.Radiobutton(frame_recomendacion, text="No", variable=var_recomendacion, value="No")

radio_no.grid(row=0, column=2, padx=5, pady=5)




label_comentarios_feedback = tk.Label(frame_comentarios_feedback, text="Comentarios Adicionales:")

label_comentarios_feedback.grid(row=0, column=0, padx=5, pady=5)

text_comentarios = tk.Text(frame_comentarios_feedback, height=4, width=30)

text_comentarios.grid(row=0, column=1, padx=5, pady=5)



var_participacion_futura = tk.StringVar()

label_participacion_futura = tk.Label(frame_participacion_futura, text="¿Participaría de nuevo en futuros eventos?")

label_participacion_futura.grid(row=0, column=0, padx=5, pady=5)

radio_futura_si = tk.Radiobutton(frame_participacion_futura, text="Sí", variable=var_participacion_futura, value="Sí")

radio_futura_si.grid(row=0, column=1, padx=5, pady=5)

radio_futura_no = tk.Radiobutton(frame_participacion_futura, text="No", variable=var_participacion_futura, value="No")

radio_futura_no.grid(row=0, column=2, padx=5, pady=5)




btn_enviar_feedback = tk.Button(ventana_feedback, text="Enviar Feedback", command=enviar_feedback)

btn_enviar_feedback.pack(pady=10)


btn_limpiar_feedback = tk.Button(ventana_feedback, text="Limpiar Formulario", command=limpiar_formulario_feedback)

btn_limpiar_feedback.pack(pady=10)




ventana_feedback.mainloop()