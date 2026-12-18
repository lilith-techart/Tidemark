<p align="center"><sub>COASTAL WORLDBUILDING · ENVIRONMENT ART × TECHNICAL ART</sub></p>
<h1 align="center">T I D E M A R K</h1>
<p align="center"><b>Coastal Worlds, Measured.</b><br>热带灯塔聚落 · 逐件制作的建筑语言 · 有据可查的环境研究</p>
<p align="center"><a href="docs/process/13-world-reconstruction.md"><img src="docs/images/world-20261215/ue-boardwalk.jpg" width="1120" alt="UE 角色视角：木栈桥、浅海和远处的灯塔聚落"></a></p>
<p align="center"><sub><b>WORLD RECONSTRUCTION · 2026-12-15</b><br>UE 5.6.1 实际角色视角 · 独立环境研发候选</sub></p>
<p align="center"><a href="https://lilith-techart.github.io/Tidemark/">交互作品集</a> &nbsp; / &nbsp; <a href="docs/process/13-world-reconstruction.md">最新制作与边界</a> &nbsp; / &nbsp; <a href="docs/visual-gallery.md">真实 UE / Blender 档案</a> &nbsp; / &nbsp; <a href="docs/status.md">当前状态</a></p>


[研发总索引](docs/process/15-research-index.md) · [工具研发与验证](docs/process/14-production-tooling.md)

## 世界重构 / From Art Blockout to Playable Space

**构图与路线 → 九个独立场景模块 → GLB 导出与 Blender 回读 → 地面支撑前后对照 → UE 5.6.1 路线检查。**

[看研发工作流、实测边界与图像来源](docs/process/13-world-reconstruction.md)

<table><tr><td width="50%"><img src="docs/images/world-20261215/support-comparison.jpg" alt="Three.js 场景支撑前后对照"><br>同机位看岩脚、柱脚和地面接触</td><td width="50%"><img src="docs/images/world-20261215/ue-route.jpg" alt="UE 鸟瞰检查图与路线叠图"><br>在 UE 中独立核对空间与路线</td></tr></table>

## 2026-12-17 · 可玩原型研发记录 / Playable Prototype

Tidemark 正从环境展示转向验证一段可操控的海岸巡检体验。这条研发线与下方的 Blender 场景档案分开记录，**不将动作预演当作环境验收**。

- **角色与动作：** 完成第三人称巡检员的起跑、转向、停步及前跳预演，并做了正侧面与半速观察。当前展示证据属于 Blender 动作预演，不是 UE 实机录像。
- **可交互道具：** 独立制作了风向校准台样件，将底座、旋钮、风向标与状态标旗拆为独立网格，便于分别绑定操作输入与可见反馈。资产已完成 Blender 回读，尚不等于游戏内联动验收通过。
- **下一步：** 在同一份 UE 工程中验证从进图、移动到操作与反馈的完整流程，再从新打包的游戏录制实际演示。整段路线、校准与主塔联动尚未在本次公开记录中验收。


## 研发迭代图板 / Development Timeline

以下图板由已公开的真实 Blender 研发截图组合展示，按研究阶段排列，并非同机位连续测试，也不代表最终 UE 场景。

<table>
<tr><td width="50%"><img src="docs/images/overnight-20261018/r1-r5-comparison.webp" alt="R1 to R5 rock iteration"><br><b>01 · 岩岛形态迭代 / R1–R5</b></td><td width="50%"><img src="docs/images/settlement-20261019/art-hero.webp" alt="Settlement look development"><br><b>02 · 聚落与建筑布局 / LookDev</b></td></tr>
<tr><td><img src="docs/images/run014/facade.webp" alt="Facade development"><br><b>03 · 建筑工艺 / RUN014</b></td><td><img src="docs/images/run016/foreground.webp" alt="Foreground asset refinement"><br><b>04 · 近景资产深化 / RUN016</b></td></tr>
<tr><td colspan="2"><img src="docs/images/selected-20261105/hero.webp" alt="Selected Blender render"><br><b>05 · 精选视觉 / RUN018</b></td></tr>
</table>

## 制作流程 / Production Pipeline

**空间规划 → 几何建模 → High/Low → UV → Bake → PBR → 场景安装 → 独立回读 → 固定机位评审 → UE 接口研究**

