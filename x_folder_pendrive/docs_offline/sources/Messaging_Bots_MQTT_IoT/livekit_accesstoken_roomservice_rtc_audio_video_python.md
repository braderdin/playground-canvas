# livekit — AccessToken RoomService rtc audio video python

- Category: Messaging_Bots_MQTT_IoT
- Library ID: /livekit/livekit
- Source: Context7 MCP

### pkg/service — authentication and grants > `APIKeyAuthMiddleware` — JWT bearer authentication

Source: https://github.com/livekit/livekit

Description: Negroni middleware that authenticates every API and signaling request against an
`auth.KeyProvider`. It reads the `Authorization: Bearer <token>` header, or falls back to the
`?access_token=` query parameter (kept intact for proxied requests). The token is parsed
(`auth.ParseAPIToken`), its API key looked up, and the JWT verified (`v.Verify(secret)`). When the
request carries a participant identity and a video room grant, the token revocation store is
consulted and a revoked token is rejected (`invalid token: revoked`). On success the claims/API
key/expiry are stored in the request context under `grantsKey{}`; `GetGrants`/`GetAPIKey`/
`GetTokenExpiresAt` read them back. The `/rtc/validate` and `/rtc/v1/validate` paths also get
`Access-Control-Allow-Origin: *`. Requests without a token simply continue without grants, so
unauthenticated non-API routes (metrics, health) still work.

--------------------------------

### Creating participant tokens and room-scoped server grants with the auth SDK

Source: https://github.com/livekit/livekit/blob/master/test/integration_helpers.go

Uses the LiveKit auth SDK (auth.AccessToken) to mint JWTs. joinToken creates a participant token whose VideoGrant is scoped to a single room (RoomJoin: true, Room: room), while adminRoomToken creates a room-scoped server grant (RoomAdmin: true, Room: name) used for room-scoped server API operations.

```go
func joinToken(room, name string, customFn func(token *auth.AccessToken, grants *auth.VideoGrant)) string {
	at := auth.NewAccessToken(testApiKey, testApiSecret).
		SetIdentity(name).
		SetName(name).
		SetMetadata("metadata" + name)
	grant := &auth.VideoGrant{RoomJoin: true, Room: room}
	if customFn != nil {
		customFn(at, grant)
	}
	at.AddGrant(grant)
	t, err := at.ToJWT()
	if err != nil {
		panic(err)
	}
	return t
}

// ...

func adminRoomToken(name string) string {
	at := auth.NewAccessToken(testApiKey, testApiSecret).
		AddGrant(&auth.VideoGrant{RoomAdmin: true, Room: name})
	t, err := at.ToJWT()
	if err != nil {
		panic(err)
	}
	return t
}
```

--------------------------------

### Verifying an access token with a local API key, checking expiry and grants

Source: https://github.com/livekit/livekit/blob/master/pkg/service/auth.go

The server's authentication middleware parses the JWT access token from the Authorization header (or access_token query param), looks up the secret for the token's API key from the locally configured key/secret pairs, verifies the token signature, captures its expiry time, checks whether the token was revoked for the room participant, and stores the token grants (which include the room-join video grant), API key, and expiry in the request context.

```go
	if authToken != "" {
		v, err := auth.ParseAPIToken(authToken)
		if err != nil {
			HandleError(w, r, http.StatusUnauthorized, ErrInvalidAuthorizationToken)
			return
		}

		secret := m.provider.GetSecret(v.APIKey())
		if secret == "" {
			HandleError(w, r, http.StatusUnauthorized, ErrInvalidAPIKey, "apiKey", v.APIKey())
			return
		}

		claims, grants, err := v.Verify(secret)
		if err != nil {
			HandleError(w, r, http.StatusUnauthorized, fmt.Errorf("%w: %s", ErrInvalidAuthorizationToken, err.Error()))
			return
		}

		var expiresAt time.Time
		if claims != nil && claims.ExpiresAt != nil {
			expiresAt = claims.ExpiresAt.Time
		}

		ctx := r.Context()
		if m.tokenRevocationStore != nil && len(grants.Identity) > 0 && grants.Video != nil && len(grants.Video.Room) > 0 {
			revoked, revokedAt, err := m.tokenRevocationStore.IsRoomParticipantRevoked(ctx, livekit.ParticipantIdentity(grants.Identity), livekit.RoomName(grants.Video.Room))
			if err != nil {
				// the store error may carry internal addresses, only log it
				handleError(w, r, http.StatusServiceUnavailable, fmt.Errorf("could not check token revocation: %w", err))
				_, _ = w.Write([]byte("could not check token revocation"))
				return
			}
			if revoked && isTokenRevoked(claims, *revokedAt) {
				HandleError(w, r, http.StatusUnauthorized, errors.New("invalid token: revoked"))
				return
			}
		}

		// set grants in context
		r = r.WithContext(context.WithValue(ctx, grantsKey{}, &grantsValue{
			claims:    grants,
			apiKey:    v.APIKey(),
			expiresAt: expiresAt,
		}))
	}

	next.ServeHTTP(w, r)
}
```

--------------------------------

### createToken — livekit-server create-join-token (hidden, deprecated)

Source: https://github.com/livekit/livekit

## `createToken` — `livekit-server create-join-token` (hidden, deprecated)

- Source: `cmd/server/commands.go`

Requires `--room`, `--identity` (and optional `--recorder`). Uses the first API key from config or the
key file to mint a 30-day `auth.AccessToken` with a `VideoGrant{RoomJoin: true, Room: room}` (plus
`Hidden`, `Recorder`, no publish permissions when `--recorder`), and prints the JWT. Superseded by the
`livekit-cli` `token create` command.

--------------------------------

### GET /rtc/validate

Source: https://github.com/livekit/livekit/blob/master/cmd/test-server/README.md

HTTP endpoint used by clients to validate the access token and check server availability when the WebSocket connection fails to open. Returns 200 on success or an error status based on the selected mock mode.

```APIDOC
## GET /rtc/validate

### Description
HTTP endpoint used by clients to validate the access token and check server availability when the WebSocket connection fails to open. Returns 200 on success or an error status based on the selected mock mode.

### Method
GET

### Endpoint
/rtc/validate

### Parameters
#### Query Parameters
- **access_token** (string) - Required - The access token used for authentication. Alternatively, a Bearer Authorization header can be used.

### Response
#### Success Response (200)
- Returns 200 when the token is valid and the mode is `happy`.

#### Error Responses
- **401** - Missing, malformed, expired, or wrongly-signed token.
- **500** - When mode is `validate_500`.
- **404** - When mode is `validate_service_not_found` (body without room marker) or `room_not_found` (body `requested room does not exist`).

### Response Example
No response body is specified for success. Error responses may include a body as described.
```
