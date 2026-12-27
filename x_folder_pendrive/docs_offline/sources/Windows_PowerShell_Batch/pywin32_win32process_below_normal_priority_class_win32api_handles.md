# pywin32 — win32process below_normal_priority_class win32api handles

- Category: Windows_PowerShell_Batch
- Library ID: /mhammond/pywin32
- Source: Context7 MCP

### win32process.GetProcessTimes via an OpenProcess handle

Source: https://github.com/mhammond/pywin32/blob/main/win32/src/win32process.i

Given a process handle as returned by win32api.OpenProcess, this win32process function wraps the Win32 GetProcessTimes API and returns a dict with CreationTime, ExitTime, KernelTime and UserTime (kernel/user times in 100-nanosecond units).

```c
// @pyswig <o dict>|GetProcessTimes|Retrieve time statics for a process by handle.  (KernelTime and UserTime in 100 nanosecond units)
%native(GetProcessTimes) PyGetProcessTimes;
%{
PyObject *PyGetProcessTimes(PyObject *self, PyObject *args)
{
	HANDLE hProcess;
	PyObject *obhProcess;
	FILETIME CreationTime, ExitTime, KernelTime, UserTime;
	ULARGE_INTEGER ulKernelTime, ulUserTime;
	// @pyparm <o PyHANDLE>|hProcess||Process handle as returned by OpenProcess
	if (!PyArg_ParseTuple(args, "O:GetProcessTimes", &obhProcess))
		return NULL;
	if (!PyWinObject_AsHANDLE(obhProcess, &hProcess))
		return NULL;

	if (!GetProcessTimes(hProcess, &CreationTime, &ExitTime, &KernelTime, &UserTime)){
		PyWin_SetAPIError("GetProcessTimes",GetLastError());
		return NULL;
		}
	memcpy(&ulKernelTime,&KernelTime,sizeof(FILETIME));
	memcpy(&ulUserTime,&UserTime,sizeof(FILETIME));
	return Py_BuildValue("{s:N,s:N,s:N,s:N}",
		"CreationTime", PyWinObject_FromFILETIME(CreationTime),
		"ExitTime", PyWinObject_FromFILETIME(ExitTime),
		"KernelTime", PyLong_FromUnsignedLongLong(ulKernelTime.QuadPart),
		"UserTime", PyLong_FromUnsignedLongLong(ulUserTime.QuadPart));
}
%}
```
