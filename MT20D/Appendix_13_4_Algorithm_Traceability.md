## 13.4 Algorithm-to-Code Traceability (File–Line Mapping)

### 13.4.1 Depression Prediction Algorithm Traceability

#### Algorithm 1: Lexicon-Based Depression Scoring
| Algorithm Component | File | Line(s) | Description |
|-------------------|------|---------|-------------|
| **Lexicon Loading** | `depression_predictor.py` | 17-49 | `_load_depression_lexicon()` method loads clinical terms from database |
| **Default Lexicon Creation** | `depression_predictor.py` | 51-149 | `_create_default_depression_lexicon()` creates comprehensive clinical term dictionary |
| **Hopelessness Indicators** | `depression_predictor.py` | 55-70 | Defines hopelessness terms with clinical weights (0.8-0.95 relevance) |
| **Fatigue Indicators** | `depression_predictor.py` | 72-82 | Maps fatigue-related terms to clinical significance scores |
| **Isolation Indicators** | `depression_predictor.py` | 84-97 | Social isolation and loneliness term mappings |
| **Self-Harm Detection** | `depression_predictor.py` | 99-120 | Critical self-harm and suicidal ideation term detection |
| **Indicator Extraction** | `depression_predictor.py` | 180-200 | `_extract_depression_indicators()` processes text for clinical markers |
| **Score Calculation** | `depression_predictor.py` | 202-220 | `_calculate_depression_score()` computes weighted depression score |
| **Risk Level Determination** | `depression_predictor.py` | 222-235 | `_determine_risk_level()` maps scores to risk categories |

#### Algorithm 2: Pattern-Based Depression Detection
| Algorithm Component | File | Line(s) | Description |
|-------------------|------|---------|-------------|
| **Pattern Initialization** | `depression_predictor.py` | 13-14 | `_initialize_depression_patterns()` loads regex patterns |
| **Cognitive Pattern Detection** | `depression_predictor.py` | 14 | `_initialize_cognitive_patterns()` sets up cognitive distortion patterns |
| **Pattern Matching** | `nlp_engine.py` | 120-135 | `detect_patterns()` applies regex patterns to text |
| **Hopelessness Patterns** | `nlp_engine.py` | 85-89 | Regex patterns for hopelessness indicators |
| **Fatigue Patterns** | `nlp_engine.py` | 90-93 | Energy and fatigue pattern detection |
| **Isolation Patterns** | `nlp_engine.py` | 94-98 | Social isolation pattern matching |
| **Self-Harm Patterns** | `nlp_engine.py` | 99-102 | Critical self-harm pattern detection |
| **Suicide Patterns** | `nlp_engine.py` | 103-106 | Suicidal ideation pattern identification |

#### Algorithm 3: Multi-Feature Depression Assessment
| Algorithm Component | File | Line(s) | Description |
|-------------------|------|---------|-------------|
| **Feature Weight Initialization** | `depression_predictor.py` | 15 | `_initialize_feature_weights()` sets algorithm weights |
| **Linguistic Feature Extraction** | `nlp_engine.py` | 85-115 | `extract_features()` computes text metrics |
| **Sentiment Analysis** | `nlp_engine.py` | 137-155 | `analyze_sentiment_indicators()` calculates sentiment scores |
| **Clinical Feature Extraction** | `depression_predictor.py` | 237-250 | `_extract_clinical_features()` identifies clinical markers |
| **Confidence Calculation** | `depression_predictor.py` | 225-235 | `_calculate_confidence()` computes prediction confidence |
| **Recommendation Generation** | `depression_predictor.py` | 252-280 | `_generate_recommendations()` creates personalized recommendations |

### 13.4.2 Emotion Detection Algorithm Traceability

#### Algorithm 4: Lexicon-Based Emotion Recognition
| Algorithm Component | File | Line(s) | Description |
|-------------------|------|---------|-------------|
| **Emotion Lexicon Loading** | `emotion_detector.py` | 17-44 | `_load_emotion_lexicon()` loads emotion word mappings |
| **Default Emotion Lexicon** | `emotion_detector.py` | 46-85 | `_create_default_lexicon()` creates six-emotion mapping |
| **Joy/Happiness Words** | `emotion_detector.py` | 50-58 | Positive emotion term definitions |
| **Sadness Words** | `emotion_detector.py` | 59-67 | Negative emotion term mappings |
| **Anger Words** | `emotion_detector.py` | 68-76 | Anger-related term definitions |
| **Fear Words** | `emotion_detector.py` | 77-85 | Fear-related term mappings |
| **Disgust Words** | `emotion_detector.py` | 86-92 | Disgust emotion term definitions |
| **Surprise Words** | `emotion_detector.py` | 93-99 | Surprise emotion term definitions |

