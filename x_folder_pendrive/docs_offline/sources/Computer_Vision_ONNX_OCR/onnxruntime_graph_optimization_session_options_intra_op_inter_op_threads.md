# onnxruntime — graph optimization session options intra_op inter_op threads

- Category: Computer_Vision_ONNX_OCR
- Library ID: /microsoft/onnxruntime
- Source: Context7 MCP

### CPU thread counts for a session (intra-op and inter-op)

Source: https://github.com/microsoft/onnxruntime/blob/main/include/onnxruntime/core/session/onnxruntime_cxx_inline.h

Session options on the C++ API control CPU threading for inference: SetIntraOpNumThreads sets the number of threads used within an operator (intra-op parallelism), and SetInterOpNumThreads sets the number of threads used to parallelize across operators in the graph (inter-op parallelism). These wrap the corresponding OrtApi functions and are the primary CPU threading settings for desktop C++ inference sessions.

```cpp
template <typename T>
inline SessionOptionsImpl<T>& SessionOptionsImpl<T>::SetIntraOpNumThreads(int intra_op_num_threads) {
  ThrowOnError(GetApi().SetIntraOpNumThreads(this->p_, intra_op_num_threads));
  return *this;
}

template <typename T>
inline SessionOptionsImpl<T>& SessionOptionsImpl<T>::SetInterOpNumThreads(int inter_op_num_threads) {
  ThrowOnError(GetApi().SetInterOpNumThreads(this->p_, inter_op_num_threads));
  return *this;
}
```

--------------------------------

### Session thread settings (IntraOpNumThreads / InterOpNumThreads)

Source: https://github.com/microsoft/onnxruntime/blob/main/csharp/src/Microsoft.ML.OnnxRuntime/SessionOptions.shared.cs

SessionOptions exposes IntraOpNumThreads (threads parallelizing execution within nodes) and InterOpNumThreads (threads parallelizing execution across graph nodes) to configure threading for inference sessions; a value of 0 lets ORT pick a default.

```csharp
        /// <summary>
        /// Sets the number of threads used to parallelize the execution within nodes
        /// A value of 0 means ORT will pick a default
        /// </summary>
        /// <value>returns _intraOpNumThreads value</value>
        public int IntraOpNumThreads
        {
            get
            {
                return _intraOpNumThreads;
            }
            set
            {
                NativeApiStatus.VerifySuccess(NativeMethods.OrtSetIntraOpNumThreads(handle, value));
                _intraOpNumThreads = value;
            }
        }
        private int _intraOpNumThreads = 0; // set to what is set in C++ SessionOptions by default;

        /// <summary>
        /// Sets the number of threads used to parallelize the execution of the graph (across nodes)
        /// If sequential execution is enabled this value is ignored
        /// A value of 0 means ORT will pick a default
        /// </summary>
        /// <value>returns _interOpNumThreads value</value>
        public int InterOpNumThreads
        {
            get
            {
                return _interOpNumThreads;
            }
            set
            {
                NativeApiStatus.VerifySuccess(NativeMethods.OrtSetInterOpNumThreads(handle, value));
                _interOpNumThreads = value;
            }
        }
        private int _interOpNumThreads = 0; // set to what is set in C++ SessionOptions by default;
```

--------------------------------

### FAQ > How do I force single threaded execution mode in ORT? By default, session.run() uses all the computer's cores.

Source: https://github.com/microsoft/onnxruntime/blob/main/docs/FAQ.md

To limit use to a single thread only:
* If built with OpenMP, set the environment variable OMP_NUM_THREADS to 1. The default inter_op_num_threads in session options is already 1.  
* If not built with OpenMP, set the session options intra_op_num_threads to 1. Do not change the default inter_op_num_threads (1).

It's recommended to build onnxruntime without openmp if you only need single threaded execution. 

This is supported in ONNX Runtime v1.3.0+

**Python example:**
```
#!/usr/bin/python3
os.environ["OMP_NUM_THREADS"] = "1"
import onnxruntime

opts = onnxruntime.SessionOptions()
opts.inter_op_num_threads = 1
opts.execution_mode = onnxruntime.ExecutionMode.ORT_SEQUENTIAL
ort_session = onnxruntime.InferenceSession('/path/to/model.onnx', sess_options=opts)
```

**C++ example:**
```
// initialize  environment...one environment per process
Ort::Env env(ORT_LOGGING_LEVEL_WARNING, "test");

// initialize session options if needed
Ort::SessionOptions session_options;
session_options.SetInterOpNumThreads(1);
#ifdef _WIN32
  const wchar_t* model_path = L"squeezenet.onnx";
#else
  const char* model_path = "squeezenet.onnx";
#endif

Ort::Session session(env, model_path, session_options);
```

--------------------------------

### Force single-threaded execution in Python

Source: https://github.com/microsoft/onnxruntime/blob/main/docs/FAQ.md

Sets OMP_NUM_THREADS to 1 and configures session options to use a single thread. This is for builds with OpenMP; for non-OpenMP builds, set intra_op_num_threads to 1 instead.

```python
#!/usr/bin/python3
os.environ["OMP_NUM_THREADS"] = "1"
import onnxruntime

opts = onnxruntime.SessionOptions()
opts.inter_op_num_threads = 1
opts.execution_mode = onnxruntime.ExecutionMode.ORT_SEQUENTIAL
ort_session = onnxruntime.InferenceSession('/path/to/model.onnx', sess_options=opts)
```

--------------------------------

### Create the CPU inference session

Source: https://github.com/microsoft/onnxruntime/blob/main/samples/cxx/main.cc

Shows how the Ort::Session is constructed for CPU inference: an Ort::Env is created first, session options are configured (intra-op threads and graph optimization level), and the session is loaded from an ONNX model file before running it.

```cpp
    // -----------------------------------------------------------------------
    // 1. Initialize the ONNX Runtime environment
    // -----------------------------------------------------------------------
    Ort::Env env(ORT_LOGGING_LEVEL_WARNING, "onnxruntime_sample");
    std::cout << "ONNX Runtime version: " << Ort::GetVersionString() << "\n\n";

    // -----------------------------------------------------------------------
    // 2. Create session options (could add execution providers here)
    // -----------------------------------------------------------------------
    Ort::SessionOptions session_options;
    session_options.SetIntraOpNumThreads(1);
    session_options.SetGraphOptimizationLevel(GraphOptimizationLevel::ORT_ENABLE_BASIC);

    // -----------------------------------------------------------------------
    // 3. Load the ONNX model from a file
    //    Generate with:  python generate_model.py
    // -----------------------------------------------------------------------
    const std::filesystem::path model_path = (argc > 1) ? argv[1] : "add_model.onnx";
    std::cout << "Loading model: " << model_path.string() << "\n";

    Ort::Session session(env, model_path.native().c_str(), session_options);
```
