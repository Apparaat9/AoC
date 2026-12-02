


## begins with a standard header: the first three bits encode the packet version
## next three bits encode the packet type ID

## 3 bits = version
## 3 bits = packet type ID

## ID 4 =   single literal value
##          padded leading zeros
##          groups of four bits
##          prefix 1, last prefix 0

##  D    2    F    E    2    8
##  1101 0010 1111 1110 0010 1000
##  110 100 10111 11110 00101 000
##  V   T    N     N     N    P
##           011111100101
##           2021

## OPERATOR PACKET
 
## ID 0 =   15 bits number tot length in bits of packets in packet
## ID 1 =   1

