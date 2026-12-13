from __future__ import annotations
import pygame; pygame.init()
import atexit
import time
import os

#            FIX FILE CLASS 


def _get_time(null=None):
    t=time.localtime()
    print(f"{abs(12 - t[3])}:{t[4]} {"AM" if t[3] < 12 else "PM"} {t[2]}/{t[1]}/{t[0]}")
screen, clock = pygame.display.set_mode((900,900),pygame.RESIZABLE), pygame.time.Clock()
running = 1
def _IntegrateFontButtons(txt):
    return txt,None,_changeFont,txt
def _changeFont(txt):
    _.txtfont = pygame.font.SysFont(txt,_Constants.txtsize)
    _.curfont=txt
def _Mmw(optl):
    ws=tuple(x.rect.w for x in optl)
    return max(ws),min(ws)
def _zoom(out):
    if not out:
        _Constants.txtsize = max(_Constants.txtsize - 5,10)
    else:
        _Constants.txtsize = min(_Constants.txtsize + 5,200)
    _changeFont(_.curfont)
def _togglemode(null=None):
    _.mode = "light" if _.mode == "dark" else "dark"
    _.opts[2][1][1][0] = f"mode: {_.mode}"
    _.topbar=tuple(Option(20 + 70*x,_.topbarY+(_.topbarH-_.font1.get_height())/2,*t) for x,t in enumerate(_.opts))
    return null
def sayHello(null=None):
    print("hi!")
    return null
def _txt2Surf(lst):
    return [_.txtfont.render(t,True,(_Constants.modecolor[_Constants.mode]["txt"],)*3) for t in lst]
def _select(num):
    I.selectedfile = I.openfiles[num][0]
    print(I.selectedfile)
def _close(null):
    if I.openfiles:
        I.selectedfile.Close()
def _delete(null):
    if I.openfiles:
        I.selectedfile.delete()
class File:
    curpath = os.path.curdir
    files = os.listdir(curpath)
    def __init__(self,name:str|None=None):
        if not name:
            name = f"new text({len(File.files)}).txt"
            if name in File.files:
                name = f"{time.perf_counter()}.txt"
        self.name = name
        self.file = open(self.name,"+a")
        self.tab = Option(20+15*len(name)*len(I.openfiles),0,name,None,_select,len(I.openfiles))
        File.files.append(self.file)
        self.filenum = len(I.openfiles)
        I.openfiles[len(I.openfiles)] = self,self.tab
        atexit.register(self.file.close)
        I.selectedfile = self
    def read(self):
        return self.readlines()
    def delete(self):
        self.Close()
        os.remove(f"{File.curpath}\{self.name}")
        File.files = os.listdir(File.curpath)
    def _remove(self):
        del I.openfiles[self.filenum]
        del self #I.openfiles[self.filenum]
    def Close(self):
        atexit.unregister(self.file.close)
        self.file.close()
        self._remove()
        if I.openfiles:
            I.selectedfile = I.openfiles[0][0]
class TextSpace:
    def __init__(self,x,y,w,h):
        self.txt=[""]
        self.rect = pygame.Rect(x,y,w,h)
    def draw(self,screen: pygame.Surface):
        pass
class Option:
    def __init__(self,x,y,txt,onHover:tuple|list|None = None,onClick:function|None=None,arguments=None):
        self.text=txt
        self.txtSurface=_Constants.font1.render(txt,True,(_Constants.modecolor[_Constants.mode]["txt"],)*3)
        self.rect = pygame.Rect(x-5,y,self.txtSurface.get_width()+10,self.txtSurface.get_height())
        self.menu=bool(onHover)
        self.clickable=bool(onClick)
        self.ishovering = self.isheld = self.sidemenu = self.keepopen=False
        self.fnCall=onClick
        self.args = arguments
        if onHover:
            if txt[-1] == ">":
                self.sidemenu = True
                x,y=x+self.txtSurface.get_width()+5,y-self.txtSurface.get_height()
            self.options = tuple(Option(x,y+_Constants.font1.get_height()*i,*t) for i,t in enumerate(onHover,start=1))
            self.menurect = pygame.Rect(x-5,self.options[0].rect.y,
                                        _Mmw(self.options)[0],
                                        self.options[-1].rect.y - self.options[0].rect.y + self.options[-1].rect.h)
        self.xy=(x,y)
    def _HoverState(self):
        if self.menurect.collidepoint(mx,my+5):
            self.ishovering=True
        else:
            self.ishovering=False
    def _check4click(self):
        if self.rect.collidepoint(mx,my):
            if self.clickable and pygame.mouse.get_pressed()[0]:  
                if not self.isheld:
                    self.fnCall(self.args)
                self.isheld = True
            else:
                self.isheld = False
    def _drawMenuButtons(self):
        if not self.keepopen:
            self._HoverState()
        for o in self.options: 
            if o.sidemenu and o.menurect.collidepoint(mx,my):
                self.keepopen = self.ishovering = True
            else:
                self.keepopen = False  #buttons in menu(usually clickable)
            if o.rect.collidepoint(mx,my):
                if o.clickable and pygame.mouse.get_pressed()[0]:  
                    if not o.isheld:
                        o.fnCall(o.args)
                    o.isheld = True
                else:
                    o.isheld = False
            o.draw(screen)
    def draw(self,screen:pygame.Surface):
        if self.rect.collidepoint(mx,my) or self.ishovering:
            pygame.draw.rect(screen,(_.modecolor[_.mode]["highlt"],)*3,self.rect)
            if self.menu:
                pygame.draw.rect(screen,(_.modecolor[_.mode]["menurect"],)*3,self.menurect)
                self._drawMenuButtons()
            elif self.clickable:
                self._check4click()
        screen.blit(self.txtSurface,(self.rect.x+5,self.rect.y))
