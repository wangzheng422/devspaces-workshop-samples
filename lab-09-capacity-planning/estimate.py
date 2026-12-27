import argparse
p=argparse.ArgumentParser()
p.add_argument('--users',type=int,choices=[1,10],required=True)
p.add_argument('--tools-m',type=int,choices=[500,1000],default=1000)
a=p.parse_args()
print(f'Requests only: {1.3+a.users*(a.tools_m+80)/1000:.2f} CPU / {(2412+2368*a.users)/1024:.2f} GiB')
