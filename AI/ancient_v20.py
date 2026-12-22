# -*- coding: utf-8 -*-
"""古风生成器 v20。Cinema 4D 2025 脚本管理器可直接运行，也可作为模块载入。
place 返回已插入的整根对象。不会自行保存文档，不覆盖源文件。
"""
import math
from pathlib import Path
import c4d as c

LIBRARY_NAME = "房屋生成器_实验_古风生成器套件_v20_标准材质_v01.c4d"
KIT = Path(globals().get('__file__') or 'AI/ancient_v20.py').resolve().parent.parent / LIBRARY_NAME
PRESET_ID, FAMILY_ID, ROLE_ID = 1079268, 1079156, 1078963
MATERIAL_ID = 1079158
CATEGORIES = {"A":"房屋与牌楼","B":"桥与梯廊","C":"台地与街道","D":"院墙与栏杆","E":"河岸与舟船","F":"街市与货品","G":"灯笼与招幌","H":"树木与远山","I":"组合示例"}
INDEX = {
    'A01': ('house', '双层歇山楼', '保留基础房屋的全部控制框和楼层'),
    'A02': ('house', '四角敞亭', '单层攒尖顶，四面无墙。适合桥头和临水角亭'),
    'A03': ('house', '三间布篷铺', '单层通开，杏色挑篷和落地撑脚'),
    'A04': ('house', '转角酒肆', '临街双面营业，二层半墙窗和木栏裙板'),
    'A05': ('house', '抱厦正厅', '正面抱厦，双开门和高石基'),
    'A06': ('house', '三层重檐阁', '上层逐级内收并保留外柱，适合主街地标'),
    'A07': ('house', '四层攒尖塔', '四层塔身，塔刹收顶，层间过渡开启'),
    'A08': ('house', '半栋接建楼', '沿 X 中切，保留左侧，便于搭接外凸房间'),
    'A09': ('gate', '三间牌楼', '中楼抬高，沿 Z 轴留正街通行'),
    'A10': ('gate', '高额街门', '收窄总宽，抬高中门，适合纵深街巷'),
    'B01': ('sky', '起拱木廊桥', '从跨中向两侧展开，桥面和瓦顶联动'),
    'B02': ('sky', '低拱露桥', '短跨无顶，木栏裙板封边'),
    'B03': ('arch', '单孔石桥', '两岸等高，桥面在端头处为零'),
    'B04': ('arch', '宽肩缓拱桥', '加宽桥面、降低起拱，适合街道跨河'),
    'B05': ('climb', '分跑登楼梯廊', '两跑之间有平段，保留起端与末端平段'),
    'B06': ('climb', '偏平台高梯廊', '偏置歇脚台，双支柱下伸，适合台侧贴楼'),
    'C01': ('terrace', '连级主街台', '二级下台，三段踏步，夹台和护栏联动'),
    'C02': ('terrace', '水平房基', '无栏平顶，轴心在基底，房屋根放在台高处'),
    'C03': ('terrace', '斜街坡段', '左右边斜收，纵坡 6°，两侧栏杆随坡'),
    'C04': ('terrace', '双向拾级', '前侧与右侧各设一部斜向落地梯'),
    'C05': ('terrace', '沿街斜收长台', '临街三条边布栏，墙脚外放，台顶水平'),
    'C06': ('terrace', '凹角院台', '沿六点凹轮廓裁石，第一边直落台底'),
    'C07': ('road', '错缝青石街', '直线街道，两侧路缘与排水沟'),
    'C08': ('road', '步道商街', '双边抬高步道，两处留口，齐缝长板和车行压边'),
    'C09': ('road', '折线坡巷', '沿三段平缓折线爬升，用路径点 Y 值控制高差'),
    'C10': ('stairs', '石栏台阶', '石扶栏，错缝踏石与平台'),
    'C11': ('stairs', '宽街无栏阶', '沿 +X 上行，街面总进深固定'),
    'C12': ('stairs', '分跑木栏阶', '高差大，分段歇脚，双侧木扶手'),
    'D01': ('wall', '漏窗院墙', '瓦顶与砖裙，直线漏窗墙'),
    'D02': ('wall', '围院门洞', '闭合回字路径，首边留门洞'),
    'D03': ('wall', '转角实墙', '折线围墙，关闭漏窗，抬高砖裙'),
    'D04': ('rail', '望柱石栏', '带栏心板，开口可调'),
    'D05': ('rail', '转角木栏', '木栏沿折线路径，适合外廊转角'),
    'D06': ('rail', '坡面开口栏', '长石栏随坡，中央留口'),
    'E01': ('quay', '石栏驳岸', '岸顶为零，临水侧朝 −Z'),
    'E02': ('quay', '顺岸下水阶', '主次开口，沿岸下行，石阶侧墙收低'),
    'E03': ('quay', '折线埠岸', '岸线折向，停靠段配系船桩'),
    'E04': ('water', '平直河道', '水面高程为零，两岸另放驳岸'),
    'E05': ('water', '弯曲水巷', '四点调整弯度和宽度，保留水平水面'),
    'E06': ('pier', '木栈码头', '甲板下打桩，带系缆桩'),
    'E07': ('pier', '长条停船栈', '加长甲板，后栏护边'),
    'E08': ('boat', '竹篾乌篷船', '船体沿 X，轴心在水线'),
    'E09': ('boat', '黛青客船', '加长客篷，衔接长栈码头'),
    'E10': ('boat', '敞口小舟', '无篷小船，保留座板'),
    'F01': ('stall', '胭脂果摊', '有果蔬的红色拼布棚'),
    'F02': ('stall', '黛青酒摊', '酒器与陶罐，黛青布棚'),
    'F03': ('stall', '杏黄饼摊', '窄摊，食盒蒸饼和杏黄色垂边'),
    'F04': ('stall', '麻布空棚', '只有棚架与布面，可独立配货桌或茶座'),
    'F05': ('goods', '蔬果货桌', '货桌上陈列蔬果'),
    'F06': ('goods', '陶器矮架', '酒器陶罐，矮木架承托'),
    'F07': ('goods', '饼食散件', '取消底架，可放到已有桌面'),
    'F08': ('cart', '果蔬木车', '推行方向为 −X，车轮贴地'),
    'F09': ('cart', '陶罐货车', '大轮与围板，装载酒器陶罐'),
    'F10': ('cart', '空斗小车', '无围板、无货，可放独立散件'),
    'F11': ('tea', '双凳茶席', '茶具、点心与桌旗齐备'),
    'F12': ('tea', '素木长桌', '关闭茶具与长凳，留作陈列桌'),
    'G01': ('lantern', '跨街圆灯串', '沿 X 跨街，两端各一立杆'),
    'G02': ('lantern', '双联挑灯', '单杆双联灯，挑臂朝 +X'),
    'G03': ('lantern', '沿街折线灯', '沿转角立杆，圆灯长灯相间'),
    'G04': ('lantern', '短杆长灯', '窄巷口用长形挑灯'),
    'G05': ('sign', '茶字店旗', '店旗带杆，可换酒茶面药鱼'),
    'G06': ('sign', '望江楼横匾', '悬挂横匾，关闭立柱'),
    'G07': ('sign', '客栈竖牌', '带立柱的竖向店招'),
    'G08': ('sign', '瓷器落地招', '落地招牌自动贴地'),
    'H01': ('tree', '岸边双柳', '双株垂柳与树池'),
    'H02': ('tree', '单株池松', '树池与街角松'),
    'H03': ('tree', '坡道松柳', '种植沿线排列，关闭花池'),
    'H04': ('hills', '双层远山', '远层沿 +Z 后移并抬高'),
    'H05': ('hills', '峭壁山口', '高峰和近层山体，用于峡谷画面'),
    'H06': ('hills', '三重叠岭', '三层错峰，供长焦远景使用'),
    'I01': ('assembly', '双楼接廊桥', '两座楼二层相接，东楼位置可拖动，桥长自动跟随'),
    'I02': ('assembly', '高台接梯廊', '低端和高端定位点控制梯廊。中段两根柱脚跟随斜台'),
    'I03': ('assembly', '河埠与小舟', '岸顶、下水阶、河面、木栈和乌篷船按水位装配'),
}

