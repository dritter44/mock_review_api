# Facebook API Unit Tests

This directory contains comprehensive unit tests for the Facebook API endpoints in the mock review API project.

## Test Structure

### Files
- `test_facebook_api.py` - Main test file containing all unit tests
- `test_runner.py` - Test runner script with Django configuration
- `requirements.txt` - Testing dependencies
- `__init__.py` - Package initialization

### Test Classes

#### TestFacebookGraphRatings
Tests the main Facebook Graph API ratings endpoint (`facebook_graph_ratings`):
- ✅ Valid page ID requests
- ✅ Invalid page ID handling (404 errors)
- ✅ Limit parameter validation (1-100 range)
- ✅ Invalid limit parameter handling
- ✅ Pagination with `after` parameter
- ✅ Data generation error handling
- ✅ Response format validation

#### TestListFacebookPages
Tests the Facebook pages listing endpoint (`list_facebook_pages`):
- ✅ Successful page listing
- ✅ Empty pages list handling
- ✅ Response structure validation

#### TestFacebookPageInfo
Tests the Facebook page info endpoint (`facebook_page_info`):
- ✅ Valid page info retrieval
- ✅ Invalid page ID handling (404 errors)
- ✅ Response data validation

#### TestFacebookURLPatterns
Tests URL pattern configuration:
- ✅ URL pattern structure validation
- ✅ Pattern name verification

#### TestFacebookAPIIntegration
Integration tests for complete request flows:
- ✅ Full request flow with realistic data
- ✅ End-to-end functionality testing

## Running Tests

### Prerequisites
Install testing dependencies:
```bash
pip install -r tests/requirements.txt
```

### Run All Tests
```bash
python tests/test_runner.py
```

### Run Individual Test Classes
```bash
python -m unittest tests.test_facebook_api.TestFacebookGraphRatings
python -m unittest tests.test_facebook_api.TestListFacebookPages
python -m unittest tests.test_facebook_api.TestFacebookPageInfo
python -m unittest tests.test_facebook_api.TestFacebookURLPatterns
python -m unittest tests.test_facebook_api.TestFacebookAPIIntegration
```

### Run Specific Test Methods
```bash
python -m unittest tests.test_facebook_api.TestFacebookGraphRatings.test_valid_page_id_success
```

## Test Coverage

The test suite covers:

### Functional Testing
- All three main API endpoints
- Parameter validation and error handling
- Response format verification
- Pagination functionality

### Error Handling
- 404 errors for invalid page IDs
- 400 errors for invalid parameters
- 500 errors for data generation failures
- Exception handling and proper error responses

### Edge Cases
- Empty data sets
- Boundary value testing (limit parameters)
- Invalid input types
- Missing parameters

### Integration Testing
- Complete request flows
- Realistic data scenarios
- End-to-end functionality

## Mock Strategy

The tests use Python's `unittest.mock` to:
- Mock external dependencies (`create_cached_facebook_response`)
- Mock data sources (`FACEBOOK_PAGES`)
- Simulate error conditions
- Isolate units under test

## Test Data

Tests use realistic mock data that matches the expected Facebook Graph API format:
- Review data with ratings, text, and timestamps
- Pagination cursors and metadata
- Business information and page details

## Continuous Integration

These tests are designed to run in CI/CD pipelines and provide:
- Fast execution (using in-memory database)
- Deterministic results
- Clear pass/fail indicators
- Detailed error reporting
