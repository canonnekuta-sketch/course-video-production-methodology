Title:
How a QR code survives damage

Description:
A QR code can lose a visible chunk and still return the exact same message. This sample explains why, then tests the limit: a level H code with 15 percent of its centre covered still decoded, and 20 percent failed in this decoder.

Follow along:
python3 -m pip install segno opencv-python-headless zxing-cpp
python3 qr_damage.py clean
python3 qr_damage.py 15
python3 qr_damage.py 20

Expected output:
made 5-H https://example.org/whiteboard-sample
clean : https://example.org/whiteboard-sample
15%  : https://example.org/whiteboard-sample
20%  : FAILED

Chapters:
00:00 Goal and prediction
00:35 Modules and finder patterns
00:50 Generate and decode
01:08 Check data
01:42 Damage test
02:09 Location matters
02:23 Goal check

Voice and typing are automated. Every run and number shown is real. The 15 percent demo segment runs at 1.15x speed and the 20 percent segment at 1.3x speed. Sample held for review, not published.
