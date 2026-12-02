import pandas as pd
import streamlit as st

# Настройка на страницата
st.set_page_config(
    page_title="Училищен Асистент", page_icon="📚", layout="wide"
)

st.title("📚 Училищен портал и Чат Асистент")

# Инициализиране на Session State за съхранение на данни между презарежданията
if "students" not in st.session_state:
  st.session_state.students = []

if "grades" not in st.session_state:
  # Примерни начални данни: име, предмет, оценка
  st.session_state.grades = []

if "lessons" not in st.session_state:
  st.session_state.lessons = []

if "messages" not in st.session_state:
  st.session_state.messages = [{
      "role": "assistant",
      "content": (
          "Здравей! Аз съм твоят училищен асистент. Можеш да ме питаш за"
          " ученици, оценки или уроци."
      ),
  }]

# Навигация в лявата лента
menu = st.sidebar.selectbox(
    "Меню", ["Начало и Справки", "Добави Ученик/Оценка", "Добави Урок", "Чатбот"]
)

# --- РАЗДЕЛ 1: НАЧАЛО И СПРАВКИ ---
if menu == "Начало и Справки":
  st.header("📊 Общ преглед на данните")

  col1, col2, col3 = st.columns(3)
  col1.metric("Общо ученици", len(set(st.session_state.students)))
  col2.metric("Въведени оценки", len(st.session_state.grades))
  col3.metric("Добавени уроци", len(st.session_state.lessons))

  st.subheader("Списък с ученици")
  if st.session_state.students:
    st.write(st.session_state.students)
  else:
    st.info("Все още няма добавени ученици.")

  st.subheader("Оценки")
  if st.session_state.grades:
    df_grades = pd.DataFrame(st.session_state.grades)
    st.dataframe(df_grades, use_container_width=True)
  else:
    st.info("Все още няма въведени оценки.")

  st.subheader("Уроци")
  if st.session_state.lessons:
    for lesson in st.session_state.lessons:
      with st.expander(f"📖 {lesson['title']} ({lesson['subject']})"):
        st.write(f"**Описание:** {lesson['description']}")
  else:
    st.info("Все още няма добавени уроци.")

# --- РАЗДЕЛ 2: ДОБАВЯНЕ НА УЧЕНИК И ОЦЕНКА ---
elif menu == "Добави Ученик/Оценка":
  st.header("✍️ Добавяне на ученик и оценка")

  with st.form("grade_form"):
    student_name = st.text_input("Име на ученика")
    subject = st.selectbox(
        "Предмет",
        ["Математика", "Български език", "Английски език", "История", "Информатика"],
    )
    grade = st.slider("Оценка", min_value=2, max_value=6, value=5)
    submit = st.form_submit_button("Запиши оценка")

    if submit:
      if student_name.strip():
        if student_name not in st.session_state.students:
          st.session_state.students.append(student_name)
        st.session_state.grades.append({
            "Ученик": student_name,
            "Предмет": subject,
            "Оценка": grade,
        })
        st.success(
            f"Успяхте да добавите оценка {grade} за {student_name} по предмет"
            f" {subject}!"
        )
      else:
        st.error("Моля, въведете име на ученика.")

# --- РАЗДЕЛ 3: ДОБАВЯНЕ НА УРОЦИ ---
elif menu == "Добави Урок":
  st.header("📖 Добавяне на нов урок")

  with st.form("lesson_form"):
    lesson_title = st.text_input("Заглавие на урока")
    lesson_subject = st.selectbox(
        "Предмет за урока",
        ["Математика", "Български език", "Английски език", "История", "Информатика"],
    )
    lesson_desc = st.text_area("Съдържание / Описание на урока")
    submit_lesson = st.form_submit_button("Добави урок")

    if submit_lesson:
      if lesson_title.strip() and lesson_desc.strip():
        st.session_state.lessons.append({
            "title": lesson_title,
            "subject": lesson_subject,
            "description": lesson_desc,
        })
        st.success(f"Урокът '{lesson_title}' беше добавен успешно!")
      else:
        st.error("Моля, попълнете заглавието и описанието.")

# --- РАЗДЕЛ 4: ЧАТБОТ АСИСТЕНТ ---
elif menu == "Чатбот":
  st.header("💬 Чат с Вашия Училищен Асистент")
  st.write(
      "Може да питате асистента например: 'Кои ученици имаме?', 'Какви оценки са"
      " поставени?' или 'Какви уроци има?'"
  )

  # Показване на историята на чата
  for message in st.session_state.messages:
    with st.chat_message(message["role"]):
      st.markdown(message["content"])

  # Въвеждане на съобщение от потребителя
  if prompt := st.chat_input("Напишете въпрос тук..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
      st.markdown(prompt)

    # Логика за отговор на чатбота на база наличните данни
    bot_response = ""
    prompt_lower = prompt.lower()

    if "ученик" in prompt_lower or "кой" in prompt_lower:
      if st.session_state.students:
        bot_response = (
            "Регистрирани ученици в системата са: "
            + ", ".join(st.session_state.students)
            + "."
        )
      else:
        bot_response = "Все още няма добавени ученици в системата."

    elif "оценк" in prompt_lower:
      if st.session_state.grades:
        bot_response = "Ето списък с въведените оценки:\n"
        for g in st.session_state.grades:
          bot_response += (
              f"- **{g['Ученик']}** по {g['Предмет']}: {g['Оценка']}\n"
          )
      else:
        bot_response = "Все още няма въведени оценки."

    elif "урок" in prompt_lower:
      if st.session_state.lessons:
        bot_response = "Налични уроци:\n"
        for l in st.session_state.lessons:
          bot_response += f"- **{l['title']}** ({l['subject']})\n"
      else:
        bot_response = "Все още няма добавени уроци."

    else:
      bot_response = (
          "Разбирам ви. Мога да ви помогна с информация за добавени ученици,"
          " оценки и уроци. Опитайте да попитате за тях!"
      )

    # Показване и запазване на отговора на бота
    with st.chat_message("assistant"):
      st.markdown(bot_response)
    st.session_state.messages.append(
        {"role": "assistant", "content": bot_response}
    )