<table><tr><td width="50%"><img src="docs/images/run014/pipeline.webp" alt="High low UV bake samples"><br>建筑与岩石样板 / RUN014</td><td width="50%"><img src="docs/images/run016/pipeline.webp" alt="Foreground asset pipeline"><br>近景资产工艺 / RUN016</td></tr></table>

- [几何与回读验证](docs/process/08-cb-continuous-rock-research.md)
- [建筑样板与烘焙](docs/process/10-run014-environment-craft.md)
- [近景 PBR 工艺](docs/process/11-run016-foreground-pbr.md)
- [真实 UE 接口研究](docs/process/07-world-art-002-real-ue-engineering.md)

本次仅重新组织已有公开图像与脱敏技术摘要，不新增原始资产、私有代码或未审核资料。各阶段的艺术与技术验收边界沿用下方历史记录。

---

## 精选视觉 / 从海港氛围，到可审查的资产工艺

奶油色拱窗、开启百叶、弧面叠瓦、木廊与蓝绿布棚构成聚落语言；前景灯笼、木桶和栈桥引导视线走向灯塔。下方历史精选选自 RUN018 的真实独立重载渲染，仅进行尺寸压缩，没有 AI 重绘或后期修形。

[精选图像、局部与边界](docs/process/12-selected-visuals.md) · [交互展示](https://lilith-techart.github.io/Tidemark/#selected-visual)

<table><tr><td width="60%"><img src="docs/images/selected-20261105/lamp.webp" alt="Actual RUN018 oak lamp post and pier scene detail"><sub>暖灯、木构与码头 / 实际场景局部</sub></td><td width="40%"><img src="docs/images/selected-20261105/roof.webp" alt="Actual curved roof tile material sample from RUN018"><sub>弧面瓦模块 / 工艺研究样板，非最终资产认证</sub></td></tr></table>

**状态截至 2026-11-06：** 精选 RUN018 仍为 **PARTIAL**。RUN024 两套岩体方法均为 **ART FAIL**，未进入建筑安装或 S02 重测。RUN025 已从整岛迭代转向单块 Hero Cliff：真实原生 Sculpt 笔刷、独立保存重载和四视图已执行，但样板仍有大平面与局部团块，**艺术自审 FAIL**，未进入 PBR 或场景安装。RUN023 的413处漏射归零仅是历史局部测量，不能继承为新候选的承托证明。不以射线命中、保存或烘焙成功冒充美术通过。

**公开范围：** 真实场景图片与脱敏说明。原画、私人课程、凭证、模型及 Painter / SpeedTree 原生工程不公开。碰撞、通行、全场景性能及正式 UE 集成未认证。

## 历史 RUN016 / 近景资产与真实 PBR 工艺

[最新成果与局限](docs/process/11-run016-foreground-pbr.md) · [线上展示](https://lilith-techart.github.io/Tidemark/#run016)

灯笼、木桶、栈桥三类资产已执行独立 High / Low / Cage、UV、2048px 高到低烘焙、Painter 材质与原生工程回读，再集成 Blender 并独立重载出图。中景棕榈经过 SpeedTree 原生编辑与场景安装。不是全场景次世代化，也不是已完成 UE 集成。

![RUN016 foreground before after](docs/images/run016/foreground.webp)
![Actual high low UV and bake evidence](docs/images/run016/pipeline.webp)

仍有岛体平台感、岩脚拼缝、背景占位、简单海水与前景植物问题。Human Art 保持 PENDING；完整碰撞、通行与生产性能未测试。只公开审查图片与脱敏说明，不公开原画、课程、模型、Painter / SpeedTree 源文件或内部日志。

## 历史 RUN014 / 让建筑有工艺，让过程有证据

**[进入响应式作品集 ↗](https://lilith-techart.github.io/Tidemark/)** — 同机位 RUN013 / RUN014 滑杆、建筑与登陆接口近景、双样板资产链、不利视角和保留的历史档案。

![Real Blender arched facade and shutters](docs/images/run014/facade.webp)

本轮有可见改善的部分：真实拱窗与开启百叶、石窗台、轻微弧形檐口、门廊支撑、灯塔窗洞，以及局部港口与环境层次。六栋建筑身份、主塔位置和原 Hero 构图保留。

**两件实际制作样板，而非全场景“次世代完成”：** 新建 Village Facade 与 CC0 扫描衍生 Hero Shore Cliff，分别具备 High/Low、UV、真实 Normal / AO / Base Color / Roughness 四类 2048² 烘焙、材质安装及独立回读证据。Blender 是实际使用的生产 DCC，Python 辅助制作和验证；没有人工 Sculpt 笔触或其他软件生产使用的虚假声明。

[查看实际高低模、UV和烘焙图板](docs/images/run014/pipeline.webp) · [公开技术摘要与来源](docs/process/10-run014-environment-craft.md) · [公开派生图哈希](docs/images/run014/manifest.json)

**仍未解决：** Side/Back 人工平台、部分岩脚拼缝、规则棕榈与占位云层、远景和海岸深度。岩石 UV 利用率约28%，抽样仍有少量重叠。保存/重载通过不等于艺术通过，碰撞、通行、完整 UE 集成与生产性能未认证。IMA 本轮身份验证失败，没有取得或编造课程来源。

下一步 RUN015 是近景灯具、木桥、木桶和棕榈的独立资产研究，**计划不等于已完成**。不自动晋级，不发布原始模型、私人原画或课程材料。

---

## 保留历史 / 一座海岛，两种尺度的思考

以下 R5 与 G012 内容属于此前阶段档案；当前精选与研发状态见页首及状态页。

Tidemark 是个人 **环境设计与 Technical Art** 研究：探索灯塔、低层聚落、岩岸与木栈桥如何组成可信的海岛空间，同时建立可追踪的资产检查、保存重载、固定机位评审与保护回归流程。

**美术目标：** 建筑依附岩岛，灯塔保持主导，栈桥形成前景引导线，保留水面留白。  
**工程目标：** 让设计约束、真实几何、测试结果与人工审查之间的关系清晰可查。

这不是已经完成的 AAA 环境，也不是完全自主制作成品的 AI 系统。Agent 辅助执行；工具产出证据；最终美术判断仍属于 Human Review。

## 01 / 先定剪影，再谈细节

![Real Blender R1 versus R5 comparison](docs/images/overnight-20261018/r1-r5-comparison.webp)

**C+B / B2 连续岩核研究。** 在七个规划区域、路线锚点与前低后高关系不变的前提下，分别研究基础岩肩、面流与岸线，再组合有效变化。不是靠增加面数判定自然度。

| 阶段 | 实际研究 | 边界 |
|---|---|---|
| R1 | 定位大三角坡面、规则承载区与岸脚 | 诊断基线 |
| R2 | 基础外侧非均匀岩肩 | Art PARTIAL |
| R3 | 长边与面流调整 | 局部改善，不代表整体自然 |
| R4 | 岸线、水线与连续岩核 | 独立研究 |
| R5 Revision2 | 组合变化、保存与新进程重载、八机位 | Technical PASS / Art PARTIAL |

[交互作品集网站 ↗](https://lilith-techart.github.io/Tidemark/) · [页面源码](docs/index.html) · [公开素材哈希与来源](docs/images/overnight-20261018/manifest.json)

> GitHub Pages 提供响应式页面与 R1/R5 拖动对比；GitHub 文件页保留可审查的 HTML 源码。

## 02 / 保留不好看的角度

![Eight actual Blender camera captures, including adverse views](docs/images/overnight-20261018/r5-eight-views.webp)

原八机位与不利视角一起保留：规则基础面、晶体状折面和水下闭合裙边仍可见，近处岩面也会遮挡原眼高机位。**问题没有被修图隐藏，R5 没有被宣称为美术通过。**

<table><tr><td width="50%"><img src="docs/images/overnight-20261018/r5-back.webp" alt="R5 adverse back view"><sub>BACK / 规则边缘和大面仍需改善</sub></td><td width="50%"><img src="docs/images/overnight-20261018/r5-eye.webp" alt="R5 actual eye-level view with foreground occlusion"><sub>EYE LEVEL / 近面遮挡如实保留</sub></td></tr></table>

## 03 / 把制作过程变成证据

**Human Design → Blender / Python → Geometry QA → Fresh Reload → Fixed-Camera Review → Human Review → UE Integration**

技术步骤及多机位输出已有局部执行证据。**R5 聚落组合、独立重载与建筑 LookDev 研究已完成；Art PARTIAL，Human Art 未通过，UE 集成未执行。**

| 技术问题 | 实现方式 | 证据边界 |
|---|---|---|
| 连续岩核是否成立？ | 连通分量、非流形边、退化面、法线与体积检查 | 有限自交检测不是严格无自交证明 |
| 规划落位是否保持？ | 锁定输入与每候选 511 个规划接触采样 | 不等于真实建筑承载、碰撞或可行走 |
| 保存结果是否可信？ | 独立 Blender 进程回读并核对几何签名 | 岩核重载 PASS 不等于聚落已生成 |
| 改动是否值得保留？ | 固定机位、前后对照、不利视角与美术门禁 | 自动技术 PASS 不能代替 Human Art |

[方法、实测结果与限制 →](docs/process/08-cb-continuous-rock-research.md)

## 04 / 真实 UE 接口研究

<p><a href="docs/process/07-world-art-002-real-ue-engineering.md"><img src="media/process/world-art-002-20261011/wart002-landing-before-after.jpg" width="1120" alt="Actual UE LowerUtility landing before-after and measured interface research"></a></p>

从登陆空隙、木质连接到建筑基础：使用实际 UE Actor、空间测量和独立保存回读。新视觉组件与 Gameplay Collision 分层；**继承路线测试不能认证新视觉结构可行走**。

[UE 接口案例](docs/process/07-world-art-002-real-ue-engineering.md) · [真实工程图板](docs/process/06-real-engineering-boards.md) · [完整历史档案](docs/visual-gallery.md)

## 05 / ROCK × SETTLEMENT — ART DEVELOPMENT · 2026.10.19

![Actual Blender R5 settlement art candidate](docs/images/settlement-20261019/art-hero.webp)

**Blender Settlement Art LookDev — Research Candidate / Art Candidate · Human Review Pending**

在六房与塔体锁定参数、路线锚点、原岩核保持不变的条件下，加入真实檐口、托架、石砌墙基、立面代理和局部木质台阶。三组台阶、两条入口连接候选已有实际几何；六段主路线仍与岩面冲突，未强行建造。门是封闭立面代理，不等于可进入建筑。

[建筑前后图板](docs/images/settlement-20261019/building-board.webp) · [登岛与路线](docs/images/settlement-20261019/access-board.webp) · [失败人眼视角](docs/images/settlement-20261019/human-board.webp) · [技术错误与修正](docs/images/settlement-20261019/technical-board.webp) · [完整说明](docs/process/09-r5-settlement-art.md)

新增 Art_Hero 不替代原固定机位或 G012 UE 主视觉。所有新画面来自 Blender 实际模型；不是 Final UE5 Environment。原八机位和旧失败视角保留；Collision / Walkability NOT CERTIFIED。

## 06 / 历史检查点 · 2026.10.19

| 项目 | 状态 |
|---|---|
| G012 | Retained visual baseline，未 canonical promotion |
| R5 岩核 / 独立重载 / 原八机位 | 已有真实技术证据 / Technical PASS |
| R5 岩体自然度 | Art PARTIAL / Human Review PENDING |
| 六房 + TowerProxy 组合 | 已生成并独立重载；建筑深化候选 Art PARTIAL / Human PENDING |
| 混元海岸绞盘研究 | **未提交**；余额与计费模式待核验，无资产展示 |
| 正式 UE 场景、Gameplay | 本轮未修改 |
| 下一里程碑 | Human 审查建筑语言、局部连接与不利视角；不自动 UE 集成 |

## About the work

个人工作围绕空间设计、Blender/Python 几何流程、UE 场景接口、自动化验证与证据整理展开，Agent 辅助编码和执行。EngineeringGuard / RestrictToolbag 展示的是**项目集成与使用**，不冒称独立原创通用产品。

本仓库是精选 Showcase，不包含完整 UE 工程、私有日志、凭据或未审查的第三方源资产。原始 governed concept 未确认公开权利，故不发布原画。新增模型图像为真实 Blender 输出，无 AI 生图替代工程截图。

**工具：** Unreal Engine 5.6.1 · Blender 2.93.18 · Python · FBX · Git · Agent-assisted QA  
**研究方向：** Environment Art · Technical Art · Reproducible Digital Design

<p align="center"><sub>Technical evidence is not art approval. Human Art PENDING · No canonical promotion.</sub></p>