#### Algorithm 5: Pattern-Based Emotion Detection
| Algorithm Component | File | Line(s) | Description |
|-------------------|------|---------|-------------|
| **Emotion Pattern Loading** | `emotion_detector.py` | 12 | `_initialize_emotion_patterns()` loads emotion patterns |
| **Pattern Detection** | `emotion_detector.py` | 150-180 | `detect_emotion_patterns()` applies pattern matching |
| **Intensity Modifiers** | `emotion_detector.py` | 13 | `_load_intensity_modifiers()` loads intensifier words |
| **Negation Handling** | `emotion_detector.py` | 14-15 | Defines negation word set for context |
| **Emotion Score Calculation** | `emotion_detector.py` | 200-220 | `calculate_emotion_scores()` computes emotion intensities |
| **Dominant Emotion Detection** | `emotion_detector.py` | 222-235 | `detect_dominant_emotion()` identifies primary emotion |

#### Algorithm 6: Context-Aware Emotion Analysis
| Algorithm Component | File | Line(s) | Description |
|-------------------|------|---------|-------------|
| **Context Processing** | `emotion_detector.py` | 120-140 | `analyze_emotional_context()` processes contextual factors |
| **Negation Detection** | `emotion_detector.py` | 180-195 | `handle_negation()` processes negation contexts |
| **Intensity Modification** | `emotion_detector.py` | 197-215 | `apply_intensity_modifiers()` adjusts emotion intensities |
| **Temporal Analysis** | `emotion_detector.py` | 237-255 | `analyze_temporal_emotions()` tracks emotion changes |
| **Emotion Blending** | `emotion_detector.py` | 257-275 | `blend_emotions()` handles mixed emotions |

### 13.4.3 Crisis Intervention Algorithm Traceability

#### Algorithm 7: Crisis Risk Assessment
| Algorithm Component | File | Line(s) | Description |
|-------------------|------|---------|-------------|
| **Crisis Indicators Initialization** | `crisis_intervention.py` | 15-76 | `_initialize_crisis_indicators()` defines crisis patterns |
| **Suicide Plan Detection** | `crisis_intervention.py` | 19-24 | Immediate suicide plan pattern detection |
| **Suicide Method Detection** | `crisis_intervention.py` | 25-30 | Method-specific suicide risk detection |
| **Imminent Intent Detection** | `crisis_intervention.py` | 31-36 | Time-critical suicidal intent detection |
| **Suicide Ideation Detection** | `crisis_intervention.py` | 39-47 | General suicidal ideation patterns |
| **Self-Harm Detection** | `crisis_intervention.py` | 48-53 | Non-suicidal self-injury detection |
| **Hopelessness Crisis Detection** | `crisis_intervention.py` | 54-61 | Severe hopelessness crisis indicators |

#### Algorithm 8: Crisis Level Classification
| Algorithm Component | File | Line(s) | Description |
|-------------------|------|---------|-------------|
| **Crisis Assessment** | `crisis_intervention.py` | 120-180 | `assess_crisis_level()` main crisis assessment algorithm |
| **Severity Score Calculation** | `crisis_intervention.py` | 140-155 | Computes weighted crisis severity score |
| **Immediate Danger Detection** | `crisis_intervention.py` | 157-165 | Identifies immediate life-threatening situations |
| **Crisis Level Determination** | `crisis_intervention.py` | 167-175 | Maps severity scores to crisis levels |
| **Response Generation** | `crisis_intervention.py` | 177-190 | `_generate_crisis_response()` creates appropriate responses |

#### Algorithm 9: Safety Planning Algorithm
| Algorithm Component | File | Line(s) | Description |
|-------------------|------|---------|-------------|
| **Safety Plan Creation** | `crisis_intervention.py` | 200-250 | `create_safety_plan()` generates personalized safety plans |
| **Warning Signs Identification** | `crisis_intervention.py` | 210-218 | Lists common crisis warning signs |
| **Coping Strategies Generation** | `crisis_intervention.py` | 220-228 | Provides evidence-based coping mechanisms |
| **Support Contact Management** | `crisis_intervention.py` | 240-248 | Manages emergency contact information |
| **Environment Safety Assessment** | `crisis_intervention.py` | 250-258 | Evaluates environmental safety factors |

