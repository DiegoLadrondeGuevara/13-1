import json
import boto3
import os

def lambda_handler(event, context):

    alumno_json = json.loads(event["Records"][0]["Sns"]["Message"])

    dynamodb = boto3.resource('dynamodb')
    table_name = f"t_alumnos_canvas-{os.environ['STAGE']}"
    table = dynamodb.Table(table_name)

    alumno = {
        "tenant_id": alumno_json["tenant_id"],
        "alumno_id": alumno_json["alumno_id"],
        "alumno_nombre": alumno_json["alumno_datos"]["nombre"]
    }

    table.put_item(Item=alumno)

    return {
        "statusCode": 200,
        "message": "Alumno guardado en Canvas"
    }
