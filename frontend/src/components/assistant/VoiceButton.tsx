
"use client";

import { useState } from "react";
import { Mic, MicOff } from "lucide-react";

interface VoiceButtonProps {
  onTranscript: (text: string) => void;
  onListeningChange?: (listening: boolean) => void;
}

export default function VoiceButton({
  onTranscript,
  onListeningChange,
}: VoiceButtonProps) {
  const [isListening, setIsListening] = useState(false);

  const startListening = () => {
    const browserWindow = window as any;

    const SpeechRecognition =
      browserWindow.SpeechRecognition ||
      browserWindow.webkitSpeechRecognition;

    if (!SpeechRecognition) {
      alert("Speech recognition is not supported in this browser.");
      return;
    }

    const recognition = new SpeechRecognition();

    recognition.lang = "hi-IN";
    recognition.continuous = false;
    recognition.interimResults = false;

    recognition.onstart = () => {
      setIsListening(true);
      onListeningChange?.(true);
    };

    recognition.onresult = (event: any) => {
      const transcript =
        event.results[0][0].transcript;

      onTranscript(transcript);
    };

    recognition.onerror = () => {
      alert("Could not recognize your voice. Please try again.");
    };

    recognition.onend = () => {
      setIsListening(false);
      onListeningChange?.(false);
    };

    recognition.start();
  };

  return (
    <button
      type="button"
      onClick={startListening}
      disabled={isListening}
      title="Speak in Hindi"
      className="send-button"
    >
      {isListening ? (
        <MicOff size={19} />
      ) : (
        <Mic size={19} />
      )}
    </button>
  );
}
