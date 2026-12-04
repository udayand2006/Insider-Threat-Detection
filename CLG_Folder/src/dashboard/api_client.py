import requests
import logging
from typing import Dict, Any

logger = logging.getLogger(__name__)

API_URL = "http://localhost:8000"

# Request timeout in seconds
REQUEST_TIMEOUT = 300  # 5 minutes for long-running analyses


def run_analysis(module: str) -> Dict[str, Any]:
    """
    Generic security analysis endpoint for any module.
    
    Args:
        module (str): Module name - IDS, IOT, UEBA, or CLOUD
    
    Returns:
        dict: Standardized AnalysisResponse with metrics and anomalies
    
    Raises:
        ConnectionError: If API server is unreachable
        ValueError: If response format is invalid
    """
    try:
        module_lower = module.lower()
        url = f"{API_URL}/{module_lower}/run-analysis"
        
        response = requests.post(url, timeout=REQUEST_TIMEOUT)
        response.raise_for_status()
        
        result = response.json()
        
        # Validate response structure
        if not isinstance(result, dict):
            raise ValueError(f"Expected dict response, got {type(result).__name__}")
        
        # Log response status
        if result.get("status") == "success":
            metrics = result.get("metrics", {})
            logger.info(
                f"{module} analysis successful: "
                f"{metrics.get('total_records', 0)} records, "
                f"{metrics.get('anomalies', 0)} anomalies"
            )
        else:
            logger.warning(f"API returned error: {result.get('error_message', 'Unknown')}")
        
        return result
        
    except requests.exceptions.ConnectionError as e:
        logger.error(f"Could not connect to API: {e}")
        raise ConnectionError(
            f"Cannot reach API at {API_URL}. "
            f"Make sure the FastAPI server is running on localhost:8000"
        )
    except requests.exceptions.Timeout:
        logger.error("API request timed out")
        raise TimeoutError(f"API request timed out after {REQUEST_TIMEOUT}s")
    except requests.exceptions.HTTPError as e:
        logger.error(f"HTTP error from API: {e.response.status_code}")
        try:
            error_detail = e.response.json()
            raise ValueError(f"API Error: {error_detail.get('detail', 'Unknown')}")
        except:
            raise ValueError(f"API returned status {e.response.status_code}")
    except requests.exceptions.RequestException as e:
        logger.error(f"Request failed: {e}")
        raise ConnectionError(f"API request failed: {str(e)}")
    except Exception as e:
        logger.exception(f"Unexpected error in run_analysis: {e}")
        raise

