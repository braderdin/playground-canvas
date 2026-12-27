# leaflet — L.map tileLayer marker popup geojson bounds

- Category: Modern_Web_JS_Runners
- Library ID: /websites/leafletjs_reference
- Source: Context7 MCP

### Create TileLayer with OpenStreetMap tiles

Source: https://leafletjs.com/reference-preview.html

Instantiates a TileLayer with a URL template and options, including attribution. The {foo} placeholder is replaced by the 'foo' option value.

```javascript
new TileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png?{foo}', {foo: 'bar', attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors'}).addTo(map);
```

--------------------------------

### Popup methods inherited from Layer

Source: https://leafletjs.com/reference.html

| Method | Description |
| --- | --- |
| Permalink `**bindPopup**(_content_: OverlayContent|Popup, _options?_: Popup options): this` | Binds a popup to the layer with the passed `content` and sets up the necessary event listeners. A `String` argument is rendered as HTML; if it may contain untrusted input, sanitize it or pass an `HTMLElement` with safe `textContent` instead. If a `Function` is passed it will receive the layer as the first argument and should return a `String`, `HTMLElement` or `DocumentFragment`. |
| Permalink `**unbindPopup**(): this` | Removes the popup previously bound with `bindPopup`. |
| Permalink `**openPopup**(_latlng?_: LatLng): this` | Opens the bound popup at the specified `latlng` or at the default popup anchor if no `latlng` is passed. |
| Permalink `**closePopup**(): this` | Closes the popup bound to this layer if it is open. |
| Permalink `**togglePopup**(): this` | Opens or closes the popup bound to this layer depending on its current state. |
| Permalink `**isPopupOpen**(): Boolean` | Returns `true` if the popup bound to this layer is currently open. |
| Permalink `**setPopupContent**(_content_: OverlayContent): this` | Sets the content of the popup bound to this layer. String content is rendered as HTML; sanitize untrusted input or pass an `HTMLElement` with safe `textContent` instead. |
| Permalink `**getPopup**(): Popup` | Returns the popup bound to this layer. |

--------------------------------

### GeoJSON Usage Example

Source: https://leafletjs.com/reference-preview.html

Creates a GeoJSON layer with a style function and a popup bound to each feature's description, then adds it to the map.

```javascript
new GeoJSON(data, {
	style: function (feature) {
		return {color: feature.properties.color};
	}
}).bindPopup(function (layer) {
	return layer.feature.properties.description;
}).addTo(map);
```

--------------------------------

### Bind popup to marker click and open

Source: https://leafletjs.com/reference-preview.html

Binds popup content to a marker and opens it on click. Recommended for usability to ensure only one popup is open at a time.

```javascript
marker.bindPopup(popupContent).openPopup();
```

--------------------------------

### GeoJSON > Options

Source: https://leafletjs.com/reference.html

| Option | Type | Default | Description |
| --- | --- | --- | --- |
| Permalink `**pointToLayer**` | `Function` | | A function defining how GeoJSON points spawn Leaflet layers. It is internally called when data is added, passing the GeoJSON point feature and its `LatLng`. The default is to spawn a default `Marker`:<br>`function(geoJsonPoint, latlng) {`<br>`	return new Marker(latlng);`<br>`}` |
| Permalink `**style**` | `Path options|StyleFunction` | | `Path` options, or a function returning them for a feature, for styling GeoJSON lines and polygons. Called internally when data is added. The default value is to not override any defaults:<br>`function (geoJsonFeature) {`<br>`	return {}`<br>`}` |
| Permalink `**onEachFeature**` | `Function` | | A function that will be called once for each created `Feature`, after it has been created and styled. Useful for attaching events and popups to features. It will receive the `feature` as the first argument and its corresponding spawned `layer` from `asFeature` as the second. The default is to do nothing with the newly created layers:<br>`function (feature, layer) {}` |
| Permalink `**filter**` | `Function` | | A function that will be used to decide whether to include a feature or not. The default is to include all features:<br>`function (geoJsonFeature) {`<br>`	return true;`<br>`}`<br>Note: dynamically changing the `filter` option will have effect only on newly added data. It will _not_ re-evaluate already included features. |
| Permalink `**coordsToLatLng**` | `Function` | | A function that will be used for converting GeoJSON coordinates to `LatLng`s. The default is the `coordsToLatLng` static method. |
| Permalink `**markersInheritOptions**` | `Boolean` | `false` | Whether default Markers for "Point" type Features inherit from group options. |
