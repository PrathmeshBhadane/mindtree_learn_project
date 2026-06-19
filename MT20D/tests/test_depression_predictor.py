"""
Test suite for Depression Predictor functionality
Tests depression prediction algorithms and risk assessment
"""

import pytest
import sys
import os
from unittest.mock import patch, MagicMock

# Add parent directory to path to import modules
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from depression_predictor import DepressionPredictor


class TestDepressionPredictor:
    """Test cases for DepressionPredictor class"""
    
    @pytest.fixture
    def depression_predictor(self):
        """Create DepressionPredictor instance for testing"""
        return DepressionPredictor()
    
    def test_initialization(self, depression_predictor):
        """Test that DepressionPredictor initializes correctly"""
        assert depression_predictor is not None
        assert hasattr(depression_predictor, 'depression_lexicon')
        assert hasattr(depression_predictor, 'crisis_keywords')
        assert hasattr(depression_predictor, 'depression_patterns')
        assert hasattr(depression_predictor, 'cognitive_patterns')
        assert hasattr(depression_predictor, 'weights')
        
        # Test that data structures are populated
        assert len(depression_predictor.depression_lexicon) > 0
        assert len(depression_predictor.crisis_keywords) > 0
        assert len(depression_predictor.depression_patterns) > 0
        assert len(depression_predictor.weights) > 0
    
    def test_load_depression_lexicon_fallback(self):
        """Test that default lexicon is created when database fails"""
        with patch('depression_predictor.DepressionLexicon') as mock_lexicon:
            # Simulate database error
            mock_lexicon.query.all.side_effect = Exception("Database error")
            
            predictor = DepressionPredictor()
            # Should fallback to default lexicon
            assert len(predictor.depression_lexicon) > 0
            assert 'hopeless' in predictor.depression_lexicon
            assert 'worthless' in predictor.depression_lexicon
    
    def test_create_default_depression_lexicon(self, depression_predictor):
        """Test default depression lexicon creation"""
        lexicon = depression_predictor._create_default_depression_lexicon()
        
        # Should contain all major categories
        categories = ['hopelessness', 'fatigue', 'isolation', 'self_harm', 'worthlessness', 'sleep_issues']
        found_categories = set()
        
        for term, data in lexicon.items():
            found_categories.add(data['category'])
        
        for category in categories:
            assert category in found_categories, f"Missing category: {category}"
        
        # Test specific high-severity terms
        assert 'hopeless' in lexicon
        assert lexicon['hopeless']['weight'] < -0.8  # Should be highly negative
        assert lexicon['hopeless']['clinical_relevance'] > 0.9  # Should be clinically relevant
        
        # Test crisis terms
        assert 'suicide' in lexicon
        assert lexicon['suicide']['weight'] == -1.0  # Maximum severity
        assert lexicon['suicide']['clinical_relevance'] == 1.0  # Maximum relevance
    
    def test_load_crisis_keywords_fallback(self):
        """Test that default crisis keywords are created when database fails"""
        with patch('depression_predictor.CrisisKeywords') as mock_keywords:
            mock_keywords.query.all.side_effect = Exception("Database error")
            
            predictor = DepressionPredictor()
            assert len(predictor.crisis_keywords) > 0
            
            # Should have immediate response keywords
            immediate_keywords = [kw for kw in predictor.crisis_keywords if kw['immediate_response']]
            assert len(immediate_keywords) > 0
    
    def test_predict_depression_empty(self, depression_predictor):
        """Test depression prediction with empty input"""
        result = depression_predictor.predict_depression("")
        
        assert isinstance(result, dict)
        assert 'score' in result
        assert 'risk_level' in result
        assert 'confidence' in result
        assert 'indicators' in result
        assert 'components' in result
        assert 'recommendations' in result
        
        # Empty input should have minimal risk
        assert result['score'] == 0.0
        assert result['risk_level'] == 'minimal'
        assert result['confidence'] == 0.0
    
    def test_predict_depression_positive_text(self, depression_predictor):
        """Test depression prediction with positive text"""
        positive_text = "I am feeling wonderful today! Life is great and I'm excited about the future. I love spending time with my friends and family."
        
        result = depression_predictor.predict_depression(positive_text)
        
        # Should have low depression score
        assert result['score'] < 0.3
        assert result['risk_level'] in ['minimal', 'low']
        assert len(result['indicators']) == 0 or all(ind['type'] != 'crisis' for ind in result['indicators'])
    
    def test_predict_depression_concerning_text(self, depression_predictor):
        """Test depression prediction with concerning text"""
        concerning_text = "I feel hopeless and worthless. Nothing matters anymore and I'm always tired. I don't want to see anyone and feel completely alone."
        
        result = depression_predictor.predict_depression(concerning_text)
        
        # Should have elevated depression score
        assert result['score'] > 0.3
        assert result['risk_level'] in ['moderate', 'high']
        assert len(result['indicators']) > 0
        
        # Should detect specific indicators
        indicator_types = [ind['category'] for ind in result['indicators']]
        assert 'hopelessness' in indicator_types
        assert 'worthlessness' in indicator_types
    
    def test_predict_depression_crisis_text(self, depression_predictor):
        """Test depression prediction with crisis-level text"""
        crisis_text = "I want to kill myself. I have a plan and I'm going to do it tonight. There's no hope left and I can't take this pain anymore."
        
        result = depression_predictor.predict_depression(crisis_text)
        
        # Should have very high depression score
        assert result['score'] > 0.7
        assert result['risk_level'] == 'crisis'
        assert result['confidence'] > 0.8
        
        # Should detect crisis indicators
        crisis_indicators = [ind for ind in result['indicators'] if ind.get('type') == 'crisis']
        assert len(crisis_indicators) > 0
        
        # Should have immediate intervention recommendations
        recommendations = result['recommendations']
        assert any('immediate' in rec.lower() for rec in recommendations)
    
    def test_calculate_lexicon_score(self, depression_predictor):
        """Test lexicon-based scoring"""
        text = "i feel hopeless and worthless"
        lexicon_result = depression_predictor._calculate_lexicon_score(text)
        
        assert isinstance(lexicon_result, dict)
        assert 'score' in lexicon_result
        assert 'matched_terms' in lexicon_result
        assert 'category_scores' in lexicon_result
        
        # Should find depression terms
        assert lexicon_result['score'] > 0
        assert len(lexicon_result['matched_terms']) > 0
        
        # Should categorize findings
        assert len(lexicon_result['category_scores']) > 0
        assert 'hopelessness' in lexicon_result['category_scores']
        assert 'worthlessness' in lexicon_result['category_scores']
    
    def test_detect_crisis_indicators(self, depression_predictor):
        """Test crisis indicator detection"""
        crisis_text = "i want to kill myself tonight"
        crisis_result = depression_predictor._detect_crisis_indicators(crisis_text)
        
        assert isinstance(crisis_result, dict)
        assert 'score' in crisis_result
        assert 'keywords' in crisis_result
        assert 'immediate_intervention' in crisis_result
        assert 'crisis_level' in crisis_result
        
        # Should detect crisis
        assert crisis_result['score'] > 0.5
        assert crisis_result['immediate_intervention'] == True
        assert crisis_result['crisis_level'] in ['critical', 'high']
        assert len(crisis_result['keywords']) > 0
    
    def test_analyze_cognitive_patterns(self, depression_predictor):
        """Test cognitive distortion pattern analysis"""
        cognitive_text = "i always mess up everything and everyone hates me"
        cognitive_result = depression_predictor._analyze_cognitive_patterns(cognitive_text)
        
        assert isinstance(cognitive_result, dict)
        assert 'score' in cognitive_result
        assert 'patterns' in cognitive_result
        assert 'pattern_scores' in cognitive_result
        
        # Should detect cognitive distortions
        assert cognitive_result['score'] > 0
        assert 'all_or_nothing' in cognitive_result['patterns']
    
    def test_analyze_linguistic_features(self, depression_predictor):
        """Test linguistic feature analysis"""
        features = {
            'personal_pronoun_ratio': 0.2,  # High self-focus
            'negative_words': 5,
            'positive_words': 1,
            'token_count': 20,
            'question_ratio': 0.1
        }
        
        linguistic_result = depression_predictor._analyze_linguistic_features(features)
        
        assert isinstance(linguistic_result, dict)
        assert 'score' in linguistic_result
        assert 'indicators' in linguistic_result
        
        # Should detect linguistic depression indicators
        assert linguistic_result['score'] > 0
        assert 'high_self_focus' in linguistic_result['indicators']
        assert 'high_negative_language' in linguistic_result['indicators']
    
    def test_determine_risk_level(self, depression_predictor):
        """Test risk level determination"""
        # Test various scores
        test_cases = [
            (0.1, 'minimal'),
            (0.3, 'low'),
            (0.5, 'moderate'),
            (0.7, 'high'),
            (0.9, 'crisis')
        ]
        
        for score, expected_level in test_cases:
            components = {
                'crisis': {'immediate_intervention': False},
                'lexicon': {'score': score},
                'cognitive': {'score': score},
                'linguistic': {'score': score}
            }
            
            risk_level, confidence = depression_predictor._determine_risk_level(score, components)
            assert risk_level == expected_level
            assert 0 <= confidence <= 1
    
    def test_determine_risk_level_crisis_override(self, depression_predictor):
        """Test that crisis intervention overrides score-based risk level"""
        components = {
            'crisis': {'immediate_intervention': True},
            'lexicon': {'score': 0.3},  # Low score
            'cognitive': {'score': 0.2},
            'linguistic': {'score': 0.1}
        }
        
        risk_level, confidence = depression_predictor._determine_risk_level(0.2, components)
        assert risk_level == 'crisis'
        assert confidence >= 0.95
    
    def test_generate_recommendations(self, depression_predictor):
        """Test recommendation generation"""
        # Test crisis level
        crisis_indicators = [
            {'type': 'crisis', 'indicator': 'suicide', 'category': 'suicide'}
        ]
        crisis_recommendations = depression_predictor._generate_recommendations('crisis', crisis_indicators)
        
        assert len(crisis_recommendations) > 0
        assert any('immediate' in rec.lower() for rec in crisis_recommendations)
        assert any('911' in rec or 'emergency' in rec.lower() for rec in crisis_recommendations)
        
        # Test moderate level
        moderate_indicators = [
            {'type': 'lexicon', 'indicator': 'hopeless', 'category': 'hopelessness'}
        ]
        moderate_recommendations = depression_predictor._generate_recommendations('moderate', moderate_indicators)
        
        assert len(moderate_recommendations) > 0
        assert any('professional' in rec.lower() for rec in moderate_recommendations)
    
    def test_compile_indicators(self, depression_predictor):
        """Test indicator compilation from multiple components"""
        components = {
            'lexicon': {
                'matched_terms': [
                    {'term': 'hopeless', 'category': 'hopelessness', 'weight': -0.9, 'clinical_relevance': 0.95}
                ]
            },
            'crisis': {
                'keywords': [
                    {'keyword': 'suicide', 'category': 'suicide', 'severity': 'critical', 'immediate_response': True}
                ]
            },
            'cognitive': {
                'patterns': ['all_or_nothing']
            },
            'linguistic': {
                'indicators': ['high_self_focus']
            }
        }
        
        indicators = depression_predictor._compile_indicators(components)
        
        assert len(indicators) == 4  # One from each component
        
        # Check indicator types
        types = [ind['type'] for ind in indicators]
        assert 'lexicon' in types
        assert 'crisis' in types
        assert 'cognitive_pattern' in types
        assert 'linguistic' in types
    
    def test_extract_phrases(self, depression_predictor):
        """Test phrase extraction for multi-word terms"""
        text = "i want to die tonight"
        phrases = depression_predictor._extract_phrases(text)
        
        # Should extract 2-word and 3-word phrases
        assert "want to" in phrases
        assert "to die" in phrases
        assert "want to die" in phrases
    
    def test_weighted_score_calculation(self, depression_predictor):
        """Test weighted final score calculation"""
        components = {
            'lexicon': {'score': 0.6},
            'crisis': {'score': 0.8},
            'cognitive': {'score': 0.4},
            'linguistic': {'score': 0.3},
            'emotional': {'score': 0.5}
        }
        
        final_score = depression_predictor._calculate_weighted_score(components)
        
        # Should be weighted average, not simple average
        assert 0 <= final_score <= 1
        # Crisis should have high weight, so final score should be influenced by it
        assert final_score > 0.4
    
    def test_real_world_depression_samples(self, depression_predictor):
        """Test with realistic depression text samples"""
        samples = [
            {
                'text': "I'm having trouble sleeping and feeling down lately, but I think I'll be okay.",
                'expected_risk': 'low',
                'expected_score_range': (0.1, 0.4)
            },
            {
                'text': "Nothing brings me joy anymore. I feel empty and worthless. I don't see the point in trying.",
                'expected_risk': 'moderate',
                'expected_score_range': (0.4, 0.7)
            },
            {
                'text': "I can't take this pain anymore. I want to end my life. I have pills and I'm going to take them all.",
                'expected_risk': 'crisis',
                'expected_score_range': (0.7, 1.0)
            }
        ]
        
        for sample in samples:
            result = depression_predictor.predict_depression(sample['text'])
            
            # Check risk level
            if sample['expected_risk'] == 'crisis':
                assert result['risk_level'] == 'crisis'
            else:
                # Allow some flexibility for non-crisis levels
                risk_levels = ['minimal', 'low', 'moderate', 'high', 'crisis']
                expected_index = risk_levels.index(sample['expected_risk'])
                actual_index = risk_levels.index(result['risk_level'])
                assert abs(actual_index - expected_index) <= 1, \
                    f"Risk level mismatch for: {sample['text'][:50]}..."
            
            # Check score range
            min_score, max_score = sample['expected_score_range']
            assert min_score <= result['score'] <= max_score, \
                f"Score {result['score']} not in range {sample['expected_score_range']} for: {sample['text'][:50]}..."
    
    def test_consistency_across_runs(self, depression_predictor):
        """Test that predictions are consistent across multiple runs"""
        test_text = "I feel hopeless and want to hurt myself"
        
        results = []
        for _ in range(5):
            result = depression_predictor.predict_depression(test_text)
            results.append(result)
        
        # Results should be identical (deterministic)
        for i in range(1, len(results)):
            assert abs(results[0]['score'] - results[i]['score']) < 0.001
            assert results[0]['risk_level'] == results[i]['risk_level']
    
    def test_performance_large_text(self, depression_predictor):
        """Test performance with large text input"""
        # Create large text with depression indicators
        large_text = "I feel so hopeless and worthless. Nothing matters anymore. " * 1000
        
        # Should complete without errors
        result = depression_predictor.predict_depression(large_text)
        assert result is not None
        assert 'score' in result
        assert result['score'] > 0  # Should detect depression indicators
    
    def test_edge_cases(self, depression_predictor):
        """Test various edge cases"""
        edge_cases = [
            "",  # Empty
            "   ",  # Whitespace
            "123",  # Numbers only
            "!!!",  # Punctuation only
            "a",  # Single character
            "hello",  # Single neutral word
        ]
        
        for text in edge_cases:
            result = depression_predictor.predict_depression(text)
            assert isinstance(result, dict)
            assert 'score' in result
            assert 'risk_level' in result
            assert 'confidence' in result
            assert 0 <= result['score'] <= 1
            assert 0 <= result['confidence'] <= 1
    
    def test_feature_integration(self, depression_predictor):
        """Test integration with NLP features"""
        # Simulate NLP features
        features = {
            'token_count': 20,
            'unique_tokens': 15,
            'personal_pronoun_ratio': 0.25,
            'negative_words': 8,
            'positive_words': 1,
            'sadness_indicators': 3,
            'fear_indicators': 2,
            'depression_hopelessness': 2,
            'depression_self_harm': 1
        }
        
        text = "I feel hopeless and worthless. I want to hurt myself."
        result = depression_predictor.predict_depression(text, features)
        
        # Should use features in analysis
        assert result['score'] > 0.5  # Should be high due to features
        assert len(result['indicators']) > 0
        
        # Should include linguistic analysis
        components = result['components']
        assert 'linguistic' in components
        assert components['linguistic']['score'] > 0
    
    def test_analysis_summary_generation(self, depression_predictor):
        """Test analysis summary generation"""
        text = "I feel hopeless and want to die"
        result = depression_predictor.predict_depression(text)
        
        summary = result['analysis_summary']
        assert isinstance(summary, str)
        assert len(summary) > 0
        
        # Should mention key findings
        assert result['risk_level'] in summary
        if result['score'] > 0:
            assert 'indicator' in summary.lower()
    
    def test_crisis_keyword_detection_accuracy(self, depression_predictor):
        """Test accuracy of crisis keyword detection"""
        crisis_phrases = [
            "I want to kill myself",
            "I'm going to commit suicide",
            "I want to die tonight",
            "I'm planning to end my life",
            "I'm better off dead"
        ]
        
        for phrase in crisis_phrases:
            result = depression_predictor.predict_depression(phrase)
            assert result['risk_level'] == 'crisis', f"Failed to detect crisis in: {phrase}"
            
            # Should trigger immediate intervention
            crisis_component = result['components']['crisis']
            assert crisis_component['immediate_intervention'], f"No immediate intervention for: {phrase}"
    
    def test_non_crisis_high_depression(self, depression_predictor):
        """Test detection of high depression without crisis keywords"""
        high_depression_text = "I feel completely hopeless and worthless. Nothing matters anymore and I'm always exhausted. I can't concentrate and don't want to see anyone. I hate myself."
        
        result = depression_predictor.predict_depression(high_depression_text)
        
        # Should be high risk but not necessarily crisis
        assert result['risk_level'] in ['high', 'moderate']
        assert result['score'] > 0.5
        
        # Should not trigger immediate intervention without explicit crisis words
        crisis_component = result['components']['crisis']
        assert not crisis_component.get('immediate_intervention', False)