class _Constants:
    txtsize=20
    font1 = pygame.font.SysFont("courier_new",20)
    topbarY=35
    topbarH=30
    fonts=pygame.font.get_fonts()
    if 'holomdl2assets' in fonts:
        fonts.remove('holomdl2assets')
    mode="dark"
    modecolor={"dark":{"backgd":30,"topbar":40,"highlt":80,"menurect":50,"tab_bar":0,"txt":255},
            "light":{"backgd":255,"topbar":190,"highlt":140,"menurect":200,"tab_bar":160,"txt":0}}
class _:
    txtsize=20
    font1 = pygame.font.SysFont("courier_new",20)
    curfont,txtfont="courier_new",pygame.font.SysFont("courier_new",_Constants.txtsize)
    topbarY=35
    topbarH=30
    fonts=pygame.font.get_fonts()
    if 'holomdl2assets' in fonts:
        fonts.remove('holomdl2assets')
    integratedButtons = tuple(_IntegrateFontButtons(txt) for txt in fonts)
    mode="dark"
    modecolor={"dark":{"backgd":0,"topbar":40,"highlt":80,"menurect":50,"tab_bar":30,"txt":255},
               "light":{"backgd":255,"topbar":190,"highlt":140,"menurect":150,"tab_bar":160,"txt":0}}
    opts=(("file",(("new",None,File),
                   ("open",None,sayHello),
                   ("save",None,sayHello),
                   ("delete",None,_delete),
                   ("rename",None,sayHello),
                   ("close",None,_close))),
          ("edit",(("paste",None,sayHello),
                   ("Time/date",None,_get_time),
                   ("fonts    >",integratedButtons,None))),
          ["view",[["zoom     >",[["zoom-in",None,_zoom,True],["zoom-out",None,_zoom,False]],None],
                   [f"mode: {mode}",None,_togglemode]]])
    topbar=tuple(Option(20 + 70*x,_Constants.topbarY+(_Constants.topbarH-_Constants.font1.get_height())/2,*t) for x,t in enumerate(opts))
class Interface:
    def __init__(self):
        self.openfiles = {}
        self.selectedfile = None
    def render(self,screen:pygame.Surface):
        pygame.draw.rect(screen,(_.modecolor[_.mode]["backgd"],)*3,(0,0,*pygame.display.get_window_size()))
        pygame.draw.rect(screen,(_.modecolor[_.mode]["tab_bar"],)*3,(0,0,pygame.display.get_window_size()[0],_.topbarY))
        pygame.draw.rect(screen,(_.modecolor[_.mode]["topbar"],)*3,(0,_.topbarY,pygame.display.get_window_size()[0],_.topbarH))
        for x in _.topbar:
            x.draw(screen)
        for y in self.openfiles.values():
            y[1].draw(screen)
I=Interface()
T1=TextSpace(0,0,*screen.get_size())
def showtxt(text,size,coords,color=(255,255,255),FONT=None):screen.blit(_.txtfont.render(text,True, color),coords)
b=Option(200,200,"clickme",None,sayHello)
while running:
    screen.fill((0,0,0))
    k=pygame.key.get_pressed()
    mx,my = pygame.mouse.get_pos()
    for event in pygame.event.get():
        if event.type == pygame.QUIT or k[pygame.K_ESCAPE]:
            running = 0
        elif event.type == pygame.KEYDOWN:
            pass
    I.render(screen)
    b.draw(screen)
    showtxt("Ayush",50,(500,500))
    pygame.display.flip()
    clock.tick(100)
pygame.quit()
