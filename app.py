import streamlit as st

# アプリのタイトル
st.title("🏫 しゅくだい報告掲示板")

# --- 1. 生徒さんの入力コーナー ---
st.subheader("📝 生徒さんへ")
student_name = st.text_input("なまえを教えてね")
homework_done = st.checkbox("今日のしゅくだい、おわった！")

if st.button("報告する"):
    if student_name:
        st.success(f"【{student_name}さん】報告を受け取りました！先生に見てもらいましょう。")
    else:
        st.warning("なまえを入力してね！")

st.divider() # 区切り線

# --- 2. 先生の確認・コメントコーナー ---
st.subheader("👨‍🏫 先生へ")
# 本来はパスワードをかけますが、まずはシンプルに。
teacher_comment = st.text_area("生徒さんへのメッセージを書くよ")

if st.button("メッセージを送る"):
    st.info(f"「{teacher_comment}」というコメントを送りました！")

# --- 3. みんなのようす（掲示板） ---
st.subheader("📢 みんなの進捗")
st.write("・佐藤くん：完了！")
st.write("・鈴木さん：あとすこし！")