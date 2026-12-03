# re:Connect

AI networking assistant for AWS re:Invent attendees. Describe your goals and get your top 3 people to meet. Each match comes with why you should meet, which session and venue to find them at, and a ready-to-send intro message.

**Live (Amplify):** https://main.dgxb6vxgzt45i.amplifyapp.com/

## Architecture
- **AWS Amplify Hosting** serves the frontend (`web/index.html`, dark theme, single page).
- **AWS Lambda** (Python 3.13, Function URL) exposes `POST /chat`.
- **Amazon Bedrock** (Converse API, Claude Haiku 4.5) picks the best 3 matches from the attendee and session data and writes the intro messages.

## Data
Attendees and sessions are fictional and hardcoded in `lambda_function.py`. No real attendee data is used. The official re:Invent catalog requires an attendee sign-in (AWS Builder ID), so it is not bundled.

## Deploy
```bash
# backend
zip function.zip lambda_function.py
aws lambda update-function-code --function-name reconnect --zip-file fileb://function.zip

# frontend (Amplify manual deployment)
cd web && zip ../web.zip index.html && cd ..
aws amplify create-deployment --app-id <APP_ID> --branch-name main   # returns jobId and zipUploadUrl
curl -T web.zip "<zipUploadUrl>"
aws amplify start-deployment --app-id <APP_ID> --branch-name main --job-id <jobId>
```