def _family(root):
    yield root
    for node in root.GetChildren():
        yield from _family(node)

def code_of(obj):
    return obj.GetDataInstance().GetString(PRESET_ID)

def family(obj):
    return obj.GetDataInstance().GetString(FAMILY_ID)

def role(obj):
    return obj.GetDataInstance().GetString(ROLE_ID)

def components(root, kind=None):
    """包括单件自身或组合下的所有生成器。返回次序与对象管理器一致。"""
    return [g for g in _family(root) if family(g) and (kind is None or family(g)==kind)]

def floors(house):
    return [g for g in house.GetChildren() if '层高' in fields(g)]

def fields(obj):
    return {b[c.DESC_NAME]:k for k,b in obj.GetUserDataContainer()}

def read(obj, key):
    return obj[fields(obj)[key]]

def _vector(where):
    if where is None: return c.Vector(0)
    if isinstance(where,c.Vector): vals=(where.x,where.y,where.z)
    else: vals=list(where)
    if len(vals)!=3 or not all(type(x) in (int,float) and math.isfinite(x) for x in vals):
        raise ValueError('坐标应为三个有限数值，单位 cm')
    return c.Vector(*vals)

def _main():
    if not c.threading.GeIsMainThread():
        raise RuntimeError('请在 C4D 主线程执行，勿从生成器或标签里调用')

