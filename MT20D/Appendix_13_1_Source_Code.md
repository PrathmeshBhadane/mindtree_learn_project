# 13. Appendix

## 13.1 Complete Source Code (Main Files)

### 13.1.1 Main Application Entry Point

**File: `main.py`**
```python
from app import app

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
```

**File: `app.py`**
```python
import os
import logging
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase
from werkzeug.middleware.proxy_fix import ProxyFix

# Configure logging
logging.basicConfig(level=logging.DEBUG)

class Base(DeclarativeBase):
    pass

db = SQLAlchemy(model_class=Base)

# Create the app
app = Flask(__name__)
app.secret_key = os.environ.get("SESSION_SECRET", "mental-health-depression-prediction-2024")
app.wsgi_app = ProxyFix(app.wsgi_app, x_proto=1, x_host=1)

# Configure the database
app.config["SQLALCHEMY_DATABASE_URI"] = os.environ.get("DATABASE_URL", "sqlite:///depression_prediction.db")
app.config["SQLALCHEMY_ENGINE_OPTIONS"] = {
    "pool_recycle": 300,
    "pool_pre_ping": True,
}

# Initialize the app with the extension
db.init_app(app)

with app.app_context():
    # Import models to ensure tables are created
    import models
    db.create_all()
    
    # Initialize data if needed (delayed import to avoid circular dependency)
    try:
        from data_manager import DataManager
        data_manager = DataManager()
        data_manager.initialize_database()
    except Exception as e:
        logging.warning(f"Could not initialize database: {e}")
        # Continue anyway - the app will work with empty database

# Add custom template filter
@app.template_filter('tojson')
def tojson_filter(obj):
    import json
    return json.dumps(obj)

# Import routes after all initialization
from routes import *

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
```

### 13.1.2 Database Models

