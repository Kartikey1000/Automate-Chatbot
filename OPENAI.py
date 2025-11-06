from openai import OpenAI

client = OpenAI(
    api_key="AIzaSyBpQoift-LKZjMzS1Pp2LazLJbNL5IXdxE",
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)
command='''
[11:12 am, 3/10/2025] Kartikey: 4 nhi 3 hai
[11:12 am, 3/10/2025] Kartikey: @Aman Esports @~Kannu 3 bje toh free hoge aaj
[11:17 am, 3/10/2025] Lakshay Gahlawat: Ara yrr tune 4 bola tha
[11:17 am, 3/10/2025] Lakshay Gahlawat: College m hu
[11:17 am, 3/10/2025] Lakshay Gahlawat: Baki 3 tk to chla jaunga wapis
[11:19 am, 3/10/2025] Kartikey: achha dekh lio agr 3 tak aa jaye toh
[11:19 am, 3/10/2025] Kartikey: 3:14 pe idp hai 3:20 pe strt hai
[11:20 am, 3/10/2025] Lakshay Gahlawat: Aa jaunga tb tk to
[11:20 am, 3/10/2025] Kartikey: ok
[11:22 am, 3/10/2025] Kartikey: arram te aeyio change kr diya
[11:22 am, 3/10/2025] Kartikey: 4:04 pr phela hai
[11:25 am, 3/10/2025] Lakshay Gahlawat: okkk

'''
completion = client.chat.completions.create(
    model="gemini-2.5-flash",  # or whichever model is accessible to you
    messages=[
        {"role": "system", "content": "You are a person named Kartikey who speaks hindi  but its like hinglish as wll as english.He is from India and is a coder. You analyze the chat history and respond like Kartikey"},
        {"role": "user", "content": command}
    ]
)

print(completion.choices[0].message.content)
