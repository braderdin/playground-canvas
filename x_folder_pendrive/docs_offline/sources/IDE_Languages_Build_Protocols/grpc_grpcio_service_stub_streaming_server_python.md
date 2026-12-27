# grpc — grpcio service stub streaming server python

- Category: IDE_Languages_Build_Protocols
- Library ID: /grpc/grpc
- Source: Context7 MCP

### Client-streaming RPC with a request iterator

Source: https://github.com/grpc/grpc/blob/master/examples/python/route_guide/route_guide_client.py

A generator function yields request messages (a request iterator); passing it to a client-streaming stub method (stub.RecordRoute) streams the requests to the server and returns a single response summary.

```python
def generate_route(feature_list):
    for _ in range(0, 10):
        random_feature = random.choice(feature_list)
        print("Visiting point %s" % format_point(random_feature.location))
        yield random_feature.location


def guide_record_route(stub):
    feature_list = route_guide_resources.read_route_guide_database()

    route_iterator = generate_route(feature_list)
    route_summary = stub.RecordRoute(route_iterator)
    print("Finished trip with %s points " % route_summary.point_count)
    print("Passed %s features " % route_summary.feature_count)
    print("Travelled %s meters " % route_summary.distance)
    print("It took %s seconds " % route_summary.elapsed_time)
```

--------------------------------

### Local insecure channel setup for the streaming calls

Source: https://github.com/grpc/grpc/blob/master/examples/python/route_guide/route_guide_client.py

Opens a grpc.insecure_channel to localhost:50051, creates the stub, and invokes the streaming RPCs against a local server.

```python
def run():
    # NOTE(gRPC Python Team): .close() is possible on a channel and should be
    # used in circumstances in which the with statement does not fit the needs
    # of the code.
    with grpc.insecure_channel("localhost:50051") as channel:
        stub = route_guide_pb2_grpc.RouteGuideStub(channel)
        print("-------------- GetFeature --------------")
        guide_get_feature(stub)
        print("-------------- ListFeatures --------------")
        guide_list_features(stub)
        print("-------------- RecordRoute --------------")
        guide_record_route(stub)
        print("-------------- RouteChat --------------")
        guide_route_chat(stub)
```

--------------------------------

### Cancelling a Streaming RPC from the Client

Source: https://github.com/grpc/grpc/blob/master/examples/python/cancellation/README.md

The streaming stub method is a grpc.Future and a generator. Cancelling the generator and exiting prevents an RpcError from the for loop.

```python
stub = hash_name_pb2_grpc.HashFinderStub(channel)
result_generator = stub.FindRange(hash_name_pb2.HashNameRequest(desired_name=name))
def cancel_request(unused_signum, unused_frame):
    result_generator.cancel()
    sys.exit(0)
signal.signal(signal.SIGINT, cancel_request)
for result in result_generator:
    print(result)
```

--------------------------------

### gRPC Python Non-Blocking Streaming RPC Client Example

Source: https://github.com/grpc/grpc/blob/master/examples/python/async_streaming/README.md

The goal of this example is to demonstrate how to handle streaming responses
without blocking the current thread. Effectively, this can be achieved by
converting the gRPC Python streaming API into callback-based.

In this example, the RPC service `Phone` simulates the life cycle of virtual
phone calls. It requires one thread to handle the phone-call session state
changes, and another thread to process the audio stream. In this case, the
normal blocking style API could not fulfill the need easily. Hence, we should
asynchronously execute the streaming RPC.

--------------------------------

### Data transmission demo for using gRPC in Python > stream-stream

Source: https://github.com/grpc/grpc/blob/master/examples/python/data_transmission/README.en.md

In a single call, both client and server can send and receive data 
to each other multiple times.

`client.py: bidirectional_streaming_method`

`server.py: BidirectionalStreamingMethod`