def load_library(path=None):
    """只加载后台文档。批量插入时复用返回值，避免每次重读总库。"""
    _main()
    path=Path(path) if path is not None else KIT
    if not path.is_file(): raise FileNotFoundError(str(path))
    src=c.documents.LoadDocument(str(path), c.SCENEFILTER_OBJECTS|c.SCENEFILTER_MATERIALS|c.SCENEFILTER_NOUNDO,None)
    if not src: raise IOError('无法读取总库 '+str(path))
    keys=[code_of(g) for grp in src.GetObjects() for g in grp.GetChildren() if code_of(g)]
    if sorted(keys)!=sorted(INDEX):
        raise ValueError('总库编号缺失或重复，请用未改动的 v20 总工程')
    if any(m.GetType()!=c.Mmaterial for m in src.GetMaterials()):
        raise ValueError('请指定 v20 标准材质版总库')
    return src

def _external_textures(m, source):
    # C4D 文档的位图保持相对路径，跨文档插入后以解压目录为基准解析。
    def shaders(node):
        while node:
            yield node
            yield from shaders(node.GetFirstShader())
            yield from shaders(node.GetDown())
            node=node.GetNext()
    for sh in shaders(m.GetFirstShader()):
        if sh.GetType()!=c.Xbitmap: continue
        fn=sh[c.BITMAPSHADER_FILENAME]
        if not fn: continue
        file=Path(source.GetDocumentPath()) / 'tex' / 'GF20_STD01' / Path(fn).name
        if not file.is_file(): raise FileNotFoundError(str(file))
        sh[c.BITMAPSHADER_FILENAME]=str(file)
        sh.Message(c.MSG_UPDATE)
    m.Message(c.MSG_UPDATE)

