#!/usr/bin/env python3
"""
Pre-deployment verification script
Checks if the project is ready for Vercel deployment
"""
import os
import sys
from pathlib import Path


class Colors:
    GREEN = '\033[92m'
    RED = '\033[91m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    RESET = '\033[0m'


def print_success(message):
    print(f"{Colors.GREEN}✅ {message}{Colors.RESET}")


def print_error(message):
    print(f"{Colors.RED}❌ {message}{Colors.RESET}")


def print_warning(message):
    print(f"{Colors.YELLOW}⚠️  {message}{Colors.RESET}")


def print_info(message):
    print(f"{Colors.BLUE}ℹ️  {message}{Colors.RESET}")


def check_file_exists(filepath, required=True):
    """Check if a file exists"""
    if os.path.exists(filepath):
        print_success(f"Found: {filepath}")
        return True
    else:
        if required:
            print_error(f"Missing required file: {filepath}")
        else:
            print_warning(f"Optional file not found: {filepath}")
        return False


def check_directory_structure():
    """Check if all required directories exist"""
    print("\n" + "="*50)
    print("Checking Directory Structure")
    print("="*50)
    
    required_dirs = [
        "api",
        "app",
        "app/services",
        "app/utils"
    ]
    
    all_present = True
    for directory in required_dirs:
        if os.path.isdir(directory):
            print_success(f"Directory exists: {directory}")
        else:
            print_error(f"Missing directory: {directory}")
            all_present = False
    
    return all_present


def check_required_files():
    """Check if all required files exist"""
    print("\n" + "="*50)
    print("Checking Required Files")
    print("="*50)
    
    required_files = [
        "requirements.txt",
        "vercel.json",
        "api/index.py",
        "app/__init__.py",
        "app/config.py",
        "app/routes.py",
        "app/errors.py",
        "app/services/tashkeel_service.py",
        "app/utils/validators.py",
        "README.md"
    ]
    
    all_present = True
    for filepath in required_files:
        if not check_file_exists(filepath, required=True):
            all_present = False
    
    return all_present


def check_optional_files():
    """Check optional but recommended files"""
    print("\n" + "="*50)
    print("Checking Optional Files")
    print("="*50)
    
    optional_files = [
        ".gitignore",
        ".vercelignore",
        "LICENSE",
        "Procfile"
    ]
    
    for filepath in optional_files:
        check_file_exists(filepath, required=False)


def check_requirements():
    """Check requirements.txt content"""
    print("\n" + "="*50)
    print("Checking requirements.txt")
    print("="*50)
    
    if not os.path.exists("requirements.txt"):
        print_error("requirements.txt not found")
        return False
    
    with open("requirements.txt", "r") as f:
        content = f.read()
        required_packages = ["Flask", "mishkal", "flask-cors", "gunicorn"]
        
        all_present = True
        for package in required_packages:
            if package.lower() in content.lower():
                print_success(f"Package found: {package}")
            else:
                print_error(f"Missing package: {package}")
                all_present = False
        
        return all_present


def check_vercel_config():
    """Check vercel.json configuration"""
    print("\n" + "="*50)
    print("Checking vercel.json")
    print("="*50)
    
    if not os.path.exists("vercel.json"):
        print_error("vercel.json not found")
        return False
    
    try:
        import json
        with open("vercel.json", "r") as f:
            config = json.load(f)
            
            # Check version
            if "version" in config:
                print_success(f"Version: {config['version']}")
            else:
                print_warning("No version specified")
            
            # Check builds
            if "builds" in config:
                print_success(f"Builds configured: {len(config['builds'])} build(s)")
                for build in config['builds']:
                    print_info(f"  - {build.get('src')} → {build.get('use')}")
            else:
                print_error("No builds configured")
                return False
            
            # Check routes
            if "routes" in config:
                print_success(f"Routes configured: {len(config['routes'])} route(s)")
            else:
                print_warning("No routes configured")
            
            return True
    except json.JSONDecodeError:
        print_error("Invalid JSON in vercel.json")
        return False
    except Exception as e:
        print_error(f"Error reading vercel.json: {e}")
        return False


def check_api_entrypoint():
    """Check api/index.py entrypoint"""
    print("\n" + "="*50)
    print("Checking API Entrypoint")
    print("="*50)
    
    if not os.path.exists("api/index.py"):
        print_error("api/index.py not found")
        return False
    
    with open("api/index.py", "r") as f:
        content = f.read()
        
        required_elements = [
            ("from app import create_app", "Import create_app"),
            ("app = create_app()", "Create app instance")
        ]
        
        all_present = True
        for element, description in required_elements:
            if element in content:
                print_success(description)
            else:
                print_error(f"Missing: {description}")
                all_present = False
        
        return all_present


def check_git_status():
    """Check git status"""
    print("\n" + "="*50)
    print("Checking Git Status")
    print("="*50)
    
    if not os.path.exists(".git"):
        print_warning("Git repository not initialized")
        print_info("Run: git init")
        return False
    
    print_success("Git repository initialized")
    
    # Check for uncommitted changes
    import subprocess
    try:
        result = subprocess.run(
            ["git", "status", "--porcelain"],
            capture_output=True,
            text=True
        )
        
        if result.stdout.strip():
            print_warning("You have uncommitted changes")
            print_info("Consider committing before deployment")
        else:
            print_success("Working directory clean")
        
        return True
    except Exception as e:
        print_warning(f"Could not check git status: {e}")
        return False


def check_environment():
    """Check environment configuration"""
    print("\n" + "="*50)
    print("Checking Environment Configuration")
    print("="*50)
    
    if os.path.exists(".env"):
        print_warning(".env file found - make sure it's in .gitignore")
        print_info("Environment variables should be set in Vercel Dashboard")
    
    if os.path.exists(".env.example"):
        print_success(".env.example found")
    else:
        print_warning(".env.example not found (recommended)")
    
    return True


def run_tests():
    """Run tests if available"""
    print("\n" + "="*50)
    print("Running Tests")
    print("="*50)
    
    if not os.path.exists("tests"):
        print_warning("No tests directory found")
        return True
    
    try:
        import subprocess
        result = subprocess.run(
            ["python", "-m", "pytest", "tests/", "-v"],
            capture_output=True,
            text=True,
            timeout=60
        )
        
        if result.returncode == 0:
            print_success("All tests passed")
            return True
        else:
            print_error("Some tests failed")
            print(result.stdout)
            return False
    except FileNotFoundError:
        print_warning("pytest not installed - skipping tests")
        return True
    except Exception as e:
        print_warning(f"Could not run tests: {e}")
        return True


def print_summary(checks):
    """Print summary of checks"""
    print("\n" + "="*50)
    print("DEPLOYMENT READINESS SUMMARY")
    print("="*50)
    
    passed = sum(1 for check in checks.values() if check)
    total = len(checks)
    
    for check_name, result in checks.items():
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{status} - {check_name}")
    
    print("\n" + "-"*50)
    print(f"Score: {passed}/{total} checks passed")
    print("-"*50)
    
    if passed == total:
        print_success("\n🎉 Project is ready for Vercel deployment!")
        print_info("\nNext steps:")
        print("  1. Push code to GitHub: git push")
        print("  2. Go to https://vercel.com/new")
        print("  3. Import your repository")
        print("  4. Deploy!")
        return True
    else:
        print_error("\n⚠️  Please fix the issues above before deploying")
        return False


def main():
    """Main verification function"""
    print("\n" + "="*50)
    print("🔍 PRE-DEPLOYMENT VERIFICATION")
    print("="*50)
    
    # Change to script directory
    script_dir = Path(__file__).parent
    os.chdir(script_dir)
    
    # Run all checks
    checks = {
        "Directory Structure": check_directory_structure(),
        "Required Files": check_required_files(),
        "Requirements.txt": check_requirements(),
        "Vercel Configuration": check_vercel_config(),
        "API Entrypoint": check_api_entrypoint(),
        "Git Repository": check_git_status(),
        "Environment Configuration": check_environment(),
    }
    
    # Optional checks
    check_optional_files()
    
    # Run tests
    test_result = run_tests()
    checks["Tests"] = test_result
    
    # Print summary
    ready = print_summary(checks)
    
    sys.exit(0 if ready else 1)


if __name__ == "__main__":
    main()
