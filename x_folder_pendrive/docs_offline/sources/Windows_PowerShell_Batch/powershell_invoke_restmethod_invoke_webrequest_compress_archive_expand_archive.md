# powershell — invoke-restmethod invoke-webrequest compress-archive expand-archive

- Category: Windows_PowerShell_Batch
- Library ID: /microsoftdocs/powershell-docs
- Source: Context7 MCP

### Compress-Archive

Source: https://github.com/microsoftdocs/powershell-docs/blob/main/reference/7.7/Microsoft.PowerShell.Archive/Compress-Archive.md

Creates a compressed archive, or zipped file, from specified files and directories. Supports specifying file paths, literal paths, compression levels, and updating or overwriting existing archives.

```APIDOC
## Compress-Archive

### Description
Creates a compressed archive, or zipped file, from specified files and directories.

### Syntax
```powershell
Compress-Archive [-Path] <String[]> [-DestinationPath] <String> [-CompressionLevel <String>] [-PassThru] [-WhatIf] [-Confirm] [<CommonParameters>]
Compress-Archive [-Path] <String[]> [-DestinationPath] <String> [-CompressionLevel <String>] -Update [-PassThru] [-WhatIf] [-Confirm] [<CommonParameters>]
Compress-Archive [-Path] <String[]> [-DestinationPath] <String> [-CompressionLevel <String>] -Force [-PassThru] [-WhatIf] [-Confirm] [<CommonParameters>]
Compress-Archive -LiteralPath <String[]> [-DestinationPath] <String> [-CompressionLevel <String>] -Update [-PassThru] [-WhatIf] [-Confirm] [<CommonParameters>]
Compress-Archive -LiteralPath <String[]> [-DestinationPath] <String> [-CompressionLevel <String>] -Force [-PassThru] [-WhatIf] [-Confirm] [<CommonParameters>]
Compress-Archive -LiteralPath <String[]> [-DestinationPath] <String> [-CompressionLevel <String>] [-PassThru] [-WhatIf] [-Confirm] [<CommonParameters>]
```

### Parameters
- **Path** (`String[]`) - Optional / Positional (0) - Specifies the path or paths to the files that you want to add to the archive file.
- **LiteralPath** (`String[]`) - Required - Specifies the path or paths to the files that you want to add to the archive file. Unlike Path, the value of LiteralPath is used exactly as it is typed.
- **DestinationPath** (`String`) - Required / Positional (1) - Specifies the path to the archive file output.
- **CompressionLevel** (`String`) - Optional - Specifies the amount of compression to apply when creating the archive file.
- **Update** (`SwitchParameter`) - Optional - Updates the specified archive file.
- **Force** (`SwitchParameter`) - Optional - Overwrites an existing archive file.
- **PassThru** (`SwitchParameter`) - Optional - Returns an object representing the item with which the cmdlet is working.
- **WhatIf** (`SwitchParameter`) - Optional - Shows what would happen if the cmdlet runs.
- **Confirm** (`SwitchParameter`) - Optional - Prompts you for confirmation before running the cmdlet.
```

--------------------------------

### Expand-Archive

Source: https://github.com/microsoftdocs/powershell-docs/blob/main/reference/7.7/Microsoft.PowerShell.Archive/Expand-Archive.md

Extracts files from a specified zipped archive file to a destination folder. Supports standard paths and literal paths.

```APIDOC
## Expand-Archive

### Description
Extracts files from a specified zipped archive file to a specified destination folder. Uses the System.IO.Compression.ZipArchive API to process ZIP archives.

### Syntax

#### Parameter Set: Path (Default)
```powershell
Expand-Archive [-Path] <String> [[-DestinationPath] <String>] [-Force] [-PassThru] [-WhatIf] [-Confirm] [<CommonParameters>]
```

#### Parameter Set: LiteralPath
```powershell
Expand-Archive -LiteralPath <String> [[-DestinationPath] <String>] [-Force] [-PassThru] [-WhatIf] [-Confirm] [<CommonParameters>]
```

### Parameters

- **Path** (`<String>`) - Optional (Positional 0) - Specifies the path to the archive file.
- **LiteralPath** (`<String>`) - Required (in LiteralPath set) - Specifies the path to an archive file without wildcard interpretation.
- **DestinationPath** (`<String>`) - Optional (Positional 1) - Specifies the destination folder path where the extracted files should be saved.
- **Force** (`SwitchParameter`) - Optional - Overwrites existing destination items.
- **PassThru** (`SwitchParameter`) - Optional - Returns an object representing the extracted items.
- **WhatIf** (`SwitchParameter`) - Optional - Shows what would happen if the cmdlet runs.
- **Confirm** (`SwitchParameter`) - Optional - Prompts for confirmation before running the cmdlet.

### Examples

#### Example 1: Extract the contents of an archive using LiteralPath
```powershell
Expand-Archive -LiteralPath 'C:\Archives\Draft[v1].zip' -DestinationPath C:\Reference
```

#### Example 2: Extract the contents of an archive in the current folder
```powershell
Expand-Archive -Path Draftv2.zip -DestinationPath C:\Reference
```
```

