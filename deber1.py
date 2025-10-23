print("Deber")

print("3. Una persona viaja en automóvil de una ciudad a otra con velocidades constantes diferentes entre las dos ciudades. Esta persona viaja por 30.0 min a 80.0 km/h, 12.0 min a 100 km/h y 45.0 min a 40.0 km/h y gasta 15.0 min en almorzar y cargar gasolina. a) Calcule la rapidez promedio para el viaje. b. Calcule la distancia entre las ciudades inicial y final a lo largo de la ruta")
tramo1_velocidad = 80.0
tramo1_tiempo = 30.0 / 60

tramo2_velocidad = 100.0
tramo2_tiempo = 12.0 / 60

tramo3_velocidad = 40.0
tramo3_tiempo = 45.0 / 60


distancia_tramo1 = tramo1_velocidad * tramo1_tiempo
distancia_tramo2 = tramo2_velocidad * tramo2_tiempo
distancia_tramo3 = tramo3_velocidad * tramo3_tiempo


distancia_total = distancia_tramo1 + distancia_tramo2 + distancia_tramo3


tiempo_total = tramo1_tiempo + tramo2_tiempo + tramo3_tiempo


rapidez_promedio = distancia_total / tiempo_total


print("Distancia tramo 1:", distancia_tramo1, "km")
print("Distancia tramo 2:", distancia_tramo2, "km")
print("Distancia tramo 3:", distancia_tramo3, "km")
print("Distancia total recorrida:", distancia_total, "km")
print("Tiempo total de viaje:", tiempo_total * 60, "min")
print("Rapidez promedio:", rapidez_promedio, "km/h")
print("Distancia entre ciudades:", distancia_total, "km")
print()
print("6.Una gráfica de posición en términos del tiempo para cierto movimiento particular a lo largo del eje x se muestra en la figura P2.6. Determine la velocidad promedio en los intervalos de tiempo desde a) 0 hasta 2.00 s, b) 0 hasta 4.00 s, c) 2.00 hasta 4.00 s, d) 4.00 hasta 7.00 s y e) 0 hasta 8.00 s")

def calcular_promedio_velocidad(distancia, tiempo_inicial, tiempo_final):
    velocidad_promedio = distancia / (tiempo_final - tiempo_inicial)
    return velocidad_promedio

print ("0 hasta 2s")
distancia_0_2 = 10
tiempo_inicial_0_2 = 0
tiempo_final_0_2 = 2
v_prom_0_2 = calcular_promedio_velocidad(distancia_0_2, tiempo_inicial_0_2, tiempo_final_0_2)
print("Velocidad promedio:", v_prom_0_2, "m/s")

print("0 hasta 4s")
distancia_0_4 = 10
tiempo_inicial_0_4 = 0
tiempo_final_0_4 = 4
v_prom_0_4 = calcular_promedio_velocidad(distancia_0_4, tiempo_inicial_0_4, tiempo_final_0_4)
print("Velocidad promedio:", v_prom_0_4, "m/s")

print("2 hasta 4s")
distancia_2_4 = -10
tiempo_inicial_2_4 = 2
tiempo_final_2_4 = 4
v_prom_2_4 = calcular_promedio_velocidad(distancia_2_4, tiempo_inicial_2_4, tiempo_final_2_4)
print("Velocidad promedio:", v_prom_2_4, "m/s")

print("4 hasta 7s")
distancia_4_7 = -10
tiempo_inicial_4_7 = 4
tiempo_final_4_7 = 7
v_prom_4_7 = calcular_promedio_velocidad(distancia_4_7, tiempo_inicial_4_7, tiempo_final_4_7)
print("Velocidad promedio:", v_prom_4_7, "m/s")

print("0 hasta 8s")
distancia_0_8 = 0
tiempo_inicial_0_8 = 0
tiempo_final_0_8 = 8
v_prom_0_8 = calcular_promedio_velocidad(distancia_0_8, tiempo_inicial_0_8, tiempo_final_0_8)
print("Velocidad promedio:", v_prom_0_8, "m/s")
print()

