import urllib.request
import json
import urllib.error
import time
import os

def find_and_download():
    # Use GitHub Search API to find repositories with 'application_record.csv'
    # We must specify a User-Agent header, otherwise GitHub API returns 403 Forbidden.
    url = "https://api.github.com/search/code?q=filename:application_record.csv"
    req = urllib.request.Request(
        url,
        headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'}
    )
    
    print("Searching GitHub API for application_record.csv...")
    try:
        with urllib.request.urlopen(req) as response:
            data = json.loads(response.read().decode('utf-8'))
            
        items = data.get('items', [])
        if not items:
            print("No items found in GitHub Search.")
            return False
            
        print(f"Found {len(items)} repositories. Trying to download from the first ones...")
        
        for item in items:
            repo_fullname = item['repository']['full_name']
            # Find the file path in repo
            file_path = item['path']
            # We want to download application_record.csv and check if credit_record.csv is also there
            # Raw URL format: https://raw.githubusercontent.com/{owner}/{repo}/{branch}/{path}
            # We need to get the default branch from the repository URL or assume it is main/master
            # Let's get the repository details to check default branch
            repo_url = item['repository']['url']
            repo_req = urllib.request.Request(
                repo_url,
                headers={'User-Agent': 'Mozilla/5.0'}
            )
            with urllib.request.urlopen(repo_req) as repo_resp:
                repo_data = json.loads(repo_resp.read().decode('utf-8'))
                default_branch = repo_data.get('default_branch', 'main')
                
            raw_base = f"https://raw.githubusercontent.com/{repo_fullname}/{default_branch}/"
            
            # The files might be in a subfolder, e.g. if file_path is 'data/application_record.csv'
            # then the base folder path is 'data/'
            folder_path = os.path.dirname(file_path)
            if folder_path:
                folder_path += "/"
                
            app_raw_url = raw_base + folder_path + "application_record.csv"
            credit_raw_url = raw_base + folder_path + "credit_record.csv"
            
            print(f"Testing URLs from repo: {repo_fullname}")
            print(f"Application URL: {app_raw_url}")
            print(f"Credit URL: {credit_raw_url}")
            
            try:
                # Try downloading application_record
                app_dest = "application_record.csv"
                urllib.request.urlretrieve(app_raw_url, app_dest)
                print("Downloaded application_record.csv")
                
                # Try downloading credit_record
                credit_dest = "credit_record.csv"
                urllib.request.urlretrieve(credit_raw_url, credit_dest)
                print("Downloaded credit_record.csv")
                
                print(f"Successfully downloaded datasets from {repo_fullname}")
                return True
            except urllib.error.HTTPError as e:
                print(f"HTTP Error {e.code} for repo {repo_fullname}, trying next repository...")
                # Clean up if one was downloaded but not the other
                if os.path.exists("application_record.csv"):
                    os.remove("application_record.csv")
                if os.path.exists("credit_record.csv"):
                    os.remove("credit_record.csv")
            except Exception as e:
                print(f"Error {e} for repo {repo_fullname}, trying next...")
                if os.path.exists("application_record.csv"):
                    os.remove("application_record.csv")
                if os.path.exists("credit_record.csv"):
                    os.remove("credit_record.csv")
                
    except Exception as e:
        print(f"Failed to query GitHub Search API: {e}")
        
    return False

if __name__ == "__main__":
    if find_and_download():
        print("Success!")
    else:
        # Fallback to a hardcoded URL that is extremely likely to be active:
        print("Falling back to hardcoded URL...")
        fallback_urls = [
            "https://raw.githubusercontent.com/shubhamsinghal-07/Credit-Card-Approval-Prediction/main/application_record.csv",
            "https://raw.githubusercontent.com/shubhamsinghal-07/Credit-Card-Approval-Prediction/main/credit_record.csv",
            "https://raw.githubusercontent.com/sudharsan13296/Credit-Card-Approval-Prediction/master/application_record.csv",
            "https://raw.githubusercontent.com/sudharsan13296/Credit-Card-Approval-Prediction/master/credit_record.csv"
        ]
        try:
            print("Trying Shubham Singhal's repository...")
            urllib.request.urlretrieve("https://raw.githubusercontent.com/shubhamsinghal-07/Credit-Card-Approval-Prediction/main/application_record.csv", "application_record.csv")
            urllib.request.urlretrieve("https://raw.githubusercontent.com/shubhamsinghal-07/Credit-Card-Approval-Prediction/main/credit_record.csv", "credit_record.csv")
            print("Downloaded from shubhamsinghal-07!")
        except Exception as e1:
            print(f"Failed Shubham Singhal: {e1}")
            try:
                print("Trying Sudharsan's repository...")
                urllib.request.urlretrieve("https://raw.githubusercontent.com/sudharsan13296/Credit-Card-Approval-Prediction/master/application_record.csv", "application_record.csv")
                urllib.request.urlretrieve("https://raw.githubusercontent.com/sudharsan13296/Credit-Card-Approval-Prediction/master/credit_record.csv", "credit_record.csv")
                print("Downloaded from sudharsan13296!")
            except Exception as e2:
                print(f"Failed Sudharsan: {e2}")
