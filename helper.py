from urlextract import URLExtract
from wordcloud import WordCloud
import pandas as pd
from collections import Counter
import emoji

extract = URLExtract()


def fetch_stats(selected_user, df):

    if selected_user != "Overall":

        df = df[df["users"] == selected_user]

    # number of messages
    num_messages = df.shape[0]

    # number of words
    words = []

    for message in df["message"]:
        words.extend(message.split())

    # media messages
    num_media_messages = df[df["message"] == "<Media omitted>"].shape[0]

    # links
    links = []

    for message in df["message"]:
        links.extend(extract.find_urls(message))

    return num_messages, len(words), num_media_messages, len(links)


def most_busy_user(df):

    x = df["users"].value_counts().head()

    new_df = (
        round((df["users"].value_counts() / df.shape[0]) * 100, 2)
        .reset_index()
    )

    new_df.columns = ["name", "percent"]

    return x, new_df


def create_wordcloud(selected_user, df):

    f = open("stop_hinglish.txt", "r")
    stop_words = f.read().split()

    if selected_user != "Overall":
        df = df[df["users"] == selected_user]

    # remove group notifications
    temp = df[df["users"] != "group_notification"]

    # remove unwanted messages
    temp = temp[
        ~temp["message"].str.contains(
            "media omitted|message was deleted|message was edited",
            case=False,
            na=False
        )
    ]

    # remove unwanted words manually
    words_to_remove = [
        "media",
        "omitted",
        "deleted",
        "edited",
        "message"
    ]

    def remove_words(message):

        words = []

        for word in message.split():

            if word.lower() not in words_to_remove:
                words.append(word)

        return " ".join(words)

    temp["message"] = temp["message"].apply(remove_words)

    def remove_stop_words(message):

        y = []

        for word in message.lower().split():

            if word not in stop_words:
                y.append(word)

        return " ".join(y)

    temp["message"] = temp["message"].apply(remove_stop_words)

    wc = WordCloud(
        width=500,
        height=500,
        min_font_size=10,
        background_color="white"
    )

    df_wc = wc.generate(temp["message"].str.cat(sep=" "))

    return df_wc


def most_common_words(selected_user, df):

    f = open("stop_hinglish.txt", "r")
    stop_words = f.read().split()

    if selected_user != "Overall":

        df = df[df["users"] == selected_user]

    temp = df[df["users"] != "group_notification"]

    temp = temp[
        ~temp["message"].str.contains(
            "Media omitted|message was deleted|message was edited",
            case=False,
            na=False
        )
    ]

    words = []

    for message in temp["message"]:

        for word in message.lower().split():

            if word not in stop_words:
                words.append(word)

    return_df = pd.DataFrame(
        Counter(words).most_common(100)
    )

    return return_df


def emoji_helper(selected_user, df):

    if selected_user != "Overall":
        df = df[df["users"] == selected_user]

    emojis = []

    for message in df["message"]:
        emojis.extend(
            [c for c in message if c in emoji.EMOJI_DATA]
        )

    emoji_df = pd.DataFrame(
        Counter(emojis).most_common(len(Counter(emojis)))
    )

    return emoji_df


def monthly_timeline(selected_user, df):

    if selected_user != "Overall":
        df = df[df["users"] == selected_user]

    timeline = df.groupby(
        ["year", "month_num", "month"]
    ).count()["message"].reset_index()

    time = []

    for i in range(timeline.shape[0]):

        time.append(
            timeline["month"][i] + "-" + str(timeline["year"][i])
        )

    timeline["time"] = time

    return timeline

def daily_timeline(selected_user,df):
    if selected_user != "Overall":
        df = df[df["users"] == selected_user]
    daily_timeline=df.groupby("only_date").count()["message"].reset_index()
    return daily_timeline

def week_activity_map(selected_user, df):

    if selected_user != "Overall":
        df = df[df["users"] == selected_user]

    return df["day_name"].value_counts()


def month_activity_map(selected_user, df):

    if selected_user != "Overall":
        df = df[df["users"] == selected_user]

    return df["month"].value_counts()