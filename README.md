## 🤖 Real-time AI Assistant for Zoom Meetings (Built with OpenAI's Realtime API and Meeting BaaS)

This project features a real-time AI assistant for Zoom meetings, powered by OpenAI's [Realtime API](https://platform.openai.com/docs/guides/realtime) API and [Meeting BaaS](https://meetingbaas.com) for meeting integration. The assistant joins meetings and provides intelligent, context-aware responses based on the ongoing conversation.

**Note:** Meeting BaaS is primarily designed for transcription and recording, not real-time audio output. This implementation focuses on transcription capabilities with Meeting BaaS and uses OpenAI for AI processing.

**Disclaimer:** This proof-of-concept showcases the potential of Meeting BaaS and OpenAI's Realtime API. It is not production-ready and requires further development, especially regarding ethical considerations, privacy, and legal compliance.

<img src="diagram.png" alt="OpenAI Realtime API and Recall.ai" width="750" height="auto">

## Prerequisites

This project assumes you've already:
- Set up a [Meeting BaaS](https://meetingbaas.com) account (free tier available)
- Created a Zoom app and added your credentials to the Meeting BaaS dashboard
- Created an [OpenAI](https://openai.com) account and obtained an API key

## Setup and Running the Bot

1. Clone this repository and install the required dependencies:
   ```
   pip3 install -r requirements.txt
   ```

2. Create a `.env` file in the project root and add the following environment variables:
   ```
   MEETING_BAAS_API_KEY=your_meeting_baas_api_key
   OPENAI_API_KEY=your_openai_api_key
   ZOOM_MEETING_URL=your_zoom_meeting_url
   ```

3. Run the main application:
   ```
   python3 api.py
   ```

## How It Works

1. The application starts and uses ngrok to create a secure tunnel to the local webhook server.
2. A new Meeting BaaS bot is created using the Meeting BaaS API and joins the Zoom meeting URL specified in the .env file.
3. Once you admit the bot into the Zoom meeting, it will begin streaming audio from the meeting back to the ngrok webhook server via websocket.
4. The webhook server establishes a concurrent websocket connection with OpenAI's Realtime API, and begins forwarding the audio stream from the meeting to the OpenAI websocket.
5. The OpenAI websocket processes the audio stream and begins sending server events back to the webhook server.
6. We listen for the `response.audio.delta` event, which contains chunks of the base64 encoded audio stream of the AI's response. We concatenate these chunks into a complete audio buffer.
7. Once we receive the `response.audio.done` event, we transcode the audio buffer using pydub and stream the audio generation back to the Zoom meeting via the Meeting BaaS `/audio` API endpoint.

## Bot Customization

- You can modify the assistant's system prompt in the `update_session` method of the `OpenAIRealtime` class in `openai.py`. The default prompt is set to provide sales assistance.

## Limitations

- **Meeting BaaS Limitation**: Meeting BaaS is primarily designed for transcription and recording, not real-time audio output like Recall.ai. This means the bot cannot directly output audio to the meeting.
- **Alternative Approach Needed**: For real-time audio output, you would need to use Zoom's SDK directly or another service that supports audio output.
- **Transcription Focus**: This implementation focuses on using Meeting BaaS for transcription and OpenAI for AI processing, rather than real-time audio interaction.
- The OpenAI Realtime API is quite expensive, which is a significant consideration for implementation and ongoing usage. In this project, we attempt to mitigate this by only allowing the bot to respond when the wake word is detected.

## Future Improvements

- Incorporate a knowledge base for the AI assistant to use as context e.g. product features, pricing, documentation, etc.
- Add function calling to the OpenAI real-time API to allow the AI assistant to perform specific tasks e.g. send follow up emails, create tasks in Jira, etc.
- Add support for other meeting platforms e.g. Google Meet, Microsoft Teams, etc.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

[MIT License](LICENSE)