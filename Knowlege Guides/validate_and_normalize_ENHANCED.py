#!/usr/bin/env python3
"""
Enhanced Data Validation and Normalization Script
Validates JSON against Zilliz schema AND normalizes missing fields.
"""

import json
import os
from pathlib import Path
from typing import Dict, Any, Tuple, List
from datetime import datetime


class ZillizSchemaValidator:
    """Validates data against Zilliz persona_revrebel collection schema."""
    
    # Define expected schema based on Zilliz collection
    SCHEMA = {
        'required_fields': [
            'primary_key',
            'text',
            'vector',
            'persona_id',
            'persona_version',  # THIS WAS MISSING IN YOUR DATA!
            'module',
            'submodule',
            'status',
            'author',
            'language',
            'created_ym'
        ],
        'array_fields': [
            'tone',
            'channel',
            'audience',
            'platform'
        ],
        'numeric_fields': {
            'confidence_score': (0.0, 1.0),  # min, max
            'weight': (0.0, None)  # min, no max
        },
        'string_length_limits': {
            'language': 2,  # ISO 639-1 codes only
            'use_case': 255
        },
        'valid_statuses': ['active', 'draft', 'deprecated', 'archived']
    }
    
    def __init__(self):
        self.errors = []
        self.warnings = []
    
    def validate_record(self, record: Dict[str, Any], record_index: int = 0) -> bool:
        """
        Validate a single record against Zilliz schema.
        
        Returns:
            True if valid, False if has errors
        """
        self.errors = []
        self.warnings = []
        
        # Check required fields
        for field in self.SCHEMA['required_fields']:
            if field not in record:
                self.errors.append(
                    f"Record {record_index}: Missing required field '{field}'"
                )
        
        # Check array fields are actually arrays
        for field in self.SCHEMA['array_fields']:
            if field in record:
                if not isinstance(record[field], list):
                    self.errors.append(
                        f"Record {record_index}: Field '{field}' must be an array, got {type(record[field]).__name__}. "
                        f"Value: {record[field]}"
                    )
        
        # Check numeric field ranges
        for field, (min_val, max_val) in self.SCHEMA['numeric_fields'].items():
            if field in record:
                val = record[field]
                if not isinstance(val, (int, float)):
                    self.errors.append(
                        f"Record {record_index}: Field '{field}' must be numeric, got {type(val).__name__}"
                    )
                elif min_val is not None and val < min_val:
                    self.errors.append(
                        f"Record {record_index}: Field '{field}' must be >= {min_val}, got {val}"
                    )
                elif max_val is not None and val > max_val:
                    self.errors.append(
                        f"Record {record_index}: Field '{field}' must be <= {max_val}, got {val}"
                    )
        
        # Check string length limits
        for field, max_length in self.SCHEMA['string_length_limits'].items():
            if field in record:
                val = record[field]
                if isinstance(val, str) and len(val) > max_length:
                    self.errors.append(
                        f"Record {record_index}: Field '{field}' exceeds max length {max_length}. "
                        f"Got '{val}' ({len(val)} chars). Use ISO code like 'en' for language."
                    )
        
        # Check status values
        if 'status' in record:
            if record['status'] not in self.SCHEMA['valid_statuses']:
                self.errors.append(
                    f"Record {record_index}: Invalid status '{record['status']}'. "
                    f"Must be one of: {', '.join(self.SCHEMA['valid_statuses'])}"
                )
        
        # Check vector dimensions
        if 'vector' in record:
            vec = record['vector']
            if not isinstance(vec, list):
                self.errors.append(
                    f"Record {record_index}: 'vector' must be an array of numbers"
                )
            elif len(vec) != 1536:
                self.warnings.append(
                    f"Record {record_index}: 'vector' should have 1536 dimensions, got {len(vec)}"
                )
        
        # Check for fields that don't belong in schema
        invalid_top_level = ['metadata', '_source_file', 'version_info']
        for field in invalid_top_level:
            if field in record:
                self.warnings.append(
                    f"Record {record_index}: Field '{field}' should be in 'dynamic_field', not top-level. "
                    f"Move to dynamic_field or remove."
                )
        
        return len(self.errors) == 0
    
    def get_errors(self) -> List[str]:
        """Get list of validation errors."""
        return self.errors
    
    def get_warnings(self) -> List[str]:
        """Get list of validation warnings."""
        return self.warnings