**File: `models.py`**
```python
from app import db
from datetime import datetime
from sqlalchemy import Text, Float, Integer, String, DateTime, Boolean, JSON

class User(db.Model):
    """User model for storing user information"""
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationship to analysis sessions
    sessions = db.relationship('AnalysisSession', backref='user', lazy=True)

class AnalysisSession(db.Model):
    """Model for storing text analysis sessions"""
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True)
    input_text = db.Column(db.Text, nullable=False)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Depression prediction results
    depression_score = db.Column(db.Float, default=0.0)
    risk_level = db.Column(db.String(20), default='low')  # low, moderate, high, crisis
    confidence = db.Column(db.Float, default=0.0)
    
    # Emotion detection results
    emotions = db.Column(db.JSON)  # Store emotion scores as JSON
    dominant_emotion = db.Column(db.String(20))
    
    # Text analysis metrics
    word_count = db.Column(db.Integer, default=0)
    sentence_count = db.Column(db.Integer, default=0)
    negative_word_count = db.Column(db.Integer, default=0)
    positive_word_count = db.Column(db.Integer, default=0)
    
    # Clinical indicators
    depression_indicators = db.Column(db.JSON)  # Store identified indicators
    crisis_keywords = db.Column(db.JSON)  # Store crisis-related keywords found
    
    # Analysis results
    detailed_analysis = db.Column(db.JSON)  # Store comprehensive analysis results

class EmotionLexicon(db.Model):
    """Model for storing emotion lexicon data"""
    id = db.Column(db.Integer, primary_key=True)
    word = db.Column(db.String(100), unique=True, nullable=False)
    emotion = db.Column(db.String(20), nullable=False)  # anger, fear, joy, sadness, disgust, surprise
    intensity = db.Column(db.Float, default=0.5)  # 0.0 to 1.0
    category = db.Column(db.String(20), default='general')  # general, clinical, slang

class DepressionLexicon(db.Model):
    """Model for storing depression-related terms and their weights"""
    id = db.Column(db.Integer, primary_key=True)
    term = db.Column(db.String(100), unique=True, nullable=False)
    weight = db.Column(db.Float, nullable=False)  # Negative values for depression indicators
    category = db.Column(db.String(30), nullable=False)  # hopelessness, worthlessness, fatigue, etc.
    clinical_relevance = db.Column(db.Float, default=0.5)  # Clinical significance score

class CrisisKeywords(db.Model):
    """Model for storing crisis intervention keywords"""
    id = db.Column(db.Integer, primary_key=True)
    keyword = db.Column(db.String(100), unique=True, nullable=False)
    severity = db.Column(db.String(20), nullable=False)  # high, critical
    immediate_response = db.Column(db.Boolean, default=False)  # Requires immediate intervention
    category = db.Column(db.String(30))  # suicide, self_harm, violence, etc.

class AnalysisMetrics(db.Model):
    """Model for storing system performance metrics"""
    id = db.Column(db.Integer, primary_key=True)
    date = db.Column(db.DateTime, default=datetime.utcnow)
    total_analyses = db.Column(db.Integer, default=0)
    high_risk_detections = db.Column(db.Integer, default=0)
    crisis_interventions = db.Column(db.Integer, default=0)
    average_response_time = db.Column(db.Float, default=0.0)  # in seconds
    accuracy_score = db.Column(db.Float, default=0.0)  # Model accuracy metrics

class VoiceAnalysisData(db.Model):
    """Model for storing simulated voice analysis questionnaire data"""
    id = db.Column(db.Integer, primary_key=True)
    session_id = db.Column(db.Integer, db.ForeignKey('analysis_session.id'), nullable=True)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Voice pattern questions
    speaking_pace_change = db.Column(db.String(20))  # slower, normal, faster, much_slower, much_faster
    voice_volume_change = db.Column(db.String(20))  # quieter, normal, louder, much_quieter, much_louder
    speech_hesitation = db.Column(db.String(20))  # never, rarely, sometimes, often, always
    voice_trembling = db.Column(db.String(20))  # never, rarely, sometimes, often, always
    speech_clarity = db.Column(db.String(20))  # very_clear, clear, unclear, very_unclear, mumbling
    
    # Calculated scores
    voice_stress_score = db.Column(db.Float, default=0.0)  # 0.0 to 1.0
    speech_pattern_score = db.Column(db.Float, default=0.0)  # 0.0 to 1.0

class FacialExpressionData(db.Model):
    """Model for storing simulated facial expression analysis data"""
    id = db.Column(db.Integer, primary_key=True)
    session_id = db.Column(db.Integer, db.ForeignKey('analysis_session.id'), nullable=True)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Facial expression questions
    smile_frequency = db.Column(db.String(20))  # never, rarely, sometimes, often, always
    facial_tiredness = db.Column(db.String(20))  # never, rarely, sometimes, often, always
    eye_contact_comfort = db.Column(db.String(20))  # very_comfortable, comfortable, uncomfortable, very_uncomfortable
    facial_tension = db.Column(db.String(20))  # relaxed, slightly_tense, tense, very_tense
    expression_control = db.Column(db.String(20))  # easy, normal, difficult, very_difficult
    
    # Calculated scores
    facial_emotion_score = db.Column(db.Float, default=0.0)  # 0.0 to 1.0
    expression_wellness_score = db.Column(db.Float, default=0.0)  # 0.0 to 1.0

class HeartRateData(db.Model):
    """Model for storing simulated heart rate and physical symptom data"""
    id = db.Column(db.Integer, primary_key=True)
    session_id = db.Column(db.Integer, db.ForeignKey('analysis_session.id'), nullable=True)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Physical symptom questions
    resting_heart_rate = db.Column(db.Integer)  # BPM (estimated by user)
    heart_racing_frequency = db.Column(db.String(20))  # never, rarely, sometimes, often, always
    chest_tightness = db.Column(db.String(20))  # never, rarely, sometimes, often, always
    breathing_difficulty = db.Column(db.String(20))  # never, rarely, sometimes, often, always
    physical_anxiety = db.Column(db.String(20))  # none, mild, moderate, severe, extreme
    sweating_frequency = db.Column(db.String(20))  # never, rarely, sometimes, often, always
    
    # Calculated scores
    cardiovascular_stress_score = db.Column(db.Float, default=0.0)  # 0.0 to 1.0
    physical_anxiety_score = db.Column(db.Float, default=0.0)  # 0.0 to 1.0
```

### 13.1.3 NLP Engine

