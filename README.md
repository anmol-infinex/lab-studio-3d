# Lab Studio 3D

[Launch the editor](https://lab-studio-3d.vercel.app/)

Design a room from an empty floor, or choose Demo to open the photo-based example. The interface uses the embedded MIT-licensed Three.js library and a deterministic English command parser. Commands and model edits stay on the device. No API keys, model downloads or server-side processing are required.

## Quick start

Enter one request at a time, or separate steps with a semicolon.

- Build a lab 8 x 10 x 3 m with a front door
- Add an island in the center
- Add 4 chairs
- Add 3 benches along the back wall
- Add 2 computers
- Add a 3 m partition on the left
- Set length to 35 ft
- Remove the right wall
- Move selected right 0.5 m
- Rotate selected
- Undo

Dimensions use width × length × height. Use metres, centimetres, millimetres or feet. Custom floor dimensions range from 2 to 30 m and height from 2.3 to 8 m. Doorways are centred on a wall. The nearest walls cut away automatically in 3D. Use the plan view to inspect all sides.

## Saving and offline use

Save HTML downloads an editable standalone file containing the design, excluding chat history. Use PNG for a snapshot. The editor starts fresh on reload, so save a copy before closing. On supported browsers install the web app from the address bar or Install button. The service worker caches the editor after the first online visit.

To run locally open index.html. To test the service worker serve the folder on localhost with a static HTTP server.

## Limitations

The assistant recognizes supported command patterns. Check dimensions and placement after each change. Overlap warnings are approximate. This is a conceptual layout editor. It does not certify construction, access, or laboratory compliance.
