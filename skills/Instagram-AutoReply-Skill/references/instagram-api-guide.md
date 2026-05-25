# Instagram Graph API Guide

## Requirements

- Instagram Business or Creator account
- Connected Facebook Page (required by Meta)
- Facebook Developer App with Instagram permissions:
  - `instagram_basic`
  - `instagram_manage_comments`
  - `pages_read_engagement`
  - `pages_manage_posts` (if replying to comments)

## Step-by-Step Setup

### 1) Create a Facebook App
1. Go to developers.facebook.com → My Apps → Create App
2. Choose "Business" type
3. Add "Instagram Graph API" product

### 2) Get Your Access Token
```
GET https://graph.facebook.com/v19.0/oauth/access_token
  ?client_id={app_id}
  &client_secret={app_secret}
  &grant_type=client_credentials
```
Then exchange for a long-lived page token (expires in 60 days, must be refreshed).

### 3) Get Your Instagram Business Account ID
```
GET https://graph.facebook.com/v19.0/me/accounts
  ?access_token={page_access_token}
```
Returns Facebook Page ID → then:
```
GET https://graph.facebook.com/v19.0/{page_id}?fields=instagram_business_account&access_token={token}
```

### 4) Set Up Webhook for New Comments
In the Facebook App Dashboard → Webhooks → Subscribe to:
- Object: `instagram`
- Fields: `comments`
- Callback URL: your server endpoint (must respond to GET verification challenge)
- Verify Token: a secret string you define

### 5) Webhook Verification (GET handler)
```python
@app.route('/webhook', methods=['GET'])
def verify():
    if request.args.get('hub.verify_token') == VERIFY_TOKEN:
        return request.args.get('hub.challenge')
    return 'Forbidden', 403
```

### 6) Receive Comment Events (POST handler)
```python
@app.route('/webhook', methods=['POST'])
def webhook():
    data = request.json
    for entry in data.get('entry', []):
        for change in entry.get('changes', []):
            if change['field'] == 'comments':
                comment_id = change['value']['id']
                comment_text = change['value']['text']
                # process keyword and reply
    return 'OK', 200
```

### 7) Reply to a Comment
```
POST https://graph.facebook.com/v19.0/{comment_id}/replies
  ?message={reply_text}
  &access_token={token}
```

## Polling Fallback (no webhook server)
If you cannot host a webhook, poll for recent comments every N minutes:
```
GET https://graph.facebook.com/v19.0/{media_id}/comments
  ?fields=id,text,username,timestamp
  &access_token={token}
```
Note: Polling is less reliable and increases rate limit consumption.

## Token Refresh
Long-lived tokens expire in 60 days. Automate refresh:
```
GET https://graph.facebook.com/v19.0/oauth/access_token
  ?grant_type=fb_exchange_token
  &client_id={app_id}
  &client_secret={app_secret}
  &fb_exchange_token={current_token}
```
