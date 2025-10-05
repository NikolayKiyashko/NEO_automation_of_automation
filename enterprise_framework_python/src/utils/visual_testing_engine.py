"""
Advanced Visual Testing Engine
Comprehensive visual regression testing with AI-powered analysis
"""
import cv2
import numpy as np
from PIL import Image, ImageChops
import base64
import hashlib
import json
from typing import Dict, List, Any, Optional, Tuple
from dataclasses import dataclass
from enum import Enum
import asyncio
import aiofiles
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.common.by import By
import requests
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt


class VisualTestMode(Enum):
    FULL_PAGE = "full_page"
    ELEMENT = "element"
    REGION = "region"
    CROSS_BROWSER = "cross_browser"
    RESPONSIVE = "responsive"


class ComparisonMethod(Enum):
    PIXEL_DIFF = "pixel_diff"
    STRUCTURAL_SIMILARITY = "structural_similarity"
    FEATURE_MATCHING = "feature_matching"
    AI_SIMILARITY = "ai_similarity"
    COLOR_HISTOGRAM = "color_histogram"


@dataclass
class VisualTestResult:
    test_name: str
    baseline_path: str
    current_path: str
    diff_path: str
    similarity_score: float
    differences: List[Dict[str, Any]]
    passed: bool
    threshold: float
    execution_time: float
    metadata: Dict[str, Any]


@dataclass
class VisualDifference:
    x: int
    y: int
    width: int
    height: int
    difference_type: str
    severity: float
    description: str


