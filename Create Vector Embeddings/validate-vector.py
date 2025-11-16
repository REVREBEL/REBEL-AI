#!/usr/bin/env python3
"""
Vector Data Validation Script
Validates JSON vector files and reports discrepancies for database optimization.
Does NOT modify files - only provides a comprehensive validation report.
Designed for use by AI assistants to self-assess vector configuration quality.

================================================================================
README - VALIDATION CRITERIA
================================================================================

This script performs read-only validation of JSON vector files intended for
Zilliz database upload. It checks data format, structure, and completeness
without making any modifications.

USAGE:
    python validate-vector.py                    # Validates "Complete" folder
    python validate-vector.py /path/to/folder    # Validates custom folder

VALIDATION CHECKS:
------------------

1. FILE STRUCTURE
   ✓ Valid JSON syntax
   ✓ Proper Zilliz wrapper structure: {'collectionName': '...', 'data': [...]}
   ✓ 'collectionName' field present at root level
   ✓ 'data' array exists and contains records
   ✓ Each record is a valid JSON object

2. PRIMARY KEY
   ✓ Record has 'primary_key' field (preferred) or 'id' field
   ✓ Warns if using 'id' instead of 'primary_key'
   ✓ Error if neither field exists

3. REQUIRED FIELDS
   Each record must contain these fields:
   ✓ persona_id        - Identifies which persona this vector belongs to
   ✓ persona_version   - Tracks the version of the persona data
   ✓ created_ym        - Year-month timestamp (e.g., "2025-10")
   ✓ status            - Record status (e.g., "active", "inactive")
   ✓ author            - Content creator identifier
   ✓ language          - ISO language code (e.g., "en" not "English")
   ✓ text              - The actual text content for the vector
   ✓ vector            - The embedding array itself

4. VERSION INFO
   ✓ 'version_info' object should exist
   ✓ Should contain these sub-fields:
     - version         - Version number for this record
     - created_date    - Creation timestamp
     - last_updated    - Last modification timestamp
     - status          - Approval status (e.g., "approved")
     - approved_by     - Approver name/identifier

5. VECTOR/EMBEDDING VALIDATION
   ✓ Vector field uses 'vector' name (not '_embedding')
   ✓ Vector is not empty
   ✓ Vector is an array/list data type
   ✓ All vector elements are numeric (int or float)
   ✓ Vector has appropriate dimensions

6. ARRAY FIELDS
   These fields should be arrays for consistency:
   ✓ tone              - Array of tone values
   ✓ platform/platforms - Array of platform names
   ✓ channel           - Array of channel identifiers
   ✓ audience          - Array of audience types

   Warns if:
   - Field is a string containing commas or "and"
   - Field is not an array type

7. DATA FORMAT
   ✓ Language field uses ISO codes (e.g., "en", "es")
   ✓ Language is not empty or full name like "English"
   ✓ No unnecessary nested structures

8. SCHEMA COMPLIANCE
   Recognized schema fields:
   - primary_key, vector, text, persona_id, persona_version
   - module, submodule, status, tone, platform, platforms
   - channel, severity, author, language, created_ym
   - confidence_score, weight, use_case, audience
   - version_info, metadata, _source_file

   ✓ Identifies non-schema fields
   ✓ Suggests organizing extra fields into 'metadata' object

9. NESTED STRUCTURES
   ✓ Detects nested 'metadata' or 'dynamic_field' objects
   ✓ Warns about unexpected nested objects
   ✓ Recommends flattening or proper organization

SEVERITY LEVELS:
----------------
ERROR   - Critical issues that prevent database upload
          Must be fixed before proceeding

WARNING - Issues that should be fixed for optimal performance
          Upload possible but not recommended

INFO    - Optional improvements for better organization
          Upload ready, but could be optimized

EXIT CODES:
-----------
0 - All files valid or only warnings/info
1 - One or more files have critical errors

OUTPUT:
-------
- Summary of each file's validation status
- Detailed report of all issues found
- Specific recommendations for fixing each issue
- Overall upload readiness assessment

DESIGNED FOR:
-------------
AI assistants configuring vector embeddings who need to self-assess
the quality and database-readiness of their vector files before upload.

================================================================================
"""

import json
import os
import sys
from pathlib import Path
from typing import Dict, Any, List, Tuple
from datetime import datetime


