# How the Internet Works

The Internet is a global network that routes data between devices using IP addresses, domain names, and standardized protocols.

## Why This Matters

Every web page, mobile app, or cloud service depends on the same underlying mechanisms to move data. Understanding these mechanics equips developers and tech-savvy professionals to diagnose connectivity issues, design scalable services, and make informed security decisions.

## Core Idea

When a device connects to a router, it receives a unique IP address registered through an Internet Service Provider. Humans navigate the web by domains, so the Domain Name System (DNS) converts those names to IP addresses before any connection is made. A browser then sends an HTTP or HTTPS request to the server’s IP on a specific port, the server processes the request, and returns a response. This entire exchange rides atop the TCP/IP protocol suite, ensuring that packets arrive intact and in order. Ports allow many concurrent services on the same machine, while HTTPS encrypts the payload so intermediaries cannot read its contents.

## Key Terms

| Term | Definition |
|---|---|
| IP Address | A unique numeric identifier (e.g., `192.0.2.1`) assigned to every device reachable on the Internet. |
| DNS (Domain Name System) | A distributed directory that maps domain names like `example.com` to their corresponding IP addresses. |
| Router | A network device that forwards data packets between networks and assigns local devices their public IP via the ISP. |
| Port | A logical endpoint number (0–65535) on a host that distinguishes multiple services running on the same IP. |
| HTTP/HTTPS | Application-layer protocols for transmitting web data; HTTPS adds TLS encryption on port 443. |
| TCP/IP | The foundational protocol suite governing how data is packetized, addressed, transmitted, and received on the Internet. |

## Process / Steps

1. **Obtain an IP Address** — Your device requests and receives a unique public IP from the router, which in turn gets it from the ISP.
2. **Resolve Domain via DNS** — The browser asks a DNS resolver for the IP that matches the domain name the user typed.
3. **Open a TCP Connection** — Using the resolved IP and default port (80 for HTTP, 443 for HTTPS), TCP handshakes establish a reliable channel.
4. **Send HTTP(S) Request** — The client issues a request (e.g., `GET /`) over the connection; HTTPS encrypts the payload with TLS.
5. **Process and Respond** — The server processes the request, generates a response, and sends it back along the same TCP connection to the client.
6. **Render and Close** — The browser renders the content and may keep or close the connection depending on keep-alive settings.

## Diagrams

### Browser to Server Request-Response Flow

```text
Browser
   |
   | 1. DNS lookup
   v
DNS Resolver --> IP Address
   |
   | 2. TCP handshake
   v
Server
   |
   | 3. HTTPS/TLS request
   v
HTTP Response
   |
   v
Browser renders content
```

Sequence of DNS lookup, TCP handshake, and encrypted HTTP request between client and server.

## Code Demos

### Find a site's IP with ping

Resolves the domain and sends one ICMP packet, revealing the underlying IP address.

```shell
ping -c 1 google.com
```

### Check DNS records with nslookup

Queries the default DNS resolver to display the A record for the domain.

```shell
nslookup sprints.ai
```

### Test a specific port with curl

Shows how to explicitly include a non-standard port in the URL.

```shell
curl http://example.com:8000/
```

## Real-World Application

### Launching a Personal Blog

Sara points her new blog's domain to a cloud server’s IP. When visitors type the URL, DNS resolves it, the browser connects over HTTPS port 443, and the server sends back the blog's HTML, all without users ever seeing the numeric address.

## Quick Facts

- IPv4 addresses contain four octets separated by dots.
- Port 80 (HTTP) and 443 (HTTPS) are the web's default entry points.
- DNS works like a phonebook, caching results to speed up repeats.
- HTTPS is now the default; browsers warn users when only HTTP is available.

## Common Mistakes

| Mistake | Fix |
|---|---|
| Assuming one IP equals one website. | Use virtual hosts and unique ports or domain names to host multiple sites on a single IP. |
| Hard-coding IP addresses in applications. | Reference domains so infrastructure changes won’t break connectivity. |
| Believing HTTPS hides destination IPs. | Encryption protects contents, but headers still reveal the server IP and domain via SNI. |
| Ignoring port numbers when a service doesn’t load. | Verify the correct port is open and specified if using non-standard ports. |

## Mini Recap

The Internet links devices through IP addresses and routers, translates human-friendly domains via DNS, and exchanges data using protocols like HTTP over designated ports, with HTTPS securing the contents in transit.

## References

- Cloudflare Learning Center – What is an IP Address?
- Mozilla Developer Network – HTTP Overview
- IETF RFC 1034 – Domain Names: Concepts and Facilities
- IETF RFC 7230 – Hypertext Transfer Protocol (HTTP/1.1): Message Syntax
- Electronic Frontier Foundation – HTTPS Everywhere
