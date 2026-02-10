#!/usr/bin/env python3
"""
MediExplain AI - Dataset Collection Script
Downloads and prepares all required datasets
"""

import os
import requests
import zipfile
import tarfile
from pathlib import Path
import subprocess
import json

class DatasetCollector:
    def __init__(self):
        self.base_dir = Path("datasets")
        self.base_dir.mkdir(exist_ok=True)
        
    def download_file(self, url, destination):
        """Download file with progress"""
        print(f"Downloading {url}...")
        response = requests.get(url, stream=True)
        total_size = int(response.headers.get('content-length', 0))
        
        with open(destination, 'wb') as f:
            downloaded = 0
            for chunk in response.iter_content(chunk_size=8192):
                if chunk:
                    f.write(chunk)
                    downloaded += len(chunk)
                    if total_size:
                        progress = (downloaded / total_size) * 100
                        print(f"\rProgress: {progress:.1f}%", end='')
        print("\nDownload complete!")
    
    def extract_archive(self, file_path, extract_to):
        """Extract zip or tar files"""
        print(f"Extracting {file_path}...")
        if file_path.endswith('.zip'):
            with zipfile.ZipFile(file_path, 'r') as zip_ref:
                zip_ref.extractall(extract_to)
        elif file_path.endswith(('.tar.gz', '.tgz')):
            with tarfile.open(file_path, 'r:gz') as tar_ref:
                tar_ref.extractall(extract_to)
        print("Extraction complete!")
    
    def setup_scispacy_models(self):
        """Download and install scispaCy models"""
        print("\n=== Installing scispaCy Models ===")
        
        models = [
            "https://s3-us-west-2.amazonaws.com/ai2-s3-scispacy/releases/v0.5.1/en_core_sci_sm-0.5.1.tar.gz",
            "https://s3-us-west-2.amazonaws.com/ai2-s3-scispacy/releases/v0.5.1/en_ner_bc5cdr_md-0.5.1.tar.gz"
        ]
        
        for model_url in models:
            try:
                print(f"Installing {model_url}...")
                subprocess.run(
                    ["pip", "install", model_url],
                    check=True,
                    capture_output=True
                )
                print("✓ Installed successfully")
            except subprocess.CalledProcessError as e:
                print(f"✗ Error installing: {e}")
    
    def download_umls(self):
        """
        UMLS requires manual registration and download
        Provide instructions instead
        """
        print("\n=== UMLS Metathesaurus ===")
        print("UMLS requires registration at: https://www.nlm.nih.gov/research/umls/")
        print("Steps:")
        print("1. Create a UMLS account")
        print("2. Sign the license agreement")
        print("3. Download the UMLS Metathesaurus")
        print("4. Place it in: datasets/umls/")
        print("\nFor now, we'll use a subset of medical terminology from public sources.")
    
    def create_medical_knowledge_base(self):
        """
        Create initial medical knowledge base from public sources
        """
        print("\n=== Creating Medical Knowledge Base ===")
        
        kb_dir = self.base_dir / "knowledge_base"
        kb_dir.mkdir(exist_ok=True)
        
        # Lab tests reference ranges
        lab_tests = {
            "Hemoglobin": {
                "male": {"min": 13.5, "max": 17.5, "unit": "g/dL"},
                "female": {"min": 12.0, "max": 15.5, "unit": "g/dL"},
                "explanation": "Protein in red blood cells that carries oxygen",
                "high_meaning": "May indicate dehydration, smoking, living at high altitude",
                "low_meaning": "May indicate anemia, blood loss, iron deficiency"
            },
            "WBC": {
                "all": {"min": 4000, "max": 11000, "unit": "/cumm"},
                "explanation": "White blood cells that fight infection",
                "high_meaning": "May indicate infection, inflammation, stress",
                "low_meaning": "May indicate weak immune system, bone marrow problem"
            },
            "FBS": {
                "all": {"min": 70, "max": 100, "unit": "mg/dL"},
                "explanation": "Sugar level in blood after overnight fasting",
                "high_meaning": "May indicate diabetes or prediabetes",
                "low_meaning": "May indicate hypoglycemia, excessive insulin"
            },
            "SGPT": {
                "all": {"min": 7, "max": 56, "unit": "U/L"},
                "explanation": "Liver enzyme indicating liver health",
                "high_meaning": "May indicate liver damage from alcohol, fatty liver, hepatitis",
                "low_meaning": "Usually not concerning"
            },
            "Total_Cholesterol": {
                "all": {"min": 0, "max": 200, "unit": "mg/dL"},
                "explanation": "Total fat in blood",
                "high_meaning": "Increases risk of heart disease and stroke",
                "low_meaning": "Usually good, but very low may need evaluation"
            }
        }
        
        with open(kb_dir / "lab_tests.json", 'w') as f:
            json.dump(lab_tests, f, indent=2)
        
        # Common medications
        medications = {
            "Metformin": {
                "category": "Antidiabetic",
                "purpose": "Controls blood sugar in type 2 diabetes",
                "side_effects": ["Nausea", "Diarrhea", "Stomach upset"],
                "precautions": "Take with food, avoid alcohol"
            },
            "Aspirin": {
                "category": "Antiplatelet",
                "purpose": "Prevents blood clots, reduces heart attack risk",
                "side_effects": ["Stomach upset", "Bleeding risk"],
                "precautions": "Avoid if you have stomach ulcers"
            },
            "Atorvastatin": {
                "category": "Statin",
                "purpose": "Lowers cholesterol",
                "side_effects": ["Muscle pain", "Liver issues (rare)"],
                "precautions": "Avoid grapefruit juice, regular liver monitoring"
            }
        }
        
        with open(kb_dir / "medications.json", 'w') as f:
            json.dump(medications, f, indent=2)
        
        print("✓ Knowledge base created")
    
    def download_sample_datasets(self):
        """
        Download sample datasets for testing
        """
        print("\n=== Downloading Sample Datasets ===")
        
        samples_dir = self.base_dir / "samples"
        samples_dir.mkdir(exist_ok=True)
        
        # For actual implementation, you would download from:
        # - Kaggle medical datasets
        # - GitHub repositories with sample data
        # - Public health databases
        
        print("Sample datasets should be manually collected from:")
        print("1. Kaggle: https://www.kaggle.com/datasets (search 'medical reports')")
        print("2. GitHub: Search for 'medical prescription dataset'")
        print("3. PhysioNet: https://physionet.org/ (requires CITI training)")
        print("\nPlace samples in: datasets/samples/")
    
    def setup_ocr_data(self):
        """
        Setup OCR training data
        """
        print("\n=== OCR Training Data ===")
        
        ocr_dir = self.base_dir / "ocr"
        ocr_dir.mkdir(exist_ok=True)
        
        print("For handwritten prescription recognition:")
        print("1. Collect sample prescriptions (with consent)")
        print("2. Use data augmentation to increase dataset size")
        print("3. Annotate handwriting samples")
        print("\nPlace OCR data in: datasets/ocr/")
    
    def run_all(self):
        """
        Run all dataset collection steps
        """
        print("=" * 60)
        print("MediExplain AI - Dataset Collection")
        print("=" * 60)
        
        # 1. Install scispaCy models
        self.setup_scispacy_models()
        
        # 2. UMLS instructions
        self.download_umls()
        
        # 3. Create knowledge base
        self.create_medical_knowledge_base()
        
        # 4. Sample datasets
        self.download_sample_datasets()
        
        # 5. OCR data
        self.setup_ocr_data()
        
        print("\n" + "=" * 60)
        print("Dataset Collection Complete!")
        print("=" * 60)
        print("\nNext steps:")
        print("1. Manually download datasets that require registration")
        print("2. Collect sample medical reports for testing")
        print("3. Review the knowledge_base/ directory")
        print("4. Start building and training models")


