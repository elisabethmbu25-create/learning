# Cloud networking notes

## VPC / Virtual Network
- My own private building in the cloud
- AWS: VPC, Azure: Virtual Network (VNet)

## Subnets
- Public subnet: front end, website, can talk to the internet
- Private subnet: database and back end, no internet door

## Firewall
- Security Group: guard for one computer or database
- Network ACL: guard for a whole subnet
- Only open the ports you need, e.g. 443 for HTTPS, close the rest

## NAT Gateway
- Private rooms can go out to get updates
- Internet cannot come in through it

## Florence example
- User -> public subnet front end -> private subnet back end -> private subnet database
- Database has no public IP, only the back end can talk to it