try:
    import re
    import os
    import json
    import boto3
    import datetime
    import uuid
    from datetime import datetime
    import json
    from faker import Faker
    import random
    import faker
except Exception as e:
    print("Error : {} ".format(e))


def main(DeliveryStreamName=''):
    for i in range(1, 25):
        faker = Faker()
        json_data = {
            "name": faker.name(),
            "phone_numbers": faker.phone_number(),
            "city": faker.city(),
            "address": faker.address(),
            "date": str(faker.date()),
            "customer_id": str(random.randint(1, 5)),
            "new_col": "newcol"
        }
        print(json_data)

        client = boto3.client(
            "firehose"
        )

        response = client.put_record(
            DeliveryStreamName=DeliveryStreamName,
            Record={
                'Data': json.dumps(json_data)
            }
        )
        print(response)


# main(DeliveryStreamName='PUT-ICE-CnxUh')
main(DeliveryStreamName='PUT-ICE-Emka5')
