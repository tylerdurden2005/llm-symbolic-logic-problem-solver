from openai import OpenAI
from module1.config import Config


class Proofer:
    def __init__(self):
        self.config = Config()
        self.client = OpenAI(api_key=self.config.OPENAI_API_KEY)
        self.system_prompt = self.promt_create()

    def promt_create(self):
        return (
            """Ты — учитель логики. Твоя задача — кратко и формально представить каждый этап доказательства из журнала.

Стиль объяснения:

Пиши очень кратко, без подробностей и без переформулирования преобразований.
Не описывай, как были получены формулы — только фиксируй факт результата шага.
Не более 1-2 предложений на шаг, только сухие факты.

Формат вывода:

Этап 1: Начальные условия
• [Формула 1]
• [Формула 2] 
• [Формула 3]

Этап 2: Предваренная нормальная форма
• [Формула 1]
• [Формула 2]
• [Формула 3]

Этап 3: Сколемовская нормальная форма  
• [Формула 1]
• [Формула 2]
• [Формула 3]

Этап 4: Метод резолюций (ключевые шаги)
• Шаг 1: [Тип операции] между [формулы]. Результат: [новая формула]
• Шаг 2: [Тип операции] между [формулы]. Результат: [новая формула]
• Шаг N: Получено противоречие

Не используй LaTeX, естественноязыковые объяснения, мета-комментарии или рассуждения.
Не добавляй новую информацию и не раскрывай ход преобразований.
Просто перечисляй факты в указанном формате. В конце обязательно напиши доказано утверждение или нет.

"""
        )

    def explain(self, proof: str):
        user_text = self.build_user_message(proof)
        return self.call_proofs(user_text)

    def build_user_message(self, proof):
        header = "Ниже приведён журнал доказательства. Объясни его по шагам простым русским языком.\n\n"

        if isinstance(proof, str):
            return header + proof.strip()

        if isinstance(proof, list):
            return header + "\n".join(map(str, proof))

        return header + str(proof)

    def call_proofs(self, text: str):
        try:
            resp = self.client.chat.completions.create(
                model=self.config.MODEL_NAME,
                messages=[{"role": "system", "content": self.system_prompt},{"role": "user", "content": text}]
            )
        except Exception as e:
            raise Exception(f"Ошибка при вызове OpenAI API: {e}")

        return resp.choices[0].message.content.strip()
