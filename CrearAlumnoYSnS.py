import json
import boto3
import os

def lambda_handler(event, context):

    tenant_id = event['tenant_id']
    alumno_id = event['alumno_id']
    alumno_datos = event['alumno_datos']

    # Guardar en DynamoDB
    dynamodb = boto3.resource('dynamodb')
    table_name = f"t_alumnos-{os.environ['STAGE']}"
    table = dynamodb.Table(table_name)

    alumno = {
        'tenant_id': tenant_id,
        'alumno_id': alumno_id,
        'alumno_datos': alumno_datos
    }
    table.put_item(Item=alumno)

    # Publicar en SNS
    sns_client = boto3.client('sns')
    topic_arn = os.environ['SNS_TOPIC_ARN']

    sns_client.publish(
        TopicArn = topic_arn,
        Subject = "Nuevo Alumno",
        Message = json.dumps(alumno),
        MessageAttributes = {
            "tenant_id": {"DataType": "String", "StringValue": tenant_id}
        }
    )

    return {
        "statusCode": 200,
        "message": "Alumno creado y publicado en SNS"
    }