def _selected_piece(doc,code,source):
    source=load_library() if source is None else source
    if doc==source: raise ValueError('请将预设插入独立的目标工程')
    matches=[g for p in source.GetObjects() for g in p.GetChildren() if code_of(g)==code]
    if len(matches)!=1: raise ValueError('未找到唯一预设 '+code)
    master=matches[0]
    part=c.documents.IsolateObjects(source,[master])
    if not part: raise IOError('提取预设失败 '+code)
    root=part.GetFirstObject()
    if not root or code_of(root)!=code: raise ValueError('提取的预设与编号不符')
    # 整组保留相对层级。显式记录链接，在跨文档迁移后复原。
    before=list(_family(master))
    after=list(_family(root))
    if [q.GetName() for q in before]!=[q.GetName() for q in after]:
        raise ValueError('原件或控制节点未完整提取')
    remap=dict(zip(before,after))
    textures=[]; data=[]; endpoints=[]
    for a,q in zip(before,after):
        for tag in q.GetTags():
            if tag.CheckType(c.Ttexture):
                if not tag.GetMaterial(): raise ValueError('缺少材质 '+q.GetName())
                textures.append((tag,tag.GetMaterial()))
        for k,b in q.GetUserDataContainer():
            if k[1].dtype!=c.DTYPE_BASELISTLINK: continue
            if isinstance(a[k],c.BaseObject):
                if a[k] not in remap: raise ValueError('对象跨组引用 '+b[c.DESC_NAME])
                endpoints.append((q,k,remap[a[k]]))
            elif isinstance(q[k],c.BaseMaterial):
                data.append((q,k,q[k]))
    new=[]; mapper={}
    seen={m.GetDataInstance().GetString(MATERIAL_ID):m for m in doc.GetMaterials()}
    for material in part.GetMaterials():
        key='GF20STD01|%d|%s'%(material.GetType(),material.GetName())
        m=seen.get(key)
        if not m or m.GetName()!=material.GetName() or m.GetType()!=material.GetType():
            m=material.GetClone()
            _external_textures(m,source)
            m.GetDataInstance().SetString(MATERIAL_ID,key)
            new.append(m)
        mapper[material]=m
    if any(a not in mapper for _,a in textures) or any(a not in mapper for _,_,a in data):
        raise ValueError('材质引用不全，未插入')
    return part,root,new,[(q,mapper[a]) for q,a in textures],[(q,k,mapper[a]) for q,k,a in data]+endpoints

def place(doc,code,where=(0,0,0),fast=False,source=None,undo=True):
    """插入一个编号根。where 是世界坐标，fast 开启简约显示。"""
    _main()
    code=code.strip().upper()
    if code not in INDEX: raise KeyError(code)
    if not doc: raise ValueError('未指定目标文档')
    if not isinstance(fast,bool): raise TypeError('fast 需要 bool')
    if doc.GetDocumentName()==LIBRARY_NAME or (doc.GetDocumentPath() and (Path(doc.GetDocumentPath())/doc.GetDocumentName()).resolve()==KIT.resolve()):
        raise ValueError('当前是母库，请先切换到目标场景')
    position=_vector(where)
    part,root,materials,textures,refs=_selected_piece(doc,code,source)
    title=root.GetName(); i=1
    while doc.SearchObject(root.GetName()):
        i+=1
        root.SetName('%s · %02d'%(title,i))
    if fast:
        for obj in components(root):
            if '仅显示 Box' in fields(obj): set_params(obj,**{'仅显示 Box':True})
    if undo: doc.StartUndo()
    try:
        for m in materials:
            doc.InsertMaterial(m)
            if undo: doc.AddUndo(c.UNDOTYPE_NEWOBJ,m)
        root.Remove()
        root.SetMl(c.Matrix(position))
        doc.InsertObject(root,pred=doc.GetObjects()[-1] if doc.GetFirstObject() else None)
        if undo: doc.AddUndo(c.UNDOTYPE_NEWOBJ,root)
        for tag,m in textures: tag.SetMaterial(m)
        for q,k,ref in refs: q[k]=ref
        for g in components(root):
            g.SetDirty(c.DIRTYFLAGS_DATA)
            g.Message(c.MSG_UPDATE)
        doc.SetActiveObject(root,c.SELECTION_NEW)
    finally:
        if undo: doc.EndUndo()
    return root