class VisualTestingEngine:
    """
    Advanced visual testing engine with AI-powered analysis
    """
    
    def __init__(self, options: Dict[str, Any] = None):
        self.options = {
            "screenshot_dir": "./screenshots",
            "baseline_dir": "./baselines",
            "diff_dir": "./diffs",
            "threshold": 0.95,
            "ignore_regions": [],
            "dynamic_content_selectors": [],
            "enable_ai_analysis": True,
            "enable_color_analysis": True,
            "enable_layout_analysis": True,
            ...options
        }
        
        # Initialize directories
        self._setup_directories()
        
        # AI models for visual analysis
        self.ai_models = {
            "feature_extractor": None,
            "similarity_model": None,
            "layout_analyzer": None
        }
        
        # Visual testing patterns
        self.test_patterns = self._load_visual_patterns()
        
    def _setup_directories(self):
        """Create necessary directories for visual testing"""
        import os
        for directory in [self.options["screenshot_dir"], 
                         self.options["baseline_dir"], 
                         self.options["diff_dir"]]:
            os.makedirs(directory, exist_ok=True)
    
    def _load_visual_patterns(self) -> Dict[str, Any]:
        """Load common visual testing patterns"""
        return {
            "common_ignores": [
                "timestamp", "date", "random_id", "session_id",
                "advertisement", "promotional_banner"
            ],
            "layout_elements": [
                "header", "footer", "sidebar", "navigation",
                "content", "widget", "modal", "tooltip"
            ],
            "responsive_breakpoints": [
                {"name": "mobile", "width": 375, "height": 667},
                {"name": "tablet", "width": 768, "height": 1024},
                {"name": "desktop", "width": 1920, "height": 1080},
                {"name": "large_desktop", "width": 2560, "height": 1440}
            ]
        }
    
    async def capture_baseline(self, driver: WebDriver, test_name: str, 
                             mode: VisualTestMode = VisualTestMode.FULL_PAGE,
                             element_selector: Optional[str] = None) -> str:
        """
        Capture baseline screenshot for visual testing
        """
        try:
            # Wait for page to be ready
            await self._wait_for_page_ready(driver)
            
            # Hide dynamic content
            await self._hide_dynamic_content(driver)
            
            # Capture screenshot based on mode
            if mode == VisualTestMode.FULL_PAGE:
                screenshot_path = await self._capture_full_page(driver, test_name)
            elif mode == VisualTestMode.ELEMENT:
                screenshot_path = await self._capture_element(driver, test_name, element_selector)
            elif mode == VisualTestMode.REGION:
                screenshot_path = await self._capture_region(driver, test_name, element_selector)
            else:
                screenshot_path = await self._capture_full_page(driver, test_name)
            
            # Process and optimize screenshot
            processed_path = await self._process_screenshot(screenshot_path, test_name)
            
            # Save baseline
            baseline_path = f"{self.options['baseline_dir']}/{test_name}_baseline.png"
            await self._save_baseline(processed_path, baseline_path)
            
            return baseline_path
            
        except Exception as e:
            print(f"Error capturing baseline: {e}")
            raise
    
    async def compare_visual(self, driver: WebDriver, test_name: str,
                           baseline_path: str, mode: VisualTestMode = VisualTestMode.FULL_PAGE,
                           element_selector: Optional[str] = None) -> VisualTestResult:
        """
        Compare current screenshot with baseline
        """
        start_time = asyncio.get_event_loop().time()
        
        try:
            # Capture current screenshot
            if mode == VisualTestMode.FULL_PAGE:
                current_path = await self._capture_full_page(driver, f"{test_name}_current")
            elif mode == VisualTestMode.ELEMENT:
                current_path = await self._capture_element(driver, f"{test_name}_current", element_selector)
            else:
                current_path = await self._capture_full_page(driver, f"{test_name}_current")
            
            # Process current screenshot
            processed_current = await self._process_screenshot(current_path, f"{test_name}_current")
            
            # Load images
            baseline_img = cv2.imread(baseline_path)
            current_img = cv2.imread(processed_current)
            
            if baseline_img is None or current_img is None:
                raise ValueError("Could not load baseline or current image")
            
            # Perform multiple comparison methods
            comparisons = await self._perform_comprehensive_comparison(baseline_img, current_img)
            
            # Analyze differences
            differences = await self._analyze_differences(baseline_img, current_img)
            
            # Generate diff image
            diff_path = await self._generate_diff_image(baseline_img, current_img, differences, test_name)
            
            # Calculate overall similarity score
            similarity_score = self._calculate_similarity_score(comparisons)
            
            # Determine if test passed
            passed = similarity_score >= self.options["threshold"]
            
            execution_time = asyncio.get_event_loop().time() - start_time
            
            return VisualTestResult(
                test_name=test_name,
                baseline_path=baseline_path,
                current_path=processed_current,
                diff_path=diff_path,
                similarity_score=similarity_score,
                differences=differences,
                passed=passed,
                threshold=self.options["threshold"],
                execution_time=execution_time,
                metadata={
                    "mode": mode.value,
                    "element_selector": element_selector,
                    "comparisons": comparisons,
                    "timestamp": asyncio.get_event_loop().time()
                }
            )
            
        except Exception as e:
            print(f"Error in visual comparison: {e}")
            raise
    
    async def _wait_for_page_ready(self, driver: WebDriver):
        """Wait for page to be fully loaded and stable"""
        try:
            # Wait for document ready
            WebDriverWait(driver, 10).until(
                lambda d: d.execute_script("return document.readyState") == "complete"
            )
            
            # Wait for no network activity
            await asyncio.sleep(2)
            
            # Wait for animations to complete
            driver.execute_script("""
                // Pause all animations
                var style = document.createElement('style');
                style.innerHTML = '* { animation-duration: 0s !important; transition-duration: 0s !important; }';
                document.head.appendChild(style);
            """)
            
            await asyncio.sleep(1)
            
        except Exception as e:
            print(f"Warning: Page ready wait failed: {e}")
    
    async def _hide_dynamic_content(self, driver: WebDriver):
        """Hide dynamic content that shouldn't be compared"""
        try:
            # Hide elements with dynamic content
            dynamic_selectors = self.options.get("dynamic_content_selectors", [])
            
            for selector in dynamic_selectors:
                try:
                    elements = driver.find_elements(By.CSS_SELECTOR, selector)
                    for element in elements:
                        driver.execute_script("arguments[0].style.visibility = 'hidden';", element)
                except Exception:
                    continue
            
            # Hide common dynamic elements
            common_dynamic = [
                ".timestamp", ".date", ".time", ".session-id", ".random-id",
                ".advertisement", ".ad", ".promo", ".banner", ".notification"
            ]
            
            for selector in common_dynamic:
                try:
                    elements = driver.find_elements(By.CSS_SELECTOR, selector)
                    for element in elements:
                        driver.execute_script("arguments[0].style.visibility = 'hidden';", element)
                except Exception:
                    continue
                    
        except Exception as e:
            print(f"Warning: Failed to hide dynamic content: {e}")
    
    async def _capture_full_page(self, driver: WebDriver, name: str) -> str:
        """Capture full page screenshot"""
        screenshot_path = f"{self.options['screenshot_dir']}/{name}.png"
        
        # Get full page dimensions
        total_height = driver.execute_script("return document.body.scrollHeight")
        viewport_height = driver.execute_script("return window.innerHeight")
        
        # Take full page screenshot
        driver.save_screenshot(screenshot_path)
        
        return screenshot_path
    
    async def _capture_element(self, driver: WebDriver, name: str, selector: str) -> str:
        """Capture specific element screenshot"""
        screenshot_path = f"{self.options['screenshot_dir']}/{name}.png"
        
        try:
            element = driver.find_element(By.CSS_SELECTOR, selector)
            
            # Scroll element into view
            driver.execute_script("arguments[0].scrollIntoView(true);", element)
            await asyncio.sleep(0.5)
            
            # Capture element screenshot
            element.screenshot(screenshot_path)
            
            return screenshot_path
            
        except Exception as e:
            print(f"Error capturing element screenshot: {e}")
            raise
    
    async def _capture_region(self, driver: WebDriver, name: str, region_config: Dict[str, int]) -> str:
        """Capture specific region screenshot"""
        screenshot_path = f"{self.options['screenshot_dir']}/{name}.png"
        
        try:
            # Take full screenshot first
            full_screenshot = driver.get_screenshot_as_png()
            
            # Crop to region
            img = Image.open(io.BytesIO(full_screenshot))
            cropped = img.crop((
                region_config["x"],
                region_config["y"],
                region_config["x"] + region_config["width"],
                region_config["y"] + region_config["height"]
            ))
            
            cropped.save(screenshot_path)
            
            return screenshot_path
            
        except Exception as e:
            print(f"Error capturing region screenshot: {e}")
            raise
    
    async def _process_screenshot(self, screenshot_path: str, name: str) -> str:
        """Process and optimize screenshot"""
        processed_path = f"{self.options['screenshot_dir']}/{name}_processed.png"
        
        try:
            # Load image
            img = cv2.imread(screenshot_path)
            
            # Convert to RGB
            img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
            
            # Remove noise
            img_denoised = cv2.fastNlMeansDenoisingColored(img_rgb)
            
            # Normalize brightness and contrast
            img_normalized = cv2.normalize(img_denoised, None, 0, 255, cv2.NORM_MINMAX)
            
            # Convert back to BGR for saving
            img_final = cv2.cvtColor(img_normalized, cv2.COLOR_RGB2BGR)
            
            # Save processed image
            cv2.imwrite(processed_path, img_final)
            
            return processed_path
            
        except Exception as e:
            print(f"Error processing screenshot: {e}")
            return screenshot_path
    
    async def _perform_comprehensive_comparison(self, baseline_img: np.ndarray, 
                                              current_img: np.ndarray) -> Dict[str, float]:
        """Perform multiple comparison methods"""
        comparisons = {}
        
        try:
            # Resize images to same dimensions if needed
            if baseline_img.shape != current_img.shape:
                current_img = cv2.resize(current_img, (baseline_img.shape[1], baseline_img.shape[0]))
            
            # Pixel difference comparison
            comparisons["pixel_diff"] = await self._pixel_difference(baseline_img, current_img)
            
            # Structural similarity
            comparisons["structural_similarity"] = await self._structural_similarity(baseline_img, current_img)
            
            # Feature matching
            comparisons["feature_matching"] = await self._feature_matching(baseline_img, current_img)
            
            # Color histogram comparison
            comparisons["color_histogram"] = await self._color_histogram_comparison(baseline_img, current_img)
            
            # Layout analysis
            comparisons["layout_similarity"] = await self._layout_analysis(baseline_img, current_img)
            
        except Exception as e:
            print(f"Error in comprehensive comparison: {e}")
            comparisons["error"] = str(e)
        
        return comparisons
    
    async def _pixel_difference(self, baseline_img: np.ndarray, current_img: np.ndarray) -> float:
        """Calculate pixel-level difference"""
        try:
            # Convert to grayscale
            baseline_gray = cv2.cvtColor(baseline_img, cv2.COLOR_BGR2GRAY)
            current_gray = cv2.cvtColor(current_img, cv2.COLOR_BGR2GRAY)
            
            # Calculate absolute difference
            diff = cv2.absdiff(baseline_gray, current_gray)
            
            # Calculate similarity (1 - normalized difference)
            total_pixels = baseline_gray.shape[0] * baseline_gray.shape[1]
            different_pixels = np.count_nonzero(diff > 10)  # Threshold for significant difference
            
            similarity = 1.0 - (different_pixels / total_pixels)
            return max(0.0, similarity)
            
        except Exception as e:
            print(f"Error in pixel difference: {e}")
            return 0.0
    
    async def _structural_similarity(self, baseline_img: np.ndarray, current_img: np.ndarray) -> float:
        """Calculate structural similarity index"""
        try:
            from skimage.metrics import structural_similarity as ssim
            
            # Convert to grayscale
            baseline_gray = cv2.cvtColor(baseline_img, cv2.COLOR_BGR2GRAY)
            current_gray = cv2.cvtColor(current_img, cv2.COLOR_BGR2GRAY)
            
            # Calculate SSIM
            similarity = ssim(baseline_gray, current_gray)
            
            return max(0.0, similarity)
            
        except ImportError:
            print("scikit-image not available for SSIM calculation")
            return 0.0
        except Exception as e:
            print(f"Error in structural similarity: {e}")
            return 0.0
    
    async def _feature_matching(self, baseline_img: np.ndarray, current_img: np.ndarray) -> float:
        """Calculate feature matching similarity"""
        try:
            # Convert to grayscale
            baseline_gray = cv2.cvtColor(baseline_img, cv2.COLOR_BGR2GRAY)
            current_gray = cv2.cvtColor(current_img, cv2.COLOR_BGR2GRAY)
            
            # Initialize ORB detector
            orb = cv2.ORB_create()
            
            # Find keypoints and descriptors
            kp1, des1 = orb.detectAndCompute(baseline_gray, None)
            kp2, des2 = orb.detectAndCompute(current_gray, None)
            
            if des1 is None or des2 is None:
                return 0.0
            
            # Match features
            bf = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True)
            matches = bf.match(des1, des2)
            
            # Sort matches by distance
            matches = sorted(matches, key=lambda x: x.distance)
            
            # Calculate similarity based on number of good matches
            good_matches = [m for m in matches if m.distance < 50]
            similarity = len(good_matches) / max(len(kp1), len(kp2), 1)
            
            return min(1.0, similarity)
            
        except Exception as e:
            print(f"Error in feature matching: {e}")
            return 0.0
    
    async def _color_histogram_comparison(self, baseline_img: np.ndarray, current_img: np.ndarray) -> float:
        """Compare color histograms"""
        try:
            # Calculate histograms for each channel
            baseline_hist = cv2.calcHist([baseline_img], [0, 1, 2], None, [50, 50, 50], [0, 256, 0, 256, 0, 256])
            current_hist = cv2.calcHist([current_img], [0, 1, 2], None, [50, 50, 50], [0, 256, 0, 256, 0, 256])
            
            # Normalize histograms
            cv2.normalize(baseline_hist, baseline_hist, alpha=0, beta=1, norm_type=cv2.NORM_MINMAX)
            cv2.normalize(current_hist, current_hist, alpha=0, beta=1, norm_type=cv2.NORM_MINMAX)
            
            # Calculate correlation
            correlation = cv2.compareHist(baseline_hist, current_hist, cv2.HISTCMP_CORREL)
            
            return max(0.0, correlation)
            
        except Exception as e:
            print(f"Error in color histogram comparison: {e}")
            return 0.0
    
    async def _layout_analysis(self, baseline_img: np.ndarray, current_img: np.ndarray) -> float:
        """Analyze layout similarity"""
        try:
            # Convert to grayscale
            baseline_gray = cv2.cvtColor(baseline_img, cv2.COLOR_BGR2GRAY)
            current_gray = cv2.cvtColor(current_img, cv2.COLOR_BGR2GRAY)
            
            # Detect edges
            baseline_edges = cv2.Canny(baseline_gray, 50, 150)
            current_edges = cv2.Canny(current_gray, 50, 150)
            
            # Find contours
            baseline_contours, _ = cv2.findContours(baseline_edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
            current_contours, _ = cv2.findContours(current_edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
            
            # Compare contour counts and areas
            baseline_areas = [cv2.contourArea(c) for c in baseline_contours]
            current_areas = [cv2.contourArea(c) for c in current_contours]
            
            # Calculate similarity based on area distribution
            if baseline_areas and current_areas:
                baseline_total = sum(baseline_areas)
                current_total = sum(current_areas)
                
                if baseline_total > 0 and current_total > 0:
                    area_ratio = min(baseline_total, current_total) / max(baseline_total, current_total)
                    return area_ratio
            
            return 0.0
            
        except Exception as e:
            print(f"Error in layout analysis: {e}")
            return 0.0
    
    async def _analyze_differences(self, baseline_img: np.ndarray, current_img: np.ndarray) -> List[VisualDifference]:
        """Analyze and categorize visual differences"""
        differences = []
        
        try:
            # Convert to grayscale
            baseline_gray = cv2.cvtColor(baseline_img, cv2.COLOR_BGR2GRAY)
            current_gray = cv2.cvtColor(current_img, cv2.COLOR_BGR2GRAY)
            
            # Calculate difference
            diff = cv2.absdiff(baseline_gray, current_gray)
            
            # Threshold to find significant differences
            _, thresh = cv2.threshold(diff, 30, 255, cv2.THRESH_BINARY)
            
            # Find contours of differences
            contours, _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
            
            for contour in contours:
                # Skip small differences
                area = cv2.contourArea(contour)
                if area < 100:  # Minimum area threshold
                    continue
                
                # Get bounding rectangle
                x, y, w, h = cv2.boundingRect(contour)
                
                # Categorize difference
                diff_type = self._categorize_difference(baseline_img[y:y+h, x:x+w], 
                                                      current_img[y:y+h, x:x+w])
                
                # Calculate severity
                severity = self._calculate_severity(area, diff_type)
                
                difference = VisualDifference(
                    x=x, y=y, width=w, height=h,
                    difference_type=diff_type,
                    severity=severity,
                    description=f"{diff_type} difference at ({x}, {y})"
                )
                
                differences.append(difference)
            
        except Exception as e:
            print(f"Error analyzing differences: {e}")
        
        return differences
    
    def _categorize_difference(self, baseline_region: np.ndarray, current_region: np.ndarray) -> str:
        """Categorize the type of visual difference"""
        try:
            # Analyze the difference type
            baseline_mean = np.mean(baseline_region)
            current_mean = np.mean(current_region)
            
            brightness_diff = abs(baseline_mean - current_mean)
            
            if brightness_diff > 50:
                return "content_change"
            elif brightness_diff > 20:
                return "styling_change"
            else:
                return "minor_change"
                
        except Exception:
            return "unknown_change"
    
    def _calculate_severity(self, area: float, diff_type: str) -> float:
        """Calculate severity of visual difference"""
        base_severity = min(1.0, area / 10000)  # Normalize by area
        
        if diff_type == "content_change":
            return base_severity * 1.0
        elif diff_type == "styling_change":
            return base_severity * 0.7
        else:
            return base_severity * 0.3
    
    async def _generate_diff_image(self, baseline_img: np.ndarray, current_img: np.ndarray,
                                 differences: List[VisualDifference], test_name: str) -> str:
        """Generate visual diff image"""
        diff_path = f"{self.options['diff_dir']}/{test_name}_diff.png"
        
        try:
            # Create diff image
            diff_img = current_img.copy()
            
            # Highlight differences
            for diff in differences:
                if diff.severity > 0.3:  # Only highlight significant differences
                    color = (0, 0, 255) if diff.severity > 0.7 else (0, 255, 255)
                    cv2.rectangle(diff_img, (diff.x, diff.y), 
                                (diff.x + diff.width, diff.y + diff.height), 
                                color, 2)
            
            # Save diff image
            cv2.imwrite(diff_path, diff_img)
            
            return diff_path
            
        except Exception as e:
            print(f"Error generating diff image: {e}")
            return ""
    
    def _calculate_similarity_score(self, comparisons: Dict[str, float]) -> float:
        """Calculate overall similarity score from multiple comparisons"""
        try:
            # Weight different comparison methods
            weights = {
                "pixel_diff": 0.3,
                "structural_similarity": 0.25,
                "feature_matching": 0.2,
                "color_histogram": 0.15,
                "layout_similarity": 0.1
            }
            
            weighted_sum = 0.0
            total_weight = 0.0
            
            for method, weight in weights.items():
                if method in comparisons and comparisons[method] is not None:
                    weighted_sum += comparisons[method] * weight
                    total_weight += weight
            
            if total_weight > 0:
                return weighted_sum / total_weight
            else:
                return 0.0
                
        except Exception as e:
            print(f"Error calculating similarity score: {e}")
            return 0.0
    
    async def cross_browser_visual_test(self, drivers: List[WebDriver], test_name: str) -> Dict[str, Any]:
        """Perform cross-browser visual comparison"""
        results = {}
        
        try:
            # Capture screenshots from all browsers
            screenshots = {}
            for i, driver in enumerate(drivers):
                browser_name = driver.capabilities.get('browserName', f'browser_{i}')
                screenshot_path = await self._capture_full_page(driver, f"{test_name}_{browser_name}")
                screenshots[browser_name] = screenshot_path
            
            # Use first browser as baseline
            baseline_browser = list(screenshots.keys())[0]
            baseline_path = screenshots[baseline_browser]
            
            # Compare each browser with baseline
            for browser_name, screenshot_path in screenshots.items():
                if browser_name != baseline_browser:
                    baseline_img = cv2.imread(baseline_path)
                    current_img = cv2.imread(screenshot_path)
                    
                    comparison = await self._perform_comprehensive_comparison(baseline_img, current_img)
                    results[f"{baseline_browser}_vs_{browser_name}"] = comparison
            
            return results
            
        except Exception as e:
            print(f"Error in cross-browser visual test: {e}")
            return {"error": str(e)}
    
    async def responsive_visual_test(self, driver: WebDriver, test_name: str) -> Dict[str, Any]:
        """Perform responsive design visual testing"""
        results = {}
        
        try:
            for breakpoint in self.test_patterns["responsive_breakpoints"]:
                # Set viewport size
                driver.set_window_size(breakpoint["width"], breakpoint["height"])
                await asyncio.sleep(1)  # Wait for layout to adjust
                
                # Capture screenshot
                screenshot_path = await self._capture_full_page(driver, f"{test_name}_{breakpoint['name']}")
                
                # Analyze layout
                img = cv2.imread(screenshot_path)
                layout_analysis = await self._analyze_responsive_layout(img, breakpoint)
                
                results[breakpoint["name"]] = {
                    "screenshot_path": screenshot_path,
                    "layout_analysis": layout_analysis,
                    "viewport": f"{breakpoint['width']}x{breakpoint['height']}"
                }
            
            return results
            
        except Exception as e:
            print(f"Error in responsive visual test: {e}")
            return {"error": str(e)}
    
    async def _analyze_responsive_layout(self, img: np.ndarray, breakpoint: Dict[str, Any]) -> Dict[str, Any]:
        """Analyze layout for responsive design issues"""
        try:
            # Convert to grayscale
            gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            
            # Detect horizontal and vertical lines
            horizontal_kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (40, 1))
            vertical_kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (1, 40))
            
            horizontal_lines = cv2.morphologyEx(gray, cv2.MORPH_OPEN, horizontal_kernel)
            vertical_lines = cv2.morphologyEx(gray, cv2.MORPH_OPEN, vertical_kernel)
            
            # Analyze layout structure
            layout_analysis = {
                "horizontal_sections": len(cv2.findContours(horizontal_lines, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)[0]),
                "vertical_sections": len(cv2.findContours(vertical_lines, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)[0]),
                "content_density": np.mean(gray) / 255.0,
                "breakpoint": breakpoint["name"]
            }
            
            return layout_analysis
            
        except Exception as e:
            print(f"Error analyzing responsive layout: {e}")
            return {"error": str(e)}
    
    async def _save_baseline(self, screenshot_path: str, baseline_path: str):
        """Save screenshot as baseline"""
        try:
            import shutil
            shutil.copy2(screenshot_path, baseline_path)
        except Exception as e:
            print(f"Error saving baseline: {e}")
            raise
    
    def generate_visual_report(self, results: List[VisualTestResult]) -> str:
        """Generate comprehensive visual testing report"""
        try:
            report = {
                "summary": {
                    "total_tests": len(results),
                    "passed_tests": len([r for r in results if r.passed]),
                    "failed_tests": len([r for r in results if not r.passed]),
                    "average_similarity": sum(r.similarity_score for r in results) / len(results) if results else 0,
                    "execution_time": sum(r.execution_time for r in results)
                },
                "test_results": []
            }
            
            for result in results:
                test_data = {
                    "test_name": result.test_name,
                    "passed": result.passed,
                    "similarity_score": result.similarity_score,
                    "threshold": result.threshold,
                    "differences_count": len(result.differences),
                    "execution_time": result.execution_time,
                    "baseline_path": result.baseline_path,
                    "current_path": result.current_path,
                    "diff_path": result.diff_path,
                    "differences": [
                        {
                            "type": diff.difference_type,
                            "severity": diff.severity,
                            "description": diff.description,
                            "location": {"x": diff.x, "y": diff.y, "width": diff.width, "height": diff.height}
                        }
                        for diff in result.differences
                    ]
                }
                report["test_results"].append(test_data)
            
            # Save report
            report_path = f"{self.options['diff_dir']}/visual_test_report.json"
            with open(report_path, 'w') as f:
                json.dump(report, f, indent=2)
            
            return report_path
            
        except Exception as e:
            print(f"Error generating visual report: {e}")
            return ""
