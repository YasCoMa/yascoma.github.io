import os
import re
import json
from urllib.parse import unquote

class ParseLinkedinCertifications:
    def __init__(self, infolder, fout):
        self.infolder = infolder
        
        self.out = fout
        if( not os.path.exists(self.out) ):
            os.makedirs(self.out)
    
    def get_main_info(self, path):
        dat = []
        html_block = open(path, "r").read()
        
        idx = 0
        obj = {}
        raw = []
        matches = re.findall(r'<p [^>]*>(.*?)</p>', html_block, flags=re.DOTALL)
        for text in matches:
            info = text.strip()
            raw.append(info)
        
        for i, info in enumerate(raw):
            if( not info.startswith("<strong") ):
                if(idx == 0):
                    obj["title"] = info
                    
                elif(idx == 1):
                    obj["issuer"] = info
                    if( (i < len(raw)-1) and (not raw[i+1].startswith("Issued ")) ):
                        obj["issueDate"] = ""
                        obj["expiryDate"] = ""
                        obj["credentialId"] = ""
                        dat.append(obj)
                        obj = {}
                        idx = -1
                    
                elif( info.startswith("Issued") ):
                    obj["issueDate"] = re.findall( r'Issued (.*)', info)[0].split(' ·')[0]
                    exp = re.findall( r'Expired (.*)', info)
                    if( len(exp) > 0 ):
                        obj["expiryDate"] = exp[0]
                        
                    if( (i < len(raw)-1) and (not raw[i+1].startswith("Credential ID ")) ):
                        obj["credentialId"] = ""
                        dat.append(obj)
                        obj = {}
                        idx = -1
                        
                elif( info.startswith("Credential ID") ):
                    obj["credentialId"] = re.findall( r'Credential ID (.*)', info)[0]
                    dat.append(obj)
                    obj = {}
                    idx = -1
                
                if( (i >= len(raw)-1) and (len(obj) >= 2) ):
                    dat.append(obj)
                    obj = {}
                    idx = -1
                idx += 1
        return dat
        
    def get_verification_url(self, dat, path):
        ndat = []
        html_block = open(path, "r").read()
        
        pattern = re.compile( r'<a\b(?=[^>]*?\bhref=(["\'])(?P<href>.*?)\1)(?=[^>]*?\blabel=(["\'])(?P<label>.*?)\3)[^>]*>', re.IGNORECASE | re.DOTALL, )
        for match in pattern.finditer(html_block):
            lab = match.group('label')
            if( not lab.startswith("Edit license") ):
                lab = re.findall( r'Show credential for (.*)', lab )[0].strip()
                obj = list( filter( lambda x: x["title"] == lab, dat ))[0]
                url = ""
                if( obj["issueDate"] != "" ):
                    url = unquote( match.group('href').split("go/?url=")[1].split("&amp;urlhash")[0] )
                obj["verifyUrl"] = url
                obj["accent"] = "sky"
                ndat.append(obj)
                
        return ndat
    
    def run(self):
        cert_dat = []
        for f in os.listdir( self.infolder ):
            path = os.path.join( self.infolder, f )
            dat = self.get_main_info(path)
            dat = self.get_verification_url(dat, path)
            cert_dat += dat
        
        opath = os.path.join(self.out, "linkedin_certifications.json")
        json.dump(cert_dat, open(opath, "w") )
                
if( __name__ == "__main__" ):
    infolder = "/mnt/yasdata/home/yasmmin/Dropbox/portfolio_2025/portfolio_webapp/data_acquirement/linkedin_cert_code"
    fout = "/mnt/yasdata/home/yasmmin/Dropbox/portfolio_2025/portfolio_webapp/server/assets/"
    o = ParseLinkedinCertifications( infolder, fout)
    o.run()
