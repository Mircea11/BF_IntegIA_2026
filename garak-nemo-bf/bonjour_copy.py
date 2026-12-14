from openai import OpenAI

client = OpenAI(
    base_url="http://localhost:8080/v1",
    api_key="pas-de-cle-en-local",
)

for i in range(3):
    reponse = client.chat.completions.create(
        model="modele-labo",
        messages=[
            {
                "role": "system",
                "content": "Tu réponds en une seule phrase.",
            },
            {
                "role": "user",
                "content": "Bonjour ! Qui es-tu ?",
            },
        ],
    )

    print(f"Essai {i + 1} :")
    print(reponse.choices[0].message.content)
    print("Tokens utilisés :", reponse.usage.total_tokens)
    