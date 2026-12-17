# Cinema 4D Automatic Texture Updater (Refresh/Reloader) Plugin

Pretty much the same (functionally, at least) as this one:

https://github.com/charlierobin/cinema-4d-bitmap-files-texture-auto-reloader-with-photoshop-save-all-plugin

The main difference is that this one uses the `GetTimer` method in `c4d.plugins.MessageData` to get a regular timed `CoreMessage` (use the `CHECK_INTERVAL` global to adjust the interval between calls), whereas the other one uses a timer thread to manage the periodic calls. (Simply because I wanted to mess around with Cinema 4D threading.)

https://developers.maxon.net/docs/py/2026_0_0/modules/c4d.plugins/BaseData/MessageData/index.html

So this one is a lot simpler, as it does not have all the extra threading/error handling crud in it.

And dare I say that in this one the code is slightly better organised - a couple of methods for getting a project's assets, going through them, comparing bitmap mod dates with previous modified dates, that kind of thing - whereas the other one just had all of that lumped together in one monolithic code block. Terrible.

https://developers.maxon.net/docs/py/2023_2/modules/c4d.documents/index.html?highlight=c4d.documents.getallassetsnew#c4d.documents.GetAllAssetsNew

But functionally their intent is the same:

Have a scene/scenes open in Cinema 4D, edit bitmap files in an external app (with me it was always Photoshop), and when the plugin detects an updated modified file date, it automatically updates the Cinema 4D material.

https://developers.maxon.net/docs/py/2023_2/modules/c4d/index.html?highlight=c4d.callbutton#c4d.CallButton

Great for painting textures in Photoshop, saving, and having Cinema 4D update automatically in the background.

Listed as Mac because that's the only platform it was ever used on in the studio, but there's nothing in it (I think) that would prevent it from being okay on Windows etc.


