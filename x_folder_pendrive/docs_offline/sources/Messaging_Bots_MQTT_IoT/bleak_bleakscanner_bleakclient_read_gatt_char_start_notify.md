# bleak — BleakScanner BleakClient read_gatt_char start_notify

- Category: Messaging_Bots_MQTT_IoT
- Library ID: /hbldh/bleak
- Source: Context7 MCP

### start_notify

Source: https://github.com/hbldh/bleak/blob/develop/docs/api/client.rst

Activates notifications/indications on a characteristic. The callback function is invoked with the characteristic and the received data as a bytearray.

```APIDOC
## start_notify

### Description
Activates notifications/indications on a characteristic. Callbacks must accept two inputs: the first will be the characteristic and the second will be a bytearray containing the data received.

### Method
async

### Signature
`async BleakClient.start_notify(char_specifier: BleakGATTCharacteristic | int | str | UUID, callback: Callable[[BleakGATTCharacteristic, bytearray], None | Awaitable[None]], bluez: BlueZNotifyArgs = {}, cb: CBStartNotifyArgs = {}, **kwargs: Any) -> None`

### Parameters
- **char_specifier** (BleakGATTCharacteristic | int | str | UUID) - Required - The characteristic to activate notifications/indications on, specified by either integer handle, UUID, or directly by the BleakGATTCharacteristic object.
- **callback** (Callable) - Required - The function to be called on notification. Can be regular function or async function.
- **bluez** (BlueZNotifyArgs) - Optional - BlueZ backend-specific arguments.
- **cb** (CBStartNotifyArgs) - Optional - CoreBluetooth backend-specific arguments.

### Raises
- **BleakCharacteristicNotFoundError** - if a characteristic with the handle or UUID specified by char_specifier could not be found.
- **backend-specific exceptions** - if the start notification operation failed.

### Request Example
```python
def callback(sender: BleakGATTCharacteristic, data: bytearray):
    print(f"{sender}: {data}")

client.start_notify(char_uuid, callback)
```
```

--------------------------------

### BleakClient.read_gatt_char

Source: https://github.com/hbldh/bleak/blob/develop/docs/api/client.rst

Perform read operation on the specified GATT characteristic. The characteristic can be specified by integer handle, UUID, or directly by the BleakGATTCharacteristic object.

```APIDOC
## BleakClient.read_gatt_char

### Description
Perform read operation on the specified GATT characteristic.

### Method
async

### Signature
`async BleakClient.read_gatt_char(char_specifier: BleakGATTCharacteristic | int | str | UUID, use_cached: bool = False, **kwargs: Any) -> bytearray`

### Parameters
- **char_specifier** (BleakGATTCharacteristic | int | str | UUID) - Required - The characteristic to read from, specified by either integer handle, UUID or directly by the BleakGATTCharacteristic object representing it.
- **use_cached** (bool) - Optional - If `True`, the cached value will be returned instead of performing a new read operation. May be ignored by some backends.
- **kwargs** (Any) - Optional - Additional keyword arguments.

### Returns
- **bytearray** - The read data.

### Raises
- **BleakCharacteristicNotFoundError** – if a characteristic with the handle or UUID specified by `char_specifier` could not be found.
- **BleakGATTProtocolError** – if the peripheral replied with ATT_ERROR_RSP.
- **backend-specific exceptions** – in rare cases

### Notes
- Changed in version 3.0: Now raises `BleakGATTProtocolError` when possible instead of backend-specific exceptions.
```

--------------------------------

### GATT Client Operations > GATT characteristics

Source: https://github.com/hbldh/bleak/blob/develop/docs/api/client.rst

Most I/O with a device is done via the characteristics.

#### *async* BleakClient.read_gatt_char(char_specifier: [BleakGATTCharacteristic](index.md#bleak.backends.characteristic.BleakGATTCharacteristic) | int | str | UUID, , use_cached: bool = False, \*\*kwargs: Any) → bytearray

Perform read operation on the specified GATT characteristic.

* **Parameters:**
  * **char_specifier** – The characteristic to read from, specified by either integer
    handle, UUID or directly by the BleakGATTCharacteristic object
    representing it.
  * **use_cached** – If `True`, the cached value will be returned instead of
    performing a new read operation. May be ignored by some backends.
* **Returns:**
  The read data.
