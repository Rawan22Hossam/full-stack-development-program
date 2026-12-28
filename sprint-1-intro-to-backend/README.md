## Dot Bookstore: Static Website

This project demonstrates how a small static website is authored, served, and made available on the web.

### Process / Steps

1. **Step 1: Author the content** — Create an `index.html` file containing the bookstore image, heading, descriptive text, and contact information.
2. **Step 2: Add presentation** — Write a CSS block or separate `.css` file to set fonts, colors, layout, and image dimensions.
3. **Step 3: Start a web server** — Run `python -m http.server 8000` (or any lightweight server) in the site directory so the files are served over HTTP.
4. **Step 4: Expose to the world** — Keep the server machine online, assign a public IP or use port-forwarding, and map the chosen domain (e.g., dotbookstore.com) to that IP via DNS. For a public site, configure the firewall and HTTPS carefully; a hosted static-site service is often safer and simpler than exposing a personal computer.

![Process / Steps illustration](https://aujseqfvfmikmuvfvvso.supabase.co/storage/v1/object/public/aiat/_section_cache/section_process_steps_v1.png)

### Diagrams

#### Browser–Server Request Flow

![Browser–Server Request Flow](https://aujseqfvfmikmuvfvvso.supabase.co/storage/v1/object/public/aiat/Introduction_to_the_Web__Dot_Bookstore/diagram_0.png)

A simple request–response cycle for the Dot Bookstore static page.

### Code Demos

#### `index.html`

Combines minimal HTML structure with embedded CSS to form the static page returned to every visitor.

![Code screenshot for index.html](https://aujseqfvfmikmuvfvvso.supabase.co/storage/v1/object/public/aiat/Introduction_to_the_Web__Dot_Bookstore/20261003_140240/code_0.png)

```html
<!DOCTYPE html>
<html>
<head>
  <title>Dot Bookstore</title>
  <style>
    body{font-family:Arial, sans-serif;background:#f4f4f4;text-align:center;}
    h1{color:#333;}
    img{max-width:400px;}
    .contact{font-weight:bold;}
  </style>
</head>
<body>
  <h1>Dot Bookstore</h1>
  <img src="storefront.jpg" alt="Dot storefront">
  <p>Your neighborhood portal to knowledge since 1998.</p>
  <p class="contact">123 Main St · (555) 010-1234</p>
</body>
</html>
```

The image path is relative to `index.html`; place `storefront.jpg` in the same folder or update the `src` to match the image's location.

#### Lightweight Python Server

Starting python -m http.server 8000 runs a server but doesn’t open a browser. When you visit http://localhost:8000, your browser requests the folder’s home page. Python serves index.html, and the browser displays it. localhost means your computer; 8000 is the server’s port.

The project’s page is in `Static Dot Bookstore`. Start the server from that directory so the browser can find `index.html` and its assets:

1. Open a terminal at the repository root.
2. Run:

   ```powershell
   cd ".\sprint-1-intro-to-backend\Static Dot Bookstore"
   python -m http.server 8000
   ```

   If `python` is not recognized on Windows, try `py -3 -m http.server 8000`.
3. While the server is running, open [http://localhost:8000](http://localhost:8000) in a browser. The server serves `index.html` automatically.
4. Press **Ctrl+C** in the terminal to stop the server.

You can also open `index.html` directly in a browser, but using the local server more closely matches how a website is served over HTTP. The `python.py` file is a note containing the command; run the command in the terminal rather than running `python python.py`.

![Code screenshot for Lightweight Python Server](https://aujseqfvfmikmuvfvvso.supabase.co/storage/v1/object/public/aiat/Introduction_to_the_Web__Dot_Bookstore/20261003_140240/code_1.png)

```python
# In a terminal, from the site directory
python -m http.server 8000
```

### Real-World Application

**Local Shop Expands Reach Overnight**

Dot Bookstore turns on a $5-a-month VPS running the above static site; within days, tourists Googling for 'english books cairo' start arriving at the physical store because the contact details and storefront photo appear in search results.

![Real-World Application illustration](https://aujseqfvfmikmuvfvvso.supabase.co/storage/v1/object/public/aiat/_section_cache/section_real_world_v1.png)

### Quick Facts

- Port 80 is the default for HTTP, 443 for HTTPS.
- Static files can be cached aggressively, making them load in under 100 ms worldwide via CDNs.
- HTML 1.0 dates back to 1993; CSS arrived in 1996 to separate style from structure.
- HTTPS encrypts traffic, protecting users on public Wi-Fi from eavesdropping.

![Quick Facts illustration](https://aujseqfvfmikmuvfvvso.supabase.co/storage/v1/object/public/aiat/_section_cache/section_quick_facts_v1.png)

### Common Mistakes

- **Mistake:** Assuming a server must be special hardware.  
  **Fix:** Any always-on computer, even a Raspberry Pi, can serve web pages.
- **Mistake:** Leaving the server offline overnight.  
  **Fix:** Use reliable hosting or keep the machine powered and connected 24/7 so the site is always reachable.
- **Mistake:** Forgetting to set correct file paths for images or CSS.  
  **Fix:** Reference assets with relative URLs that match the directory structure.
- **Mistake:** Running a public site without HTTPS.  
  **Fix:** Obtain a free TLS certificate (e.g., via Let’s Encrypt) and serve over port 443 to protect user privacy.

![Common Mistakes illustration](https://aujseqfvfmikmuvfvvso.supabase.co/storage/v1/object/public/aiat/_section_cache/section_common_mistakes_v1.png)

### Mini Recap

The Dot Bookstore story shows how any organization can publish a static site: craft HTML/CSS, serve it over HTTP, and map a domain—demonstrating the fundamental client-server mechanics of the web.