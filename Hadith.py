import streamlit as st
import requests

st.markdown("""
<h1 style='text-align: center; color: #228B22;'>
    HADITH HUB
</h1>
""", unsafe_allow_html=True)

Hadithbooks = requests.get(
    "https://hadithapi.com/api/books?apiKey=$2y$10$BylaBcXs5Lw7ZOtYmQ3PXO1x15zpp26oc1FeGktdmF6YeYoRd88e"
)

allBooksDATA = Hadithbooks.json()["books"]

options = []

for b in allBooksDATA:
    options.append(f'{b["bookName"]} | {b["bookSlug"]}')

itemBook = st.selectbox("Choose the Hadith Book", options)

bookSlug = itemBook.split(" | ")[1]

st.write(bookSlug)

HadithChapters = requests.get(
    f"https://hadithapi.com/api/{bookSlug}/chapters?apiKey=$2y$10$BylaBcXs5Lw7ZOtYmQ3PXO1x15zpp26oc1FeGktdmF6YeYoRd88e"
)

allChapDATA = HadithChapters.json()["chapters"]

optionsChap = []

for c in allChapDATA:
    optionsChap.append(
        f'{c["chapterNumber"]} | {c["chapterArabic"]} | {c["chapterUrdu"]}'
    )

itemchap = st.selectbox("Choose The Chapters", optionsChap)

chapterNO = itemchap.split(" | ")[0]

search_number = st.text_input(
    "🔍 Search Hadith Number",
    placeholder="Example: 1"
)

hadith = requests.get(
    f"https://hadithapi.com/api/hadiths/?apiKey=$2y$10$BylaBcXs5Lw7ZOtYmQ3PXO1x15zpp26oc1FeGktdmF6YeYoRd88e&book={bookSlug}&chapter={chapterNO}&paginate=100000"
)

allHadith = hadith.json()["hadiths"]["data"]

for a in allHadith:

    # Search Filter
    if search_number != "":
        if str(a["hadithNumber"]) != search_number:
            continue

    st.title(a["hadithNumber"])
    st.info(a["hadithArabic"])
    st.success(a["hadithUrdu"])
    st.warning(a["hadithEnglish"])