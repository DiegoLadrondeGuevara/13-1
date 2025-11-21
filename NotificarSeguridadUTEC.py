import json

def lambda_handler(event, context):

    alumno = json.loads(event["Records"][0]["Sns"]["Message"])

    print("======================================")
    print(" NOTIFICANDO AL SISTEMA DE SEGURIDAD ")
    print(f" Nuevo alumno: {alumno['alumno_id']}")
    print(f" Nombre: {alumno['alumno_datos']['nombre']}")
    print(" Notificación registrada correctamente")
    print("======================================")

    return {
        "statusCode": 200,
        "message": "Notificación enviada a seguridad"
    }
