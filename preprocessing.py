import pandas as pd
import streamlit as st
import numpy as np
import re


def preprocess(data):

    pattern = r'(\d{1,2}/\d{1,2}/\d{4},\s\d{1,2}:\d{2}\s?[ap]m)\s-\s'

    # Split messages
    messages = re.split(pattern, data)[1:]

    dates = messages[0::2]

    chat_messages = messages[1::2]

    # Create DataFrame
    df = pd.DataFrame({
        'date_time': dates,
        'message': chat_messages
    })

    # separate users and messages
    users = []

    messages = []

    for message in df["message"]:

        entry = re.split(r'([\w\W]+?):\s', message)

        if entry[1:]:

            users.append(entry[1])

            messages.append(entry[2])

        else:

            users.append("group_notification")

            messages.append(entry[0])

    df["users"] = users

    df["message"] = messages

    # remove new line
    df["message"] = df["message"].str.replace("\n", "")

    # convert to datetime
    df["date_time"] = pd.to_datetime(
        df["date_time"],
        format="%d/%m/%Y, %I:%M %p"
    )

    # extract features
    df["year"] = df["date_time"].dt.year

    df["month_num"] = df["date_time"].dt.month

    df["month"] = df["date_time"].dt.month_name()

    df["day"] = df["date_time"].dt.day

    df["day_name"]=df["date_time"].dt.day_name()

    df["hour"] = df["date_time"].dt.hour

    df["minute"] = df["date_time"].dt.minute

    df["only_date"] = df["date_time"].dt.date

    return df