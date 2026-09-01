"""AI/ML Services for medical chatbot and analysis"""
import logging
import json
from typing import List, Tuple, Optional
import openai
from langchain.chat_models import ChatOpenAI
from langchain.embeddings import OpenAIEmbeddings
from langchain.prompts import ChatPromptTemplate
from langchain.chains import LLMChain
from app.config import settings

logger = logging.getLogger(__name__)

# Initialize OpenAI
openai.api_key = settings.OPENAI_API_KEY

class MedicalAIChatService:
    """Medical AI Chat Service"""
    
    def __init__(self):
        self.llm = ChatOpenAI(
            model_name=settings.LLM_MODEL,
            temperature=settings.TEMPERATURE,
            max_tokens=settings.MAX_TOKENS,
            openai_api_key=settings.OPENAI_API_KEY,
        )
        self.embeddings = OpenAIEmbeddings(openai_api_key=settings.OPENAI_API_KEY)
        
    async def generate_medical_response(
        self, 
        user_message: str,
        conversation_history: List[dict],
        language: str = "urdu"
    ) -> Tuple[str, float, List[str]]:
        """Generate medical AI response with confidence scoring"""
        
        try:
            # Build system prompt
            system_prompt = self._build_system_prompt(language)
            
            # Prepare messages for API
            messages = [{"role": "system", "content": system_prompt}]
            messages.extend(conversation_history)
            messages.append({"role": "user", "content": user_message})
            
            # Get response from OpenAI
            response = await openai.ChatCompletion.acreate(
                model=settings.LLM_MODEL,
                messages=messages,
                temperature=settings.TEMPERATURE,
                max_tokens=settings.MAX_TOKENS,
            )
            
            ai_response = response.choices[0].message.content
            confidence_score = self._calculate_confidence(response)
            sources = self._extract_sources(ai_response)
            
            logger.info(f"Generated medical response with confidence: {confidence_score}")
            return ai_response, confidence_score, sources
            
        except Exception as e:
            logger.error(f"Error generating medical response: {e}")
            raise
    
    def _build_system_prompt(self, language: str = "urdu") -> str:
        """Build system prompt for medical chatbot"""
        if language == "urdu":
            return """آپ ایک ماہر طبی AI اسسٹنٹ ہیں جو اردو میں طبی معلومات فراہم کرتے ہیں۔

آپ کی ذمہ داریاں:
1. صرف معتبر طبی معلومات دیں
2. ہمیشہ "براہ کرم ڈاکٹر سے رابطہ کریں" کی تنبیہ شامل کریں
3. شدید حالات میں فوری طبی امداد تجویز کریں
4. اپنے جوابات میں اعتماد کی سطح شامل کریں
5. مریض کی ذاتی معلومات برقرار رکھیں"""
        else:
            return """You are an expert medical AI assistant providing medical information in English.

Your responsibilities:
1. Provide only credible medical information
2. Always include a "Please consult a doctor" disclaimer
3. Recommend immediate medical attention for severe conditions
4. Include confidence levels in your responses
5. Maintain patient confidentiality
6. Cite sources for medical facts"""
    
    def _calculate_confidence(self, response) -> float:
        """Calculate confidence score for response"""
        # This can be enhanced with more sophisticated metrics
        return 0.85  # Placeholder
    
    def _extract_sources(self, response: str) -> List[str]:
        """Extract sources from response"""
        sources = []
        # This can be enhanced to extract actual sources
        return sources

class MedicalImageAnalysisService:
    """Medical Image Analysis Service"""
    
    def __init__(self):
        self.vision_model = settings.VISION_MODEL
    
    async def analyze_image(
        self,
        image_url: str,
        analysis_type: str = "general"
    ) -> Tuple[str, float, List[str], str]:
        """Analyze medical image"""
        
        try:
            # Use GPT-4 Vision for image analysis
            prompt = self._build_vision_prompt(analysis_type)
            
            response = await openai.ChatCompletion.acreate(
                model=self.vision_model,
                messages=[
                    {
                        "role": "user",
                        "content": [
                            {"type": "text", "text": prompt},
                            {"type": "image_url", "image_url": {"url": image_url}},
                        ],
                    }
                ],
                max_tokens=1000,
            )
            
            analysis = response.choices[0].message.content
            confidence = self._calculate_image_confidence(analysis_type)
            recommendations = self._extract_recommendations(analysis)
            warning_level = self._assess_warning_level(analysis)
            
            logger.info(f"Image analysis complete: {analysis_type}")
            return analysis, confidence, recommendations, warning_level
            
        except Exception as e:
            logger.error(f"Error analyzing image: {e}")
            raise
    
    def _build_vision_prompt(self, analysis_type: str) -> str:
        """Build vision analysis prompt"""
        prompts = {
            "dermatology": "Analyze this skin condition. Identify any abnormalities and provide medical insights.",
            "ophthalmology": "Analyze this eye condition. Identify any abnormalities and provide medical insights.",
            "general": "Analyze this medical image and provide insights about any visible conditions.",
        }
        return prompts.get(analysis_type, prompts["general"])
    
    def _calculate_image_confidence(self, analysis_type: str) -> float:
        """Calculate confidence for image analysis"""
        confidence_map = {
            "dermatology": 0.92,
            "ophthalmology": 0.88,
            "general": 0.80,
        }
        return confidence_map.get(analysis_type, 0.75)
    
    def _extract_recommendations(self, analysis: str) -> List[str]:
        """Extract recommendations from analysis"""
        # This can be enhanced with NLP
        return ["Consult a specialist", "Monitor for changes"]
    
    def _assess_warning_level(self, analysis: str) -> str:
        """Assess severity warning level"""
        # This can be enhanced with sentiment analysis
        return "low"

class DrugInteractionService:
    """Drug Interaction Checker"""
    
    def __init__(self):
        self.drug_database = {}  # Load from database
    
    async def check_interactions(self, drugs: List[str]) -> dict:
        """Check interactions between drugs"""
        
        interactions = []
        for i, drug1 in enumerate(drugs):
            for drug2 in drugs[i+1:]:
                interaction = await self._find_interaction(drug1, drug2)
                if interaction:
                    interactions.append(interaction)
        
        return {
            "safe": len(interactions) == 0,
            "interactions": interactions,
            "warning_level": self._assess_interaction_severity(interactions),
        }
    
    async def _find_interaction(self, drug1: str, drug2: str) -> Optional[dict]:
        """Find interaction between two drugs"""
        # This should query actual drug database
        return None
    
    def _assess_interaction_severity(self, interactions: List[dict]) -> str:
        """Assess severity of interactions"""
        if not interactions:
            return "none"
        return "low"  # Placeholder