print("9.Un avión de reacción tiene una velocidad de despegue de la vto 5 75 m/s y puede moverse a lo largo de la pista con una aceleración media de 1.3 m/s2. Si la longitud de la pista es de 2.5 km, ¿el avión puede utilizar esta pista en forma segura? Argumente su respuesta.")
def tiempo_para_alcanzar_velocidad_despegue(velocidad_despegue):
    tiempo = velocidad_despegue / 1.3
    return tiempo

def distancia_recorrida(tiempo):
    distancia = 0.5 * 1.3 * tiempo ** 2
    return distancia

def verificar_seguridad_pista(distancia):
    return distancia < 2500

def main():
    velocidad_despegue = 75  # Velocidad de despegue en m/s
    tiempo = tiempo_para_alcanzar_velocidad_despegue(velocidad_despegue)
    print("Tiempo para alcanzar la velocidad de despegue:", tiempo, "s")

    distancia = distancia_recorrida(tiempo)
    print("Distancia recorrida:", distancia, "m")

    seguro = verificar_seguridad_pista(distancia)
    if seguro:
        print("Es seguro para el avión utilizar la pista para despegar.")
    else:
        print("No es seguro para el avión utilizar la pista para despegar.")

if __name__ == "__main__":
    main()
print()

print("12.Un atleta nada la longitud L de una alberca en un tiempo t1 y hace el viaje de regreso hasta la posición de inicio en un tiempo t2. Si está nadando inicialmente en la dirección x positiva, establezca simbólicamente las velocidades promedio en a) la primera mitad, b) en la segunda mitad, c) viaje completo. d) ¿Cuál es su velocidad promedio para el viaje completo?")
print("Velocidad promedio de la primera mitad (V1): V1 = (L / 2) / t1 ")
print("Velocidad promedio de la segunda mitad (V2): V2 = (L / 2) / t2 ")
print("Velocidad total: (Vtotal): Vtotal = 2 * L / (t1 + t2) ")
print()

print("15.Para calificar a las finales en una carrera, un auto de carreras debe lograr una velocidad promedio de 250 km/h sobre una pista con una longitud total de 1 600 m. Si un auto particular cubre la primera mitad de la pista con una velocidad promedio de 230 km/h, ¿qué velocidad promedio mínima debe tener en la segunda mitad del evento con la finalidad de calificar?")
Vp = 250
x = 1600
V1 = 230
x1 = x2 = 800

x_km = x / 1000
x1_km = x1 / 1000
x2_km = x2 / 1000

Vp_ms = Vp * (1000 / 3600)
V1_ms = V1 * (1000 / 3600)

t = x_km / Vp_ms
t1 = x1_km / V1_ms

V2_min = x2_km / (t - t1)

print("La velocidad promedio mínima en el segundo tramo para clasificar es:", round(V2_min, 2), "km/h")
print()

print("18.Un automóvil de carreras se mueve de forma tal que suposición se ajusta a la relación x 5 (5.0 m/s)t 1 (0.75 m/s3)t3 donde x se mide en metros y t en segundos. a) Trace una gráfica de la posición del automóvil en términos del tiempo. b) Calcule la velocidad instantánea del automóvil en t 5 4.0 s, utilizando intervalos de tiempo de 0.40 s, 0.20 s y 0.10 s. c) Compare la velocidad promedio durante los primeros 4.0 s con los resultados del inciso b).")
print("Velocidad instantánea en t = 4.0 s: v(4) = 5 + 2.25 (4)^2 = 45 m/s")

print("Intervalo de 0.40 s: v ≈ (x(4.4) - x(4)) / (0.4) = (70.25 - 62) / 0.4 ≈ 20.63 m/s")

print("Intervalo de 0.20 s: v ≈ (x(4.2) - x(4)) / (0.2) = (66.5 - 62) / 0.2 ≈ 22.5 m/s")

print("Intervalo de 0.10 s: v ≈ (x(4.1) - x(4)) / (0.1) = (64.25 - 62) / 0.1 ≈ 22.5 m/s")

print("Comparación con la velocidad promedio: Velocidad promedio = (x(4) - x(0)) / 4 = (62 - 0) / 4 = 15.5 m/s")
print()

print("21.Un balón de 50.0 g que viaja a 25.0 m/s rebota en una pared de ladrillos a 22.0 m/s. Una cámara de alta velocidad graba este evento. Si el balón está en contacto con la pared 3.50 ms, ¿cuál es la magnitud de la aceleración media de la pelota durante este intervalo de tiempo?")

