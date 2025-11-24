from apscheduler.schedulers.background import BackgroundScheduler
from models.post_model import get_pending_posts, update_post_status
from datetime import datetime

from social_api.facebook_api import post_to_facebook
from social_api.twitter_api import post_to_twitter
from social_api.linkedin_api import post_to_linkedin


def check_and_post():
    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    pending_posts = get_pending_posts(current_time)

    for post in pending_posts:
        platform = post[1]
        content = post[2]
        post_id = post[0]
        success = False

        if platform == "facebook":
            success = post_to_facebook(content)
        elif platform == "twitter":
            success = post_to_twitter(content)
        elif platform == "linkedin":
            success = post_to_linkedin(content)

        if success:
            update_post_status(post_id)


def start_scheduler():
    scheduler = BackgroundScheduler()
    scheduler.add_job(check_and_post, 'interval', seconds=10)
    scheduler.start()
