"""
Test suite for NLP Engine functionality
Tests text preprocessing, tokenization, and feature extraction
"""

import pytest
import sys
import os

# Add parent directory to path to import modules
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from nlp_engine import NLPEngine


class TestNLPEngine:
    """Test cases for NLPEngine class"""
    
    @pytest.fixture
    def nlp_engine(self):
        """Create NLPEngine instance for testing"""
        return NLPEngine()
    
    def test_initialization(self, nlp_engine):
        """Test that NLPEngine initializes correctly"""
        assert nlp_engine is not None
        assert hasattr(nlp_engine, 'stop_words')
        assert hasattr(nlp_engine, 'contractions')
        assert hasattr(nlp_engine, 'emotion_patterns')
        assert hasattr(nlp_engine, 'depression_patterns')
        
        # Test that data structures are populated
        assert len(nlp_engine.stop_words) > 0
        assert len(nlp_engine.contractions) > 0
        assert len(nlp_engine.emotion_patterns) > 0
        assert len(nlp_engine.depression_patterns) > 0
    
    def test_preprocess_text_basic(self, nlp_engine):
        """Test basic text preprocessing functionality"""
        # Test normal text
        input_text = "Hello World! This is a TEST."
        result = nlp_engine.preprocess_text(input_text)
        assert result == "hello world! this is a test."
        
        # Test empty text
        assert nlp_engine.preprocess_text("") == ""
        assert nlp_engine.preprocess_text(None) == ""
    
    def test_preprocess_text_contractions(self, nlp_engine):
        """Test contraction expansion in preprocessing"""
        input_text = "I can't believe it's working! We're so happy."
        result = nlp_engine.preprocess_text(input_text)
        expected = "i cannot believe it is working! we are so happy."
        assert result == expected
    
    def test_preprocess_text_urls_emails(self, nlp_engine):
        """Test URL and email removal"""
        input_text = "Check out https://example.com or email me at test@email.com"
        result = nlp_engine.preprocess_text(input_text)
        # URLs and emails should be removed
        assert "https://example.com" not in result
        assert "test@email.com" not in result
        assert "check out  or email me at" in result
    
    def test_preprocess_text_whitespace(self, nlp_engine):
        """Test whitespace normalization"""
        input_text = "Too    many   spaces\n\nand\tlines"
        result = nlp_engine.preprocess_text(input_text)
        assert result == "too many spaces and lines"
    
    def test_tokenize_basic(self, nlp_engine):
        """Test basic tokenization"""
        text = "hello world test"
        tokens = nlp_engine.tokenize(text)
        assert tokens == ["hello", "world", "test"]
        
        # Test empty input
        assert nlp_engine.tokenize("") == []
        assert nlp_engine.tokenize(None) == []
    
    def test_tokenize_punctuation(self, nlp_engine):
        """Test tokenization with emotionally significant punctuation"""
        text = "I'm so sad!!! Why me???"
        tokens = nlp_engine.tokenize(text)
        # Should preserve emotional punctuation
        assert "!!!" in tokens
        assert "???" in tokens
    
    def test_tokenize_stop_words(self, nlp_engine):
        """Test stop word filtering in tokenization"""
        text = "the quick brown fox jumps over the lazy dog"
        tokens = nlp_engine.tokenize(text)
        # Most stop words should be filtered out
        assert "the" not in tokens
        assert "over" not in tokens
        # Content words should remain
        assert "quick" in tokens
        assert "brown" in tokens
        assert "fox" in tokens
    
    def test_split_sentences(self, nlp_engine):
        """Test sentence splitting functionality"""
        text = "First sentence. Second sentence! Third sentence?"
        sentences = nlp_engine.split_sentences(text)
        expected = ["First sentence", "Second sentence", "Third sentence"]
        assert sentences == expected
        
        # Test edge cases
        assert nlp_engine.split_sentences("") == []
        assert nlp_engine.split_sentences("No punctuation") == ["No punctuation"]
    
    def test_extract_features_basic(self, nlp_engine):
        """Test basic feature extraction"""
        tokens = ["happy", "sad", "good", "bad", "!!"]
        features = nlp_engine.extract_features(tokens)
        
        # Check required features exist
        assert 'token_count' in features
        assert 'unique_tokens' in features
        assert 'avg_word_length' in features
        assert 'exclamation_ratio' in features
        assert 'question_ratio' in features
        
        # Check values
        assert features['token_count'] == 5
        assert features['unique_tokens'] == 5
        assert features['exclamation_ratio'] > 0  # Has exclamation marks
    
    def test_extract_features_empty(self, nlp_engine):
        """Test feature extraction with empty input"""
        features = nlp_engine.extract_features([])
        assert features == {}
    
    def test_extract_features_emotion_patterns(self, nlp_engine):
        """Test emotion pattern detection in features"""
        tokens = ["very", "sad", "crying", "angry", "happy"]
        features = nlp_engine.extract_features(tokens)
        
        # Should detect emotion indicators
        assert 'sadness_indicators' in features
        assert 'anger_indicators' in features
        assert 'joy_indicators' in features
        
        # Sadness should be detected
        assert features['sadness_indicators'] > 0
    
    def test_extract_features_depression_patterns(self, nlp_engine):
        """Test depression pattern detection in features"""
        tokens = ["hopeless", "worthless", "tired", "alone", "suicide"]
        features = nlp_engine.extract_features(tokens)
        
        # Should detect depression patterns
        assert 'depression_hopelessness' in features
        assert 'depression_worthlessness' in features
        assert 'depression_fatigue' in features
        assert 'depression_isolation' in features
        assert 'depression_self_harm' in features
        
        # Should find indicators
        assert features['depression_hopelessness'] > 0
        assert features['depression_self_harm'] > 0
    
    def test_extract_features_sentiment_words(self, nlp_engine):
        """Test positive/negative word counting"""
        tokens = ["good", "great", "wonderful", "bad", "terrible", "awful"]
        features = nlp_engine.extract_features(tokens)
        
        assert 'positive_words' in features
        assert 'negative_words' in features
        assert features['positive_words'] == 3
        assert features['negative_words'] == 3
    
    def test_extract_features_personal_pronouns(self, nlp_engine):
        """Test personal pronoun ratio calculation"""
        tokens = ["i", "am", "sad", "my", "life", "is", "hard"]
        features = nlp_engine.extract_features(tokens)
        
        assert 'personal_pronoun_ratio' in features
        # "i" and "my" are personal pronouns out of 7 tokens
        expected_ratio = 2 / 7
        assert abs(features['personal_pronoun_ratio'] - expected_ratio) < 0.01
    
    def test_calculate_readability(self, nlp_engine):
        """Test readability calculation"""
        text = "This is a simple test. It has two sentences."
        readability = nlp_engine.calculate_readability(text)
        
        assert 'flesch_score' in readability
        assert 'complexity' in readability
        assert 'avg_sentence_length' in readability
        assert 'avg_syllables' in readability
        
        # Check value ranges
        assert 0 <= readability['flesch_score'] <= 100
        assert readability['complexity'] > 0
    
    def test_calculate_readability_empty(self, nlp_engine):
        """Test readability with empty text"""
        readability = nlp_engine.calculate_readability("")
        assert readability['flesch_score'] == 0
        assert readability['complexity'] == 0
    
    def test_count_syllables(self, nlp_engine):
        """Test syllable counting"""
        # Test various words
        assert nlp_engine._count_syllables("cat") == 1
        assert nlp_engine._count_syllables("happy") >= 2
        assert nlp_engine._count_syllables("beautiful") >= 3
        assert nlp_engine._count_syllables("") == 1  # Minimum 1 syllable
    
    def test_extract_ngrams(self, nlp_engine):
        """Test n-gram extraction"""
        tokens = ["this", "is", "a", "test"]
        
        # Test bigrams
        bigrams = nlp_engine.extract_ngrams(tokens, 2)
        expected_bigrams = ["this is", "is a", "a test"]
        assert bigrams == expected_bigrams
        
        # Test trigrams
        trigrams = nlp_engine.extract_ngrams(tokens, 3)
        expected_trigrams = ["this is a", "is a test"]
        assert trigrams == expected_trigrams
        
        # Test edge case
        assert nlp_engine.extract_ngrams(["word"], 2) == []
    
    def test_get_word_frequency(self, nlp_engine):
        """Test word frequency calculation"""
        tokens = ["word", "test", "word", "another", "test", "word"]
        freq = nlp_engine.get_word_frequency(tokens)
        
        assert freq["word"] == 3
        assert freq["test"] == 2
        assert freq["another"] == 1
    
    def test_real_world_depression_text(self, nlp_engine):
        """Test with realistic depression-related text"""
        text = "I feel so hopeless and worthless. Nothing matters anymore and I can't sleep. I'm always tired and don't want to see anyone. Sometimes I think about hurting myself."
        
        # Preprocess
        processed = nlp_engine.preprocess_text(text)
        assert processed is not None
        assert len(processed) > 0
        
        # Tokenize
        tokens = nlp_engine.tokenize(processed)
        assert len(tokens) > 0
        
        # Extract features
        features = nlp_engine.extract_features(tokens)
        
        # Should detect multiple depression indicators
        assert features['depression_hopelessness'] > 0
        assert features['depression_worthlessness'] > 0
        assert features['depression_fatigue'] > 0
        assert features['depression_isolation'] > 0
        assert features['depression_self_harm'] > 0
        assert features['depression_sleep_issues'] > 0
        
        # Should have high negative word count
        assert features['negative_words'] > 0
        # Should have high personal pronoun usage (self-focus)
        assert features['personal_pronoun_ratio'] > 0
    
    def test_real_world_positive_text(self, nlp_engine):
        """Test with realistic positive text"""
        text = "I'm feeling great today! The sun is shining and I'm excited about meeting my friends. Life is wonderful and I'm so grateful for everything I have."
        
        processed = nlp_engine.preprocess_text(text)
        tokens = nlp_engine.tokenize(processed)
        features = nlp_engine.extract_features(tokens)
        
        # Should detect positive emotions
        assert features['joy_indicators'] > 0
        assert features['positive_words'] > 0
        # Should have low or zero depression indicators
        assert features.get('depression_hopelessness', 0) == 0
        assert features.get('depression_self_harm', 0) == 0
    
    def test_performance_large_text(self, nlp_engine):
        """Test performance with large text input"""
        # Create large text (repeated patterns)
        large_text = ("I am feeling sad and lonely. " * 1000)
        
        # Should complete without errors
        processed = nlp_engine.preprocess_text(large_text)
        assert processed is not None
        
        tokens = nlp_engine.tokenize(processed)
        assert len(tokens) > 0
        
        features = nlp_engine.extract_features(tokens)
        assert len(features) > 0
    
    def test_edge_cases(self, nlp_engine):
        """Test various edge cases"""
        # Unicode text
        unicode_text = "I'm feeling 😢 sad today"
        result = nlp_engine.preprocess_text(unicode_text)
        assert result is not None
        
        # Very short text
        short_text = "Hi"
        tokens = nlp_engine.tokenize(short_text)
        features = nlp_engine.extract_features(tokens)
        assert features is not None
        
        # Text with only punctuation
        punct_text = "!!! ??? ..."
        tokens = nlp_engine.tokenize(punct_text)
        assert len(tokens) > 0  # Should capture emotional punctuation
        
        # Text with numbers
        number_text = "I am 25 years old and feeling sad"
        processed = nlp_engine.preprocess_text(number_text)
        assert "25" in processed  # Numbers should be preserved
    
    def test_pattern_matching_accuracy(self, nlp_engine):
        """Test accuracy of pattern matching for emotions and depression"""
        # Test specific depression phrases
        depression_phrases = [
            "I want to kill myself",
            "no hope left", 
            "completely worthless",
            "can't sleep at night",
            "totally exhausted"
        ]
        
        for phrase in depression_phrases:
            tokens = nlp_engine.tokenize(phrase)
            features = nlp_engine.extract_features(tokens)
            
            # Should detect relevant patterns
            depression_indicators = sum([
                features.get('depression_hopelessness', 0),
                features.get('depression_self_harm', 0),
                features.get('depression_worthlessness', 0),
                features.get('depression_sleep_issues', 0),
                features.get('depression_fatigue', 0)
            ])
            
            assert depression_indicators > 0, f"Failed to detect depression patterns in: {phrase}"