def set_params(obj,**values):
    """严格按中文名写入用户数据，先校验所有输入再写入。枚举支持 int 或完整菜单文字。"""
    _main()
    desc={b[c.DESC_NAME]:(k,b) for k,b in obj.GetUserDataContainer()}
    edits=[]
    for n,v in values.items():
        if n not in desc: raise KeyError((obj.GetName(),n))
        key,bc=desc[n]
        t=key[1].dtype
        if t==c.DTYPE_LONG and bc[c.DESC_CYCLE]:
            opts=dict(bc[c.DESC_CYCLE])
            if isinstance(v,str): v=next((i for i,s in opts.items() if s==v),None)
            if type(v)!=int or v not in opts: raise ValueError((n,v,opts))
        if t==c.DTYPE_BOOL:
            if type(v)!=bool: raise TypeError(n+' 需要 bool')
        elif t in (c.DTYPE_REAL,c.DTYPE_LONG):
            if type(v) not in (int,float) or not math.isfinite(v): raise TypeError(n+' 需要有限数值')
            if t==c.DTYPE_LONG and type(v)!=int: raise TypeError(n+' 需要 int')
            if t==c.DTYPE_REAL: v=float(v)
            lo,hi=bc[c.DESC_MIN],bc[c.DESC_MAX]
            if lo is not None and hi is not None and lo<hi and not lo<=v<=hi:
                raise ValueError((n,v,lo,hi))
        elif t==c.DTYPE_BASELISTLINK:
            if v is not None and (not isinstance(v,c.BaseObject) or not obj.GetDocument() or obj.GetDocument()!=v.GetDocument()):
                raise ValueError(n+' 需要同文档对象或 None')
        elif t==c.DTYPE_STRING and n=='围栏边号':
            if not isinstance(v,str): raise TypeError(n+' 需要逗号分隔的字符串')
            parts=v.replace('，',',').split(',')
            if not all(i.strip().isdigit() and int(i)>0 for i in parts): raise ValueError('边号从 1 开始')
            v=','.join(str(int(i)) for i in parts)
        else: raise TypeError('不能直接写入 '+n)
        edits.append((key,v))
    for k,v in edits: obj[k]=v
    obj.SetDirty(c.DIRTYFLAGS_DATA)
    obj.Message(c.MSG_UPDATE)
    return obj

def press(obj,label):
    _main()
    keys=[k for k,b in obj.GetUserDataContainer() if k[1].dtype==c.DTYPE_BUTTON and b[c.DESC_NAME].startswith(label)]
    if len(keys)!=1: raise ValueError('请输入唯一的按钮名或前缀')
    obj.Message(c.MSG_DESCRIPTION_COMMAND,{'id':keys[0]})
    return obj

def sync(doc,times=3):
    """对当前文档持续求值。联动后检查应当在此调用之后。"""
    _main()
    for _ in range(times): doc.ExecutePasses(None,True,True,True,c.BUILDFLAGS_NONE)

def _spline(g,what,pts,closed):
    spl=next((p for p in g.GetChildren() if role(p)==what and p.CheckType(c.Ospline)),None)
    if not spl: raise ValueError('缺少控制样条 '+what)
    if any((a.x-b.x)**2+(a.z-b.z)**2<1 for a,b in zip(pts,pts[1:]+pts[:int(closed)])):
        raise ValueError('两点过近、重复首尾点或垂直段')
    xyz=list(zip(*[(p.x,p.y,p.z) for p in pts]))
    center=c.Vector(*[(min(coord)+max(coord))*.5 for coord in xyz])
    spl.ResizeObject(len(pts))
    spl.SetMl(c.Matrix(center))
    spl.SetAllPoints([p-center for p in pts])
    spl[c.SPLINEOBJECT_CLOSED]=closed
    spl.Message(c.MSG_UPDATE)

