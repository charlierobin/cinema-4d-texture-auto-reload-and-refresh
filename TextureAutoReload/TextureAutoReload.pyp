import c4d, os, sys, importlib
from c4d import plugins, bitmaps
from datetime import datetime

# CONFIG

CHECK_INTERVAL = 0.5

# GLOBALS

MESSAGE_PLUGIN_ID = 1076385
COMMAND_PLUGIN_ID = 1076386
COMMAND_TOGGLE_PLUGIN_ID = 1076387
COMMAND_PRINT_TO_CONSOLE_PLUGIN_ID = 1076388

g_Active = True
g_Data = {}

# GLOBALS END

class TextureAutoReloaderMainTimedMessageHandler( c4d.plugins.MessageData ):

    def GetTimer( self ):

        return int( CHECK_INTERVAL * 1000 )

    def GetAssets( self, doc ):

        assets = []

        result = c4d.documents.GetAllAssetsNew( doc, False, "", c4d.ASSETDATA_FLAG_TEXTURESONLY, assets )

        # result will be False if assets could not be gotten, but we just ignore this and return empty list

        return assets

    def GetModifiedShaders( self, doc ):

        assets = self.GetAssets( doc )

        modifiedShaders = []

        for asset in assets:

            path = asset[ "filename" ]

            try:

                modDate = os.path.getmtime( path )

            except OSError:

                continue

            previousModDate = g_Data.get( path, 0 )

            if previousModDate > 0 and modDate > previousModDate:

                owner = asset.get( "owner" )

                if owner and owner.GetType() == c4d.Xbitmap: modifiedShaders.append( owner )

            g_Data[ path ] = modDate

        return modifiedShaders

    def ReloadShaders( self, shaders ):

        for shader in shaders:

            c4d.CallButton( shader, c4d.BITMAPSHADER_RELOADIMAGE )

    def CoreMessage( self, id, msg ):

        if id == c4d.MSG_TIMER:

            if not g_Active: return True

            doc = c4d.documents.GetActiveDocument()

            if doc and doc.IsAlive():

                currentDocumentPath = doc.GetDocumentPath()

                # skip unsaved documents with empty paths

                if currentDocumentPath != "":

                    modifiedShaders = self.GetModifiedShaders( doc )

                    self.ReloadShaders( modifiedShaders )

                    if modifiedShaders: c4d.EventAdd()

                    return True

        return False

class ClearData( plugins.CommandData ):
    
    def Execute( self, doc ):

        print( "{} path keys/file last mod date/times cleared".format( len( g_Data ) ) )
        
        g_Data.clear()

        return True

class TurnOnAndOff( plugins.CommandData ):
    
    def Execute( self, doc ):

        global g_Active

        g_Active = not g_Active

        return True

    def GetState( self, doc ):

        if g_Active: return c4d.CMD_ENABLED | c4d.CMD_VALUE
        else: return c4d.CMD_ENABLED

class PrintToConsole( plugins.CommandData ):
    
    def Execute( self, doc ):

        print( "interval:", CHECK_INTERVAL )

        maxPathWidth = max( len( k ) for k in g_Data ) if g_Data else 0

        maxPathWidth = maxPathWidth + 4

        print( f"{'i':<4} {'path':<{maxPathWidth}} {'mod date':<22} mod Unix" )

        if len( g_Data ) > 0:

            for i, ( k, v ) in enumerate( g_Data.items() ):

                modDate = datetime.fromtimestamp( v ).strftime( "%Y-%m-%d %H:%M:%S" )
                
                print( f"{i:<4} {k:<{maxPathWidth}} {modDate:<22} {v}" )

        else: print( "(no entries)" )

        if g_Active: print( "Running" )
        else: print ( "Inactive" )

        doc = c4d.documents.GetActiveDocument()

        print( doc )

        if doc:

            print( doc.GetDocumentName() )

            currentDocumentPath = doc.GetDocumentPath()

            if currentDocumentPath == "": print ( "Active doc is unsaved" )
            else: print( currentDocumentPath )

        return True

if __name__ == "__main__":

    plugins.RegisterMessagePlugin( id = MESSAGE_PLUGIN_ID, str = "Texture Auto Reloader", info = 0, dat = TextureAutoReloaderMainTimedMessageHandler() )

    plugins.RegisterCommandPlugin( id = COMMAND_PLUGIN_ID, str = "Clear Data", info = 0, icon = None, help = "Clears stored texture file paths and last modified date/times", dat = ClearData() )

    plugins.RegisterCommandPlugin( id = COMMAND_TOGGLE_PLUGIN_ID, str = "Toggle Active or Inactive", info = 0, icon = None, help = "Toggles whether Auto Reloader is watching or not", dat = TurnOnAndOff() )

    plugins.RegisterCommandPlugin( id = COMMAND_PRINT_TO_CONSOLE_PLUGIN_ID, str = "Print Debug to Console", info = 0, icon = None, help = "Prints some simple debug state info to Python console", dat = PrintToConsole() )
