# wsl — port forwarding mirrored networking memory limits

- Category: WSL2_Hardware_Systemd_NVENC
- Library ID: /microsoft/wsl
- Source: Context7 MCP

### .wslconfig [wsl2] memory (global VM cap) and networkingMode (mirrored) are one global Config

Source: https://github.com/microsoft/wsl/blob/master/src/windows/common/WslCoreConfig.cpp

The memory cap and mirrored networking come from the global [wsl2] section of %userprofile%\.wslconfig, parsed into a single wsl::core::Config (`ConfigKey(ConfigSetting::Memory, ...)` and `ConfigKey({ConfigSetting::NetworkingMode, ...}, ...)`). The `memory=` value is the total memory for the one utility VM that all distros share (default 50% of host RAM, clamped to the 256MB-to-physical-RAM range), i.e. a global cap, and mirrored networking lives in that same VM-global config. Because this Config is consumed when the shared VM is created (m_utilityVm = WslCoreVm::Create(...) in LxssUserSessionImpl::_CreateVm, which distro instances then reuse), changing these settings takes effect only after `wsl --shutdown` tears down the whole VM/all distros — `wsl --terminate <distro>` alone reuses the running VM with its existing settings.

```cpp
        ConfigKey(ConfigSetting::Memory, MemoryString(MemorySizeBytes)),
        // ...
        ConfigKey({ConfigSetting::NetworkingMode, ConfigSetting::Experimental::NetworkingMode}, wsl::core::NetworkingModes, NetworkingMode, &NetworkingModePresence),
        // ...
    // Determine how much memory to add to the VM. If the user did not specify a value,
    // use 50% of host memory. Otherwise, ensure the value falls within 256MB and the total system memory.
    MEMORYSTATUSEX memInfo{sizeof(MEMORYSTATUSEX)};
    THROW_IF_WIN32_BOOL_FALSE(GlobalMemoryStatusEx(&memInfo));

    MaximumMemorySizeBytes = memInfo.ullTotalPhys;
    if (MemorySizeBytes == 0)
    {
        MemorySizeBytes = (MaximumMemorySizeBytes / 2);
    }
    else
    {
        MemorySizeBytes = std::max<UINT64>(MemorySizeBytes, (256 * _1MB));
        MemorySizeBytes = std::min<UINT64>(MemorySizeBytes, MaximumMemorySizeBytes);
    }
```

--------------------------------

### NAT localhost relay: host listener binds only to loopback

Source: https://github.com/microsoft/wsl/blob/master/src/windows/wslrelay/localhost.cpp

Host side of the WSL localhost port relay (the 'port proxy' used in NAT/mirrored-off modes). When a Linux app binds a listening socket, WSL creates a matching TCP listener on the Windows host that binds to 127.0.0.1/::1 (INADDR_LOOPBACK / IN6ADDR_LOOPBACK_INIT) and relays connections to the guest via hvsocket. Because the proxy listens on loopback only, the web app is reachable from the Windows host as localhost, but not directly from other machines on the home LAN - LAN access in NAT mode needs additional forwarding (e.g. netsh portproxy) on the host.