### 13.4.4 Natural Language Processing Algorithm Traceability

#### Algorithm 10: Text Preprocessing Pipeline
| Algorithm Component | File | Line(s) | Description |
|-------------------|------|---------|-------------|
| **Text Preprocessing** | `nlp_engine.py` | 60-75 | `preprocess_text()` comprehensive text cleaning |
| **Tokenization** | `nlp_engine.py` | 77-85 | `tokenize()` word tokenization with stop word removal |
| **Stop Word Loading** | `nlp_engine.py` | 18-30 | `_load_stop_words()` defines stop word set |
| **Contraction Expansion** | `nlp_engine.py` | 32-50 | `_load_contractions()` defines contraction mappings |
| **Feature Extraction** | `nlp_engine.py` | 87-115 | `extract_features()` comprehensive linguistic feature extraction |

#### Algorithm 11: Sentiment Analysis Algorithm
| Algorithm Component | File | Line(s) | Description |
|-------------------|------|---------|-------------|
| **Positive/Negative Word Lists** | `nlp_engine.py` | 140-142 | Defines sentiment word dictionaries |
| **Sentiment Counting** | `nlp_engine.py` | 144-148 | Counts positive and negative words |
| **Sentiment Ratio Calculation** | `nlp_engine.py` | 150-152 | Computes sentiment balance metrics |
| **Total Sentiment Words** | `nlp_engine.py` | 154-155 | Tracks overall sentiment word usage |

#### Algorithm 12: Pattern Recognition Algorithm
| Algorithm Component | File | Line(s) | Description |
|-------------------|------|---------|-------------|
| **Pattern Detection** | `nlp_engine.py` | 120-135 | `detect_patterns()` regex-based pattern matching |
| **Emotion Patterns** | `nlp_engine.py` | 52-70 | Emotion-specific regex patterns |
| **Depression Patterns** | `nlp_engine.py` | 72-106 | Depression indicator patterns |
| **Pattern Weighting** | `nlp_engine.py` | 130-135 | Applies weights to pattern matches |

### 13.4.5 Multi-Modal Analysis Algorithm Traceability

#### Algorithm 13: Voice Analysis Algorithm
| Algorithm Component | File | Line(s) | Description |
|-------------------|------|---------|-------------|
| **Voice Data Collection** | `voice_analyzer.py` | 15-35 | `collect_voice_data()` gathers voice assessment data |
| **Speaking Pace Analysis** | `voice_analyzer.py` | 37-50 | `analyze_speaking_pace()` processes speech rate changes |
| **Voice Volume Analysis** | `voice_analyzer.py` | 52-65 | `analyze_voice_volume()` assesses volume variations |
| **Speech Hesitation Detection** | `voice_analyzer.py` | 67-80 | `detect_hesitation()` identifies speech hesitation patterns |
| **Voice Stress Scoring** | `voice_analyzer.py` | 120-140 | `calculate_voice_stress_score()` computes stress indicators |
| **Speech Pattern Analysis** | `voice_analyzer.py` | 142-160 | `analyze_speech_patterns()` comprehensive speech analysis |

#### Algorithm 14: Facial Expression Analysis Algorithm
| Algorithm Component | File | Line(s) | Description |
|-------------------|------|---------|-------------|
| **Facial Data Collection** | `facial_analyzer.py` | 15-35 | `collect_facial_data()` gathers facial assessment data |
| **Smile Frequency Analysis** | `facial_analyzer.py` | 37-50 | `analyze_smile_frequency()` processes positive expressions |
| **Facial Tension Detection** | `facial_analyzer.py` | 52-65 | `detect_facial_tension()` identifies stress indicators |
| **Eye Contact Analysis** | `facial_analyzer.py` | 67-80 | `analyze_eye_contact()` assesses social engagement |
| **Facial Emotion Scoring** | `facial_analyzer.py` | 120-140 | `calculate_facial_emotion_score()` computes emotion indicators |
| **Expression Wellness Analysis** | `facial_analyzer.py` | 142-160 | `analyze_expression_wellness()` comprehensive expression analysis |

