from groq import gen_resp
import re
import streamlit as st

def look_inc(text: str) -> bool:
    if not text or len(text.strip()) < 10:
        return True
    t = text.strip()
    if t.endswith(('**',
                   '*',
                   '-',
                   '—',
                   ':',
                   ',',
                   '(',
                   '[',
                   '{')):
        return True
    if re.search(r'\d+\.\s*\*\*$',
                 t):
        return True
    if not re.search(r'[.!?]\s*$',
                     t):
        return True
    return False

def comp_ans(ques: str, max_rou: int = 2) -> str:
    base_pro = ('Answer Clearly In Numbered Points. '
                'Do not cut sentences. Finish each point fully.\n\n'
                f'Question: {ques}')
    ans = gen_resp(base_pro, temp = 0.3, max_tok = 1024)
    rou = 0
    while rou < max_rou and look_inc(ans):
        cont_pro = ('Continue EXACTLY From Where You Stopped. '
                    'Do NOT Repeat Earlier Text. '
                    'Finish The Incomplete Point And Complete The Answer.\n\n'
                    f'Question: {ques}\n\n'
                    f'Answer so far:\n{ans}\n\nContinue:')
        more = gen_resp(cont_pro, temp = 0.3, max_tok = 1024)
        if not more or more.strip() in ans:
            break
        ans = (ans.rstrip() + '\n' + more.lstrip()).strip()
        rou += 1
    return ans

def main():
    st.title('AI Teaching Assistant')
    st.write("Welcome! You Can Ask Me Anything About Various subjects, And I'll Provide An Answer.")
    user_inp = st.text_input('Enter Your Question Here:')
    if user_inp:
        st.write(f'**Your question:** {user_inp}')
        resp = comp_ans(user_inp)
        st.write("**AI's Answer:**")
        st.markdown(resp)
    else:
        st.info('Please Enter A Question To Ask.')

if __name__ == '__main__':
    main()