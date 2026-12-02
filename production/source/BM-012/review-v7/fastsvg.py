"""Render original SVG source directly via librsvg + Cairo, 4x supersampling.
No earlier frames or pixel patches used. Downsample premultiplied surface with area filter.
"""
import ctypes as ct, cairocffi as cairo, numpy as np, cv2
from PIL import Image
cv2.setNumThreads(1)
lib=ct.CDLL('librsvg-2.so.2');gobject=ct.CDLL('libgobject-2.0.so.0');gobject.g_object_unref.argtypes=[ct.c_void_p]
lib.rsvg_handle_new_from_data.argtypes=[ct.c_void_p,ct.c_size_t,ct.c_void_p];lib.rsvg_handle_new_from_data.restype=ct.c_void_p
class Rect(ct.Structure):_fields_=[('x',ct.c_double),('y',ct.c_double),('width',ct.c_double),('height',ct.c_double)]
lib.rsvg_handle_render_document.argtypes=[ct.c_void_p,ct.c_void_p,ct.POINTER(Rect),ct.c_void_p];lib.rsvg_handle_render_document.restype=ct.c_int

def raster(s,w,h,ss=1):
 b=s.encode();handle=lib.rsvg_handle_new_from_data(b,len(b),None)
 if not handle:raise RuntimeError('SVG parse failed')
 surface=cairo.ImageSurface(cairo.FORMAT_ARGB32,w*ss,h*ss);ctx=cairo.Context(surface)
 try:
  if not lib.rsvg_handle_render_document(handle,int(cairo.ffi.cast('uintptr_t',ctx._pointer)),ct.byref(Rect(0,0,w*ss,h*ss)),None):raise RuntimeError('SVG render failed')
 finally:gobject.g_object_unref(handle)
 surface.flush();arr=np.frombuffer(surface.get_data(),dtype=np.uint8).reshape(h*ss,w*ss,4)
 if ss!=1:arr=cv2.resize(arr,(w,h),interpolation=cv2.INTER_AREA)
 return Image.frombytes('RGBa',(w,h),arr.tobytes(),'raw','BGRa',0,1).convert('RGBA')