#### Algorithm 15: Heart Rate Analysis Algorithm
| Algorithm Component | File | Line(s) | Description |
|-------------------|------|---------|-------------|
| **Heart Rate Data Collection** | `heart_rate_analyzer.py` | 15-35 | `collect_heart_rate_data()` gathers cardiac assessment data |
| **Resting Heart Rate Analysis** | `heart_rate_analyzer.py` | 37-50 | `analyze_resting_heart_rate()` processes baseline cardiac data |
| **Heart Racing Detection** | `heart_rate_analyzer.py` | 52-65 | `detect_heart_racing()` identifies anxiety-related cardiac symptoms |
| **Cardiovascular Stress Scoring** | `heart_rate_analyzer.py` | 120-140 | `calculate_cardiovascular_stress_score()` computes stress indicators |
| **Physical Anxiety Analysis** | `heart_rate_analyzer.py` | 142-160 | `analyze_physical_anxiety()` comprehensive physical symptom analysis |

### 13.4.6 Wellness Journey Algorithm Traceability

#### Algorithm 16: Comprehensive Risk Assessment
| Algorithm Component | File | Line(s) | Description |
|-------------------|------|---------|-------------|
| **Wellness Journey Analysis** | `routes.py` | 30-120 | `analyze_wellness_journey()` main assessment algorithm |
| **Stress Factor Analysis** | `routes.py` | 46-54 | Analyzes life stressor accumulation |
| **PHQ-9 Symptom Scoring** | `routes.py` | 56-71 | Clinical depression symptom assessment |
| **Safety Assessment** | `routes.py` | 73-94 | Critical suicide risk evaluation |
| **Protective Factor Analysis** | `routes.py` | 96-110 | Identifies resilience factors |
| **Risk Score Integration** | `routes.py` | 112-125 | Combines multi-modal risk indicators |

#### Algorithm 17: Recommendation Engine
| Algorithm Component | File | Line(s) | Description |
|-------------------|------|---------|-------------|
| **Personalized Recommendations** | `routes.py` | 127-150 | Generates tailored recommendations |
| **Risk-Based Response** | `routes.py` | 152-170 | Scales responses to risk level |
| **Resource Matching** | `routes.py` | 172-185 | Matches needs to appropriate resources |
| **Follow-up Planning** | `routes.py` | 187-200 | Creates ongoing support plans |

### 13.4.7 Database and Data Management Algorithm Traceability

#### Algorithm 18: Data Initialization Algorithm
| Algorithm Component | File | Line(s) | Description |
|-------------------|------|---------|-------------|
| **Database Initialization** | `data_manager.py` | 12-46 | `initialize_database()` main data setup |
| **Emotion Lexicon Population** | `data_manager.py` | 48-80 | `_populate_emotion_lexicon()` loads emotion data |
| **Depression Lexicon Population** | `data_manager.py` | 82-120 | `_populate_depression_lexicon()` loads clinical terms |
| **Crisis Keywords Population** | `data_manager.py` | 122-150 | `_populate_crisis_keywords()` loads emergency terms |
| **Sample Session Creation** | `data_manager.py` | 152-180 | `_create_sample_sessions()` generates test data |

#### Algorithm 19: Data Persistence Algorithm
| Algorithm Component | File | Line(s) | Description |
|-------------------|------|---------|-------------|
| **Session Data Storage** | `models.py` | 15-42 | `AnalysisSession` model definition |
| **User Data Management** | `models.py` | 5-13 | `User` model with relationships |
| **Clinical Data Storage** | `models.py` | 44-66 | Clinical lexicon models |
| **Multi-Modal Data Storage** | `models.py` | 78-129 | Voice, facial, and heart rate data models |

### 13.4.8 Testing and Validation Algorithm Traceability

#### Algorithm 20: Model Validation Algorithm
| Algorithm Component | File | Line(s) | Description |
|-------------------|------|---------|-------------|
| **Depression Predictor Testing** | `test_depression_predictor.py` | 15-200 | Comprehensive unit tests for depression algorithms |
| **Emotion Detector Testing** | `test_emotion_detector.py` | 15-180 | Emotion detection algorithm validation |
| **NLP Engine Testing** | `test_nlp_engine.py` | 15-150 | Text processing algorithm verification |
| **Crisis Intervention Testing** | `test_crisis_intervention.py` | 15-220 | Crisis detection algorithm validation |
| **Integration Testing** | `test_integration.py` | 15-250 | End-to-end system validation |

This comprehensive algorithm-to-code traceability mapping provides complete transparency of how each theoretical algorithm component is implemented in the actual codebase, enabling reproducibility, validation, and maintenance of the mental health support system.