def main():
    """Main execution"""
    print("""
╔════════════════════════════════════════════════════════════╗
║         MediExplain AI - Dataset Collection Tool           ║
║                                                             ║
║  This script will help you collect and prepare datasets    ║
║  needed for the MediExplain AI project.                   ║
╚════════════════════════════════════════════════════════════╝
    """)
    
    collector = DatasetCollector()
    
    choice = input("\nProceed with dataset collection? (y/n): ").lower()
    
    if choice == 'y':
        collector.run_all()
    else:
        print("Dataset collection cancelled.")
        
    print("\n✓ All done! Check the 'datasets/' directory for your data.")


if __name__ == "__main__":
    main()


# Additional Dataset Sources Reference
"""
=== COMPREHENSIVE DATASET SOURCES ===

1. MIMIC-III Clinical Database
   - URL: https://physionet.org/content/mimiciii/1.4/
   - Content: 60,000+ ICU patient records
   - Access: Requires CITI training completion
   - Use: Lab results, discharge summaries, prescriptions

2. i2b2/n2c2 Challenges
   - URL: https://portal.dbmi.hms.harvard.edu/projects/n2c2-nlp/
   - Content: Clinical notes, medications
   - Access: Registration required
   - Use: NER training

3. NCBI Disease Corpus
   - URL: https://www.ncbi.nlm.nih.gov/CBBresearch/Dogan/DISEASE/
   - Content: Disease annotations
   - Access: Free download
   - Use: Disease entity recognition

4. BC5CDR Dataset
   - URL: https://biocreative.bioinformatics.udel.edu/
   - Content: Chemical and disease entities
   - Access: Free download
   - Use: NER model training

5. PubMed Central Open Access
   - URL: https://www.ncbi.nlm.nih.gov/pmc/tools/openftlist/
   - Content: Full-text medical articles
   - Access: Free
   - Use: Medical knowledge extraction

6. MedlinePlus
   - URL: https://medlineplus.gov/
   - Content: Patient-friendly health info
   - Access: Free (can scrape with attribution)
   - Use: Simplification training data

7. LOINC
   - URL: https://loinc.org/
   - Content: Lab test codes and names
   - Access: Free with license
   - Use: Lab test identification

8. RxNorm
   - URL: https://www.nlm.nih.gov/research/umls/rxnorm/
   - Content: Medication nomenclature
   - Access: Free
   - Use: Drug name normalization

9. SNOMED CT
   - URL: https://www.snomed.org/
   - Content: Clinical terminology
   - Access: Free for members
   - Use: Medical term standardization

10. Kaggle Medical Datasets
    - URL: https://www.kaggle.com/datasets
    - Search: "medical reports", "prescription", "clinical notes"
    - Content: Various medical datasets
    - Access: Free
    - Use: Training and testing
"""
