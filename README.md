# 艾恩葛朗特 · UE5 场景研究

**作者 [aib-abc](https://github.com/aib-abc)**　·　Unreal Engine 5.6.1　·　Blender 5.2　·　非官方、非营利学习项目

从浮游城外墙到湖边的双人露台，这个项目用四个独立场景研究《刀剑神域》艾恩葛朗特篇的建筑比例、色彩与光照。可以直接在 UE5 中切换机位、修改材质与灯光，也可以在 Blender 里拆开建筑构件，查看它们如何生成。

[下载完整工程](https://github.com/aib-abc/aincrad-ue5/releases/download/v1.0.0/Aincrad-UE5.6.1-v1.0.0.zip)　·　[下载离线画册](https://github.com/aib-abc/aincrad-ue5/releases/download/v1.0.0/Aincrad-Gallery-v1.0.0.zip)　·　[版本说明与校验值](https://github.com/aib-abc/aincrad-ue5/releases/tag/v1.0.0)　·　[权利与反馈](NOTICE.md)

[![UE5 实际渲染总览。左上浮游城，右上起始之镇，左下湖畔木屋，右下青焰大厅。](Renders/场景总览.png)](Renders/场景总览.png)

## 看场景

下表的机位链接可直接打开对应的 2560 × 1440 原始 PNG。全部 16 张图由 UE5 编辑器使用 Lumen 硬件光追输出。

| 场景与建模说明 | 主要构件 | 机位 01 | 机位 02 | 机位 03 | 机位 04 |
| --- | --- | --- | --- | --- | --- |
| [浮游城](01_Castle/README.md) | 百层环壁、红玉宫、外伸长桥与倒悬基岩 | [全景](Renders/01_Castle/01.png) | [红玉宫](Renders/01_Castle/02.png) | [外环与悬桥](Renders/01_Castle/03.png) | [苍穹俯视](Renders/01_Castle/04.png) |
| [第一层 · 起始之镇](02_Town/README.md) | 四面钟、转移门、放射状铺地和拱廊 | [转移门广场](Renders/02_Town/01.png) | [中庭俯瞰](Renders/02_Town/02.png) | [四面钟](Renders/02_Town/03.png) | [星盘](Renders/02_Town/04.png) |
| [第二十二层 · 湖畔木屋](03_Cabin/README.md) | 原木屋、屋瓦、露台、泊船与杉林 | [林间石径](Renders/03_Cabin/01.png) | [湖上归来](Renders/03_Cabin/02.png) | [双人露台](Renders/03_Cabin/03.png) | [湖心远望](Renders/03_Cabin/04.png) |
| [第七十四层 · 迷宫区](04_Labyrinth/README.md) | 兽纹门、双排蓝焰、黄铜星盘和后殿 | [青焰之厅](Renders/04_Labyrinth/01.png) | [守门兽纹](Renders/04_Labyrinth/02.png) | [黄铜星盘](Renders/04_Labyrinth/03.png) | [后殿印记](Renders/04_Labyrinth/04.png) |

## 工程特点

- **同一模型，两种编辑方式**　模型源文件保留细分物件，UE5 端将重复构件归并为 39 组建筑与环境网格，共 2,356,575 个源三角面。中间文件包含二进制 FBX 和相机、材料、灯光数据。
- **可复查的机位与照明**　每个关卡有四台命名相机，共 51 盏场景灯，另设室外天光。DX12、SM6、Lumen 全局光照与反射、硬件光追和光追阴影已配置。出图时的设置、文件名和 SHA-256 校验值见[渲染清单](Renders/manifest.json)。
- **可离线浏览**　画册使用本地图片，无需后端服务。可用方向键对比同一地点的不同视角，或在四个场景之间切换。

## 快速开始

### 只看画面

解压离线画册或完整工程，保持 `场景画册.html` 和 `Renders` 在同一目录。双击 HTML 文件，使用 **← / →** 翻页、**↑ / ↓** 切换相同序号的场景、**1–4** 直达对应场景。单击大图查看原图。GitHub 网页中的 HTML 文件显示源代码，请在本机解压后打开。

### 在 UE5 中编辑

1. 安装 [Unreal Engine](https://www.unrealengine.com/zh-CN/download) 5.6.1，解压完整工程，或在终端克隆仓库。
   ```sh
   git clone https://github.com/aib-abc/aincrad-ue5.git
   ```
2. 双击 [UE5/Aincrad.uproject](UE5/Aincrad.uproject)，首次启动时等待着色器编译。Windows 下也可使用 `打开UE5工程.cmd`，脚本优先读取 `AINCRAD_EDITOR`，其次尝试 D 盘的 UE 5.6 和系统文件关联。
3. 在内容浏览器的 **Content → Aincrad → Maps** 中选择 `L_01_Castle`、`L_02_Town`、`L_03_Cabin` 或 `L_04_Labyrinth`。默认进入浮游城。
4. 在世界大纲的 **Cameras** 中右键 `CAM_01`，选择 **Pilot（驾驶）**。按 **G** 隐藏编辑器图标，按 **Shift + Ctrl + P** 退出驾驶。自由视图的焦距可能与画册不同。
5. 展开 **Architecture** 和 **Lighting** 调整建筑、灯光、雾与曝光。材质实例在各场景的 **Materials** 文件夹内。更多操作见[使用说明](使用说明.md)。

### 修改模型与复渲

四个编号目录分别包含同名 `.blend` 文件及 `source/` 建模脚本。用 Blender 5.2 打开即可编辑模型。源文件修改后不会自动同步到现有 UE 资产。

下列 PowerShell 命令在仓库根目录执行。示例只输出浮游城第一台相机。批量出图会写入同名 PNG、更新光照并保存关卡，请先复制工程。

```powershell
$env:AINCRAD_EDITOR = 'D:\Epic Games\UE_5.6\Engine\Binaries\Win64\UnrealEditor-Cmd.exe'
& .\Tools\editor.ps1 publish '01' editor 2560 '01'
```

将两个 `'01'` 分别改成 `all` 可渲染全部场景与机位。命令行渲染使用 `UnrealEditor-Cmd.exe`，可视启动脚本使用 `UnrealEditor.exe`。切换用途时请同步调整或清除该环境变量。

## 运行环境

| 用途 | 本项目使用的环境 |
| --- | --- |
| 查看离线画册 | 支持本地 HTML、JavaScript 和 PNG 的现代浏览器 |
| 修改 UE 工程及硬件光追出图 | Windows 64 位、UE 5.6.1、DirectX 12、Shader Model 6，实测使用 NVIDIA GeForce RTX 4060 Laptop GPU，8 GB 显存 |
| 编辑源模型 | [Blender 5.2](https://www.blender.org/download/)，建模脚本使用 Blender 内置 Python |
| 校验工程与成图 | Python 3.9+ 和 Pillow，安装后在根目录运行 `python Tools/check.py`。部分生成工具还需要 NumPy |

完整包是可编辑的静态场景工程。离线画册可独立运行，无需安装游戏或编辑器。未制作独立游戏 EXE、人物、战斗交互、百层内部空间或跨楼层通行。各区域按镜头单独取景，建筑背面、尺寸和部分纹样根据公开参考资料推定。

## 许可、声明与侵权反馈

本项目由 **aib-abc** 制作，面向非营利学习交流，与原作方和引擎厂商无隶属或背书关系。作者有权授权的原创代码采用 [MIT License](LICENSE)，项目的非营利定位不限制 MIT 代码许可。作品设定、模型、纹理、截图与第三方素材不随代码授权，相关版权和商标归各自权利人所有。请自行确认二次使用所需的权利。

工程按现状提供，不保证适合特定用途。详见[许可边界与免责声明](NOTICE.md)。如有侵权疑问，请[提交版权反馈](https://github.com/aib-abc/aincrad-ue5/issues/new)，注明文件路径、原作或权属依据与处理诉求。请勿公开个人证件和私密材料。