--------------------------------

### Invoke-RestMethod

Source: https://github.com/microsoftdocs/powershell-docs/blob/main/reference/7.7/Microsoft.PowerShell.Utility/Invoke-RestMethod.md

Sends HTTP and HTTPS requests to RESTful web services. Supports authentication, custom headers, proxy configuration, and various HTTP methods.

```APIDOC
## Invoke-RestMethod

### Description
Sends HTTP and HTTPS requests to RESTful web services that return richly structured data.

### Syntax

#### StandardMethod (Default)
```powershell
Invoke-RestMethod [-FollowRelLink] [-MaximumFollowRelLink <Int32>]
 [-ResponseHeadersVariable <String>] [-StatusCodeVariable <String>] [-UseBasicParsing]
 [-Uri] <Uri> [-HttpVersion <Version>] [-WebSession <WebRequestSession>]
 [-SessionVariable <String>] [-AllowUnencryptedAuthentication]
 [-Authentication <WebAuthenticationType>] [-Credential <PSCredential>]
 [-UseDefaultCredentials] [-CertificateThumbprint <String>]
 [-Certificate <X509Certificate>] [-SkipCertificateCheck] [-SslProtocol <WebSslProtocol>]
 [-Token <SecureString>] [-UserAgent <String>] [-DisableKeepAlive]
 [-ConnectionTimeoutSeconds <Int32>] [-OperationTimeoutSeconds <Int32>]
 [-Headers <IDictionary>] [-SkipHeaderValidation] [-AllowInsecureRedirect]
 [-MaximumRedirection <Int32>] [-MaximumRetryCount <Int32>]
 [-PreserveAuthorizationOnRedirect] [-RetryIntervalSec <Int32>]
 [-Method <WebRequestMethod>] [-PreserveHttpMethodOnRedirect]
 [-UnixSocket <UnixDomainSocketEndPoint>] [-Proxy <Uri>] [-ProxyCredential <PSCredential>]
 [-ProxyUseDefaultCredentials] [-Body <Object>] [-Form <IDictionary>]
 [-ContentType <String>] [-TransferEncoding <String>] [-InFile <String>]
 [-OutFile <String>] [-PassThru] [-Resume] [-SkipHttpErrorCheck] [<CommonParameters>]
```

#### StandardMethodNoProxy
```powershell
Invoke-RestMethod [-FollowRelLink] [-MaximumFollowRelLink <Int32>]
 [-ResponseHeadersVariable <String>] [-StatusCodeVariable <String>] [-UseBasicParsing]
 [-Uri] <Uri> [-HttpVersion <Version>] [-WebSession <WebRequestSession>]
 [-SessionVariable <String>] [-AllowUnencryptedAuthentication]
 [-Authentication <WebAuthenticationType>] [-Credential <PSCredential>]
 [-UseDefaultCredentials] [-CertificateThumbprint <String>]
 [-Certificate <X509Certificate>] [-SkipCertificateCheck] [-SslProtocol <WebSslProtocol>]
 [-Token <SecureString>] [-UserAgent <String>] [-DisableKeepAlive]
 [-ConnectionTimeoutSeconds <Int32>] [-OperationTimeoutSeconds <Int32>]
 [-Headers <IDictionary>] [-SkipHeaderValidation] [-AllowInsecureRedirect]
 [-MaximumRedirection <Int32>] [-MaximumRetryCount <Int32>]
 [-PreserveAuthorizationOnRedirect] [-RetryIntervalSec <Int32>]
 [-Method <WebRequestMethod>] [-PreserveHttpMethodOnRedirect]
 [-UnixSocket <UnixDomainSocketEndPoint>] [-NoProxy] [-Body <Object>]
 [-Form <IDictionary>] [-ContentType <String>] [-TransferEncoding <String>]
 [-InFile <String>] [-OutFile <String>] [-PassThru] [-Resume] [-SkipHttpErrorCheck]
 [<CommonParameters>]