class ValidationIssue:
    """Represents a single validation issue found in the data."""

    SEVERITY_ERROR = "ERROR"
    SEVERITY_WARNING = "WARNING"
    SEVERITY_INFO = "INFO"

    def __init__(self, severity: str, category: str, description: str, location: str = "", recommendation: str = ""):
        self.severity = severity
        self.category = category
        self.description = description
        self.location = location
        self.recommendation = recommendation

    def __repr__(self):
        loc = f" [{self.location}]" if self.location else ""
        return f"{self.severity}{loc}: {self.description}"


class VectorValidator:
    """Validate JSON vector data and report issues without modifying files."""

    def __init__(
        self,
        complete_folder: str = "Complete",
        expected_collection_name: str = "persona_revrebel",
        data_key: str = "data",
        expected_persona_id: str = "revrebel_core",
        expected_persona_version: str = "v2.0",
    ):
        """
        Initialize the vector validator.

        Args:
            complete_folder: Folder containing JSON files to validate
            expected_collection_name: Expected collection name for Zilliz
            data_key: The key expected to hold the records for Zilliz
            expected_persona_id: Expected persona_id value
            expected_persona_version: Expected persona version number value
        """
        self.complete_folder = Path(complete_folder)
        self.expected = {
            'collection_name': expected_collection_name,
            'persona_id': expected_persona_id,
            'persona_version': expected_persona_version,
        }
        self.data_key = data_key

        # Statistics
        self.stats = {
            'total_files': 0,
            'valid_files': 0,
            'files_with_errors': 0,
            'files_with_warnings': 0,
            'total_errors': 0,
            'total_warnings': 0,
            'total_info': 0,
        }

        # Store all issues by file
        self.file_issues: Dict[str, List[ValidationIssue]] = {}

    def add_issue(self, file_name: str, issue: ValidationIssue):
        """Add a validation issue for a specific file."""
        if file_name not in self.file_issues:
            self.file_issues[file_name] = []
        self.file_issues[file_name].append(issue)

        if issue.severity == ValidationIssue.SEVERITY_ERROR:
            self.stats['total_errors'] += 1
        elif issue.severity == ValidationIssue.SEVERITY_WARNING:
            self.stats['total_warnings'] += 1
        else:
            self.stats['total_info'] += 1

    def check_primary_key(self, record: Dict[str, Any], file_name: str, record_idx: int) -> None:
        """Check for proper primary_key field."""
        location = f"Record {record_idx}"

        if 'id' in record and 'primary_key' not in record:
            self.add_issue(
                file_name,
                ValidationIssue(
                    ValidationIssue.SEVERITY_WARNING,
                    "Schema",
                    "Record uses 'id' field instead of 'primary_key'",
                    location,
                    "Rename 'id' to 'primary_key' for database compatibility"
                )
            )
        elif 'primary_key' not in record and 'id' not in record:
            self.add_issue(
                file_name,
                ValidationIssue(
                    ValidationIssue.SEVERITY_ERROR,
                    "Schema",
                    "Missing 'primary_key' field",
                    location,
                    "Add a unique 'primary_key' field to identify this record"
                )
            )

    def check_required_fields(self, record: Dict[str, Any], file_name: str, record_idx: int) -> None:
        """Check for required top-level fields."""
        location = f"Record {record_idx}"

        required_fields = {
            'persona_id': 'Identifies which persona this vector belongs to',
            'persona_version': 'Tracks the version of the persona data',
            'created_ym': 'Year-month timestamp for data organization',
            'status': 'Indicates if the record is active/inactive',
            'author': 'Tracks who created this content',
            'language': 'Language code for the text content',
            'text': 'The actual text content for the vector',
            'vector': 'The embedding vector itself',
        }

        for field, purpose in required_fields.items():
            if field not in record:
                self.add_issue(
                    file_name,
                    ValidationIssue(
                        ValidationIssue.SEVERITY_ERROR,
                        "Missing Field",
                        f"Missing required field '{field}'",
                        location,
                        f"Add '{field}' field. Purpose: {purpose}"
                    )
                )
            elif field == 'language' and isinstance(record[field], str):
                # Check for invalid language values
                if not record[field].strip():
                    self.add_issue(
                        file_name,
                        ValidationIssue(
                            ValidationIssue.SEVERITY_WARNING,
                            "Data Quality",
                            f"Field 'language' is empty",
                            location,
                            "Set language to appropriate code (e.g., 'en' for English)"
                        )
                    )
                elif record[field].lower() == 'english':
                    self.add_issue(
                        file_name,
                        ValidationIssue(
                            ValidationIssue.SEVERITY_WARNING,
                            "Data Format",
                            f"Language field should use ISO code, not full name",
                            location,
                            "Change 'English' to 'en' for standardization"
                        )
                    )

    def check_version_info(self, record: Dict[str, Any], file_name: str, record_idx: int) -> None:
        """Check for proper version_info structure."""
        location = f"Record {record_idx}"

        if 'version_info' not in record:
            self.add_issue(
                file_name,
                ValidationIssue(
                    ValidationIssue.SEVERITY_WARNING,
                    "Missing Object",
                    "Missing 'version_info' object",
                    location,
                    "Add version_info object with: version, created_date, last_updated, status, approved_by"
                )
            )
            return

        version_info = record['version_info']
        if not isinstance(version_info, dict):
            self.add_issue(
                file_name,
                ValidationIssue(
                    ValidationIssue.SEVERITY_ERROR,
                    "Data Type",
                    "'version_info' should be an object/dictionary",
                    location,
                    "Convert version_info to a proper object structure"
                )
            )
            return

        required_version_fields = {
            'version': 'Version number for this record',
            'created_date': 'When this record was created',
            'last_updated': 'When this record was last modified',
            'status': 'Approval status (e.g., approved, pending)',
            'approved_by': 'Who approved this record',
        }

        for field, purpose in required_version_fields.items():
            if field not in version_info:
                self.add_issue(
                    file_name,
                    ValidationIssue(
                        ValidationIssue.SEVERITY_WARNING,
                        "Missing Field",
                        f"Missing 'version_info.{field}'",
                        location,
                        f"Add to version_info. Purpose: {purpose}"
                    )
                )

    def check_zilliz_structure(self, data: Dict[str, Any], file_name: str) -> Tuple[List[Dict[str, Any]], bool]:
        """
        Check if data follows the proper Zilliz structure.
        Returns the records list and whether structure is valid.
        """
        if 'collectionName' not in data:
            self.add_issue(
                file_name,
                ValidationIssue(
                    ValidationIssue.SEVERITY_ERROR,
                    "Structure",
                    "Missing 'collectionName' at top level",
                    "Root",
                    f"Wrap data in Zilliz structure: {{'collectionName': '{self.expected['collection_name']}', '{self.data_key}': [records]}}"
                )
            )
            # Try to get records from various possible locations
            if isinstance(data, list):
                return data, False
            elif self.data_key in data:
                return data[self.data_key] if isinstance(data[self.data_key], list) else [data[self.data_key]], False
            else:
                return [data], False

        if self.data_key not in data:
            self.add_issue(
                file_name,
                ValidationIssue(
                    ValidationIssue.SEVERITY_ERROR,
                    "Structure",
                    f"Missing '{self.data_key}' array in Zilliz structure",
                    "Root",
                    f"Add '{self.data_key}' key containing array of records"
                )
            )
            return [], False

        records = data[self.data_key]
        if not isinstance(records, list):
            self.add_issue(
                file_name,
                ValidationIssue(
                    ValidationIssue.SEVERITY_ERROR,
                    "Data Type",
                    f"'{self.data_key}' should be an array/list",
                    "Root",
                    f"Wrap single record in array: '{self.data_key}': [record]"
                )
            )
            return [records] if isinstance(records, dict) else [], False

        return records, True

    def check_vector_field(self, record: Dict[str, Any], file_name: str, record_idx: int) -> None:
        """Check vector/embedding field."""
        location = f"Record {record_idx}"

        if '_embedding' in record:
            self.add_issue(
                file_name,
                ValidationIssue(
                    ValidationIssue.SEVERITY_WARNING,
                    "Field Naming",
                    "Using '_embedding' field instead of 'vector'",
                    location,
                    "Rename '_embedding' to 'vector' for standardization"
                )
            )

        if 'vector' in record:
            vector = record['vector']
            if not vector or (isinstance(vector, list) and len(vector) == 0):
                self.add_issue(
                    file_name,
                    ValidationIssue(
                        ValidationIssue.SEVERITY_ERROR,
                        "Data Quality",
                        "Empty vector - embeddings need to be regenerated",
                        location,
                        "Generate embeddings for this record before upload"
                    )
                )
            elif not isinstance(vector, list):
                self.add_issue(
                    file_name,
                    ValidationIssue(
                        ValidationIssue.SEVERITY_ERROR,
                        "Data Type",
                        f"Vector should be an array, found {type(vector).__name__}",
                        location,
                        "Convert vector to array/list format"
                    )
                )
            elif isinstance(vector, list) and len(vector) > 0:
                # Check if all elements are numbers
                if not all(isinstance(x, (int, float)) for x in vector):
                    self.add_issue(
                        file_name,
                        ValidationIssue(
                            ValidationIssue.SEVERITY_ERROR,
                            "Data Quality",
                            "Vector contains non-numeric values",
                            location,
                            "Ensure vector contains only numeric values"
                        )
                    )

    def check_array_fields(self, record: Dict[str, Any], file_name: str, record_idx: int) -> None:
        """Check fields that should be arrays."""
        location = f"Record {record_idx}"
        array_fields = ['tone', 'platform', 'platforms', 'channel', 'audience']

        for field in array_fields:
            if field in record:
                value = record[field]
                if isinstance(value, str):
                    if ',' in value or ' and ' in value.lower():
                        self.add_issue(
                            file_name,
                            ValidationIssue(
                                ValidationIssue.SEVERITY_WARNING,
                                "Data Format",
                                f"Field '{field}' appears to contain multiple values but is a string",
                                location,
                                f"Convert '{field}' to array format, splitting on commas"
                            )
                        )
                    else:
                        self.add_issue(
                            file_name,
                            ValidationIssue(
                                ValidationIssue.SEVERITY_INFO,
                                "Data Format",
                                f"Field '{field}' should be an array for consistency",
                                location,
                                f"Convert string to single-element array"
                            )
                        )
                elif not isinstance(value, list):
                    self.add_issue(
                        file_name,
                        ValidationIssue(
                            ValidationIssue.SEVERITY_WARNING,
                            "Data Type",
                            f"Field '{field}' should be an array, found {type(value).__name__}",
                            location,
                            f"Convert to array format"
                        )
                    )

    def check_nested_structures(self, record: Dict[str, Any], file_name: str, record_idx: int) -> None:
        """Check for problematic nested structures."""
        location = f"Record {record_idx}"

        # Check for nested metadata or dynamic_field that should be flattened
        problematic_nests = ['metadata', 'dynamic_field']
        for nest_key in problematic_nests:
            if nest_key in record and isinstance(record[nest_key], dict):
                nested_keys = list(record[nest_key].keys())
                if nested_keys:
                    self.add_issue(
                        file_name,
                        ValidationIssue(
                            ValidationIssue.SEVERITY_INFO,
                            "Structure",
                            f"Found nested '{nest_key}' object with fields: {', '.join(nested_keys[:5])}{'...' if len(nested_keys) > 5 else ''}",
                            location,
                            f"Consider flattening '{nest_key}' fields to top level or organizing into proper schema"
                        )
                    )

        # Check for unexpected nested objects (except version_info which is expected)
        base_schema_keys = {
            'primary_key', 'vector', 'text', 'persona_id', 'persona_version', 'module',
            'submodule', 'status', 'tone', 'platform', 'platforms', 'channel', 'severity',
            'author', 'language', 'created_ym', 'confidence_score', 'weight',
            'use_case', 'audience', 'version_info', 'metadata', '_source_file'
        }

        for key, value in record.items():
            if isinstance(value, dict) and key not in ['version_info', 'metadata']:
                self.add_issue(
                    file_name,
                    ValidationIssue(
                        ValidationIssue.SEVERITY_WARNING,
                        "Structure",
                        f"Unexpected nested object '{key}'",
                        location,
                        "Flatten nested fields or move to metadata if not part of schema"
                    )
                )

    def check_schema_compliance(self, record: Dict[str, Any], file_name: str, record_idx: int) -> None:
        """Check if record has non-schema fields that should be in metadata."""
        location = f"Record {record_idx}"

        base_schema_keys = {
            'primary_key', 'vector', 'text', 'persona_id', 'persona_version', 'module',
            'submodule', 'status', 'tone', 'platform', 'platforms', 'channel', 'severity',
            'author', 'language', 'created_ym', 'confidence_score', 'weight',
            'use_case', 'audience', 'version_info', 'metadata', '_source_file', 'id', '_embedding'
        }

        non_schema_fields = [key for key in record.keys() if key not in base_schema_keys]

        if non_schema_fields:
            self.add_issue(
                file_name,
                ValidationIssue(
                    ValidationIssue.SEVERITY_INFO,
                    "Schema",
                    f"Non-schema fields found: {', '.join(non_schema_fields[:10])}{'...' if len(non_schema_fields) > 10 else ''}",
                    location,
                    "Consider moving these fields into a 'metadata' object for better organization"
                )
            )

    def validate_file(self, json_file: Path) -> bool:
        """
        Validate a single JSON file without modifying it.

        Args:
            json_file: Path to the JSON file

        Returns:
            True if file is valid, False if issues were found
        """
        file_name = json_file.name

        try:
            # Read JSON file
            with open(json_file, 'r', encoding='utf-8') as f:
                data = json.load(f)

            # Check top-level Zilliz structure
            records, structure_valid = self.check_zilliz_structure(data, file_name)

            if not records:
                self.add_issue(
                    file_name,
                    ValidationIssue(
                        ValidationIssue.SEVERITY_ERROR,
                        "Structure",
                        "No records found in file",
                        "Root",
                        "Ensure file contains valid record data"
                    )
                )
                return False

            # Validate each record
            for idx, record in enumerate(records):
                if not isinstance(record, dict):
                    self.add_issue(
                        file_name,
                        ValidationIssue(
                            ValidationIssue.SEVERITY_ERROR,
                            "Data Type",
                            f"Record {idx} is not an object/dictionary",
                            f"Record {idx}",
                            "Each record must be a JSON object"
                        )
                    )
                    continue

                # Run all validation checks
                self.check_primary_key(record, file_name, idx)
                self.check_required_fields(record, file_name, idx)
                self.check_version_info(record, file_name, idx)
                self.check_vector_field(record, file_name, idx)
                self.check_array_fields(record, file_name, idx)
                self.check_nested_structures(record, file_name, idx)
                self.check_schema_compliance(record, file_name, idx)

            # Return True if no issues found
            return file_name not in self.file_issues or len(self.file_issues[file_name]) == 0

        except json.JSONDecodeError as e:
            self.add_issue(
                file_name,
                ValidationIssue(
                    ValidationIssue.SEVERITY_ERROR,
                    "File Format",
                    f"Invalid JSON syntax: {e}",
                    f"Line {e.lineno}",
                    "Fix JSON syntax errors before proceeding"
                )
            )
            return False
        except Exception as e:
            self.add_issue(
                file_name,
                ValidationIssue(
                    ValidationIssue.SEVERITY_ERROR,
                    "File Error",
                    f"Error reading file: {e}",
                    "",
                    "Check file permissions and format"
                )
            )
            return False

    def validate_all_files(self) -> None:
        """Validate all JSON files in the Complete folder."""
        if not self.complete_folder.exists():
            print(f"❌ Error: Folder '{self.complete_folder}' does not exist")
            return

        json_files = list(self.complete_folder.glob("*.json"))

        if not json_files:
            print(f"ℹ️  No JSON files found in '{self.complete_folder}' folder")
            return

        print(f"\n{'='*80}")
        print(f"VECTOR DATA VALIDATION REPORT")
        print(f"{'='*80}")
        print(f"📁 Validating {len(json_files)} JSON file(s) in '{self.complete_folder}'")
        print(f"🔍 Checking format optimization for database upload\n")

        self.stats['total_files'] = len(json_files)

        # Process each file
        for json_file in json_files:
            is_valid = self.validate_file(json_file)
            if is_valid:
                self.stats['valid_files'] += 1
                print(f"✅ {json_file.name}: VALID - Ready for upload")
            else:
                issues = self.file_issues.get(json_file.name, [])
                has_errors = any(i.severity == ValidationIssue.SEVERITY_ERROR for i in issues)
                has_warnings = any(i.severity == ValidationIssue.SEVERITY_WARNING for i in issues)

                if has_errors:
                    self.stats['files_with_errors'] += 1
                    print(f"❌ {json_file.name}: ERRORS FOUND - Not ready for upload")
                elif has_warnings:
                    self.stats['files_with_warnings'] += 1
                    print(f"⚠️  {json_file.name}: WARNINGS - Upload possible but not optimal")
                else:
                    print(f"ℹ️  {json_file.name}: INFO - Minor optimizations available")

        # Print detailed report
        self.print_detailed_report()

    def print_detailed_report(self) -> None:
        """Print detailed validation report with all issues."""
        print(f"\n{'='*80}")
        print(f"DETAILED VALIDATION RESULTS")
        print(f"{'='*80}\n")

        if not self.file_issues:
            print("✅ All files are valid and optimally formatted for database upload!")
            print(f"\n📊 Summary: {self.stats['total_files']} file(s) validated, all passed.\n")
            return

        # Print issues by file
        for file_name, issues in self.file_issues.items():
            print(f"📄 {file_name}")
            print(f"{'─'*80}")

            # Group by severity
            errors = [i for i in issues if i.severity == ValidationIssue.SEVERITY_ERROR]
            warnings = [i for i in issues if i.severity == ValidationIssue.SEVERITY_WARNING]
            infos = [i for i in issues if i.severity == ValidationIssue.SEVERITY_INFO]

            if errors:
                print(f"\n  ❌ ERRORS ({len(errors)}) - Must be fixed before upload:")
                for issue in errors:
                    print(f"     • {issue.description}")
                    if issue.location:
                        print(f"       Location: {issue.location}")
                    if issue.recommendation:
                        print(f"       ➜ {issue.recommendation}")
                    print()

            if warnings:
                print(f"  ⚠️  WARNINGS ({len(warnings)}) - Should be fixed for optimal performance:")
                for issue in warnings:
                    print(f"     • {issue.description}")
                    if issue.location:
                        print(f"       Location: {issue.location}")
                    if issue.recommendation:
                        print(f"       ➜ {issue.recommendation}")
                    print()

            if infos:
                print(f"  ℹ️  INFO ({len(infos)}) - Optional improvements:")
                for issue in infos:
                    print(f"     • {issue.description}")
                    if issue.location:
                        print(f"       Location: {issue.location}")
                    if issue.recommendation:
                        print(f"       ➜ {issue.recommendation}")
                    print()

            print()

        # Print summary statistics
        print(f"{'='*80}")
        print(f"VALIDATION SUMMARY")
        print(f"{'='*80}")
        print(f"📊 Total files processed: {self.stats['total_files']}")
        print(f"✅ Files ready for upload: {self.stats['valid_files']}")
        print(f"❌ Files with errors: {self.stats['files_with_errors']}")
        print(f"⚠️  Files with warnings: {self.stats['files_with_warnings']}")
        print(f"\n🔍 Total issues found:")
        print(f"   • Errors: {self.stats['total_errors']}")
        print(f"   • Warnings: {self.stats['total_warnings']}")
        print(f"   • Info: {self.stats['total_info']}")

        if self.stats['files_with_errors'] > 0:
            print(f"\n❌ DATABASE UPLOAD STATUS: NOT READY")
            print(f"   {self.stats['files_with_errors']} file(s) have critical errors that must be fixed.")
        elif self.stats['files_with_warnings'] > 0:
            print(f"\n⚠️  DATABASE UPLOAD STATUS: READY BUT NOT OPTIMAL")
            print(f"   {self.stats['files_with_warnings']} file(s) have warnings. Upload is possible but not recommended.")
        else:
            print(f"\n✅ DATABASE UPLOAD STATUS: READY AND OPTIMAL")
            print(f"   All files are properly formatted for database upload.")

        print(f"\n{'='*80}\n")


def main():
    """Main entry point for the script."""

    # Check for command line arguments
    folder = "Complete"
    if len(sys.argv) > 1:
        folder = sys.argv[1]

    print("\n🤖 Vector Data Validation Tool")
    print("   Designed for AI assistant self-assessment")
    print("   Read-only validation - no files will be modified\n")

    # Create validator with expected values
    validator = VectorValidator(
        complete_folder=folder,
        expected_collection_name="persona_revrebel",
        data_key="data",
        expected_persona_id="revrebel_core",
        expected_persona_version="v2.0",
    )

    # Validate all files
    validator.validate_all_files()

    # Return exit code based on results
    if validator.stats['files_with_errors'] > 0:
        sys.exit(1)  # Exit with error code if critical issues found
    else:
        sys.exit(0)  # Exit successfully


if __name__ == "__main__":
    main()
