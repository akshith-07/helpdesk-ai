"""
AI service for processing customer messages and generating responses.
"""
import os
from typing import Dict, List, Tuple
import google.generativeai as genai
from conversations.models import Conversation, Message
from stores.models import KnowledgeBase


class AIService:
    """
    Service class for AI-powered customer support.
    """

    def __init__(self):
        """Initialize Google Gemini client."""
        genai.configure(api_key=os.getenv('GEMINI_API_KEY'))
        self.model = genai.GenerativeModel('gemini-1.5-flash')

    def process_message(
        self,
        message: str,
        conversation_id: str,
        store_id: int
    ) -> Dict[str, any]:
        """
        Process customer message and generate AI response.

        Args:
            message: Customer message text
            conversation_id: UUID of the conversation
            store_id: ID of the store

        Returns:
            Dict with response, sentiment, confidence, and escalation flag
        """
        # Get conversation and history
        conversation = Conversation.objects.get(conversation_id=conversation_id)
        history = self._get_conversation_history(conversation)

        # Search knowledge base for relevant FAQs
        relevant_faqs = self.search_knowledge_base(message, store_id)

        # Analyze sentiment of customer message
        sentiment, sentiment_score = self.analyze_sentiment(message)

        # Build context prompt
        context = self._build_context_prompt(
            store_name=conversation.store.name,
            history=history,
            relevant_faqs=relevant_faqs,
            current_message=message
        )

        # Get AI response
        ai_response, confidence = self._get_ai_response(context)

        # Check if escalation is needed
        should_escalate, escalation_reason = self.should_escalate(
            conversation_id=conversation_id,
            confidence=confidence,
            sentiment_score=sentiment_score,
            message=message
        )

        # Update conversation sentiment score
        self._update_conversation_sentiment(conversation, sentiment_score)

        return {
            'response': ai_response,
            'sentiment': sentiment,
            'sentiment_score': sentiment_score,
            'confidence': confidence,
            'should_escalate': should_escalate,
            'escalation_reason': escalation_reason
        }

    def analyze_sentiment(self, text: str) -> Tuple[str, float]:
        """
        Analyze sentiment of message.

        Args:
            text: Message text

        Returns:
            Tuple of (sentiment_label, sentiment_score)
            sentiment_label: 'positive', 'neutral', or 'negative'
            sentiment_score: float from -1.0 to 1.0
        """
        try:
            prompt = f"""Analyze the sentiment of the following message.
Respond with only a sentiment score from -1.0 (very negative) to 1.0 (very positive) as a single number.

Message: {text}"""

            response = self.model.generate_content(
                prompt,
                generation_config=genai.types.GenerationConfig(
                    temperature=0.3,
                    max_output_tokens=10
                )
            )

            score_str = response.text.strip()
            sentiment_score = float(score_str)

            # Clamp between -1 and 1
            sentiment_score = max(-1.0, min(1.0, sentiment_score))

            # Determine label
            if sentiment_score > 0.3:
                sentiment_label = 'positive'
            elif sentiment_score < -0.3:
                sentiment_label = 'negative'
            else:
                sentiment_label = 'neutral'

            return sentiment_label, sentiment_score

        except Exception as e:
            # Fallback to keyword-based sentiment analysis
            return self._keyword_based_sentiment(text)

    def should_escalate(
        self,
        conversation_id: str,
        confidence: float = None,
        sentiment_score: float = None,
        message: str = ""
    ) -> Tuple[bool, str]:
        """
        Determine if conversation should be escalated to human agent.

        Args:
            conversation_id: UUID of conversation
            confidence: AI confidence score
            sentiment_score: Customer sentiment score
            message: Latest message text

        Returns:
            Tuple of (should_escalate, reason)
        """
        # Check AI confidence
        if confidence is not None and confidence < 0.7:
            return True, "Low AI confidence"

        # Check sentiment
        if sentiment_score is not None and sentiment_score < -0.6:
            return True, "Very negative customer sentiment"

        # Check for human agent keywords
        human_keywords = [
            'speak to human', 'talk to human', 'human agent',
            'speak to manager', 'talk to manager', 'manager',
            'speak to representative', 'real person'
        ]

        message_lower = message.lower()
        for keyword in human_keywords:
            if keyword in message_lower:
                return True, "Customer requested human agent"

        # Check conversation length
        conversation = Conversation.objects.get(conversation_id=conversation_id)
        message_count = conversation.messages.count()

        if message_count > 10 and conversation.status == 'open':
            return True, "Unresolved after multiple turns"

        return False, ""

    def search_knowledge_base(
        self,
        query: str,
        store_id: int,
        limit: int = 3
    ) -> List[Dict[str, str]]:
        """
        Search knowledge base for relevant FAQs.

        Args:
            query: Search query
            store_id: ID of store
            limit: Maximum number of results

        Returns:
            List of FAQ dictionaries
        """
        # Simple keyword-based search
        # In production, use embeddings-based semantic search
        query_lower = query.lower()
        words = query_lower.split()

        # Get all active knowledge base entries for store
        kb_entries = KnowledgeBase.objects.filter(
            store_id=store_id,
            is_active=True
        )

        # Score each entry based on keyword matches
        scored_entries = []
        for entry in kb_entries:
            question_lower = entry.question.lower()
            answer_lower = entry.answer.lower()

            score = 0
            for word in words:
                if word in question_lower:
                    score += 3
                if word in answer_lower:
                    score += 1

            if score > 0:
                scored_entries.append((score, entry))

        # Sort by score and get top results
        scored_entries.sort(key=lambda x: x[0], reverse=True)
        top_entries = scored_entries[:limit]

        # Increment usage count for returned entries
        for _, entry in top_entries:
            entry.usage_count += 1
            entry.save()

        return [
            {
                'question': entry.question,
                'answer': entry.answer,
                'category': entry.category
            }
            for _, entry in top_entries
        ]

    def _get_conversation_history(
        self,
        conversation: Conversation,
        limit: int = 10
    ) -> List[Dict[str, str]]:
        """
        Get recent conversation history.

        Args:
            conversation: Conversation object
            limit: Maximum number of messages

        Returns:
            List of message dictionaries
        """
        messages = conversation.messages.order_by('-timestamp')[:limit]
        messages = list(reversed(messages))

        return [
            {
                'role': 'assistant' if msg.sender_type == 'ai' else 'user',
                'content': msg.content
            }
            for msg in messages
        ]

    def _build_context_prompt(
        self,
        store_name: str,
        history: List[Dict[str, str]],
        relevant_faqs: List[Dict[str, str]],
        current_message: str
    ) -> str:
        """
        Build context prompt for AI.

        Args:
            store_name: Name of the store
            history: Conversation history
            relevant_faqs: Relevant FAQ entries
            current_message: Current customer message

        Returns:
            Formatted prompt string for Gemini API
        """
        # System prompt
        prompt = f"""You are a helpful customer support agent for {store_name}.
Your goal is to assist customers with their inquiries in a friendly and professional manner.

Be concise, clear, and helpful. If you don't know the answer, be honest about it.

"""

        # Add knowledge base context if available
        if relevant_faqs:
            prompt += "Relevant information from knowledge base:\n"
            for faq in relevant_faqs:
                prompt += f"\nQ: {faq['question']}\nA: {faq['answer']}\n"
            prompt += "\n"

        # Add conversation history
        if history:
            prompt += "Conversation history:\n"
            for msg in history:
                role = "Customer" if msg['role'] == 'user' else "Agent"
                prompt += f"{role}: {msg['content']}\n"
            prompt += "\n"

        # Add current message
        prompt += f"Customer: {current_message}\n\nAgent:"

        return prompt

    def _get_ai_response(
        self,
        prompt: str
    ) -> Tuple[str, float]:
        """
        Get AI response from Google Gemini.

        Args:
            prompt: Formatted prompt string

        Returns:
            Tuple of (response_text, confidence_score)
        """
        try:
            response = self.model.generate_content(
                prompt,
                generation_config=genai.types.GenerationConfig(
                    temperature=0.7,
                    max_output_tokens=500
                )
            )

            content = response.text

            # Calculate confidence based on response length and quality
            confidence = 1.0
            if len(content) < 20:
                confidence = 0.7
            elif not response.candidates[0].finish_reason == genai.types.FinishReason.STOP:
                confidence = 0.8

            return content, confidence

        except Exception as e:
            return (
                "I apologize, but I'm having trouble processing your request. "
                "Please try again or contact our support team.",
                0.3
            )

    def _update_conversation_sentiment(
        self,
        conversation: Conversation,
        new_sentiment: float
    ) -> None:
        """
        Update conversation's overall sentiment score.

        Args:
            conversation: Conversation object
            new_sentiment: New sentiment score
        """
        # Calculate weighted average (favor recent sentiment)
        current_score = conversation.sentiment_score
        updated_score = (current_score * 0.7) + (new_sentiment * 0.3)

        conversation.sentiment_score = updated_score
        conversation.save()

    def _keyword_based_sentiment(self, text: str) -> Tuple[str, float]:
        """
        Fallback keyword-based sentiment analysis.

        Args:
            text: Message text

        Returns:
            Tuple of (sentiment_label, sentiment_score)
        """
        positive_words = [
            'thanks', 'thank you', 'great', 'good', 'excellent',
            'perfect', 'happy', 'love', 'appreciate'
        ]
        negative_words = [
            'bad', 'terrible', 'awful', 'hate', 'angry',
            'frustrated', 'disappointed', 'unhappy', 'problem', 'issue'
        ]

        text_lower = text.lower()
        positive_count = sum(1 for word in positive_words if word in text_lower)
        negative_count = sum(1 for word in negative_words if word in text_lower)

        if positive_count > negative_count:
            return 'positive', 0.5
        elif negative_count > positive_count:
            return 'negative', -0.5
        else:
            return 'neutral', 0.0
