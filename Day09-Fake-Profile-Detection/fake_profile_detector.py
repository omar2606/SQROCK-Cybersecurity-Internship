#function that checks if the X profile is fake or not
def fake_profile_detector(profile):
    score=0

    #check if the profile has a profile picture
    if profile.get("no_profile_pic"):
        score+=20
    
    #check age of the account
    age=profile.get("account_age_days")
    if age < 30:
        score+=30

    followers=profile.get("followers",1)
    following=profile.get("following",1)
    ratio = following/max(followers,1)
    if ratio > 10:
        score+=25

    #check if the profile has a default bio
    if profile.get("default_bio"):
        score+=10
    
    #check if the profile has posts
    if profile.get("posts",0) < 5:
        score+=15

    return min(score,100)


profiles = [

    #test1
    #{"account_age_days":7,"followers":2,"following":900,
    # "no_profile_pic":True,"posts":1,"default_bio":True},

    #test2
    #{"account_age_days":1200,"followers":4500,"following":320,
    # "no_profile_pic":False,"posts":870,"default_bio":False},

    #Anonymous 1
    {"account_age_days":5116,"followers":25800,"following":23500,
     "no_profile_pic":False,"posts":1500,"default_bio":False},

    #Anonymous 2
    {"account_age_days":2065,"followers":1872,"following":951,
     "no_profile_pic":False,"posts":4158,"default_bio":False},

    #Anonymous 3 (Actual fake)
    {"account_age_days":365,"followers":0,"following":0,
     "no_profile_pic":True,"posts":0,"default_bio":True},   

    #Anonymous 4 (Actual fake)
    {"account_age_days":970,"followers":0,"following":1,              
     "no_profile_pic":True,"posts":0,"default_bio":True},

    #Anonymous 5
    {"account_age_days":5300,"followers":106300,"following":846,
     "no_profile_pic":False,"posts":143600,"default_bio":False}

]


for i, profile in enumerate(profiles):
    score = fake_profile_detector(profile)
    print(f"Profile {i+1} Fake Score: {score}%")
