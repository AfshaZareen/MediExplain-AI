#!/usr/bin/env python3
"""
MediExplain AI - Standalone Demo
No dependencies required - just run it!
"""

import json

# Simple Risk Assessor
class SimpleRiskAssessor:
    def __init__(self):
        self.reference_ranges = {
            'Hemoglobin': {'male': (13.5, 17.5), 'female': (12.0, 15.5)},
            'WBC': {'all': (4000, 11000)},
            'FBS': {'all': (70, 100)},
            'SGPT': {'all': (7, 56)},
            'Cholesterol': {'all': (0, 200)},
        }
    
    def check_value(self, test_name, value, gender='male'):
        if test_name not in self.reference_ranges:
            return (False, 'unknown')
        
        ranges = self.reference_ranges[test_name]
        if gender in ranges:
            min_val, max_val = ranges[gender]
        else:
            min_val, max_val = ranges['all']
        
        if min_val <= value <= max_val:
            return (False, 'normal')
        elif value < min_val:
            return (True, 'low')
        else:
            return (True, 'high')
    
    def assess_risk(self, abnormal_count):
        if abnormal_count >= 3:
            return 'HIGH'
        elif abnormal_count >= 1:
            return 'MEDIUM'
        return 'LOW'


# Simple Text Simplifier
class SimpleSimplifier:
    def __init__(self):
        self.medical_terms = {
            'elevated': 'higher than normal',
            'decreased': 'lower than normal',
            'hepatic': 'liver',
            'cardiac': 'heart',
            'renal': 'kidney',
            'dysfunction': 'not working properly',
            'hypertension': 'high blood pressure',
            'hyperglycemia': 'high blood sugar',
            'tachycardia': 'fast heartbeat',
            'inflammation': 'swelling',
            'chronic': 'long-term',
            'acute': 'sudden',
        }
    
    def simplify(self, text):
        result = text.lower()
        for medical, simple in self.medical_terms.items():
            result = result.replace(medical, simple)
        return result


