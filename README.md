# Plivo IVR Assignment

This project implements a multi-level IVR (Interactive Voice Response) system using the Plivo Voice API.

## Features
- Outbound call initiation using Plivo REST API
- Level 1 IVR: Language selection
  - Press 1 for English
  - Press 2 for Spanish
- Level 2 IVR (after language selection):
  - Press 1 to play an audio message
  - Press 2 to connect to a live associate (placeholder)
- Built using Flask and Plivo XML

## Tech Stack
- Python
- Flask
- Plivo Voice API
- ngrok (for exposing local server)

## How to Run
1. Install dependencies:
