# ARP Handling in SDN Networks using POX

##  Problem Statement
To implement ARP handling in SDN by intercepting ARP packets, generating ARP responses, enabling host discovery, and validating communication.

##  Setup Steps

1. Install Mininet
2. Install POX:
   git clone https://github.com/noxrepo/pox.git

3. Run Controller:
   cd pox
   ./pox.py arp_controller

4. Run Mininet:
   sudo mn --topo single,3 --controller remote

##  Execution

mininet> h1 ping h2

##  Expected Output

- ARP packets logged in controller
- ARP replies generated
- Successful ping between hosts

##  Proof of Execution

  - ARP logs :
  - <img width="829" height="1136" alt="Mininet_controller" src="https://github.com/user-attachments/assets/724fa0ca-d46f-426b-be4e-55fd6581a609" />

  - Ping output :
  - <img width="821" height="623" alt="image" src="https://github.com/user-attachments/assets/2216ca61-d467-4fc4-af54-d42141e6b116" />
  
  - Wireshark output :
  - <img width="1850" height="1146" alt="Proof_wireshark" src="https://github.com/user-attachments/assets/8879fb34-346f-4ab3-a02f-27913602564c" />


##  Features

- ARP interception
- ARP reply generation
- Host discovery
- SDN-based control
