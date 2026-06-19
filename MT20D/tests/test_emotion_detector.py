"""
Test suite for Emotion Detector functionality
Tests emotion detection algorithms and lexicon-based analysis
"""

import pytest
import sys
import os
from unittest.mock import patch, MagicMock

# Add parent directory to path to import modules
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from emotion_detector import EmotionDetector


class TestEmotionDetector:
    """Test cases for EmotionDetector class"""
    
    @pytest.fixture
    def emotion_detector(self):
        """Create EmotionDetector instance for testing"""
        return EmotionDetector()
    
    def test_initialization(self, emotion_detector):
        """Test that EmotionDetector initializes correctly"""
        assert emotion_detector is not None
        assert hasattr(emotion_detector, 'emotion_lexicon')
        assert hasattr(emotion_detector, 'emotion_patterns')
        assert hasattr(emotion_detector, 'intensity_modifiers')
        assert hasattr(emotion_detector, 'negation_words')
        
        # Test that data structures are populated
        assert len(emotion_detector.emotion_lexicon) > 0
        assert len(emotion_detector.emotion_patterns) > 0
        assert len(emotion_detector.intensity_modifiers) > 0
        assert len(emotion_detector.negation_words) > 0
    
    def test_load_emotion_lexicon_fallback(self):
        """Test that default lexicon is created when database fails"""
        with patch('emotion_detector.EmotionLexicon') as mock_lexicon:
            # Simulate database error
            mock_lexicon.query.all.side_effect = Exception("Database error")
            
            detector = EmotionDetector()
            # Should fallback to default lexicon
            assert len(detector.emotion_lexicon) > 0
            assert 'happy' in detector.emotion_lexicon
            assert 'sad' in detector.emotion_lexicon
    
    def test_create_default_lexicon(self, emotion_detector):
        """Test default lexicon creation"""
        lexicon = emotion_detector._create_default_lexicon()
        
        # Should contain all major emotions
        emotions = ['joy', 'sadness', 'anger', 'fear', 'disgust', 'surprise']
        for emotion in emotions:
            # Find at least one word for each emotion
            found = False
            for word, emotion_scores in lexicon.items():
                if emotion in emotion_scores:
                    found = True
                    break
            assert found, f"No words found for emotion: {emotion}"
        
        # Test specific words
        assert 'happy' in lexicon
        assert 'joy' in lexicon['happy']
        assert 'sad' in lexicon
        assert 'sadness' in lexicon['sad']
    
    def test_detect_emotions_basic(self, emotion_detector):
        """Test basic emotion detection"""
        # Test positive text
        positive_text = "I am very happy and excited today!"
        emotions = emotion_detector.detect_emotions(positive_text)
        
        assert isinstance(emotions, dict)
        assert len(emotions) == 6  # All six emotions
        assert all(0 <= score <= 1 for score in emotions.values())
        assert emotions['joy'] > emotions['sadness']
        
        # Test negative text
        negative_text = "I feel so sad and depressed"
        emotions = emotion_detector.detect_emotions(negative_text)
        assert emotions['sadness'] > emotions['joy']
    
    def test_detect_emotions_empty(self, emotion_detector):
        """Test emotion detection with empty input"""
        emotions = emotion_detector.detect_emotions("")
        assert all(score == 0.0 for score in emotions.values())
        
        emotions = emotion_detector.detect_emotions(None)
        assert all(score == 0.0 for score in emotions.values())
    
    def test_detect_emotions_intensity_modifiers(self, emotion_detector):
        """Test that intensity modifiers affect emotion scores"""
        base_text = "I am happy"
        intensified_text = "I am very happy"
        diminished_text = "I am slightly happy"
        
        base_emotions = emotion_detector.detect_emotions(base_text)
        intensified_emotions = emotion_detector.detect_emotions(intensified_text)
        diminished_emotions = emotion_detector.detect_emotions(diminished_text)
        
        # Intensified should be higher than base
        assert intensified_emotions['joy'] > base_emotions['joy']
        # Diminished should be lower than base
        assert diminished_emotions['joy'] < base_emotions['joy']
    
    def test_detect_emotions_negation(self, emotion_detector):
        """Test that negation affects emotion detection"""
        positive_text = "I am happy"
        negated_text = "I am not happy"
        
        positive_emotions = emotion_detector.detect_emotions(positive_text)
        negated_emotions = emotion_detector.detect_emotions(negated_text)
        
        # Negation should reduce positive emotions
        assert negated_emotions['joy'] < positive_emotions['joy']
    
    def test_detect_emotion_patterns(self, emotion_detector):
        """Test pattern-based emotion detection"""
        # Test joy patterns
        joy_text = "I feel great! This is the best day ever!!!"
        pattern_scores = emotion_detector._detect_emotion_patterns(joy_text)
        assert pattern_scores['joy'] > 0
        
        # Test sadness patterns
        sad_text = "I feel so sad and want to cry"
        pattern_scores = emotion_detector._detect_emotion_patterns(sad_text)
        assert pattern_scores['sadness'] > 0
        
        # Test anger patterns
        anger_text = "I am so angry and pissed off!"
        pattern_scores = emotion_detector._detect_emotion_patterns(anger_text)
        assert pattern_scores['anger'] > 0
    
    def test_get_dominant_emotion(self, emotion_detector):
        """Test dominant emotion identification"""
        # Test clear dominant emotion
        emotion_scores = {
            'joy': 0.8,
            'sadness': 0.1,
            'anger': 0.0,
            'fear': 0.0,
            'disgust': 0.0,
            'surprise': 0.0
        }
        
        dominant, score = emotion_detector.get_dominant_emotion(emotion_scores)
        assert dominant == 'joy'
        assert score == 0.8
        
        # Test low scores (should return neutral)
        low_scores = {emotion: 0.05 for emotion in emotion_scores.keys()}
        dominant, score = emotion_detector.get_dominant_emotion(low_scores)
        assert dominant == 'neutral'
    
    def test_get_dominant_emotion_empty(self, emotion_detector):
        """Test dominant emotion with empty scores"""
        dominant, score = emotion_detector.get_dominant_emotion({})
        assert dominant == 'neutral'
        assert score == 0.0
    
    def test_analyze_emotional_progression(self, emotion_detector):
        """Test emotional progression analysis across multiple texts"""
        texts = [
            "I am happy today",
            "Feeling a bit down now",
            "Very sad and depressed",
            "Getting better, feeling hopeful"
        ]
        
        progression = emotion_detector.analyze_emotional_progression(texts)
        
        assert isinstance(progression, dict)
        assert len(progression) == 6  # All emotions
        assert all(len(scores) == 4 for scores in progression.values())  # 4 texts
        
        # Should show progression in sadness then recovery
        sadness_scores = progression['sadness']
        assert sadness_scores[2] > sadness_scores[0]  # Peak sadness in third text
    
    def test_get_emotion_summary(self, emotion_detector):
        """Test emotion summary generation"""
        # Test high intensity emotions
        emotion_scores = {
            'joy': 0.1,
            'sadness': 0.8,
            'anger': 0.2,
            'fear': 0.3,
            'disgust': 0.1,
            'surprise': 0.0
        }
        
        summary = emotion_detector.get_emotion_summary(emotion_scores)
        
        assert 'dominant_emotion' in summary
        assert 'intensity_level' in summary
        assert 'emotional_complexity' in summary
        assert 'description' in summary
        
        assert summary['dominant_emotion'] == 'sadness'
        assert summary['intensity_level'] in ['low', 'moderate', 'high', 'very high']
        assert isinstance(summary['emotional_complexity'], int)
        assert isinstance(summary['description'], str)
        assert len(summary['description']) > 0
    
    def test_get_emotion_summary_low_intensity(self, emotion_detector):
        """Test emotion summary with low intensity emotions"""
        low_scores = {emotion: 0.05 for emotion in ['joy', 'sadness', 'anger', 'fear', 'disgust', 'surprise']}
        summary = emotion_detector.get_emotion_summary(low_scores)
        
        assert summary['intensity_level'] == 'low'
        assert 'neutral' in summary['description'].lower()
    
    def test_generate_emotion_description(self, emotion_detector):
        """Test emotion description generation"""
        # Test various emotions and intensities
        test_cases = [
            ('joy', 0.8, 0.9, 'positive'),
            ('sadness', 0.7, 0.8, 'melancholic'),
            ('anger', 0.6, 0.7, 'frustrated'),
            ('fear', 0.5, 0.6, 'anxious'),
            ('neutral', 0.05, 0.1, 'neutral')
        ]
        
        for emotion, max_score, total_intensity, expected_word in test_cases:
            description = emotion_detector._generate_emotion_description(emotion, max_score, total_intensity)
            assert isinstance(description, str)
            assert len(description) > 0
            if emotion != 'neutral':
                assert expected_word in description.lower()
    
    def test_real_world_emotion_detection(self, emotion_detector):
        """Test with realistic emotional text samples"""
        test_samples = [
            {
                'text': "I'm absolutely thrilled! This is the best news ever! I can't contain my excitement!",
                'expected_dominant': 'joy',
                'expected_high': ['joy']
            },
            {
                'text': "I feel so hopeless and empty. Nothing brings me joy anymore. I just want to cry.",
                'expected_dominant': 'sadness',
                'expected_high': ['sadness']
            },
            {
                'text': "I'm furious about this situation! This makes me so angry I could scream!",
                'expected_dominant': 'anger',
                'expected_high': ['anger']
            },
            {
                'text': "I'm terrified about the upcoming surgery. I can't stop worrying about what might go wrong.",
                'expected_dominant': 'fear',
                'expected_high': ['fear']
            },
            {
                'text': "This food is absolutely disgusting. I feel sick just looking at it.",
                'expected_dominant': 'disgust',
                'expected_high': ['disgust']
            },
            {
                'text': "Wow! I never expected that to happen! What a surprise!",
                'expected_dominant': 'surprise',
                'expected_high': ['surprise']
            }
        ]
        
        for sample in test_samples:
            emotions = emotion_detector.detect_emotions(sample['text'])
            dominant, _ = emotion_detector.get_dominant_emotion(emotions)
            
            assert dominant == sample['expected_dominant'], f"Failed for text: {sample['text']}"
            
            # Check that expected emotions are high
            for expected_emotion in sample['expected_high']:
                assert emotions[expected_emotion] > 0.2, f"Low {expected_emotion} score for: {sample['text']}"
    
    def test_mixed_emotions(self, emotion_detector):
        """Test detection of mixed emotional states"""
        mixed_text = "I'm happy about the promotion but scared about the new responsibilities and angry at how long it took."
        
        emotions = emotion_detector.detect_emotions(mixed_text)
        
        # Should detect multiple emotions
        assert emotions['joy'] > 0.1  # Happy about promotion
        assert emotions['fear'] > 0.1  # Scared about responsibilities
        assert emotions['anger'] > 0.1  # Angry about timing
        
        # Should show emotional complexity
        summary = emotion_detector.get_emotion_summary(emotions)
        assert summary['emotional_complexity'] >= 3
    
    def test_contextual_emotion_detection(self, emotion_detector):
        """Test emotion detection with context-dependent phrases"""
        # Same phrase in different contexts
        base_phrase = "I feel"
        
        contexts = [
            (f"{base_phrase} amazing and wonderful", 'joy'),
            (f"{base_phrase} terrible and hopeless", 'sadness'),
            (f"{base_phrase} furious and outraged", 'anger'),
            (f"{base_phrase} anxious and worried", 'fear')
        ]
        
        for text, expected_emotion in contexts:
            emotions = emotion_detector.detect_emotions(text)
            dominant, _ = emotion_detector.get_dominant_emotion(emotions)
            
            assert dominant == expected_emotion or emotions[expected_emotion] > 0.2, \
                f"Failed to detect {expected_emotion} in: {text}"
    
    def test_intensity_progression(self, emotion_detector):
        """Test emotion intensity progression"""
        intensity_levels = [
            "I am happy",
            "I am quite happy", 
            "I am very happy",
            "I am extremely happy",
            "I am absolutely ecstatic"
        ]
        
        scores = []
        for text in intensity_levels:
            emotions = emotion_detector.detect_emotions(text)
            scores.append(emotions['joy'])
        
        # Scores should generally increase with intensity
        for i in range(1, len(scores)):
            # Allow some tolerance for slight variations
            assert scores[i] >= scores[i-1] * 0.8, f"Intensity not increasing properly at level {i}"
    
    def test_negation_context(self, emotion_detector):
        """Test complex negation scenarios"""
        negation_tests = [
            ("I am not sad", 'sadness', 'decrease'),
            ("I am not happy", 'joy', 'decrease'),
            ("I am not afraid", 'fear', 'decrease'),
            ("I am never angry", 'anger', 'decrease')
        ]
        
        for negated_text, emotion, expected_change in negation_tests:
            # Get base text without negation
            base_text = negated_text.replace('not ', '').replace('never ', '')
            
            base_emotions = emotion_detector.detect_emotions(base_text)
            negated_emotions = emotion_detector.detect_emotions(negated_text)
            
            if expected_change == 'decrease':
                assert negated_emotions[emotion] < base_emotions[emotion], \
                    f"Negation failed for: {negated_text}"
    
    def test_performance_large_text(self, emotion_detector):
        """Test performance with large text input"""
        # Create large emotional text
        large_text = "I am very happy and excited about this wonderful opportunity! " * 500
        
        # Should complete without errors
        emotions = emotion_detector.detect_emotions(large_text)
        assert emotions is not None
        assert len(emotions) == 6
        assert emotions['joy'] > 0
    
    def test_edge_cases_emotion_detection(self, emotion_detector):
        """Test various edge cases"""
        edge_cases = [
            "",  # Empty string
            "   ",  # Whitespace only
            "123 456 789",  # Numbers only
            "!!! ??? ...",  # Punctuation only
            "a",  # Single character
            "I",  # Single word
            "😊😢😡",  # Emojis (should handle gracefully)
        ]
        
        for text in edge_cases:
            emotions = emotion_detector.detect_emotions(text)
            assert isinstance(emotions, dict)
            assert len(emotions) == 6
            assert all(0 <= score <= 1 for score in emotions.values())
    
    def test_consistency(self, emotion_detector):
        """Test that emotion detection is consistent across multiple runs"""
        test_text = "I am feeling very happy and excited about this wonderful day!"
        
        # Run detection multiple times
        results = []
        for _ in range(5):
            emotions = emotion_detector.detect_emotions(test_text)
            results.append(emotions)
        
        # Results should be identical (deterministic)
        for i in range(1, len(results)):
            for emotion in results[0]:
                assert abs(results[0][emotion] - results[i][emotion]) < 0.001, \
                    f"Inconsistent results for emotion: {emotion}"
    
    def test_emotion_lexicon_coverage(self, emotion_detector):
        """Test that emotion lexicon has good coverage"""
        lexicon = emotion_detector.emotion_lexicon
        
        # Should have words for all major emotions
        emotions_found = set()
        for word, emotion_scores in lexicon.items():
            emotions_found.update(emotion_scores.keys())
        
        required_emotions = {'joy', 'sadness', 'anger', 'fear', 'disgust', 'surprise'}
        assert required_emotions.issubset(emotions_found), \
            f"Missing emotions in lexicon: {required_emotions - emotions_found}"
        
        # Should have reasonable number of words
        assert len(lexicon) >= 50, "Lexicon seems too small"
        
        # Words should have valid intensity scores
        for word, emotion_scores in lexicon.items():
            for emotion, intensity in emotion_scores.items():
                assert 0 <= intensity <= 1, f"Invalid intensity {intensity} for {word}:{emotion}"