**File: `nlp_engine.py`**
```python
import re
import string
import json
import os
from collections import Counter
from typing import List, Dict, Tuple
import logging

class NLPEngine:
    """Custom NLP Engine for text preprocessing and feature extraction"""
    
    def __init__(self):
        self.stop_words = self._load_stop_words()
        self.contractions = self._load_contractions()
        self.emotion_patterns = self._load_emotion_patterns()
        self.depression_patterns = self._load_depression_patterns()
        
    def _load_stop_words(self) -> set:
        """Load common English stop words"""
        stop_words = {
            'a', 'an', 'and', 'are', 'as', 'at', 'be', 'by', 'for', 'from',
            'has', 'he', 'in', 'is', 'it', 'its', 'of', 'on', 'that', 'the',
            'to', 'was', 'were', 'will', 'with', 'the', 'this', 'but', 'they',
            'have', 'had', 'what', 'said', 'each', 'which', 'their', 'time',
            'if', 'up', 'out', 'many', 'then', 'them', 'these', 'so', 'some',
            'her', 'would', 'make', 'like', 'into', 'him', 'has', 'two', 'more',
            'very', 'after', 'words', 'long', 'than', 'first', 'been', 'call',
            'who', 'its', 'now', 'find', 'could', 'made', 'may', 'part'
        }
        return stop_words
    
    def _load_contractions(self) -> dict:
        """Load contraction mappings for expansion"""
        return {
            "aren't": "are not", "can't": "cannot", "couldn't": "could not",
            "didn't": "did not", "doesn't": "does not", "don't": "do not",
            "hadn't": "had not", "hasn't": "has not", "haven't": "have not",
            "he'd": "he would", "he'll": "he will", "he's": "he is",
            "i'd": "i would", "i'll": "i will", "i'm": "i am", "i've": "i have",
            "isn't": "is not", "it'd": "it would", "it'll": "it will",
            "it's": "it is", "let's": "let us", "mustn't": "must not",
            "shan't": "shall not", "she'd": "she would", "she'll": "she will",
            "she's": "she is", "shouldn't": "should not", "that's": "that is",
            "there's": "there is", "they'd": "they would", "they'll": "they will",
            "they're": "they are", "they've": "they have", "we'd": "we would",
            "we're": "we are", "we've": "we have", "weren't": "were not",
            "what's": "what is", "where's": "where is", "who's": "who is",
            "won't": "will not", "wouldn't": "would not", "you'd": "you would",
            "you'll": "you will", "you're": "you are", "you've": "you have"
        }
    
    def _load_emotion_patterns(self) -> List[Dict]:
        """Load emotion-specific text patterns"""
        return [
            # Joy patterns
            {'emotion': 'joy', 'pattern': r'\b(happy|excited|glad|joyful|cheerful|delighted)\b', 'weight': 0.8},
            {'emotion': 'joy', 'pattern': r'\b(love|wonderful|amazing|fantastic|great|awesome)\b', 'weight': 0.7},
            
            # Sadness patterns
            {'emotion': 'sadness', 'pattern': r'\b(sad|depressed|unhappy|miserable|heartbroken)\b', 'weight': 0.9},
            {'emotion': 'sadness', 'pattern': r'\b(crying|tears|lonely|empty|numb)\b', 'weight': 0.8},
            
            # Anger patterns
            {'emotion': 'anger', 'pattern': r'\b(angry|mad|furious|annoyed|frustrated)\b', 'weight': 0.8},
            {'emotion': 'anger', 'pattern': r'\b(hate|disgusting|terrible|awful|horrible)\b', 'weight': 0.7},
            
            # Fear patterns
            {'emotion': 'fear', 'pattern': r'\b(scared|afraid|terrified|frightened|anxious)\b', 'weight': 0.8},
            {'emotion': 'fear', 'pattern': r'\b(worry|nervous|panic|dread|fearful)\b', 'weight': 0.7},
            
            # Disgust patterns
            {'emotion': 'disgust', 'pattern': r'\b(disgusted|revolted|repulsed|sickened)\b', 'weight': 0.8},
            
            # Surprise patterns
            {'emotion': 'surprise', 'pattern': r'\b(surprised|shocked|amazed|astonished)\b', 'weight': 0.7}
        ]
    
    def _load_depression_patterns(self) -> List[Dict]:
        """Load depression-specific text patterns"""
        return [
            # Hopelessness patterns
            {'category': 'hopelessness', 'pattern': r'\b(hopeless|pointless|meaningless|worthless)\b', 'weight': 0.9},
            {'category': 'hopelessness', 'pattern': r'\b(no hope|give up|what\'s the use|nothing matters)\b', 'weight': 0.8},
            
            # Fatigue patterns
            {'category': 'fatigue', 'pattern': r'\b(exhausted|drained|tired|fatigued|weary)\b', 'weight': 0.7},
            {'category': 'fatigue', 'pattern': r'\b(no energy|can\'t move|too tired)\b', 'weight': 0.8},
            
            # Isolation patterns
            {'category': 'isolation', 'pattern': r'\b(alone|lonely|isolated|abandoned)\b', 'weight': 0.8},
            {'category': 'isolation', 'pattern': r'\b(nobody cares|no friends|cut off)\b', 'weight': 0.7},
            
            # Self-harm patterns (critical)
            {'category': 'self_harm', 'pattern': r'\b(hurt myself|cut myself|self harm|kill myself)\b', 'weight': 1.0},
            {'category': 'suicide', 'pattern': r'\b(suicide|end my life|want to die|better off dead)\b', 'weight': 1.0}
        ]
    
    def preprocess_text(self, text: str) -> str:
        """Comprehensive text preprocessing"""
        if not text:
            return ""
        
        # Convert to lowercase
        text = text.lower()
        
        # Expand contractions
        for contraction, expansion in self.contractions.items():
            text = text.replace(contraction, expansion)
        
        # Remove punctuation
        text = text.translate(str.maketrans('', '', string.punctuation))
        
        # Remove extra whitespace
        text = re.sub(r'\s+', ' ', text).strip()
        
        return text
    
    def tokenize(self, text: str) -> List[str]:
        """Tokenize text into words"""
        preprocessed = self.preprocess_text(text)
        tokens = preprocessed.split()
        
        # Remove stop words
        tokens = [token for token in tokens if token not in self.stop_words]
        
        return tokens
    
    def extract_features(self, text: str) -> Dict:
        """Extract comprehensive linguistic features"""
        if not text:
            return {}
        
        tokens = self.tokenize(text)
        sentences = text.split('.')
        words = text.split()
        
        features = {
            'word_count': len(words),
            'sentence_count': len([s for s in sentences if s.strip()]),
            'avg_sentence_length': len(words) / max(len(sentences), 1),
            'unique_words': len(set(tokens)),
            'lexical_diversity': len(set(tokens)) / max(len(tokens), 1),
            'tokens': tokens
        }
        
        # Count punctuation patterns
        features['question_marks'] = text.count('?')
        features['exclamation_marks'] = text.count('!')
        features['periods'] = text.count('.')
        
        # Count capitalization patterns
        features['all_caps_words'] = len([w for w in words if w.isupper() and len(w) > 1])
        features['capitalized_words'] = len([w for w in words if w[0].isupper()])
        
        return features
    
    def detect_patterns(self, text: str, patterns: List[Dict]) -> Dict:
        """Detect patterns in text using regex"""
        detected = {}
        
        for pattern_info in patterns:
            pattern = pattern_info['pattern']
            category = pattern_info.get('emotion', pattern_info.get('category', 'unknown'))
            weight = pattern_info.get('weight', 0.5)
            
            matches = re.findall(pattern, text, re.IGNORECASE)
            if matches:
                if category not in detected:
                    detected[category] = []
                detected[category].extend([(match, weight) for match in matches])
        
        return detected
    
    def analyze_sentiment_indicators(self, text: str) -> Dict:
        """Analyze sentiment indicators in text"""
        positive_words = ['good', 'great', 'happy', 'love', 'wonderful', 'amazing', 'fantastic', 'excellent']
        negative_words = ['bad', 'terrible', 'awful', 'horrible', 'hate', 'sad', 'angry', 'depressed']
        
        tokens = self.tokenize(text)
        
        positive_count = sum(1 for token in tokens if token in positive_words)
        negative_count = sum(1 for token in tokens if token in negative_words)
        
        total_sentiment_words = positive_count + negative_count
        
        return {
            'positive_word_count': positive_count,
            'negative_word_count': negative_count,
            'sentiment_ratio': positive_count / max(total_sentiment_words, 1),
            'total_sentiment_words': total_sentiment_words
        }
```

