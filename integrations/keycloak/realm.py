"""Create disposable, synthetic workshop identities in a private host directory."""
import argparse
import json
import os
from pathlib import Path
import secrets
from urllib.parse import urlsplit

parser=argparse.ArgumentParser()
parser.add_argument('dest',type=Path)
parser.add_argument('callback')
parser.add_argument('--students',type=int,default=16)
args=parser.parse_args()
url=urlsplit(args.callback)
if url.scheme!='https' or not url.hostname or url.path!='/oauth2callback/workshop' or url.username:
    parser.error('expected HTTPS OpenShift OAuth callback')
os.umask(0o077)
out=args.dest
out.mkdir(mode=0o700)
users=[]
client=secrets.token_urlsafe(40)
(out/'clientSecret').write_text(client)
for n in range(1,args.students+1):
    name=f'lab{n:02}'
    secret=secrets.token_urlsafe(24)
    (out/name).write_text(secret)
    users.append(dict(username=name,enabled=True,emailVerified=True,email=name+'@example.invalid',
                      firstName='Lab',lastName=f'{n:02}',
                      credentials=[dict(type='password',value=secret,temporary=False)],
                      requiredActions=['CONFIGURE_TOTP'] if n==1 else []))
realm=dict(realm='workshop',enabled=True,registrationAllowed=False,resetPasswordAllowed=False,
           sslRequired='all',users=users,clients=[dict(clientId='ocp-workshop',enabled=True,
           publicClient=False,secret=client,protocol='openid-connect',redirectUris=[args.callback],
           standardFlowEnabled=True,directAccessGrantsEnabled=False)])
(out/'workshop-realm.json').write_text(json.dumps(realm))
print(f'Generated {len(users)} synthetic users, 1 OTP enrolment and one scoped OAuth client')