```cpp
static wil::unique_socket BindRelayListener(ADDRESS_FAMILY const Family, USHORT const Port)
{

    // Perform a mapping from Linux address family to Windows.
    const int AddressFamily = WindowsAddressFamily(Family);

    // Create a listening tcp socket on the specified port.

    wil::unique_socket ListenSocket(WSASocket(AddressFamily, SOCK_STREAM, IPPROTO_TCP, nullptr, 0, WSA_FLAG_OVERLAPPED));

    THROW_LAST_ERROR_IF(!ListenSocket);

    // Set the SO_REUSEADDR socket option.

    constexpr BOOLEAN On = true;
    THROW_LAST_ERROR_IF(setsockopt(ListenSocket.get(), SOL_SOCKET, SO_REUSEADDR, reinterpret_cast<const char*>(&On), sizeof(On)) == SOCKET_ERROR);

    sockaddr* Address;
    sockaddr_in InetAddress{};
    sockaddr_in6 Inet6Address{};
    DWORD AddressSize;
    if (AddressFamily == AF_INET)
    {
        InetAddress.sin_family = AF_INET;
        InetAddress.sin_port = htons(Port);
        InetAddress.sin_addr.s_addr = htonl(INADDR_LOOPBACK);
        Address = reinterpret_cast<sockaddr*>(&InetAddress);
        AddressSize = sizeof(InetAddress);
    }
    else
    {
        Inet6Address.sin6_family = AF_INET6;
        Inet6Address.sin6_port = htons(Port);
        Inet6Address.sin6_addr = IN6ADDR_LOOPBACK_INIT;
        Address = reinterpret_cast<sockaddr*>(&Inet6Address);
        AddressSize = sizeof(Inet6Address);
    }

    // Start listening on the specified port.
    // TODO: Catch relevant bind errors WSAEACCES, WSAEADDRINUSE and throw as a new hr that will
    // end up being emitted by seccomp as EADDRINUSE.
    THROW_LAST_ERROR_IF(bind(ListenSocket.get(), Address, AddressSize) == SOCKET_ERROR);

    THROW_LAST_ERROR_IF(listen(ListenSocket.get(), -1) == SOCKET_ERROR);

    WSL_LOG("PortRelayBind", TraceLoggingValue(Family, "family"), TraceLoggingValue(Port, "port"), TraceLoggingLevel(WINEVENT_LEVEL_VERBOSE));

    return ListenSocket;
}
```

--------------------------------

### WslcSetSessionSettingsMemory function signature

Source: https://github.com/microsoft/wsl/blob/master/doc/docs/api-reference/c/session-apis/wslcsetsessionsettingsmemory.md

Declares the WslcSetSessionSettingsMemory function, which sets the memory limit for a WSL session. It takes a pointer to WslcSessionSettings and a uint32_t memory size in MB, and returns an HRESULT.

```c
STDAPI WslcSetSessionSettingsMemory(_In_ WslcSessionSettings* sessionSettings, _In_ uint32_t memoryMB);
```

--------------------------------

### NAT localhost relay: only loopback/any-bound listeners get a port proxy

Source: https://github.com/microsoft/wsl/blob/master/src/windows/wslrelay/localhost.cpp

The relay worker that receives the guest's bind notifications only starts a Windows-side relay for addresses that are INADDR_ANY or loopback (IPv4) and ::/loopback (IPv6); binds to any other interface are explicitly ignored ("Ignore non-localhost addresses"). This is the listener-binding rule for the NAT port proxy: the Linux web server must bind to 127.0.0.1 or 0.0.0.0 for its port to be forwarded to Windows localhost, matching how the localhost relay in mirrored mode works, and unlike mirrored mode it never listens on the host's LAN-facing interfaces.

```cpp
            // Ignore non-localhost addresses.
            if (WindowsAddressFamily(RelayOperation->Family) == AF_INET)
            {
                if (RelayOperation->Address[0] != INADDR_ANY && RelayOperation->Address[0] != htonl(INADDR_LOOPBACK))
                {
                    continue;
                }
            }
            else
            {
                WI_ASSERT(WindowsAddressFamily(RelayOperation->Family) == AF_INET6);
                bool IgnorePort = false;
                for (int Part = 0; Part < 3; ++Part)
                {
                    if (RelayOperation->Address[Part] != 0)
                    {
                        IgnorePort = true;
                        break;
                    }
                }
                // Create relays for unspecified (any) or loopback Ipv6 addresses.
                if (IgnorePort || ntohl(RelayOperation->Address[3]) > 1)
                {
                    continue;
                }
            }
```

--------------------------------

### WslcContainerPortMapping struct definition

Source: https://github.com/microsoft/wsl/blob/master/doc/docs/api-reference/c/structures/wslccontainerportmapping.md

Defines a port mapping between a Windows host port and a container port, with an optional custom binding address. The windowsAddress field is optional and accepts IPv4 or IPv6 addresses.

```c
typedef struct WslcContainerPortMapping
{
    _In_ uint16_t windowsPort;      // Port on Windows host
    _In_ uint16_t containerPort;    // Port inside container
    _In_ WslcPortProtocol protocol; // TCP or UDP

    // if you want to override the default binding address
    _In_opt_ struct sockaddr_storage* windowsAddress; // accepts ipv4/6
} WslcContainerPortMapping;
```