* **Raises:**
  * [**BleakCharacteristicNotFoundError**](index.md#bleak.exc.BleakCharacteristicNotFoundError) – if a characteristic with the
        handle or UUID specified by `char_specifier` could not be found.
  * [**BleakGATTProtocolError**](index.md#bleak.exc.BleakGATTProtocolError) – if the peripheral replied with ATT_ERROR_RSP.
  * **backend-specific exceptions** – in rare cases

#### Versionchanged
Changed in version 3.0: Now raises `BleakGATTProtocolError` when possible instead of
backend-specific exceptions.

--------------------------------

### BleakScanner.__init__

Source: https://github.com/hbldh/bleak/blob/develop/docs/api/scanner.rst

Initializes a new BleakScanner instance with optional detection callback, service UUID filters, scanning mode, and backend-specific arguments.

```APIDOC
## BleakScanner.__init__

### Description
Initializes a BleakScanner instance to listen for BLE advertisements. The scanner can be configured with a detection callback, service UUID filters, scanning mode, and backend-specific arguments.

### Method
Constructor

### Signature
`BleakScanner(detection_callback: Callable[[BLEDevice, AdvertisementData], Coroutine[Any, Any, None] | None] | None = None, service_uuids: list[str] | None = None, scanning_mode: Literal['active', 'passive'] = 'active', bluez: BlueZScannerArgs = {}, cb: CBScannerArgs = {}, backend: type[BaseBleakScanner] | None = None, **kwargs: Any)`

### Parameters
- **detection_callback** (Callable) - Optional - Function called each time a device is discovered or advertising data has changed.
- **service_uuids** (list[str]) - Optional - List of service UUIDs to filter on. Only advertisements containing this advertising data will be received. Required on macOS >= 12.0, < 12.3 (unless you create an app with `py2app`).
- **scanning_mode** (Literal['active', 'passive']) - Optional - Set to `"passive"` to avoid the `"active"` scanning mode. Passive scanning is not supported on macOS; will raise `BleakError` if set to `"passive"` on macOS.
- **bluez** (BlueZScannerArgs) - Optional - Dictionary of arguments specific to the BlueZ backend.
- **cb** (CBScannerArgs) - Optional - Dictionary of arguments specific to the CoreBluetooth backend.
- **backend** (type[BaseBleakScanner]) - Optional - Used to override the automatically selected backend (i.e. for a custom backend).
- **\*\*kwargs** (Any) - Optional - Additional args for backwards compatibility.

### Notes
- The first received advertisement in `detection_callback` may or may not include scan response data if the remote device supports it. Be sure to take this into account when handling the callback. For example, the scan response often contains the local name of the device so if you are matching a device based on other data but want to display the local name to the user, be sure to wait for `adv_data.local_name is not None`.
- Changed in version 0.15: `detection_callback`, `service_uuids` and `scanning_mode` are no longer keyword-only. Added `bluez` parameter.
- Changed in version 0.18: No longer is alias for backend type and no longer inherits from `BaseBleakScanner`. Added `backend` parameter.
- Changed in version 3.0: Deprecated `adapter` keyword argument. Use `bluez` argument instead with `{"adapter": "<adapter_name>"}`.
```

--------------------------------

### Find device by address, connect with async manager, and start/stop notifications

Source: https://github.com/hbldh/bleak/blob/develop/examples/enable_notifications.py

From the enable_notifications example: scans for the device via BleakScanner.find_device_by_address, uses BleakClient's asynchronous context manager to connect, and activates notifications with start_notify (and stops them after a delay). This covers the first part of the request: finding a device by address and starting notifications inside the async manager.

```python
async def main(args: Args):
    logger.info("starting scan...")

    if args.address:
        device = await BleakScanner.find_device_by_address(
            args.address, cb={"use_bdaddr": args.macos_use_bdaddr}
        )
        if device is None:
            logger.error("could not find device with address '%s'", args.address)
            return
    elif args.name:
        device = await BleakScanner.find_device_by_name(
            args.name, cb={"use_bdaddr": args.macos_use_bdaddr}
        )
        if device is None:
            logger.error("could not find device with name '%s'", args.name)
            return
    else:
        raise ValueError("Either --name or --address must be provided")

    logger.info("connecting to device...")

    async with BleakClient(device, pair=args.pair) as client:
        logger.info("Connected")

        await client.start_notify(args.characteristic, notification_handler)
        await asyncio.sleep(5.0)
        await client.stop_notify(args.characteristic)
```
