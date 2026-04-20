from pox.core import core
import pox.openflow.libopenflow_01 as of
from pox.lib.packet import ethernet, arp
from pox.lib.addresses import EthAddr

log = core.getLogger()

arp_table = {}
mac_to_port = {}

def _handle_PacketIn(event):
    packet = event.parsed
    dpid = event.connection.dpid
    in_port = event.port

    if not packet.parsed:
        return

    # Learn MAC address
    mac_to_port[packet.src] = in_port

    arp_packet = packet.find('arp')

    if arp_packet:
        log.info("ARP Packet: %s asks for %s",
                 arp_packet.protosrc, arp_packet.protodst)

        # Learn IP → MAC
        arp_table[arp_packet.protosrc] = arp_packet.hwsrc
        #Arp table info...
        print("ARP Table:", arp_table)

        if arp_packet.opcode == arp.REQUEST:
            target_ip = arp_packet.protodst

            if target_ip in arp_table:
                log.info("Sending ARP Reply")

                reply = arp()
                reply.opcode = arp.REPLY
                reply.hwsrc = arp_table[target_ip]
                reply.hwdst = arp_packet.hwsrc
                reply.protosrc = target_ip
                reply.protodst = arp_packet.protosrc

                ether = ethernet()
                ether.type = ethernet.ARP_TYPE
                ether.src = reply.hwsrc
                ether.dst = reply.hwdst
                ether.payload = reply

                msg = of.ofp_packet_out()
                msg.data = ether.pack()
                msg.actions.append(of.ofp_action_output(port=in_port))
                event.connection.send(msg)

    # 🔥 NORMAL PACKET FORWARDING (IMPORTANT)
    if packet.dst in mac_to_port:
        out_port = mac_to_port[packet.dst]
    else:
        out_port = of.OFPP_FLOOD

    msg = of.ofp_packet_out()
    msg.data = event.ofp
    msg.actions.append(of.ofp_action_output(port=out_port))
    event.connection.send(msg)


def launch():
    log.info("ARP Controller + Switching Started 🚀")
    core.openflow.addListenerByName("PacketIn", _handle_PacketIn)