# Main Demo Function
def demo_mediexplain():
    print("=" * 70)
    print("🏥 MediExplain AI - Core Functionality Demo")
    print("=" * 70)
    print()
    
    # Sample patient data
    patient_data = {
        'name': 'John Doe',
        'age': 45,
        'gender': 'male',
        'lab_results': {
            'Hemoglobin': 10.5,
            'WBC': 12000,
            'FBS': 145,
            'SGPT': 75,
        }
    }
    
    print(f"📋 Patient: {patient_data['name']}")
    print(f"   Age: {patient_data['age']}, Gender: {patient_data['gender']}")
    print()
    
    # Initialize services
    risk_assessor = SimpleRiskAssessor()
    simplifier = SimpleSimplifier()
    
    # Analyze results
    print("📊 LAB RESULTS ANALYSIS")
    print("-" * 70)
    
    abnormal_count = 0
    abnormal_tests = []
    
    for test_name, value in patient_data['lab_results'].items():
        is_abnormal, status = risk_assessor.check_value(
            test_name, 
            value, 
            patient_data['gender']
        )
        
        status_icon = "✓" if not is_abnormal else "⚠️"
        print(f"{status_icon} {test_name}: {value} - {status.upper()}")
        
        if is_abnormal:
            abnormal_count += 1
            abnormal_tests.append({'test': test_name, 'value': value, 'status': status})
    
    print()
    
    # Risk Assessment
    risk_level = risk_assessor.assess_risk(abnormal_count)
    
    risk_colors = {
        'LOW': '🟢',
        'MEDIUM': '🟡',
        'HIGH': '🔴'
    }
    
    print("⚠️  RISK ASSESSMENT")
    print("-" * 70)
    print(f"{risk_colors[risk_level]} Risk Level: {risk_level}")
    print(f"   Abnormal values: {abnormal_count} out of {len(patient_data['lab_results'])}")
    print()
    
    # Simplified Explanations
    print("💡 SIMPLIFIED EXPLANATION")
    print("-" * 70)
    
    for test in abnormal_tests:
        print(f"\n{test['test']} is {test['status']}:")
        
        if test['test'] == 'Hemoglobin' and test['status'] == 'low':
            explanation = "Your blood doesn't have enough oxygen-carrying protein."
            causes = "Common causes: Iron deficiency, vitamin deficiency, blood loss"
            action = "Consult doctor. May need iron supplements."
        
        elif test['test'] == 'WBC' and test['status'] == 'high':
            explanation = "Your body has more infection-fighting cells than normal."
            causes = "Common causes: Infection, inflammation, stress"
            action = "See doctor to find the cause."
        
        elif test['test'] == 'FBS' and test['status'] == 'high':
            explanation = "Your blood sugar is higher than normal after fasting."
            causes = "Common causes: Prediabetes or diabetes"
            action = "Consult doctor. May need diet changes or medication."
        
        elif test['test'] == 'SGPT' and test['status'] == 'high':
            explanation = "Your liver enzyme is elevated, showing liver stress."
            causes = "Common causes: Alcohol, fatty liver, medications, hepatitis"
            action = "Avoid alcohol. Consult doctor for proper diagnosis."
        
        else:
            explanation = f"Your {test['test']} is outside normal range."
            causes = "Consult your doctor for details"
            action = "Get medical advice"
        
        print(f"   What it means: {explanation}")
        print(f"   Why it happens: {causes}")
        print(f"   What to do: {action}")
    
    print()
    
    # Recommendations
    print("✅ RECOMMENDATIONS")
    print("-" * 70)
    
    recommendations = []
    
    if risk_level == 'HIGH':
        recommendations.append("⚠️  URGENT: Consult your doctor immediately")
        recommendations.append("Do not delay medical attention")
    elif risk_level == 'MEDIUM':
        recommendations.append("Schedule doctor appointment within this week")
        recommendations.append("Monitor your symptoms carefully")
    else:
        recommendations.append("Discuss results in next routine checkup")
    
    if any(t['test'] == 'FBS' for t in abnormal_tests):
        recommendations.append("Reduce sugar and refined carbs in diet")
        recommendations.append("Exercise regularly (30 min/day)")
    
    if any(t['test'] == 'SGPT' for t in abnormal_tests):
        recommendations.append("Avoid alcohol completely")
        recommendations.append("Reduce fatty and fried foods")
    
    if any(t['test'] == 'Hemoglobin' for t in abnormal_tests):
        recommendations.append("Include iron-rich foods (spinach, beans, meat)")
    
    for i, rec in enumerate(recommendations, 1):
        print(f"{i}. {rec}")
    
    print()
    
    # Questions
    print("❓ QUESTIONS TO ASK YOUR DOCTOR")
    print("-" * 70)
    
    questions = [
        "What caused these abnormal values?",
        "Do I need any additional tests?",
        "What treatment do you recommend?",
        "Should I make any lifestyle changes?",
        "When should I come back for follow-up?",
        "Are there any foods I should avoid?"
    ]
    
    for i, question in enumerate(questions, 1):
        print(f"{i}. {question}")
    
    print()
    
    # Text Simplification Demo
    print("🔄 TEXT SIMPLIFICATION DEMO")
    print("-" * 70)
    
    medical_text = "Patient presents with elevated SGPT indicating hepatic dysfunction"
    simplified_text = simplifier.simplify(medical_text)
    
    print(f"Medical: {medical_text}")
    print(f"Simple:  {simplified_text}")
    
    print()
    print("=" * 70)
    print("✓ Demo Complete!")
    print("=" * 70)
    print()
    print("This demonstrates the CORE functionality of MediExplain AI.")
    print("The full system includes:")
    print("  • OCR for reading scanned reports")
    print("  • Advanced AI for better simplification")
    print("  • Database for storing reports")
    print("  • Web/mobile interface")
    print("  • Multilingual support")
    print()


if __name__ == "__main__":
    print("""
╔══════════════════════════════════════════════════════════════════════╗
║                    🏥 MediExplain AI Demo                           ║
║                                                                      ║
║  This script demonstrates core functionality without requiring      ║
║  any complex setup.                                                 ║
╚══════════════════════════════════════════════════════════════════════╝
    """)
    
    demo_mediexplain()
    
    print("\n💡 Want to run the full system?")
    print("   Run: python backend/run_simple.py")
    print()