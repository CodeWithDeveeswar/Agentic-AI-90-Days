# Day 9 - Function Arguments & Return Values

# Mini project - Tool Request Builder

def build_tool_request(tool_name, **inputs):
    if not tool_name:
        return {'status': 'error', 'message': 'tool_name is required'}

    return {
        'status': 'ready',
        'tool': tool_name,
        'inputs': inputs
    }

search_request = build_tool_request('search', query='What is RAG?', top_k=3)
print(search_request)

weather_request = build_tool_request('weather', city='Coimbatore', country='India', unit='celsius')
print(weather_request)

calculator_request = build_tool_request('calculator', operation='multiply', num1=10, num2=5)
print(calculator_request)

pdf_request = build_tool_request('', file_name='report.pdf', operation='extract_text', page_number=2)
print(pdf_request)