import config
from openai import OpenAI

groq_url = 'https://api.groq.com/openai/v1'
mod = getattr(config,
              'GROQ_MODELS',
              ['openai/gpt-oss-20b',
               'openai/gpt-oss-120b',
               'qwen/qwen3.8-27b'])
def gen_resp(pro: str, temp: float = 0.3, max_tok: int = 512) -> str:
    key = getattr(config, 'GROQ_API_KEY', None)
    if not key or key == 'YOUR_GROQ_API_KEY':
        return 'Error: Paste Your GROQ_API_KEY Into The .env File'
    c = OpenAI(api_key = key, base_url = groq_url)
    last_err = None
    for m in mod:
        try:
            extra = {'reasoning_effort' : 'low'} if 'gpt-oss' in m else {}
            r = c.chat.completions.create(model = m,
                                         messages = [{'role' : 'user',
                                                      'content' : pro}],
                                         temperature = temp,
                                         max_tokens = max_tok,
                                         **extra)
            text = r.choices[0].message.content
            if text and text.strip():
                return text
            last_err = Exception(f'{m} Gave An Empty Answer')
        except Exception as e:
            last_err = e

    return ('Groq Model Failed.\n'
            f'Tried Models: {mod}.\n'
            'Fix:\n'
            '1) Wait A Minute And Try Again (The Free Plan Allows 30 Requests A Minute).\n'
            '2) Pick Another Model From https://console.groq.com/docs/models And Put It In mod In groq.py.\n'
            f'Details: {type(last_err).__name__}: {last_err}.')