import { useState } from 'react';
import { sendMessage, Message } from '../services/api';

export const useChat = () => {
  const [sessionId, setSessionId] = useState<string | null>(null);
  const [messages, setMessages] = useState<Message[]>([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const send = async (text: string) => {
    if (!text.trim()) return;

    setLoading(true);
    setError(null);

    try {
      const response = await sendMessage({
        message: text,
        session_id: sessionId || undefined,
      });

      setSessionId(response.session_id);
      setMessages(response.messages);
    } catch (err: any) {
      setError(err.message || 'Failed to send message');
    } finally {
      setLoading(false);
    }
  };

  const reset = () => {
    setSessionId(null);
    setMessages([]);
    setError(null);
  };

  return {
    messages,
    loading,
    error,
    send,
    reset,
  };
};