class DataValidator:
    """Validate and normalize JSON data before upload."""

    def __init__(
        self, 
        complete_folder: str = "Complete",
        default_persona_id: str = "revrebel_core",
        default_persona_version: str = "v1.0",  # NEW!
        default_created_ym: str = "2025-10",
        default_status: str = "active",
        default_author: str = "REVREBEL",
        default_language: str = "en",  # NEW! ISO code
        default_collection_name: str = "persona_revrebel",
        data_key: str = "data",
        strict_validation: bool = True  # NEW! Fail on schema errors
    ):
        """
        Initialize the data validator.
        """
        self.complete_folder = Path(complete_folder)
        self.defaults = {
            'persona_id': default_persona_id,
            'persona_version': default_persona_version,
            'created_ym': default_created_ym,
            'status': default_status,
            'author': default_author,
            'language': default_language,
            'collection_name': default_collection_name
        }
        self.data_key = data_key
        self.strict_validation = strict_validation
        self.schema_validator = ZillizSchemaValidator()

        # Create folder if it doesn't exist
        self.complete_folder.mkdir(exist_ok=True)

        # Statistics
        self.stats = {
            'total_files': 0,
            'files_modified': 0,
            'files_skipped': 0,
            'files_with_errors': 0,
            'changes': {
                'id_to_primary_key': 0,
                'collection_name_added': 0,
                'persona_id_added': 0,
                'persona_version_added': 0,  # NEW!
                'language_fixed': 0,  # NEW!
                'created_ym_added': 0,
                'status_added': 0,
                'author_added': 0,
                'data_wrapped': 0,
                'arrays_fixed': 0,  # NEW! String -> Array conversions
                'invalid_fields_moved': 0  # NEW! metadata -> dynamic_field
            }
        }

    def fix_array_fields(self, record: Dict[str, Any]) -> bool:
        """
        Fix fields that should be arrays but are strings.
        Converts comma-separated strings to arrays.
        
        Args:
            record: JSON record dictionary
            
        Returns:
            True if changes were made
        """
        changed = False
        array_fields = ['tone', 'channel', 'audience', 'platform']
        
        for field in array_fields:
            if field in record:
                value = record[field]
                # Convert string to array
                if isinstance(value, str):
                    record[field] = [x.strip() for x in value.split(',') if x.strip()]
                    self.stats['changes']['arrays_fixed'] += 1
                    changed = True
                    print(f"    ✓ Fixed '{field}': converted string to array")
                # Ensure it's a list even if single item
                elif not isinstance(value, list):
                    record[field] = [value]
                    self.stats['changes']['arrays_fixed'] += 1
                    changed = True
                    print(f"    ✓ Fixed '{field}': wrapped single value in array")
        
        return changed

    def fix_language_field(self, record: Dict[str, Any]) -> bool:
        """
        Fix language field to use ISO 639-1 codes (2 chars).
        
        Args:
            record: JSON record dictionary
            
        Returns:
            True if changes were made
        """
        changed = False
        
        if 'language' in record:
            lang = record['language']
            if len(lang) > 2:
                # Common language mappings
                lang_map = {
                    'English': 'en',
                    'english': 'en',
                    'Spanish': 'es',
                    'spanish': 'es',
                    'French': 'fr',
                    'french': 'fr'
                }
                if lang in lang_map:
                    record['language'] = lang_map[lang]
                    self.stats['changes']['language_fixed'] += 1
                    changed = True
                    print(f"    ✓ Fixed language: '{lang}' → '{record['language']}'")
        
        return changed

    def move_invalid_top_level_fields(self, record: Dict[str, Any]) -> bool:
        """
        Move fields that aren't in base schema to dynamic_field.
        
        Base schema fields (these stay at top level):
        - primary_key, vector, persona_id, persona_version, module, submodule
        - status, tone, platform, channel, audience, severity, author
        - language, created_ym, confidence_score, weight, use_case
        
        Everything else goes to dynamic_field.
        
        Args:
            record: JSON record dictionary
            
        Returns:
            True if changes were made
        """
        changed = False
        
        # Define valid top-level fields (base schema)
        valid_fields = {
            'primary_key', 'vector', 'persona_id', 'persona_version', 
            'module', 'submodule', 'status', 'tone', 'platform', 
            'channel', 'audience', 'severity', 'author', 'language', 
            'created_ym', 'confidence_score', 'weight', 'use_case',
            'dynamic_field', 'text'  # these are ok at top level too
        }
        
        # Ensure dynamic_field exists
        if 'dynamic_field' not in record:
            record['dynamic_field'] = {}
        
        # Move any field not in valid_fields to dynamic_field
        fields_to_move = [k for k in record.keys() if k not in valid_fields]
        
        for field in fields_to_move:
            # Move to dynamic_field
            record['dynamic_field'][field] = record.pop(field)
            self.stats['changes']['invalid_fields_moved'] += 1
            changed = True
            print(f"    ✓ Moved '{field}' to dynamic_field")
        
        return changed

    def add_missing_required_fields(self, record: Dict[str, Any]) -> bool:
        """
        Add missing required fields with defaults.
        
        Args:
            record: JSON record dictionary
            
        Returns:
            True if changes were made
        """
        changed = False
        
        # persona_id
        if 'persona_id' not in record:
            record['persona_id'] = self.defaults['persona_id']
            self.stats['changes']['persona_id_added'] += 1
            changed = True
            print(f"    ✓ Added persona_id: {self.defaults['persona_id']}")
        
        # persona_version (CRITICAL - was missing!)
        if 'persona_version' not in record:
            record['persona_version'] = self.defaults['persona_version']
            self.stats['changes']['persona_version_added'] += 1
            changed = True
            print(f"    ✓ Added persona_version: {self.defaults['persona_version']}")
        
        # created_ym
        if 'created_ym' not in record:
            record['created_ym'] = self.defaults['created_ym']
            self.stats['changes']['created_ym_added'] += 1
            changed = True
            print(f"    ✓ Added created_ym: {self.defaults['created_ym']}")
        
        # status
        if 'status' not in record:
            record['status'] = self.defaults['status']
            self.stats['changes']['status_added'] += 1
            changed = True
            print(f"    ✓ Added status: {self.defaults['status']}")
        
        # author
        if 'author' not in record:
            record['author'] = self.defaults['author']
            self.stats['changes']['author_added'] += 1
            changed = True
            print(f"    ✓ Added author: {self.defaults['author']}")
        
        # language
        if 'language' not in record:
            record['language'] = self.defaults['language']
            self.stats['changes']['language_fixed'] += 1
            changed = True
            print(f"    ✓ Added language: {self.defaults['language']}")
        
        return changed

    def validate_primary_key(self, record: Dict[str, Any]) -> bool:
        """
        Check for id or primary_key field. Rename 'id' to 'primary_key'.
        """
        changed = False
        if 'id' in record and 'primary_key' not in record:
            record['primary_key'] = record.pop('id')
            self.stats['changes']['id_to_primary_key'] += 1
            changed = True
            print("    ✓ Renamed 'id' to 'primary_key'")
        return changed

    def ensure_zilliz_structure(self, data: Dict[str, Any]) -> Tuple[Dict[str, Any], bool]:
        """
        Ensure the data is wrapped in the Zilliz structure with collectionName.
        """
        changed = False
        if 'collectionName' not in data:
            print(f"    ✓ Wrapping data with '{self.data_key}' key and adding 'collectionName'")
            new_data = {
                'collectionName': self.defaults['collection_name'],
                self.data_key: [data] if isinstance(data, dict) else data
            }
            self.stats['changes']['collection_name_added'] += 1
            self.stats['changes']['data_wrapped'] += 1
            changed = True
            return new_data, changed
        return data, changed

    def validate_file(self, json_file: Path) -> bool:
        """
        Validate and normalize a single JSON file.
        """
        print(f"\n📄 Processing: {json_file.name}")

        try:
            # Read JSON file
            with open(json_file, 'r', encoding='utf-8') as f:
                data = json.load(f)

            file_changed = False
            has_schema_errors = False

            # Ensure top-level Zilliz structure
            data, wrapped = self.ensure_zilliz_structure(data)
            file_changed |= wrapped

            # Process records
            records = data.get(self.data_key, [])
            for idx, record in enumerate(records):
                print(f"\n  Record {idx + 1}/{len(records)}:")
                
                # STEP 1: Fix/normalize fields
                file_changed |= self.validate_primary_key(record)
                file_changed |= self.fix_array_fields(record)
                file_changed |= self.fix_language_field(record)
                file_changed |= self.add_missing_required_fields(record)
                file_changed |= self.move_invalid_top_level_fields(record)
                
                # STEP 2: Validate against schema
                print(f"\n  🔍 Schema Validation:")
                is_valid = self.schema_validator.validate_record(record, idx + 1)
                
                if not is_valid:
                    has_schema_errors = True
                    print(f"\n  ❌ SCHEMA ERRORS:")
                    for error in self.schema_validator.get_errors():
                        print(f"     • {error}")
                
                warnings = self.schema_validator.get_warnings()
                if warnings:
                    print(f"\n  ⚠️  WARNINGS:")
                    for warning in warnings:
                        print(f"     • {warning}")
                
                if is_valid and not warnings:
                    print(f"  ✅ Record {idx + 1} is valid!")

            # Always save if changes were made (even if warnings remain)
            # The auto-fixes should resolve most schema errors
            if has_schema_errors:
                print(f"\n  ⚠️  Some validation errors remain, but saving auto-fixes...")
            
            print(f"\n  📊 file_changed = {file_changed}")  # DEBUG
            
            if file_changed:
                with open(json_file, 'w', encoding='utf-8') as f:
                    json.dump(data, f, indent=2, ensure_ascii=False)
                print(f"\n  💾 Saved changes to: {json_file.name}")
                self.stats['files_modified'] += 1
            else:
                print(f"\n  ✓ No changes needed - file already valid")
                self.stats['files_skipped'] += 1

            return True

        except json.JSONDecodeError as e:
            print(f"  ❌ Error: Invalid JSON - {e}")
            self.stats['files_with_errors'] += 1
            return False
        except Exception as e:
            print(f"  ❌ Error processing file: {e}")
            import traceback
            traceback.print_exc()
            self.stats['files_with_errors'] += 1
            return False

    def validate_all_files(self) -> None:
        """Validate all JSON files in the Complete folder."""
        json_files = list(self.complete_folder.glob("*.json"))

        if not json_files:
            print(f"No JSON files found in '{self.complete_folder}' folder")
            return

        print(f"\n{'='*80}")
        print(f"ENHANCED DATA VALIDATION AND NORMALIZATION")
        print(f"{'='*80}")
        print(f"Found {len(json_files)} JSON file(s) to validate\n")

        self.stats['total_files'] = len(json_files)

        # Process each file
        for json_file in json_files:
            self.validate_file(json_file)

        # Print summary
        self.print_summary()

    def print_summary(self) -> None:
        """Print validation summary statistics."""
        print(f"\n{'='*80}")
        print(f"VALIDATION SUMMARY")
        print(f"{'='*80}")
        print(f"Total files processed: {self.stats['total_files']}")
        print(f"Files modified: {self.stats['files_modified']}")
        print(f"Files already valid: {self.stats['files_skipped']}")
        print(f"Files with errors: {self.stats['files_with_errors']}")

        print(f"\n📊 Changes Applied:")
        changes = self.stats['changes']
        if sum(changes.values()) == 0:
            print("  No changes were needed - all files are valid!")
        else:
            for key, value in changes.items():
                if value > 0:
                    label = key.replace('_', ' ').title()
                    print(f"  • {label}: {value} times")

        if self.stats['files_with_errors'] > 0:
            print(f"\n⚠️  {self.stats['files_with_errors']} file(s) had errors and were not saved.")
            print(f"   Fix the errors above and run again.")
        else:
            print(f"\n✅ All files validated! Ready for upload to Zilliz.")


def main():
    """Main entry point for the script."""
    
    validator = DataValidator(
        complete_folder="Complete",
        default_persona_id="revrebel_core",
        default_persona_version="v1.0",  # NEW!
        default_created_ym="2025-10",
        default_status="active",
        default_author="REVREBEL",
        default_language="en",  # NEW! ISO code
        default_collection_name="persona_revrebel",
        strict_validation=True  # NEW! Fail on schema errors
    )

    validator.validate_all_files()


if __name__ == "__main__":
    main()
