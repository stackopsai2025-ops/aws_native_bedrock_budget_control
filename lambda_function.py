import boto3
import json

iam = boto3.client('iam')

DENY_POLICY_NAME = 'BedrockAccessDenied'
TEAM_ROLE_NAME = 'claude-code-team-role'

DENY_POLICY = {
    "Version": "2012-10-17",
    "Statement": [{
        "Effect": "Deny",
        "Action": [
            "bedrock:InvokeModel",
            "bedrock:InvokeModelWithResponseStream"
        ],
        "Resource": "*"
    }]
}

def lambda_handler(event, context):
    message = json.loads(event['Records'][0]['Sns']['Message'])
    alarm_state = message.get('NewStateValue')

    if alarm_state == 'ALARM':
        print(f"Budget breached — attaching deny policy to {TEAM_ROLE_NAME}")
        iam.put_role_policy(
            RoleName=TEAM_ROLE_NAME,
            PolicyName=DENY_POLICY_NAME,
            PolicyDocument=json.dumps(DENY_POLICY)
        )
        print("Bedrock access suspended for team role")

    elif alarm_state == 'OK':
        print(f"Alarm cleared — removing deny policy from {TEAM_ROLE_NAME}")
        try:
            iam.delete_role_policy(
                RoleName=TEAM_ROLE_NAME,
                PolicyName=DENY_POLICY_NAME
            )
            print("Bedrock access restored")
        except iam.exceptions.NoSuchEntityException:
            print("Policy already removed — nothing to do")

    return {"statusCode": 200}