```

#### CustomMethod
```powershell
Invoke-RestMethod [-FollowRelLink] [-MaximumFollowRelLink <Int32>]
 [-ResponseHeadersVariable <String>] [-StatusCodeVariable <String>] [-UseBasicParsing]
 [-Uri] <Uri> [-HttpVersion <Version>] [-WebSession <WebRequestSession>]
 [-SessionVariable <String>] [-AllowUnencryptedAuthentication]
 [-Authentication <WebAuthenticationType>] [-Credential <PSCredential>]
 [-UseDefaultCredentials] [-CertificateThumbprint <String>]
 [-Certificate <X509Certificate>] [-SkipCertificateCheck] [-SslProtocol <WebSslProtocol>]
 [-Token <SecureString>] [-UserAgent <String>] [-DisableKeepAlive]
 [-ConnectionTimeoutSeconds <Int32>] [-OperationTimeoutSeconds <Int32>]
 [-Headers <IDictionary>] [-SkipHeaderValidation] [-AllowInsecureRedirect]
 [-MaximumRedirection <Int32>] [-MaximumRetryCount <Int32>]
 [-PreserveAuthorizationOnRedirect] [-RetryIntervalSec <Int32>]
 -CustomMethod <String> [-PreserveHttpMethodOnRedirect]
 [-UnixSocket <UnixDomainSocketEndPoint>] [-Proxy <Uri>] [-ProxyCredential <PSCredential>]
 [-ProxyUseDefaultCredentials] [-Body <Object>] [-Form <IDictionary>]
 [-ContentType <String>] [-TransferEncoding <String>] [-InFile <String>]
 [-OutFile <String>] [-PassThru] [-Resume] [-SkipHttpErrorCheck] [<CommonParameters>]
```

#### CustomMethodNoProxy
```powershell
Invoke-RestMethod [-FollowRelLink] [-MaximumFollowRelLink <Int32>]
 [-ResponseHeadersVariable <String>] [-StatusCodeVariable <String>] [-UseBasicParsing]
 [-Uri] <Uri> [-HttpVersion <Version>] [-WebSession <WebRequestSession>]
 [-SessionVariable <String>] [-AllowUnencryptedAuthentication]
 [-Authentication <WebAuthenticationType>] [-Credential <PSCredential>]
 [-UseDefaultCredentials] [-CertificateThumbprint <String>]
 [-Certificate <X509Certificate>] [-SkipCertificateCheck] [-SslProtocol <WebSslProtocol>]
 [-Token <SecureString>] [-UserAgent <String>] [-DisableKeepAlive]
 [-ConnectionTimeoutSeconds <Int32>] [-OperationTimeoutSeconds <Int32>]
 [-Headers <IDictionary>] [-SkipHeaderValidation] [-AllowInsecureRedirect]
 [-MaximumRedirection <Int32>] [-MaximumRetryCount <Int32>]
 [-PreserveAuthorizationOnRedirect] [-RetryIntervalSec <Int32>] -CustomMethod <String>
 [-PreserveHttpMethodOnRedirect] [-UnixSocket <UnixDomainSocketEndPoint>] [-NoProxy]
 [-Body <Object>] [-Form <IDictionary>] [-ContentType <String>]
 [-TransferEncoding <String>] [-InFile <String>] [-OutFile <String>] [-PassThru] [-Resume]
 [-SkipHttpErrorCheck] [<CommonParameters>]