Vf = 22
Vi = -25
t = 3.5e-3

a = (Vf - Vi) / t
print("a = (Vf - Vi) / t")
print("a =", round(a, 2), "m/s²")
print("La aceleración de la superbola es de aproximadamente", round(a, 2), "m/s².")
print()

print("24.La gráfica velocidad en términos del tiempo para un objeto móvil a lo largo de una trayectoria recta se muestra en la figura P2.24. i) Determine la aceleración promedio de un objeto durante los intervalos de tiempo de a) 0 a 5.0 s, b) 5.0 a 15 s y c) 0 a 20 s. ii) Determine la aceleración instantánea en a) 2.0 s, b) 10 s y c) 18 s")
def calcular_aceleracion_promedio(Vf, Vi, tf, ti):
    return (Vf - Vi) / (tf - ti)

def calcular_aceleracion_instantanea(dv, dt):
    return dv / dt


    Vi1 = -8
    Vf1 = -8
    ti1 = 0
    tf1 = 5

    ap1 = calcular_aceleracion_promedio(Vf1, Vi1, tf1, ti1)
    print("Aceleración promedio en el intervalo 0s a 5s:", ap1, "m/s²")

    Vi2 = -8
    Vf2 = 8
    ti2 = 5
    tf2 = 15

    ap2 = calcular_aceleracion_promedio(Vf2, Vi2, tf2, ti2)
    print("Aceleración promedio en el intervalo 5s a 15s:", ap2, "m/s²")

    Vi3 = -8
    Vf3 = 8
    ti3 = 0
    tf3 = 20

    ap3 = calcular_aceleracion_promedio(Vf3, Vi3, tf3, ti3)
    print("Aceleración promedio en el intervalo 0s a 20s:", ap3, "m/s²")

    dv1 = 0
    dt1 = 2

    ai1 = calcular_aceleracion_instantanea(dv1, dt1)
    print("Aceleración instantánea en 2s:", ai1, "m/s²")

    dv2 = 0
    dt2 = 10

    ai2 = calcular_aceleracion_instantanea(dv2, dt2)
    print("Aceleración instantánea en 10s:", ai2, "m/s²")

    dv3 = 0
    dt3 = 18

    ai3 = calcular_aceleracion_instantanea(dv3, dt3)
    print("Aceleración instantánea en 18s:", ai3, "m/s²")

if __name__ == "__main__":
    main()
    print()

print("27.Un objeto en movimiento con aceleración uniforme tiene una velocidad de 12.0 cm/s en el sentido positivo de las x cuando su coordenada x es de 3.00 cm. Si su coordenada x 2.00 s más tarde es 25.00 cm, ¿cuál es su aceleración? ")

print("coordenada total = 25.00")
print("coordenada inicial = 3.00")
print("velocidad inicial = 12.0")
print("tiempo = 2")

print("a = (coordenada total - coordenada inicial - velocidad inicial * t) / (0.5 * t ** 2)")

print("La aceleración del objeto es:1.50cm²")
print()

print("30.Una lancha de carreras incrementa su velocidad de manera uniforme desde vi 5 20.0 m/s hasta vf 5 30.0 m/s en una distancia de 2.00 3 102 m. a) Dibuje un sistema coordenado para esta situación y etiquete las cantidades relevantes, incluyendo vectores. b) Para la información que se proporciona, ¿qué ecuación simple es más adecuada para determinar la aceleración? c) Resuelva la ecuación elegida en el inciso b) de manera simbólica para la aceleración del bote en términos de vf , vi y )x. d) Sustituya los valores conocidos, para obtener la aceleración. e) Determine el tiempo que tarda el bote al viajar la distancia conocida")
import math
Vi = 20
Vf = 30
d = 200

a = (Vf**2 - Vi**2) / (2 * d)
print("a =", a, "m/s^2")

t = math.sqrt(d / (0.5 * a))
print("t =", t, "s")
print()

print("33.En una carrera de prueba, cierto automóvil acelera de manera uniforme desde cero hasta 24.0 m/s en 2.95 s. a) ¿Cuál es la magnitud de la aceleración del automóvil? b) ¿Cuánto tiempo le toma al automóvil cambiar su velocidad desde 10.0 hasta 20.0 m/s? c) ¿Duplicar el tiempo siempre duplicará el cambio en la velocidad? ¿Por qué?")
Vf = 24
t = 2.95

