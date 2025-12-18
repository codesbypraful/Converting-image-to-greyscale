import wx
import cv2
import numpy as np
import os




def show_frame(bitmap_ctrl, frame):
    if frame is None:
        return

    if len(frame.shape) == 2:
        frame = cv2.cvtColor(frame, cv2.COLOR_GRAY2RGB)
    else:
        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    bw, bh = bitmap_ctrl.GetSize()
    if bw > 0 and bh > 0:
        frame = cv2.resize(frame, (bw, bh), interpolation=cv2.INTER_AREA)

    h, w = frame.shape[:2]
    bmp = wx.Bitmap.FromBuffer(w, h, frame)
    bitmap_ctrl.SetBitmap(bmp)




def on_convert(event, frame, input_bmp, output_bmp):
    dialog = wx.FileDialog(
        frame,
        "Select Image or Video",
        wildcard="Media files (*.jpg;*.png;*.jpeg;*.bmp;*.mp4;*.avi)|*.jpg;*.png;*.jpeg;*.bmp;*.mp4;*.avi",
        style=wx.FD_OPEN | wx.FD_FILE_MUST_EXIST
    )

    if dialog.ShowModal() != wx.ID_OK:
        dialog.Destroy()
        return

    path = dialog.GetPath()
    dialog.Destroy()

    ext = os.path.splitext(path)[1].lower()

    
    if ext in [".jpg", ".png", ".jpeg", ".bmp"]:
        img = cv2.imread(path)
        if img is None:
            wx.MessageBox("Cannot open image", "Error", wx.OK | wx.ICON_ERROR)
            return
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

        show_frame(input_bmp, img)
        show_frame(output_bmp, gray)

     
    elif ext in [".mp4", ".avi", ".mov"]:
        cap = cv2.VideoCapture(path)
        ret, frame_cv = cap.read()
        # cap.release()

        if not ret:
            wx.MessageBox("Cannot open video", "Error", wx.OK | wx.ICON_ERROR)
            return

        gray = cv2.cvtColor(frame_cv, cv2.COLOR_BGR2GRAY)

        show_frame(input_bmp, frame_cv)
        show_frame(output_bmp, gray)




app = wx.App(False)

frame = wx.Frame(None, title="Grayscale Viewer", size=(1200, 600))
panel = wx.Panel(frame)

button = wx.Button(panel, label="Select File")

input_bmp = wx.StaticBitmap(panel)
output_bmp = wx.StaticBitmap(panel)


horibox = wx.BoxSizer(wx.HORIZONTAL)
horibox.Add(input_bmp, 1, wx.EXPAND | wx.ALL, 5)
horibox.Add(output_bmp, 1, wx.EXPAND | wx.ALL, 5)

veribox = wx.BoxSizer(wx.VERTICAL)
veribox.Add(button, 0, wx.CENTER | wx.ALL, 10)
veribox.Add(horibox, 1, wx.EXPAND)

panel.SetSizer(veribox)


button.Bind(wx.EVT_BUTTON,
            lambda event: on_convert(event, frame, input_bmp, output_bmp))

frame.Show()
app.MainLoop()
