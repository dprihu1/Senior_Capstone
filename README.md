# Anniversary Video Website - Student Template

A responsive website template for sharing anniversary (or celebration) videos. Students should customize this with their own media files.

## Required Files to Add

Before running the server, you must add the following files to this folder:

| File | Description |
|------|-------------|
| `anniversary.mp4` | Desktop version of your video |
| `anniversary-mobile.mp4` | Mobile-optimized version of your video (smaller file size) |
| `background.jpg` | Main image displayed on desktop |
| `background-mobile.jpg` | Mobile version of the image (optional) |

**Tip:** Keep video files under 50MB for faster loading. Mobile versions should be under 15MB.

## Required Code Changes

Open `index.html` and update:

1. **Social media thumbnail URLs** (lines 11-18): Replace `YOUR_SERVER_URL` with your actual server URL
2. **RSVP links**: Replace `href="#"` with your Google Form or RSVP page URL (appears twice)
3. **Page title and text**: Customize the heading and subtitle as desired

## Quick Start

1. **Add your media files** (see table above)
2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
3. **Start the server**:
   ```bash
   python3 server.py
   ```

4. **Access locally**: Open `http://localhost:8080` in your browser

## Making It Public

To allow anyone on the internet to view:

### Option 1: Port Forwarding (Recommended for home server)
1. Find your public IP: Search "what is my ip" on Google
2. Log into your router (usually `192.168.1.1` or `192.168.0.1`)
3. Find "Port Forwarding" settings
4. Forward external port 8080 to your computer's local IP on port 8080
5. Share: `http://<your-public-ip>:8080`

### Option 2: ngrok (Quick temporary tunnel)
```bash
# Install ngrok, then run:
ngrok http 8080
```
This gives you a public URL like `https://abc123.ngrok.io`

### Option 3: Cloudflare Tunnel (Free, secure)
```bash
cloudflared tunnel --url http://localhost:8080
```

## Security Notes

- The video is accessible to **anyone** with the URL
- The server runs only while the script is active
- Stop the server with `Ctrl+C` when done sharing

## Customization

Edit `index.html` to change:
- Page title and heading
- Colors and styling
- Add personal messages
