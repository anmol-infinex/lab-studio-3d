# Lab Studio 3D

[Launch the editor](https://lab-studio-3d.vercel.app/)

The workspace opens on the photo-based example. Choose New lab to start with an empty floor. Demo reloads the sample. The interface uses the embedded MIT-licensed Three.js library and a deterministic English command parser. Commands and model edits stay on the device. No API keys or server-side image processing are required. Optional photo detection downloads about 20 MB of public model and runtime assets.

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

## Training and research classroom

Open the [Training & Research Room](https://lab-studio-3d.vercel.app/?lab=training) or choose its button in Manual edit → LAB Equipment. The editable photo-based reconstruction includes six study benches with power rails, 24 task chairs plus spare/instructor seating, a teaching desk, display, portable whiteboard, laptops, oak columns and window/partition details. Use Inside views to inspect the tiled ceiling, LED panels, fans and cassette AC units. All geometry is procedural; source photographs are not published. Room dimensions (9 × 8.2 × 2.8 m), furniture counts and positions are estimates, not surveyed measurements. Existing LAB 104, LAB 105 and research layouts are unchanged.

## Research lab drawings

Open [the research plan](https://lab-studio-3d.vercel.app/?plan=35) or choose **Layout → Open 35-item lab plan**. The plan is bundled for offline use. Select a drawing, search the schedule and click a row to highlight the corresponding objects. Edit opens the selected object's properties, including its label and installation status. PNG exports include visible callouts.

The proposal uses the 7.5 × 8 × 2.667 m model and furniture dimensions in the repository. It combines 32 schedule groups from the combined lab with three proposed cold-storage units. Repeated units and packs share IDs. The separate comparison lists the 28 A-series groups on their modeled supports. Door geometry, glazing, utility symbols and dashed plumbing routes are indicative. Confirm measurements and connections on site.

## Layout layers

Select the stacked **Layout** icon beside the wall control in either 3D or plan view. Choose **All layers** to see the complete current design.

| Layer | View |
| --- | --- |
| 0 · Floor plan | Change the room size to highlight added floor area in green, measured from the original back-left corner. |
| 1 · Equipment placement | Position equipment with seating and utility markers hidden. |
| 2 · Electrical connections | Place sockets, dedicated connections, UPS and high-load points, or low- and high-voltage markers. |
| 3 · Plumbing placement | Place washing stations, water inlets and drains. |
| 4 · Furniture | Inspect benches, seating, cabinets, storage and partitions. |
| 5 · Existing laboratory | Compare with the read-only starting layout. |
| 6 · Functional areas | Locate work areas and their associated equipment. |

Save HTML includes the edited room and its original setup. An older file uses its saved room as the starting layout when first opened.

## Saving and offline use

Choose **Open HTML** next to **Save HTML** or in fullscreen Tools. Select a local `.html` or `.htm` file up to 24 MB. Lab Studio exports reopen as editable rooms. Undo restores your previous room. The browser reads the file locally.

Standalone viewers with a canvas or SVG can open in an isolated preview. Choose **Preview layout** only for files you trust, as their scripts run inside the preview. Close it to return to your room. Viewers that depend on external assets may display incompletely.

Save HTML downloads an editable standalone file containing the design, excluding chat history. Use PNG for a snapshot. The editor starts fresh on reload, so save a copy before closing. On supported browsers install the web app from the address bar or Install button. The service worker caches the editor after the first online visit.

To run locally open index.html. To test the service worker serve the folder on localhost with a static HTTP server.

## Limitations

The assistant recognizes supported command patterns. Check dimensions and placement after each change. Overlap warnings are approximate. This is a conceptual layout editor. It does not certify construction, access, or laboratory compliance.

## Fullscreen

Use the expand icon at the upper right or press F. On touchscreens, pinch to zoom and drag empty space to orbit. Open Tools to return to the editing panel, choose an item, and tap the canvas to place it. Undo, New lab and Save HTML are also available from Tools. Tap the collapse icon to exit. When the browser disallows native fullscreen, the editor fills the available tab.

## Manual edit

Open **Manual edit → Object library** to search 24 objects or select **Reju2 (9)** for the round station, instructor desk, oak column, power hub, yellow station, test kit, tool case, parts tray and bench display. Pick a thumbnail and click the floor or a work surface in 2D or 3D. Escape cancels placement.

Place devices on workbenches, central islands, round stations or instructor desks. The yellow station also fits on a power hub. Devices move and turn with their supporting furniture. Use **Open HTML** to edit older Reju2 rooms locally, including their original wall finishes and right-side doorway.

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

Selecting one photo runs analysis and builds the estimated room automatically. The editor combines model predictions with colour and edge cues for warm cabinetry and dark worktops. Positioning uses an estimated horizon, inverse depth, furniture support surfaces and a search for unoccupied floor space. These are approximations. Pins and manual editing remain available. An unsuccessful scan leaves the previous room unchanged.

The four reference views also have hand-labelled regions with estimated plan coordinates. The browser compares local brightness gradients and colour contrasts to these annotations and accepts a consistent set of matches. Ref labels identify matches. The app can merge two to four matching reference views by their shared coordinates. This is specific to the annotated lab. Arbitrary multi-view photogrammetry is unsupported. Reference performance does not establish accuracy on other labs.

The deployment includes region descriptors and estimated positions. The original photographs stay on the device. The neural detector needs connectivity until its assets are cached. Reference matching and manual pin editing work offline. Save HTML includes the resulting layout and excludes the imported photographs.
