import os
import json
import requests
from time import sleep

class RepoCategorization:
    def __init__(self, user, fout):
        self.ugit = user
        self.header = { "Authorization": "Bearer xxxxxx", "Accept": "application/vnd.github+json", "X-GitHub-Api-Version": "2026-03-10" }
        
        self.out = fout
        if( not os.path.exists(self.out) ):
            os.makedirs(self.out)
            
    def _fetch_languages(self, languages_url):
        r = requests.get(languages_url, headers = self.header)
        d = r.json()
        return d
    
    def _fetch_readme(self, fullname):
        content = None
        #try:
        r = requests.get( f"https://api.github.com/repos/{fullname}/readme", headers = self.header )
        link = r.json()
        if('download_url' in link):
            r = requests.get( link["download_url"] )
            content = r.text.split("\n")
            print('len readme', len(content))
        else:
            print(link['message'])
        #except:
        #    pass
        return content
    
    def _get_paper_link(self, readme_lines):
        link = ""
        flag = False
        for el in readme_lines:
            if(flag and el.lower().startswith('link:') ):
                link = el[el.find('https://'):]
                flag = False
            if(el.lower().startswith('## reference')):
                flag = True
        return link
    
    def fetch_user_repos(self):
        #r = requests.get( f"https://api.github.com/users/{self.ugit}/repos?per_page=100", headers = self.header )
        #data = r.json()
        data = json.load( open("gitraw.json") )
        vcols = ["name", "description", "full_name", "default_branch", "topics", "has_pages", "stargazers_count"]
        dat = []
        for rp in data:
            obj = {}
            obj["deploy_url"] = None
            for c in vcols:
                obj[c] = rp[c]
            print( '---', obj["name"] )
            if( len( obj['topics'] ) > 0 ):
                languages = self._fetch_languages( rp["languages_url"])
                readme_text = self._fetch_readme(obj["full_name"])
                obj["readme"] = readme_text
                if( readme_text is not None ):
                    obj["paper_link"] = self._get_paper_link(readme_text)
                if( obj["has_pages"] ):
                    obj["deploy_url"] = f"https://{self.ugit}.github.io/{obj['name']}"
                dat.append(obj)
            sleep(1)
            print(obj)
                
        if( len(dat) > 0 ):
            opath = os.path.join(self.out, "filtered_repo_data.json")
            json.dump(dat, open(opath, "w") )
        
    def run(self):
        self.fetch_user_repos()
        #t = self._fetch_readme( "yascoma/ner-fair-workflow" )
        #print(t)
                
if( __name__ == "__main__" ):
    user = "yascoma"
    fout = "/mnt/yasdata/home/yasmmin/Dropbox/portfolio_2025/portfolio_webapp/server/assets/"
    o = RepoCategorization(user, fout)
    o.run()
