# k6 — http.get check sleep stages thresholds load test

- Category: IDE_Testing_Packaging_Infra
- Library ID: /grafana/k6-docs
- Source: Context7 MCP

### Combine checks and thresholds to fail a load test

Source: https://github.com/grafana/k6-docs/blob/main/docs/sources/k6/v2.4.x/using-k6/thresholds.md

Use a threshold on the checks metric to fail the test run when the rate of successful checks is below 90%. The check 'status is 500' is expected to succeed for the example endpoint.

```javascript
import http from 'k6/http';
import { check, sleep } from 'k6';

export const options = {
  vus: 50,
  duration: '10s',
  thresholds: {
    // the rate of successful checks should be higher than 90%
    checks: ['rate>0.9'],
  },
};

export default function () {
  const res = http.get('https://quickpizza.grafana.com/api/status/500');

  check(res, {
    'status is 500': (r) => r.status == 500,
  });

  sleep(1);
}
```

--------------------------------

### Use tags on checks to define a threshold for a specific check

Source: https://github.com/grafana/k6-docs/blob/main/docs/sources/k6/v2.4.x/using-k6/thresholds.md

Define a threshold on a tagged check metric 'checks{myTag:hola}' to require a success rate above 90% for that group. The example tags the second check with 'myTag:hola' and leaves the first check untagged.

```javascript
import http from 'k6/http';
import { check, sleep } from 'k6';

export const options = {
  vus: 50,
  duration: '10s',
  thresholds: {
    'checks{myTag:hola}': ['rate>0.9'],
  },
};

export default function () {
  let res;

  res = http.get('https://quickpizza.grafana.com/api/status/500');
  check(res, {
    'status is 500': (r) => r.status == 500,
  });

  res = http.get('https://quickpizza.grafana.com/api/status/200');
  check(
    res,
    {
      'status is 200': (r) => r.status == 200,
    },
    { myTag: 'hola' }
  );

  sleep(1);
}
```

--------------------------------

### Threshold: rate<0.01 for http_req_failed

Source: https://github.com/grafana/k6-docs/blob/main/docs/sources/k6/v2.4.x/using-k6/thresholds.md

Sets a threshold that the error rate must be lower than 1% during the whole test execution. Uses the built-in metric http_req_failed.

```javascript
import http from 'k6/http';
import { sleep } from 'k6';

export const options = {
  thresholds: {
    // During the whole test execution, the error rate must be lower than 1%.
    http_req_failed: ['rate<0.01'],
  },
};

export default function () {
  http.get('https://quickpizza.grafana.com');
  sleep(1);
}
```

--------------------------------

### Multiple thresholds on http_req_duration

Source: https://github.com/grafana/k6-docs/blob/main/docs/sources/k6/v2.4.x/using-k6/thresholds.md

Applies multiple thresholds for one metric, with different duration requirements for different request percentiles: p(90) < 400, p(95) < 800, p(99.9) < 2000.

```javascript
import http from 'k6/http';
import { sleep } from 'k6';

export const options = {
  thresholds: {
    // 90% of requests must finish within 400ms, 95% within 800, and 99.9% within 2s.
    http_req_duration: ['p(90) < 400', 'p(95) < 800', 'p(99.9) < 2000'],
  },
};

export default function () {
  const res1 = http.get('https://quickpizza.grafana.com');
  sleep(1);
}
```

--------------------------------

### Add abortOnFail to http_req_failed threshold

Source: https://github.com/grafana/k6-docs/blob/main/docs/sources/k6/v2.4.x/examples/get-started-with-k6/test-for-performance.md

Configures the http_req_failed threshold with abortOnFail: true so the test aborts when the error rate exceeds 1%. Also sets a latency threshold for p(99) below 1000ms.

```javascript
export const options = {
  // define thresholds
  thresholds: {
    http_req_failed: [{ threshold: 'rate<0.01', abortOnFail: true }], // http errors should be less than 1%, otherwise abort the test
    http_req_duration: ['p(99)<1000'], // 99% of requests should be below 1s
  },
  // ...
};
```
