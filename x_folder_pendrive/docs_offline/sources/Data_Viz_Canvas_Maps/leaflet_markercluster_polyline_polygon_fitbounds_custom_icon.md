# leaflet — markercluster polyline polygon fitbounds custom icon

- Category: Data_Viz_Canvas_Maps
- Library ID: /leaflet/leaflet
- Source: Context7 MCP

### Drawing a vector polyline overlay

Source: https://github.com/leaflet/leaflet/blob/main/src/layer/vector/Polyline.js

Usage example from the Polyline class docs: build a red polyline from an array of LatLng points, add it to the map (addTo(map)), and zoom the map to it with fitBounds(polyline.getBounds()).

```javascript
 * // create a red polyline from an array of LatLng points
 * const latlngs = [
 * 	[45.51, -122.68],
 * 	[37.77, -122.43],
 * 	[34.04, -118.2]
 * ];
 *
 * const polyline = new Polyline(latlngs, {color: 'red'}).addTo(map);
 *
 * // zoom the map to the polyline
 * map.fitBounds(polyline.getBounds());
```

--------------------------------

### Create a custom icon with new Icon()

Source: https://github.com/leaflet/leaflet/blob/main/docs/examples/custom-icons/index.md

Defines a green leaf icon using the Leaflet Icon class with iconUrl, shadowUrl, and size/anchor options. The white area in the images is transparent.

```js
const greenIcon = new Icon({
	iconUrl: 'leaf-green.png',
	shadowUrl: 'leaf-shadow.png',
	iconSize:     [38, 95], // size of the icon
	shadowSize:   [50, 64], // size of the shadow
	iconAnchor:   [22, 94], // point of the icon which will correspond to marker's location
	shadowAnchor: [4, 62],  // the same for the shadow
	popupAnchor:  [-3, -76] // point from which the popup should open relative to the iconAnchor
});
```

--------------------------------

### Custom DivIcon for numbered HTML markers

Source: https://github.com/leaflet/leaflet/blob/main/src/layer/marker/DivIcon.js

DivIcon renders a marker as a plain <div> instead of an image: set `html` to the marker's number text and `className` to style it. It extends Icon, so `_setIconStyles` applies the same anchor/margin handling (iconAnchor, popupAnchor, tooltipAnchor) as image icons, letting numbered markers align precisely on narrow mobile maps.

```javascript
/** @satisfies {Defaults<IconOptions>} */
const defaultOptions = {
	iconSize: [12, 12], // also can be set through CSS

	/**
	 * Custom HTML code to put inside the div element, empty by default. Alternatively, an instance of `HTMLElement`.
	 * @type {string | HTMLElement | false}
	 */
	html: false,

	/**
	 * Optional relative position of the background, in pixels.
	 * @type {PointExpression | null}
	 */
	bgPos: null,

	className: 'leaflet-div-icon'
};

/** @typedef {typeof defaultOptions} DivIconDefaultsValues */

/**
 * Represents a lightweight icon for markers that uses a simple `<div>` element instead
 * of an image. Inherits from `Icon` but ignores the `iconUrl` and shadow options.
 * @example
 * ```js
 * const myIcon = new DivIcon({className: 'my-div-icon'});
 * // you can set .my-div-icon styles in CSS
 *
 * new Marker([50.505, 30.57], {icon: myIcon}).addTo(map);
 * ```
 *
 * By default, it has a 'leaflet-div-icon' CSS class and is styled as a little white square with a shadow.
 * @template {DivIconOptions} [O=DivIconOptions]
 * @extends {Icon<O & DivIconDefaults>}
 */
export class DivIcon extends Icon {

	/** @type {Defaults<DivIconOptions>} */
	static defaultOptions = defaultOptions;

	/** @param {HTMLElement | null} [oldIcon] */
	createIcon(oldIcon) {
		const div = oldIcon instanceof HTMLDivElement ? oldIcon : document.createElement('div'),
		options = this.options;

		if (options.html instanceof Element) {
			div.replaceChildren(options.html);
		} else {
			div.innerHTML = options.html !== false ? options.html : '';
		}

		const bgPos = options.bgPos && new Point(options.bgPos);
		div.style.backgroundPosition = bgPos ? `${-bgPos.x}px ${-bgPos.y}px` : '';
		this._setIconStyles(div, 'icon');

		return div;
	}

	createShadow() {
		return null;
	}
}
```

--------------------------------

### DivIcon: the divIcon API for lightweight HTML marker icons

Source: https://github.com/leaflet/leaflet/blob/main/src/layer/marker/DivIcon.js

Implementation of `divIcon` as the `DivIcon` class (in this Leaflet 2.x codebase factories were replaced by constructors, so `L.divIcon(...)` is now `new DivIcon(...)`). It creates marker icons from a plain HTML `<div>` — with an optional `html`, `bgPos` and `className` — instead of an image, and shows the exact usage with `Marker`.

```javascript
/**
 * Represents a lightweight icon for markers that uses a simple `<div>` element instead
 * of an image. Inherits from `Icon` but ignores the `iconUrl` and shadow options.
 * @example
 * ```js
 * const myIcon = new DivIcon({className: 'my-div-icon'});
 * // you can set .my-div-icon styles in CSS
 *
 * new Marker([50.505, 30.57], {icon: myIcon}).addTo(map);
 * ```
 *
 * By default, it has a 'leaflet-div-icon' CSS class and is styled as a little white square with a shadow.
 * @template {DivIconOptions} [O=DivIconOptions]
 * @extends {Icon<O & DivIconDefaults>}
 */
export class DivIcon extends Icon {

	/** @type {Defaults<DivIconOptions>} */
	static defaultOptions = defaultOptions;

	/** @param {HTMLElement | null} [oldIcon] */
	createIcon(oldIcon) {
		const div = oldIcon instanceof HTMLDivElement ? oldIcon : document.createElement('div'),
		options = this.options;

		if (options.html instanceof Element) {
			div.replaceChildren(options.html);
		} else {
			div.innerHTML = options.html !== false ? options.html : '';
		}

		const bgPos = options.bgPos && new Point(options.bgPos);
		div.style.backgroundPosition = bgPos ? `${-bgPos.x}px ${-bgPos.y}px` : '';
		this._setIconStyles(div, 'icon');

		return div;
	}

	createShadow() {
		return null;
	}
}
```

--------------------------------

### Define a custom icon class extending Icon

Source: https://github.com/leaflet/leaflet/blob/main/docs/examples/custom-icons/index.md

Defines a LeafIcon class that extends Icon with shared default options (shadowUrl, sizes, anchors). This allows creating multiple icons with common settings.

```js
class LeafIcon extends Icon {
	static defaultOptions = {
		shadowUrl: 'leaf-shadow.png',
		iconSize:     [38, 95],
		shadowSize:   [50, 64],
		iconAnchor:   [22, 94],
		shadowAnchor: [4, 62],
		popupAnchor:  [-3, -76]
	};
}
```
