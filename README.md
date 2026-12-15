# Lab Studio 3D

[Launch the editor](https://lab-studio-3d.vercel.app/)

Design a room from an empty floor, or choose Demo to open the photo-based example. The interface uses the embedded MIT-licensed Three.js library and a deterministic English command parser. Commands and model edits stay on the device. No API keys or server-side image processing are required. Optional photo detection downloads about 20 MB of public model and runtime assets.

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

## Manual edit

Choose one of 15 rendered icons in Object library and click the floor in 2D or 3D. Place devices on a workbench by clicking the countertop. Escape cancels placement.

## Chat shortcuts

- Build a computer lab for 8 students (replaces the room)
- Inventory
- Move chair 2 left 50 cm
- Resize bench 1 to 2 x 0.8 x 0.9 m
- Duplicate chair 1
- Add a fridge and a sink

Numbering in chat is by object type in creation order. The manual inspector lists global object numbers.

## Photo to 3D

The browser loads TensorFlow.js 4.22.0 and COCO-SSD 2.2.3 from jsDelivr, plus SSD Lite MobileNet V2 weights from Google Storage. Only static assets are fetched. The app uses local object detection on the full image and two crops. The supported mappings include chairs, screens, laptops, tables, benches, sinks and fridges. Check the predictions, drag pins to the foot of each item, mark missing items and enter measured room sizes. The upper and lower image regions are mapped to approximate floor depth, assuming the camera faces the back wall. Top-down mode maps marks directly to normalized floor positions.

The matching demo option compares short local SHA-256 fingerprints of the four original references and loads the existing approximate demo on request. It is independent of detection. No reference photos are included in the deployment. Automatic detection needs connectivity until its assets are cached. Manual photo marking works without the model. The resulting HTML export contains the layout, not the original image.
