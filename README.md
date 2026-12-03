# re:Connect

AI networking helper for AWS re:Invent attendees. Describe your goals and get your top 3 people to meet. Each match comes with why you should meet, which session and venue to find them at, and a ready-to-send intro message.

**Live:** https://rha37nkf4vpqrrnq3htpae7mku0ycveq.lambda-url.us-east-1.on.aws/

## How it works
- `GET /` serves a single-page dark-theme UI.
- `POST /chat` sends your goals plus 15 fictional attendees and 10 sessions to Claude (Haiku 4.5) via the Bedrock Converse API. It returns structured JSON, which renders as cards.

## AWS services
- AWS Lambda (Python 3.13, Function URL)
- Amazon Bedrock (Converse API, Anthropic Claude)
- AWS IAM, Amazon CloudWatch Logs

All attendee data is fictional and hardcoded. There is no database.