```

### Parameters
- **Uri** (Uri) - Required
- **CustomMethod** (String) - Required (in CustomMethod parameter sets)
- **Method** (WebRequestMethod) - Optional
- **Body** (Object) - Optional
- **Form** (IDictionary) - Optional
- **Headers** (IDictionary) - Optional
- **ContentType** (String) - Optional
- **InFile** (String) - Optional
- **OutFile** (String) - Optional
- **Proxy** (Uri) - Optional
- **NoProxy** (SwitchParameter) - Optional
- **ProxyCredential** (PSCredential) - Optional
- **ProxyUseDefaultCredentials** (SwitchParameter) - Optional
- **Credential** (PSCredential) - Optional
- **Authentication** (WebAuthenticationType) - Optional
- **Token** (SecureString) - Optional
- **Certificate** (X509Certificate) - Optional
- **CertificateThumbprint** (String) - Optional
- **SkipCertificateCheck** (SwitchParameter) - Optional
- **SslProtocol** (WebSslProtocol) - Optional
- **WebSession** (WebRequestSession) - Optional
- **SessionVariable** (String) - Optional
- **ResponseHeadersVariable** (String) - Optional
- **StatusCodeVariable** (String) - Optional
- **ConnectionTimeoutSeconds** (Int32) - Optional
- **OperationTimeoutSeconds** (Int32) - Optional
- **MaximumRedirection** (Int32) - Optional
- **MaximumRetryCount** (Int32) - Optional
- **RetryIntervalSec** (Int32) - Optional
- **HttpVersion** (Version) - Optional
- **UnixSocket** (UnixDomainSocketEndPoint) - Optional
- **UserAgent** (String) - Optional
- **PassThru** (SwitchParameter) - Optional
- **Resume** (SwitchParameter) - Optional
- **SkipHttpErrorCheck** (SwitchParameter) - Optional
- **SkipHeaderValidation** (SwitchParameter) - Optional
- **AllowInsecureRedirect** (SwitchParameter) - Optional
- **PreserveAuthorizationOnRedirect** (SwitchParameter) - Optional
- **PreserveHttpMethodOnRedirect** (SwitchParameter) - Optional
- **AllowUnencryptedAuthentication** (SwitchParameter) - Optional
- **UseBasicParsing** (SwitchParameter) - Optional
- **UseDefaultCredentials** (SwitchParameter) - Optional
- **DisableKeepAlive** (SwitchParameter) - Optional
- **FollowRelLink** (SwitchParameter) - Optional
- **MaximumFollowRelLink** (Int32) - Optional
- **TransferEncoding** (String) - Optional
```

--------------------------------

### Invoke-WebRequest

Source: https://github.com/microsoftdocs/powershell-docs/blob/main/reference/7.7/Microsoft.PowerShell.Utility/Invoke-WebRequest.md

Gets content from a web page on the internet. Supports standard and custom HTTP methods, proxy configurations, sessions, and credentials.

```APIDOC
## Invoke-WebRequest

### Description
Gets content from a web page on the internet.

### Syntax

#### StandardMethod (Default)
```powershell
Invoke-WebRequest [-UseBasicParsing] [-Uri] <Uri> [-HttpVersion <Version>]
 [-WebSession <WebRequestSession>] [-SessionVariable <String>]
 [-AllowUnencryptedAuthentication] [-Authentication <WebAuthenticationType>]
 [-Credential <PSCredential>] [-UseDefaultCredentials] [-CertificateThumbprint <String>]
 [-Certificate <X509Certificate>] [-SkipCertificateCheck] [-SslProtocol <WebSslProtocol>]
 [-Token <SecureString>] [-UserAgent <String>] [-DisableKeepAlive]
 [-ConnectionTimeoutSeconds <Int32>] [-OperationTimeoutSeconds <Int32>]
 [-Headers <IDictionary>] [-SkipHeaderValidation] [-AllowInsecureRedirect]
 [-MaximumRedirection <Int32>] [-MaximumRetryCount <Int32>]
 [-PreserveAuthorizationOnRedirect] [-RetryIntervalSec <Int32>]
 [-Method <WebRequestMethod>] [-PreserveHttpMethodOnRedirect]
 [-UnixSocket <UnixDomainSocketEndPoint>] [-Proxy <Uri>] [-ProxyCredential <PSCredential>]
 [-ProxyUseDefaultCredentials] [-Body <Object>] [-Form <IDictionary>]
 [-ContentType <String>] [-TransferEncoding <String>] [-InFile <String>]
 [-OutFile <String>] [-PassThru] [-Resume] [-SkipHttpErrorCheck] [<CommonParameters>]
```

#### StandardMethodNoProxy
```powershell
Invoke-WebRequest [-UseBasicParsing] [-Uri] <Uri> [-HttpVersion <Version>]
 [-WebSession <WebRequestSession>] [-SessionVariable <String>]
 [-AllowUnencryptedAuthentication] [-Authentication <WebAuthenticationType>]
 [-Credential <PSCredential>] [-UseDefaultCredentials] [-CertificateThumbprint <String>]
 [-Certificate <X509Certificate>] [-SkipCertificateCheck] [-SslProtocol <WebSslProtocol>]
 [-Token <SecureString>] [-UserAgent <String>] [-DisableKeepAlive]
 [-ConnectionTimeoutSeconds <Int32>] [-OperationTimeoutSeconds <Int32>]
 [-Headers <IDictionary>] [-SkipHeaderValidation] [-AllowInsecureRedirect]
 [-MaximumRedirection <Int32>] [-MaximumRetryCount <Int32>]
 [-PreserveAuthorizationOnRedirect] [-RetryIntervalSec <Int32>]
 [-Method <WebRequestMethod>] [-PreserveHttpMethodOnRedirect]
 [-UnixSocket <UnixDomainSocketEndPoint>] [-NoProxy] [-Body <Object>]
 [-Form <IDictionary>] [-ContentType <String>] [-TransferEncoding <String>]
 [-InFile <String>] [-OutFile <String>] [-PassThru] [-Resume] [-SkipHttpErrorCheck]
 [<CommonParameters>]
