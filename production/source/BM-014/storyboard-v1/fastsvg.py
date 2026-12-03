"""Native SVG source rasterizer using system librsvg and Cairo."""
import ctypes as c, ctypes.util as u
from PIL import Image
class Rect(c.Structure):
    _fields_=[(k,c.c_double) for k in ("x","y","width","height")]
def bind(lib,name,result,*args):
    f=getattr(lib,name);f.restype=result;f.argtypes=args;return f
svg=c.CDLL(u.find_library("rsvg-2")); ca=c.CDLL(u.find_library("cairo")); go=c.CDLL(u.find_library("gobject-2.0"))
V=c.c_void_p; I=c.c_int
new=bind(svg,"rsvg_handle_new_from_data",V,c.c_char_p,c.c_size_t,V)
draw=bind(svg,"rsvg_handle_render_document",I,V,V,c.POINTER(Rect),V)
unref=bind(go,"g_object_unref",None,V)
surface=bind(ca,"cairo_image_surface_create",V,I,I,I)
context=bind(ca,"cairo_create",V,V)
flush=bind(ca,"cairo_surface_flush",None,V)
data=bind(ca,"cairo_image_surface_get_data",V,V)
stride=bind(ca,"cairo_image_surface_get_stride",I,V)
destroy=bind(ca,"cairo_destroy",None,V)
free=bind(ca,"cairo_surface_destroy",None,V)
def raster(source,w,h,supersample=1):
    b=source.encode(); handle=new(b,len(b),None)
    if not handle: raise ValueError("Invalid SVG")
    sw,sh=w*supersample,h*supersample
    surf=surface(0,sw,sh);ctx=context(surf)
    try:
        if not draw(handle,ctx,c.byref(Rect(0,0,sw,sh)),None): raise ValueError("SVG raster failed")
        flush(surf); st=stride(surf)
        return Image.frombytes("RGBA",(sw,sh),c.string_at(data(surf),st*sh),"raw","BGRa",st,1).resize((w,h),Image.Resampling.LANCZOS)
    finally:
        destroy(ctx);free(surf);unref(handle)
