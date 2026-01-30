from django.shortcuts import render

# Create your views here.
import requests
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import GitHubIssue
from openai import OpenAI

GITHUB_API = "https://api.github.com/repos/{repo}/issues"

@api_view(['POST'])
def scan_repo(request):
    repo = request.data.get("repo")

    if not repo:
        return Response({"error": "repo is required"}, status=400)

    url = GITHUB_API.format(repo=repo)
    response = requests.get(url, params={"state": "open", "per_page": 100})

    if response.status_code != 200:
        return Response({"error": "GitHub API failed"}, status=400)

    issues = response.json()
    count = 0

    for issue in issues:
        if "pull_request" in issue:
            continue  # skip PRs

        GitHubIssue.objects.update_or_create(
            repo=repo,
            issue_id=issue["id"],
            defaults={
                "title": issue["title"],
                "body": issue.get("body", ""),
                "html_url": issue["html_url"],
                "created_at": issue["created_at"],
            }
        )
        count += 1

    return Response({
        "repo": repo,
        "issues_fetched": count,
        "cached_successfully": True
    })



client = OpenAI(api_key="YOUR_API_KEY")

@api_view(['POST'])
def analyze_repo(request):
    repo = request.data.get("repo")
    prompt = request.data.get("prompt")

    if not repo or not prompt:
        return Response({"error": "repo and prompt required"}, status=400)

    issues = GitHubIssue.objects.filter(repo=repo)

    if not issues.exists():
        return Response({"error": "No cached issues. Scan first."}, status=400)

    issue_text = ""
    for issue in issues[:20]:  # limit context
        issue_text += f"""
Title: {issue.title}
Body: {issue.body}
URL: {issue.html_url}
---
"""

    full_prompt = f"""
{prompt}

Here are the GitHub issues:
{issue_text}
"""

    try:
        completion = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": full_prompt}]
        )

        return Response({
            "analysis": completion.choices[0].message.content
        })

    except Exception as e:
        return Response({"error": str(e)}, status=500)
