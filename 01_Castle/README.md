# 艾恩葛朗特 · 浮游城全景

[打开 Blender 5.2 模型](01_Castle.blend)　[主机位](../Renders/01_Castle/01.png)　[红玉宫](../Renders/01_Castle/02.png)　[外环与悬桥](../Renders/01_Castle/03.png)　[俯视](../Renders/01_Castle/04.png)

浮游城取景参考[浮游城全景图](https://di.gameres.com/attachment/forum/202106/10/095429kt4ebg40y99uudbj.jpg)，结合[艾恩葛朗特篇](https://www.swordart-online.net/aincrad/story/?no=08)的背景设定。以中央塔体的相对高度、环壁收分、外伸长桥与倒悬轮廓确定主要比例。没有原作三视图，红玉宫背面、桥梁数量、分层和雕饰图案均为推定。

镜头按远景模型布置。100 层环壁由 10 段几何构成，按层次分组，便于改造。主体底部半径约 111 个场景单位，最远的栈桥向外伸至约 292 个场景单位。这里只表现浮游城外观，未建百层室内空间。四个关卡独立取景，各层场景没有按同一比例嵌进浮游城。

Blender 工程保留独立的薄云、天气节点、噪波金属与合成器。UE5 的穹顶为天空和下方云海分别设置贴图坐标，在地平线处混合。近处的薄云和城底云层由单独的半透明网格组成，可在世界大纲的 Lighting → Clouds 中调整。上方四个链接对应 UE5 机位成图。

运行 `source/castle.py` 可以重建 Blender 模型。保存前请为自己修改过的同名文件留好副本。