def set_path(g,points,closed=False):
    _main()
    if family(g) not in ('road','quay','rail','wall','water','tree','lantern'): raise ValueError('不支持沿路径')
    if closed and (family(g)!='wall' or len(points)<3): raise ValueError('闭合路径供院墙使用，至少三个点')
    if not 2<=len(points)<=80: raise ValueError('输入 2 至 80 个点')
    _spline(g,'guide',[_vector(p) for p in points],bool(closed))
    return set_params(g,走向=1)

def terrace_outline(g,xz):
    _main()
    if family(g)!='terrace' or not 3<=len(xz)<=256: raise ValueError('请输入台地局部的 3 至 256 个 XZ 点')
    pts=[_vector((x,read(g,'台高'),z)) for x,z in xz]
    if any((p-q).GetLength()<48 for p,q in zip(pts,pts[1:]+pts[:1])):
        raise ValueError('每段台边至少 48 cm，首尾不重复')
    _spline(g,'top',pts,True)
    return set_params(g,平面=1)

def connect(bridge,start,end):
    if family(bridge) not in ('sky','arch','climb'): raise TypeError('仅桥和梯廊能连接两端')
    if not start or not end or start==end or bridge in (start,end): raise ValueError('需要两个不同端点')
    return set_params(bridge,起点对象=start,终点对象=end,跟随两端=True)

def check(root):
    """sync 后检查对象实例绑定、状态和缓存。未执行几何碰撞或通行性检测。"""
    def inspect(g):
        cache=g.GetCache()
        if not cache or cache.GetName().startswith(('错误','缺原件','检查')):
            raise RuntimeError((g.GetName(),cache.GetName() if cache else '没有缓存，请先 sync'))
        faces=0; instances=0
        for sub in _family(cache):
            if sub.CheckType(c.Oinstance):
                sub=sub[c.INSTANCEOBJECT_LINK]
                if not sub or sub.GetDocument()!=g.GetDocument() or not sub.GetUp() or sub.GetUp().GetUp()!=g:
                    raise RuntimeError('原件失联或串用 '+g.GetName())
                instances+=1
            if sub.CheckType(c.Opolygon): faces+=sub.GetPolygonCount()
        if not faces: raise RuntimeError('没有生成面 '+g.GetName())
        if '跟随两端' in fields(g) and read(g,'跟随两端'):
            if not read(g,'起点对象') or not read(g,'终点对象'): raise RuntimeError('桥端链接不完整')
        return dict(name=g.GetName(),type=family(g),status=read(g,'检查'),faces=faces,instances=instances)
    items=components(root)
    if not items: raise ValueError('请选择生成器或预设组')
    return [inspect(q) for q in items]

def house_rect(house,width,depth,porch=120):
    """重画矩形底层，控制框按原轴心相对外边/墙线迁移，上层只在开启跟随时继承。"""
    _main()
    if family(house)!='house': raise TypeError('请选择房屋根')
    if not all(type(v) in (float,int) and math.isfinite(v) for v in (width,depth,porch)):
        raise ValueError('请输入有限数值')
    if porch<0 or min(width,depth)<=porch*2+100: raise ValueError('室内矩形过小')
    base=floors(house)[0]
    spl={role(q):q for q in base.GetChildren() if role(q) in ('in','out')}
    if set(spl)!={'in','out'}: raise ValueError('缺少轮廓')
    scale={}
    for key,offset in [('out',0),('in',porch)]:
        p=spl[key]
        x=width*.5-offset
        z=depth*.5-offset
        old=[p.GetMl()*a for a in p.GetAllPoints()]
        sx=max(abs(a.x) for a in old)
        sz=max(abs(a.z) for a in old)
        if min(sx,sz)<.001: raise ValueError('旧轮廓宽或深为零')
        scale[key]=(x/sx,z/sz)
        _spline(base,key,[c.Vector(i,0,j) for i,j in [(-x,-z),(x,-z),(x,z),(-x,z)]],True)
    for q in base.GetChildren():
        if role(q) in ('door','open','window','step','erase'):
            sx,sz=scale['out' if role(q) in ('step','erase') else 'in']
            pt=q.GetRelPos()
            q.SetRelPos(c.Vector(pt.x*sx,pt.y,pt.z*sz))
            q.Message(c.MSG_UPDATE)
    house.SetDirty(c.DIRTYFLAGS_DATA)
    return house