```

#### CustomMethod
```powershell
Invoke-WebRequest [-UseBasicParsing] [-Uri] <Uri> [-HttpVersion <Version>]
 [-WebSession <WebRequestSession>] [-SessionVariable <String>]
 [-AllowUnencryptedAuthentication] [-Authentication <WebAuthenticationType>]
 [-Credential <PSCredential>] [-UseDefaultCredentials] [-CertificateThumbprint <String>]
 [-Certificate <X509Certificate>] [-SkipCertificateCheck] [-SslProtocol <WebSslProtocol>]
 [-Token <SecureString>] [-UserAgent <String>] [-DisableKeepAlive]
 [-ConnectionTimeoutSeconds <Int32>] [-OperationTimeoutSeconds <Int32>]
 [-Headers <IDictionary>] [-SkipHeaderValidation] [-AllowInsecureRedirect]
 [-MaximumRedirection <Int32>] [-MaximumRetryCount <Int32>]
 [-PreserveAuthorizationOnRedirect] [-RetryIntervalSec <Int32>] -CustomMethod <String>
 [-PreserveHttpMethodOnRedirect] [-UnixSocket <UnixDomainSocketEndPoint>] [-Proxy <Uri>]
 [-ProxyCredential <PSCredential>] [-ProxyUseDefaultCredentials] [-Body <Object>]
 [-Form <IDictionary>] [-ContentType <String>] [-TransferEncoding <String>]
 [-InFile <String>] [-OutFile <String>] [-PassThru] [-Resume] [-SkipHttpErrorCheck]
 [<CommonParameters>]
```

#### CustomMethodNoProxy
```powershell
Invoke-WebRequest [-UseBasicParsing] [-Uri] <Uri> [-HttpVersion <Version>]
 [-WebSession <WebRequestSession>] [-SessionVariable <String>]
 [-AllowUnencryptedAuthentication] [-Authentication <WebAuthenticationType>]
 [-Credential <PSCredential>] [-UseDefaultCredentials] [-CertificateThumbprint <String>]
 [-Certificate <X509Certificate>] [-SkipCertificateCheck] [-SslProtocol <WebSslProtocol>]
 [-Token <SecureString>] [-UserAgent <String>] [-DisableKeepAlive]
 [-ConnectionTimeoutSeconds <Int32>] [-OperationTimeoutSeconds <Int32>]
 [-Headers <IDictionary>] [-SkipHeaderValidation] [-AllowInsecureRedirect]
 [-MaximumRedirection <Int32>] [-MaximumRetryCount <Int32>]
 [-PreserveAuthorizationOnRedirect] [-RetryIntervalSec <Int32>] -CustomMethod <String>
 [-PreserveHttpMethodOnRedirect] [-UnixSocket <UnixDomainSocketEndPoint>] [-NoProxy]
 [-Body <Object>] [-Form <IDictionary>] [-ContentType <String>]
 [-TransferEncoding <String>] [-InFile <String>] [-OutFile <String>] [-PassThru] [-Resume]
 [-SkipHttpErrorCheck] [<CommonParameters>]
```
```

--------------------------------

### Expand-Archive with LiteralPath and DestinationPath

Source: https://github.com/microsoftdocs/powershell-docs/blob/main/reference/7.7/Microsoft.PowerShell.Archive/Expand-Archive.md

Extracts an archive using -LiteralPath (path is taken literally, so filenames with wildcard characters like brackets are safe) into the folder specified by -DestinationPath, without -Force. The same article's -Force parameter documentation states that by default Expand-Archive doesn't overwrite existing files, directly answering the 'without force' behavior.

```powershell
Expand-Archive -LiteralPath 'C:\Archives\Draft[v1].zip' -DestinationPath C:\Reference
```
