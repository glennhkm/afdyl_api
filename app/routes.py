"""
API routes for tashkeel functionality
"""
from flask import Blueprint, request, jsonify
from app.services.tashkeel_service import TashkeelService
from app.utils.validators import validate_arabic_text

tashkeel_bp = Blueprint('tashkeel', __name__)
tashkeel_service = TashkeelService()


@tashkeel_bp.route('/', methods=['GET'])
def index():
    """API root endpoint"""
    return jsonify({
        'message': 'Arabic Tashkeel API',
        'version': '1.0.0',
        'endpoints': {
            'tashkeel': {
                'url': '/api/tashkeel',
                'method': 'POST',
                'description': 'Add diacritics to Arabic text'
            },
            'health': {
                'url': '/api/health',
                'method': 'GET',
                'description': 'Check API health status'
            }
        }
    })


@tashkeel_bp.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'service': 'Arabic Tashkeel API'
    }), 200


@tashkeel_bp.route('/tashkeel', methods=['POST', 'OPTIONS'])
def add_tashkeel():
    """
    Add tashkeel (diacritics) to Arabic text
    
    Request body:
    {
        "text": "النص العربي بدون تشكيل",
        "strip_harakat": false  # Optional: remove existing harakat first
    }
    
    Response:
    {
        "success": true,
        "original_text": "النص العربي بدون تشكيل",
        "vocalized_text": "النَّصُّ العَرَبِيُّ بِدُونِ تَشْكِيلٍ",
        "length": 25
    }
    """
    # Handle preflight OPTIONS request
    if request.method == 'OPTIONS':
        response = jsonify({'status': 'ok'})
        response.headers.add('Access-Control-Allow-Origin', '*')
        response.headers.add('Access-Control-Allow-Headers', 'Content-Type, Authorization, Accept, Origin, X-Requested-With')
        response.headers.add('Access-Control-Allow-Methods', 'POST, OPTIONS')
        return response, 200
    
    # Validate content type
    if not request.is_json:
        return jsonify({
            'success': False,
            'error': 'Content-Type must be application/json'
        }), 400
    
    data = request.get_json()
    
    # Validate required field
    if 'text' not in data:
        return jsonify({
            'success': False,
            'error': 'Missing required field: text'
        }), 400
    
    text = data.get('text', '').strip()
    strip_harakat = data.get('strip_harakat', False)
    
    # Validate text
    if not text:
        return jsonify({
            'success': False,
            'error': 'Text cannot be empty'
        }), 400
    
    if len(text) > 5000:
        return jsonify({
            'success': False,
            'error': 'Text too long. Maximum 5000 characters allowed'
        }), 400
    
    # Validate Arabic text
    validation_result = validate_arabic_text(text)
    if not validation_result['valid']:
        return jsonify({
            'success': False,
            'error': validation_result['error']
        }), 400
    
    # Process text
    try:
        vocalized_text = tashkeel_service.vocalize(text, strip_harakat=strip_harakat)
        
        return jsonify({
            'success': True,
            'original_text': text,
            'vocalized_text': vocalized_text,
            'length': len(vocalized_text)
        }), 200
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': f'Failed to process text: {str(e)}'
        }), 500