a = Vf / t
print("La aceleración es:", round(a, 2), "m/s²")

Vi = 10
a = 8.24

t = (Vf - Vi) / a
print("El tiempo es:", round(t, 2), "s")
print()

print("36.Un registro de viaje a lo largo de una trayectoria rectilínea es como sigue: 1. Se inicia desde el reposo con una aceleración constante de 2.77 m/s2 por 15.0 s. 2. Se mantiene la velocidad constante por los próximos 2.05 min. 3. Se aplica una aceleración negativa constante de 29.47 m/s2 por 4.39 s. a) ¿Cuál es el desplazamiento total para el viaje?b) ¿Cuáles fueron las magnitudes de la velocidad promedio en los tramos 1, 2 y 3 del viaje, así como para el viaje completo?")
distancias = [623.25, 5110.65, 91.2]
d_total = sum(distancias)
print("La distancia total (d) es:", d_total, "m")

Vp1 = (41.55 - 0) / 2
Vp2 = 41.55
Vp3 = 20.77
VpT = (Vp1 + Vp2 + Vp3) / 3

print("\nVelocidad promedio (VpT) es:", VpT, "m/s")
print()

print("39.Un automóvil inicia desde el reposo y viaja por 5.0 s con una aceleración uniforme de 11.5 m/s2. Entonces el conductor aplica los frenos, ocasionando una aceleración uniforme de 22.0 m/s2. Si los frenos son aplicados por 3.0 s, a) ¿qué tan rápido va el automóvil al final del periodo de frenado? b) ¿Qué tan lejos llega el automóvil?")
import math

def distancia_recorrida(vo, t, a):
    d = vo * t - (a * t**2) / 2
    return d

def velocidad_final(vo, a, d):
    vf = math.sqrt(vo**2 - 2 * a * d)
    return vf

def main():
    vo = 57.5
    a = 22.0
    t = 3

    d = distancia_recorrida(vo, t, a)
    print("La distancia recorrida es:", d, "metros")

    vf = velocidad_final(vo, a, d)
    print("La velocidad final es:", vf, "m/s")

if __name__ == "__main__":
    main()
print()

print("42.Cierto tranvía en San Francisco puede detenerse en 10 s cuando viaja a velocidad máxima. En una ocasión, el conductor ve un perro a la distancia d frente al tranvía lo que obliga a frenar de manera súbita. El tranvía alcanza al perro 8.0 s después y el perro salta justo a tiempo fuera de la vía. Si el tranvía viaja 4.0 m más allá de la posición del perro antes de detenerse, ¿a qué distancia estaba del tranvía del perro?")

def distancia_despues_perro():
    v1 = 4
    a = v1 ** 2 / 8

    t = 2
    d_tiempo = v1 * t - 0.5 * a * t ** 2

    d_sin_tiempo = (0 - v1 ** 2) / (-2 * a)

    return d_tiempo, d_sin_tiempo


def distancia_antes_perro():
    v1 = 4
    vo_options = [20, 12]
    a = v1 ** 2 / 8

    distances = []
    for vo in vo_options:
        t = 8
        x_tiempo = vo * t - 0.5 * a * t ** 2

        x_sin_tiempo = (v1 ** 2 - vo ** 2) / (-2 * a)

        distances.append(x_tiempo if x_tiempo >= 0 else x_sin_tiempo)

    return max(distances)

def main():
    distancia_despues, distancia_antes = distancia_despues_perro(), distancia_antes_perro()
    print("Distancia después del perro:", distancia_despues[0], "m (usando tiempo)")
    print("Distancia después del perro:", distancia_despues[1], "m (sin usar tiempo)")
    print("Distancia antes del perro:", distancia_antes, "m")

if __name__ == "__main__":
    main()

print()
print("45.Se lanza una pelota verticalmente hacia arriba con una velocidad de 25.0 m/s. a) ¿A qué altura se eleva? b) ¿Cuánto tarda en lograr su punto más alto? c) ¿Cuánto tarda la pelota en tocar la superficie de la tierra después de que logra su punto más alto? d) ¿Cuál es su velocidad cuando regresa al nivel de donde inició?")
import math

