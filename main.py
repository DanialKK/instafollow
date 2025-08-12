import instaloader

L = instaloader.Instaloader()
L.load_session_from_file('danialkhoshkhan', '/Users/danialkk/.config/instaloader/session-danialkhoshkhan')

profile = instaloader.Profile.from_username(L.context, 'danialkhoshkhan')

followers = {f.username for f in profile.get_followers()}
followees = {f.username for f in profile.get_followees()}

not_following_back = followees - followers

print("❌ کسانی که فالو نکردند:")
for user in sorted(not_following_back):
    print(user)
