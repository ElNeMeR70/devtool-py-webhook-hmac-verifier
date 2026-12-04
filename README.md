# devtool-py-webhook-hmac-verifier — Webhook HMAC-SHA256 Signer, Timing-Safe Verifier & Replay Guard

> Signs and verifies Stripe/GitHub/Slack-style HMAC-SHA256 webhook payloads with constant-time comparison and configurable timestamp replay-window protection.

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-3776AB.svg)](https://www.python.org/)
[![Zero Dependencies](https://img.shields.io/badge/Dependencies-Zero-success.svg)](#)

## Overview | نظرة عامة
**EN:** Signs and verifies Stripe/GitHub/Slack-style HMAC-SHA256 webhook payloads with constant-time comparison and configurable timestamp replay-window protection.

**AR (موثق ومدقق تواقيع Webhook المشفرة وحمايتها من إعادة الإرسال):** يوثّق ويتحقق من تواقيع الـ Webhooks بأسلوب GitHub و Stripe مع الحماية الكاملة من هجمات الإعادة والتوقيت.

## Quick Start | التشغيل السريع
```bash
git clone https://github.com/ElNeMeR70/devtool-py-webhook-hmac-verifier.git
cd devtool-py-webhook-hmac-verifier
python core.py --payload '{"id":"evt_1"}' --secret "whsec_key"
```

## Run Unit Tests | تشغيل الاختبارات
```bash
python -m unittest discover -v
```

## Author
**Eng. Mahmoud Bek ElNemer** (`@ElNeMeR70`) — [ElNeMeR Mega Hub](https://elnemer-ai.com/megahub/tool.php?name=devtool-py-webhook-hmac-verifier)