def calcular_altura_velocidad(v):
    g = 9.81
    h = (v ** 2) / (2 * g)
    t = math.sqrt(2 * h / g)
    V = g * t
    return h, t, V

def main():
    velocidad = 25
    altura, tiempo, velocidad_final = calcular_altura_velocidad(velocidad)
    print("a) La altura alcanzada es:", round(altura, 2), "metros")
    print("b) El tiempo que tarda en caer es:", round(tiempo, 2), "segundos")
    print("c) La velocidad final es:", round(velocidad_final, 2), "m/s")

if __name__ == "__main__":
    main()
print()

print("48.Un guerrero en la base de la pared de un castillo de 3.65 m de altura lanza una roca en una trayectoria rectilínea hacia arriba con una rapidez de 7.40 m/s a una altura de 1.55 m por encima de la superficie de la tierra. a) ¿La roca alcanzará la parte superior de la pared? b) Si es así, ¿cuál es la velocidad de la roca en la parte superior? Si no, ¿qué velocidad inicial debe tener la roca para alcanzar la parte superior? c) Determine el cambio en la velocidad de una roca lanzada directamente hacia abajo desde la parte superior de la pared con una velocidad inicial de 7.40 m/s y que se mueve entre los mismos dos puntos. d) ¿El cambio en la velocidad de la roca en movimiento hacia abajo coincide con la magnitud del cambio en la velocidad de la roca moviéndose hacia arriba entre las mismas elevaciones? Explique físicamente por qué.")
import math


viy = 7.4
g = 9.8
hi = 1.55
hf_castillo = 3.65


t = -viy / -g


h = hi + viy * t - 0.5 * g * t**2


sobrepasa_castillo = h > hf_castillo


vf = math.sqrt(viy**2 - 2 * g * (hi - hf_castillo))


a = 0.5 * g
b = viy
c = hi - hf_castillo
discriminante = b**2 - 4 * a * c

if discriminante >= 0:
    t1 = (-b + math.sqrt(discriminante)) / (2 * a)
    t2 = (-b - math.sqrt(discriminante)) / (2 * a)
    if t1 >= 0:
        t_desde_pared = t1
    else:
        t_desde_pared = t2
else:
    t_desde_pared = None

if t_desde_pared is not None:
    vf_desde_pared = viy + g * t_desde_pared
    cambio_rapidez = vf_desde_pared - viy
else:
    cambio_rapidez = None

print("a) Tiempo de vuelo:", round(t, 2), "s")
print("   Altura final del objeto:", round(h, 2), "m")
if sobrepasa_castillo:
    print("   El objeto sobrepasa la altura del castillo.")
else:
    print("   El objeto no sobrepasa la altura del castillo.")
print("b) Rapidez en el punto cuando el objeto llega a la altura del castillo:", round(vf, 2), "m/s")
if cambio_rapidez is not None:
    print("c) Cambio de rapidez en la roca desde lo alto de la pared:", round(cambio_rapidez, 2), "m/s")
else:
    print("c) No se puede calcular el cambio de rapidez en la roca.")
print()

print("51.Un jugador de tenis lanza una pelota en trayectoria rectilínea hacia arriba y entonces la atrapa después de 2.00 s en el mismo punto en que la liberó. a) ¿Cuál es la aceleración de la pelota mientras está en vuelo? b) ¿Cuál es la velocidad de la pelota cuando logra su altura máxima? Determine c) la velocidad inicial de la pelota y d) la altura máxima que alcanza")
g = -9.81
vo = 0
t = 2

vf = g * t

d = vo * t + 0.5 * g * t**2

print("Velocidad final en la altura máxima:", vf, "m/s")
print("Distancia recorrida:", d, "metros")
print()

print()
print("54.Una pelota de béisbol viaja directamente hacia arriba después de ser golpeada por el bate. Un aficionado observa que transcurren 3.00 s para que la pelota alcance su altura máxima. Calcule a) la velocidad inicial de la pelota y b) la altura que alcanza.")
t = 3
g = 9.8

Vi = g * t

h = (Vi ** 2) / (2 * g)

print("a) La velocidad inicial de la bola:")
print("Vi =", Vi, "m/seg")

print("\nb) La altura que alcanza:")
print("h =", h, "metros")