class InsertPanel(c.gui.GeDialog):
    """脚本管理器入口。选择分组和预设后点击插入。"""
    def CreateLayout(self):
        self.SetTitle('古风生成器  /  v20 标准材质版')
        self.GroupBegin(10,c.BFH_SCALEFIT,1,0)
        self.GroupBorderSpace(16,14,16,14)
        self.AddStaticText(11,c.BFH_LEFT,name='01   选择分类')
        self.AddComboBox(12,c.BFH_SCALEFIT,435,0)
        for i,key in enumerate(CATEGORIES):
            self.AddChild(12,100+i,key+'    '+CATEGORIES[key])
        self.AddStaticText(15,c.BFH_LEFT,name='02   选择整件或组合')
        self.AddComboBox(16,c.BFH_SCALEFIT,435,0)
        self.AddStaticText(17,c.BFH_SCALEFIT,460,30,name=' ')
        self.AddCheckbox(18,c.BFH_LEFT,name='放到所选对象的轴心，默认放在世界原点')
        self.AddCheckbox(19,c.BFH_LEFT,name='仅显示 Box，方便先排位置')
        self.GroupBegin(20,c.BFH_RIGHT,2,0)
        self.AddButton(21,c.BFH_LEFT,100,26,'取消')
        self.AddButton(22,c.BFH_LEFT,135,26,'插入当前工程')
        self.GroupEnd()
        self.GroupEnd()
        return True

    def InitValues(self):
        self.choice=None
        self.SetInt32(12,100)
        self.populate()
        return True

    def populate(self):
        key=list(CATEGORIES)[self.GetInt32(12)-100]
        self.codes=[a for a in INDEX if a[0]==key]
        self.FreeChildren(16)
        for i,a in enumerate(self.codes):
            self.AddChild(16,200+i,a+'    '+INDEX[a][1])
        self.SetInt32(16,200)
        self.SetString(17,INDEX[self.codes[0]][2])

    def Command(self,i,msg):
        if i==12: self.populate()
        if i==16: self.SetString(17,INDEX[self.codes[self.GetInt32(16)-200]][2])
        if i==21: self.Close()
        if i==22:
            self.choice=(self.codes[self.GetInt32(16)-200],self.GetBool(18),self.GetBool(19))
            self.Close()
        return True

def main():
    global KIT
    if not KIT.is_file():
        picked=c.storage.LoadDialog(title='定位 v20 标准材质版总库',flags=c.FILESELECT_LOAD)
        if not picked: return
        KIT=Path(picked)
    dlg=InsertPanel()
    dlg.choice=None
    dlg.Open(c.DLG_TYPE_MODAL_RESIZEABLE,defaultw=490,defaulth=0)
    if not dlg.choice: return
    try:
        doc=c.documents.GetActiveDocument()
        key,selected,fast=dlg.choice
        obj=doc.GetActiveObject()
        if selected and not obj: raise ValueError('请选一个定位对象，或取消轴心选项')
        where=obj.GetMg().off if selected else None
        c.StopAllThreads()
        place(doc,key,where,fast)
        c.EventAdd()
    except Exception as exc: c.gui.MessageDialog(str(exc))

if __name__=='__main__':
    main()

