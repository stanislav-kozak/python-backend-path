"""Print basic info about a GitHub user."""

import sys

import httpx


def fetch_user(username: str) -> dict:
    response = httpx.get(f"https://api.github.com/users/{username}", timeout=10)
    try:
        response.raise_for_status()  # 4xx/5xx → raises HTTPStatusError
    except httpx.HTTPStatusError as e:
        if e.response.status_code == 404:
            print(f"User '{username}' not found")
            sys.exit(1)
        raise  # other errors (403 rate limit, 500...) → crash loudly
    return response.json()


def main() -> None:
    username = sys.argv[1] if len(sys.argv) > 1 else "torvalds"
    user = fetch_user(username)
    print(f"Name:         {user['name']}")
    print(f"Public repos: {user['public_repos']}")
    print(f"Followers:    {user['followers']}")


if __name__ == "__main__":
    main()
