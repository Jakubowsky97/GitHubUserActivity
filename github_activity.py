import sys
import requests

def main():
    if len(sys.argv) < 2:
        print("[-] You need to pass username as a second argument")
    username = sys.argv[1]
    events = fetch_activity(username)
    if events is not None:
        print(f"Latest events for {username}:")
        for event in events:
            if event['type'] == 'IssueCommentEvent':
                print(f"- Commented on issue {event['payload']['issue']['number']}")
            elif event['type'] == 'PushEvent':
                print(f"- Pushed to {event['repo']['name']}")
            elif event['type'] == 'IssuesEvent':
                print(f"- Created issue {event['payload']['issue']['number']}")
            elif event['type'] == 'WatchEvent':
                print(f"- Starred {event['repo']['name']}")
            elif event['type'] == 'PullRequestEvent':
                print(f"- Created pull request {event['payload']['pull_request']['number']}")
            elif event['type'] == 'PullRequestReviewEvent':
                print(f"- Reviewed pull request {event['payload']['pull_request']['number']}")
            elif event['type'] == 'PullRequestReviewCommentEvent':
                print(f"- Commented on pull request {event['payload']['pull_request']['number']}")
            elif event['type'] == 'CreateEvent':
                print(f"- Created {event['payload']['ref_type']} {event['payload']['ref']}")
            else:
                print(f"- {event['type']}")

def fetch_activity(username):
    url = f"https://api.github.com/users/{username}/events"
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        return data
    else:
        print(f"Error fetching events for {username}: {response.status_code}")
        return None


if __name__ == "__main__":
    main()