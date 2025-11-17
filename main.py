from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from langchain_ollama import ChatOllama
import os
load_dotenv()

def main():
    print("Hello from langchain-course!")
    print(os.environ.get("OPENAI_API_KEY"))
    information = """
    Shubhdeep Singh Sidhu (11 June 1993 – 29 May 2022), known professionally as Sidhu Moose Wala,[5][6] was an Indian singer and rapper. He worked predominantly in Punjabi-language music and cinema. Moose Wala is considered to be one of the most influential and successful Punjabi rappers of all time [7][8] and to many, among the greatest Indian musicians of his generation.[9][10][11][12]

In 2020, Moose Wala was named by The Guardian among 50 up and coming artists.[13] He also became the first Punjabi and Indian singer to perform at Wireless Festival and won four awards at the Brit Asia TV Music Awards.[14]

Moose Wala rose to mainstream popularity with his track "So High". In 2018, he released his debut album PBX 1, which peaked at number 66 on the Billboard Canadian Albums chart. His singles "47" and "Mera Na" were ranked on the UK Singles Chart.

Born in Moosa, Punjab, Moose Wala began his career in 2016 as a songwriter for the song "License" by Ninja, and as lead artist in 2017 with Gurlez Akhtar for a duet song, "G Wagon". Following his debut, he collaborated with Brown Boyz for various tracks. Moose Wala's tracks peaked on the UK Asian Music chart. His song "Bambiha Bole" was among the top five on the Global YouTube music chart. In 2021, he released Moosetape, tracks from which charted globally including on the Billboard Global 200, Billboard Global Excl. US, Canadian Hot 100, UK Asian, and New Zealand Hot charts. He has the most number-one singles on the Billboard India Songs chart. It became the first Indian album to have more than 1 billion streams on Spotify.[15]

In 2021, Moose Wala joined the Indian National Congress (INC) political party and unsuccessfully contested the 2022 Punjab Legislative Assembly election for Mansa.

He was shot dead by unidentified assailants on 29 May 2022; a Canada-based gangster named Goldy Brar and a member of the Lawrence Bishnoi gang, claimed responsibility for the killing, which the police said was the culmination of an inter-gang rivalry.[16] On 23 June 2022, his first posthumous single, "SYL", was released.

Moose Wala's lyrics and themes promoting gun culture and violence were often seen as controversial in India.[17] Subsequently, he had faced legal challenges for his support of gun culture and his inflammatory lyrics.[18]
    """

    summary_template = """
    given the information {information} about the person , I want you to create : 
    1. A short summary about the person in maximum 50 words.
    2. 2 Interseting facts about the person.
    """

    summary_prompt_template = PromptTemplate(
        input_variables=["information"],
        template=summary_template
    )

    #llm = ChatOpenAI(temperature=0, model_name="gpt-5")
    llm = ChatOllama(model="gemma3:270m", temperature=0)
    chain = summary_prompt_template | llm

    response = chain.invoke(input = {
        "information": information
    })
    print(response.content)
    


if __name__ == "__main__":
    main()
