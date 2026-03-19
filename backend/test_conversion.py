#!/usr/bin/env python3
"""
Quick test script for HTML to Elementor conversion.
Run: python3 test_conversion.py
"""

import requests
import json

# Test HTML
html_content = """
<!DOCTYPE html>
<html>
<head>
    <title>Test Page</title>
</head>
<body>
    <section class="hero" style="background:#1A1D3A">
        <h1>Welcome to Our Platform</h1>
        <p>Transform your HTML into beautiful Elementor templates</p>
        <a href="/get-started" class="btn">Get Started</a>
        <a href="/learn-more" class="btn">Learn More</a>
    </section>
    
    <section class="features">
        <h2>Our Features</h2>
        <div class="card-grid">
            <div class="card">
                <h3>Fast Conversion</h3>
                <p>Convert HTML to Elementor JSON in seconds</p>
            </div>
            <div class="card">
                <h3>Accurate Parsing</h3>
                <p>Maintains your design and structure</p>
            </div>
            <div class="card">
                <h3>Easy to Use</h3>
                <p>Simple API, no complex setup required</p>
            </div>
        </div>
    </section>
    
    <section class="pricing">
        <h2>Pricing Plans</h2>
        <table>
            <thead>
                <tr>
                    <th>Plan</th>
                    <th>Price</th>
                    <th>Features</th>
                </tr>
            </thead>
            <tbody>
                <tr>
                    <td>Free</td>
                    <td>$0</td>
                    <td>10 conversions/month</td>
                </tr>
                <tr>
                    <td>Pro</td>
                    <td>$29</td>
                    <td>500 conversions/month</td>
                </tr>
                <tr>
                    <td>Enterprise</td>
                    <td>$199</td>
                    <td>Unlimited conversions</td>
                </tr>
            </tbody>
        </table>
    </section>
</body>
</html>
"""

def test_conversion():
    """Test the conversion API"""
    url = "http://localhost:8000/api/convert/"
    
    print("Testing HTML to Elementor conversion...")
    print("-" * 50)
    
    payload = {
        "html_content": html_content,
        "filename": "test-page.html"
    }
    
    try:
        response = requests.post(url, json=payload)
        
        if response.status_code == 200:
            result = response.json()
            print("✅ Conversion successful!")
            print(f"   Widgets: {result['stats']['widget_count']}")
            print(f"   Sections: {result['stats']['section_count']}")
            print(f"   Output file: {result['filename']}")
            print("\n📄 Elementor JSON Preview:")
            print(json.dumps(result['elementor_json'], indent=2)[:500] + "...")
            
            # Save to file
            with open('output.json', 'w') as f:
                json.dump(result['elementor_json'], f, indent=2, ensure_ascii=False)
            print("\n💾 Saved to: output.json")
            
        else:
            print(f"❌ Error: {response.status_code}")
            print(response.json())
            
    except requests.exceptions.ConnectionError:
        print("❌ Cannot connect to backend.")
        print("   Make sure Django is running: python manage.py runserver")
    except Exception as e:
        print(f"❌ Error: {e}")


def test_download():
    """Test the download endpoint"""
    url = "http://localhost:8000/api/convert/download/"
    
    print("\n" + "=" * 50)
    print("Testing download endpoint...")
    print("-" * 50)
    
    payload = {
        "html_content": html_content,
        "filename": "test-page.html"
    }
    
    try:
        response = requests.post(url, json=payload)
        
        if response.status_code == 200:
            print("✅ Download successful!")
            
            # Save downloaded file
            with open('downloaded.json', 'wb') as f:
                f.write(response.content)
            print("💾 Saved to: downloaded.json")
            
        else:
            print(f"❌ Error: {response.status_code}")
            
    except Exception as e:
        print(f"❌ Error: {e}")


if __name__ == "__main__":
    test_conversion()
    test_download()
    
    print("\n" + "=" * 50)
    print("✨ Testing complete!")
    print("\nNext steps:")
    print("1. Import output.json or downloaded.json into Elementor")
    print("2. Check the conversion quality")
    print("3. Report any issues")