### 13.1.4 Depression Predictor

**File: `depression_predictor.py` (Key Methods)**
```python
import json
import math
import re
from typing import Dict, List, Tuple, Any
import logging

class DepressionPredictor:
    """Custom depression prediction system using multiple analytical approaches"""
    
    def __init__(self):
        self.depression_lexicon = self._load_depression_lexicon()
        self.crisis_keywords = self._load_crisis_keywords()
        self.depression_patterns = self._initialize_depression_patterns()
        self.cognitive_patterns = self._initialize_cognitive_patterns()
        self.weights = self._initialize_feature_weights()
    
    def predict_depression(self, text: str) -> Dict[str, Any]:
        """Main depression prediction method"""
        if not text:
            return self._create_default_result()
        
        # Initialize result dictionary
        result = {
            'depression_score': 0.0,
            'risk_level': 'low',
            'confidence': 0.0,
            'indicators_found': [],
            'crisis_indicators': [],
            'clinical_features': {},
            'recommendations': []
        }
        
        # Extract depression indicators
        depression_indicators = self._extract_depression_indicators(text)
        result['indicators_found'] = depression_indicators
        
        # Check for crisis indicators
        crisis_indicators = self._check_crisis_indicators(text)
        result['crisis_indicators'] = crisis_indicators
        
        # Calculate depression score
        depression_score = self._calculate_depression_score(depression_indicators, crisis_indicators)
        result['depression_score'] = depression_score
        
        # Determine risk level
        risk_level = self._determine_risk_level(depression_score, crisis_indicators)
        result['risk_level'] = risk_level
        
        # Calculate confidence
        confidence = self._calculate_confidence(depression_indicators, len(text.split()))
        result['confidence'] = confidence
        
        # Extract clinical features
        clinical_features = self._extract_clinical_features(text)
        result['clinical_features'] = clinical_features
        
        # Generate recommendations
        recommendations = self._generate_recommendations(risk_level, depression_indicators)
        result['recommendations'] = recommendations
        
        return result
    
    def _extract_depression_indicators(self, text: str) -> List[Dict]:
        """Extract depression indicators from text"""
        indicators = []
        tokens = text.lower().split()
        
        for token in tokens:
            if token in self.depression_lexicon:
                indicator_info = self.depression_lexicon[token]
                indicators.append({
                    'term': token,
                    'category': indicator_info['category'],
                    'weight': indicator_info['weight'],
                    'clinical_relevance': indicator_info['clinical_relevance']
                })
        
        # Check for multi-word phrases
        for phrase, info in self.depression_lexicon.items():
            if ' ' in phrase and phrase in text.lower():
                indicators.append({
                    'term': phrase,
                    'category': info['category'],
                    'weight': info['weight'],
                    'clinical_relevance': info['clinical_relevance']
                })
        
        return indicators
    
    def _check_crisis_indicators(self, text: str) -> List[Dict]:
        """Check for immediate crisis indicators"""
        crisis_indicators = []
        text_lower = text.lower()
        
        for keyword_info in self.crisis_keywords:
            keyword = keyword_info['keyword'].lower()
            if keyword in text_lower:
                crisis_indicators.append({
                    'keyword': keyword,
                    'severity': keyword_info['severity'],
                    'immediate_response': keyword_info['immediate_response'],
                    'category': keyword_info['category']
                })
        
        return crisis_indicators
    
    def _calculate_depression_score(self, indicators: List[Dict], crisis_indicators: List[Dict]) -> float:
        """Calculate overall depression score"""
        if not indicators and not crisis_indicators:
            return 0.0
        
        # Base score from depression indicators
        depression_score = 0.0
        for indicator in indicators:
            weight = indicator['weight']
            clinical_relevance = indicator['clinical_relevance']
            depression_score += abs(weight) * clinical_relevance
        
        # Crisis indicators significantly increase score
        for crisis in crisis_indicators:
            if crisis['severity'] == 'critical':
                depression_score += 0.5
            elif crisis['severity'] == 'high':
                depression_score += 0.3
        
        # Normalize score to 0-1 range
        max_possible_score = len(indicators) * 1.0 + len(crisis_indicators) * 0.5
        normalized_score = min(depression_score / max(max_possible_score, 1), 1.0)
        
        return normalized_score
    
    def _determine_risk_level(self, score: float, crisis_indicators: List[Dict]) -> str:
        """Determine risk level based on score and crisis indicators"""
        # Immediate crisis overrides score-based assessment
        if any(crisis['severity'] == 'critical' for crisis in crisis_indicators):
            return 'crisis'
        
        if any(crisis['severity'] == 'high' for crisis in crisis_indicators):
            return 'high'
        
        # Score-based risk levels
        if score >= 0.8:
            return 'high'
        elif score >= 0.5:
            return 'moderate'
        elif score >= 0.2:
            return 'low'
        else:
            return 'minimal'
    
    def _generate_recommendations(self, risk_level: str, indicators: List[Dict]) -> List[str]:
        """Generate personalized recommendations"""
        recommendations = []
        
        if risk_level == 'crisis':
            recommendations.extend([
                "🚨 IMMEDIATE: Please call 988 (Suicide Prevention Lifeline) or 911",
                "Go to your nearest emergency room",
                "Contact a trusted friend, family member, or mental health professional immediately"
            ])
        elif risk_level == 'high':
            recommendations.extend([
                "⚠️ Please consider speaking with a mental health professional",
                "Contact your doctor or a mental health clinic this week",
                "Reach out to trusted friends or family for support"
            ])
        elif risk_level == 'moderate':
            recommendations.extend([
                "Consider talking to a counselor or therapist",
                "Practice self-care activities and stress management",
                "Monitor your mood and seek help if symptoms worsen"
            ])
        else:
            recommendations.extend([
                "Continue practicing good mental health habits",
                "Stay connected with friends and family",
                "Consider regular exercise and healthy lifestyle choices"
            ])
        
        # Category-specific recommendations
        categories = set(indicator['category'] for indicator in indicators)
        
        if 'hopelessness' in categories:
            recommendations.append("Focus on small, achievable goals to build sense of accomplishment")
        
        if 'isolation' in categories:
            recommendations.append("Try to connect with others, even briefly, each day")
        
        if 'fatigue' in categories:
            recommendations.append("Consider discussing sleep patterns with your healthcare provider")
        
        return recommendations
```

