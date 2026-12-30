# AI 角色库 · 大冰的小屋

给一位角色定下五官、发型和衣着，再让他走进不同的镜头。可以直接在浏览器里挑图，也可以让 Codex 按一句话检索素材，交付编号、参考图和可再次导入的配方。

**[下载完整安装包 · 1.6 GB](https://github.com/tianxingw881-max/ai-character-library-dabingdexiaowu/releases/download/v1.0.0/ai-character-library-dabingdexiaowu.zip)**　·　[图文实操](docs/guide.md)　·　[示例配方](docs/rain.json)　·　[技能说明](SKILL.md)　·　[分包校验表](assets/manifest.json)

![在角色库里挑选驼色风衣、组装人像和动作，右侧查看提示词](docs/03-recipe.jpg)

## 先试一场戏

> 用 $ai-character-library-dabingdexiaowu 给我搭配一位 30 岁的虚构男主角。窄长脸、黑色纹理卷发、清瘦，穿驼色风衣，在雨后的街口迎着晨光走来。给我四张参考图、电影剧照提示词和可以导入的 JSON 配方。

![从左至右为人脸、体型、衣着和行走姿态，这是参考拼图](docs/05-reference.png)

这是从网页实际导出的参考拼图。让图像工具只取第一张的脸和发型、第二张的比例、第三张的衣服、第四张的姿势。成片中只需出现一个人。页面本身不调用生图服务。

想复现这套造型，打开图库，在右侧「已存配方」旁点「导入」，选择仓库内的 `docs/rain.json`。换场景时保留前三项，替换动作，再另存为第二镜。[查看逐步操作和第二镜示例](docs/guide.md)

## 安装完整版

1. 在 [Releases](https://github.com/tianxingw881-max/ai-character-library-dabingdexiaowu/releases/tag/v1.0.0) 的 Assets 中下载 **ai-character-library-dabingdexiaowu.zip**，完整解压。请登录有权限的账号。绿色 Code 菜单里的 Download ZIP 和自动生成的 Source code 仅含脚本、教程与校验表，不包含图库。安装包内的使用说明以本页下载方式为准。
2. 将包含 `SKILL.md` 的文件夹命名为 `ai-character-library-dabingdexiaowu`，放在 `~/.codex/skills/` 下。不要把分包单独移走。只使用浏览器时可放在任意目录。
3. 在该文件夹中执行 `python3 scripts/unpack.py`。需要 Python 3.9 或更新版本，无需第三方依赖。脚本依次校验 84 个分包并解包到 `assets/library/`，完成后会打印入口路径。已解包时再次运行会直接显示入口。请为下载、解压和使用预留约 6 GB 空间。
4. 本地图文手册可双击 `docs/guide.html` 阅读。双击 `assets/library/index.html`。使用 Codex 时新开会话，输入上方示例即可。首次使用技能检索时也会自动解包。

下载文件大小为 1,722,419,807 字节。需要校验完整性时，对照完整包的 SHA-256 摘要。

```text
f87b2c15fe9f7b74948bd2f5986949669e66ee496e175592fc79d861e39cda46
```

已登录 GitHub CLI 的 macOS 或 Linux 用户也可以在空目录执行以下命令。若已安装，请先备份原有版本。

```sh
gh release download v1.0.0 -R tianxingw881-max/ai-character-library-dabingdexiaowu -p ai-character-library-dabingdexiaowu.zip
unzip -n ai-character-library-dabingdexiaowu.zip -d ~/.codex/skills
cd ~/.codex/skills/ai-character-library-dabingdexiaowu
python3 scripts/unpack.py
python3 scripts/cast.py --kind 人像 --stats
```

## 这套库有多少素材

| 类别 | 女生 | 男生 | 合计 | 用途 |
| --- | ---: | ---: | ---: | --- |
| 人脸与发型 | 1,515 | 91 | **1,606** | 五官比例、发型轮廓、表情 |
| 服装穿搭 | 3,197 | 3,598 | 6,795 | 单品、颜色、层次 |
| 姿势动作 | 1,439 | 1,452 | 2,891 | 动作、视角、重心 |
| 角色三视图 | 990 | 13 | 1,003 | 统一正侧背造型 |
| 身材体型 | 8 | 80 | 88 | 身体比例与轮廓 |
| 索引合计 | 7,149 | 5,234 | **12,383** | 按素材条目统计 |

**全部 1,606 张人像原图及对应预览都随包保存。** 同一角色的不同角度和表情分别计数。3,202 张已下架卡通头像不在包内。服装中有 1,760 条原本就是联网引用，离线不可看，来源站失效也会影响显示。服装和体型中保留原有的示意图。

![选择女生并保留全部年龄查看 1515 张人像](docs/06-women.jpg)

找女生时先选「女生 → 人脸与发型 → 全部年龄」。其中 1,499 张原库人像未标注年龄，选择某个年龄段后会被过滤。已标注的年龄为角色设定，服饰、动作和体型可跨年龄使用。

| 人像设定 | 18–24 | 25–34 | 35–44 | 45–59 | 60 及以上 | 未标注 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 女生 | 4 | 4 | 1 | 3 | 4 | 1,499 |
| 男生 | 28 | 31 | 28 | 2 | 2 | 0 |

## 直接交给 Codex 的三种任务

- **选角**　“从女生库里找 6 张短发候选，包含未标年龄的图。按刘海、下颌轮廓和发尾比较，给我原图与编号。”
- **换镜头**　“保留雨后街口配方的脸、身材和衣服，把动作改为低头整理袖口，地点换到咖啡馆屋檐下。另存一份配方。”
- **三视图**　“选一位 45–59 岁的女性角色，花白波波头、深蓝羊毛外套。输出正面、侧面、背面统一比例的三视图提示词。”

## 命令行查找与导出

在技能根目录执行。脚本默认排除联网和敏感条目，可检索 9,165 条。网页还会按视角合并动作，因此显示数可能不同。

```sh
python3 scripts/cast.py --sex 女 --kind 人像 --query 短发 --limit 6
python3 scripts/cast.py --sex 女 --age 56 --kind 人像
python3 scripts/cast.py --kind 穿搭 --query 风衣
python3 scripts/cast.py --pick studio-m4 studio-body1 studio-wear3 studio-act9 --style 电影剧照 --scene '雨后清晨，街口逆光，全身入镜' --out shot01.json
```

每类最多选一个编号。导出不会覆盖已有配方。用 `--library` 指定兼容的图库目录，或用 `--library bundle` 强制读取随包版。JSON 记录编号和参数，跨设备时需使用含相同编号的图库。网页导入后会根据配方重新生成文字。

## 来源与保存

人像来自造型室 AI 原创素材与 [原库 AI 人像](https://ai-portrait-gallery.pages.dev/)。其他素材包含原创服装示意、人台、原库穿搭与动作、动捕渲染及角色卡。解包后可在「搭配与创作说明」和单张详情中核对来源。请保留来源信息，使用或分享前核对相关使用条件。此仓库用于个人创作，未将第三方素材统一授权给他人。

浏览器收藏和配方保存在本机，换设备前请导出 JSON。仓库未收录旧实拍备份、个人收藏、用户生成的成片或账号凭据。
