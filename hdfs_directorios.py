from hdfs import InsecureClient

USUARIO = "iabd-user10"

base = f"/user/{USUARIO}/grupo1_reto_telemetria"


client = InsecureClient("http://10.22.87.215:50070", user=USUARIO)
carpetas = [
    "datalake/bronze/postgres/edificios",
    "datalake/bronze/postgres/dispositivos",
    "datalake/bronze/postgres/metricas",
    "datalake/bronze/postgres/mediciones",
    "datalake/bronze/kafka_telemetria",
    "datalake/bronze/csv_consumos",
    "datalake/bronze/json_incidencias",
    "datalake/silver",
    "datalake/gold",
    "checkpoints",
]


for c in carpetas:
    ruta = f"{base}/{c}"
    client.makedirs(ruta)  
    print("Creada:", ruta)

# Comprobación
print(client.list(base))
print(client.list(f"{base}/datalake/bronze"))