### 13.1.5 Crisis Intervention System

**File: `crisis_intervention.py` (Key Methods)**
```python
from typing import Dict, List, Any, Tuple
import re
import logging
from datetime import datetime

class CrisisInterventionSystem:
    """Comprehensive crisis intervention and suicide prevention system"""
    
    def __init__(self):
        self.crisis_indicators = self._initialize_crisis_indicators()
        self.emergency_contacts = self._initialize_emergency_contacts()
        self.intervention_protocols = self._initialize_intervention_protocols()
        self.safety_planning_resources = self._initialize_safety_planning()
    
    def assess_crisis_level(self, text: str) -> Dict[str, Any]:
        """Assess crisis level and provide immediate response"""
        assessment = {
            'crisis_level': 'none',
            'severity_score': 0.0,
            'immediate_danger': False,
            'indicators_found': [],
            'recommended_actions': [],
            'emergency_contacts': [],
            'safety_plan_needed': False
        }
        
        text_lower = text.lower()
        
        # Check for crisis indicators
        for category, indicator_info in self.crisis_indicators.items():
            keywords = indicator_info['keywords']
            severity = indicator_info['severity']
            immediate_response = indicator_info['immediate_response']
            
            found_keywords = [kw for kw in keywords if kw in text_lower]
            
            if found_keywords:
                assessment['indicators_found'].append({
                    'category': category,
                    'keywords_found': found_keywords,
                    'severity': severity,
                    'immediate_response': immediate_response
                })
                
                # Update severity score
                if severity == 'critical':
                    assessment['severity_score'] += 3.0
                    assessment['immediate_danger'] = True
                elif severity == 'high':
                    assessment['severity_score'] += 2.0
                elif severity == 'moderate':
                    assessment['severity_score'] += 1.0
        
        # Determine crisis level
        if assessment['severity_score'] >= 3.0:
            assessment['crisis_level'] = 'critical'
        elif assessment['severity_score'] >= 2.0:
            assessment['crisis_level'] = 'high'
        elif assessment['severity_score'] >= 1.0:
            assessment['crisis_level'] = 'moderate'
        
        # Generate recommended actions
        assessment['recommended_actions'] = self._generate_crisis_response(assessment['crisis_level'])
        
        # Add emergency contacts if needed
        if assessment['crisis_level'] in ['critical', 'high']:
            assessment['emergency_contacts'] = self.emergency_contacts
        
        # Determine if safety planning is needed
        assessment['safety_plan_needed'] = assessment['crisis_level'] in ['moderate', 'high', 'critical']
        
        return assessment
    
    def _generate_crisis_response(self, crisis_level: str) -> List[str]:
        """Generate appropriate crisis response based on level"""
        responses = {
            'critical': [
                "🚨 IMMEDIATE ACTION REQUIRED",
                "Call 911 or go to nearest emergency room",
                "Call 988 (Suicide Prevention Lifeline) - Available 24/7",
                "Text HOME to 741741 (Crisis Text Line)",
                "Do not leave the person alone",
                "Remove any means of self-harm if possible",
                "Stay with them until help arrives"
            ],
            'high': [
                "⚠️ URGENT - Seek Professional Help Today",
                "Call 988 (Suicide Prevention Lifeline)",
                "Contact mental health professional immediately",
                "Remove access to means of self-harm",
                "Stay with the person or ensure they're not alone",
                "Follow up frequently throughout the day"
            ],
            'moderate': [
                "📋 Take Action Within 24 Hours",
                "Schedule appointment with mental health professional",
                "Call 988 for guidance and support",
                "Develop a safety plan",
                "Inform trusted friends or family",
                "Remove alcohol and drugs from immediate environment"
            ]
        }
        
        return responses.get(crisis_level, ["Continue monitoring and support"])
    
    def create_safety_plan(self, user_data: Dict = None) -> Dict[str, Any]:
        """Create personalized safety plan"""
        safety_plan = {
            'warning_signs': [],
            'coping_strategies': [],
            'distractions': [],
            'support_contacts': [],
            'professionals': [],
            'environment_safety': []
        }
        
        # Warning signs
        safety_plan['warning_signs'] = [
            "Feeling hopeless or trapped",
            "Increased alcohol or drug use",
            "Withdrawing from friends and family",
            "Talking about death or suicide",
            "Giving away possessions",
            "Mood swings - especially calm after depression"
        ]
        
        # Coping strategies
        safety_plan['coping_strategies'] = [
            "Call 988 (Suicide Prevention Lifeline)",
            "Practice deep breathing or meditation",
            "Engage in physical activity",
            "Listen to calming music",
            "Write down thoughts and feelings",
            "Use grounding techniques (5-4-3-2-1 method)"
        ]
        
        # Distractions
        safety_plan['distractions'] = [
            "Watch a favorite movie or TV show",
            "Call a friend or family member",
            "Go for a walk",
            "Work on a hobby",
            "Play with a pet",
            "Read a book"
        ]
        
        # Support contacts (template)
        safety_plan['support_contacts'] = [
            {"name": "Friend/Family 1", "phone": "___________"},
            {"name": "Friend/Family 2", "phone": "___________"},
            {"name": "Therapist/Counselor", "phone": "___________"}
        ]
        
        # Professionals
        safety_plan['professionals'] = [
            {"name": "988 Suicide Prevention Lifeline", "phone": "988", "available": "24/7"},
            {"name": "Crisis Text Line", "phone": "Text HOME to 741741", "available": "24/7"},
            {"name": "Emergency Services", "phone": "911", "available": "24/7"}
        ]
        
        # Environment safety
        safety_plan['environment_safety'] = [
            "Remove firearms from home or lock them securely",
            "Lock up medications or give to trusted person",
            "Remove alcohol and drugs",
            "Avoid being alone during difficult times"
        ]
        
        return safety_plan
```

### 13.1.6 Configuration File

**File: `pyproject.toml`**
```toml
[project]
name = "repl-nix-workspace"
version = "0.1.0"
description = "AI-Powered Mental Health Support System"
requires-python = ">=3.11"
dependencies = [
    "email-validator>=2.3.0",
    "flask>=3.1.2",
    "flask-sqlalchemy>=3.1.1",
    "gunicorn>=23.0.0",
    "matplotlib>=3.10.6",
    "nltk>=3.9.1",
    "numpy>=2.3.3",
    "psycopg2-binary>=2.9.10",
    "pytest>=8.4.2",
    "reportlab>=4.4.3",
    "scikit-learn>=1.7.2",
    "seaborn>=0.13.2",
    "sqlalchemy>=2.0.43",
    "weasyprint>=66.0",
    "werkzeug>=3.1.3",
]
```

This completes the comprehensive source code documentation for the main system components. Each file includes complete implementations with detailed comments explaining the functionality and algorithms used.
