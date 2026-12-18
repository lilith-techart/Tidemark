# Tidemark 研发总索引 / R&D Index

Tidemark 是一项独立的海岸世界与技术美术研究。这里按工作线整理可公开的方法和证据，区分历史样板、候选场景、工具实测与尚未打通的接口。

| 工作线 | 可复用的方法 | 公开记录与边界 |
|---|---|---|
| 岩岛与岸线 | 先锁路线和地形承载区，再调整岩核、岩肩、面流及水线；保留不利机位 | [地质原型](01-geology-prototypes.md) · [模块化岩体](02-modular-rock-research.md) · [连续岩核](08-cb-continuous-rock-research.md)。回读和射线通过不等于美术通过 |
| 聚落与建筑 | 先定高差、空间分区和塔楼剪影，再做立面、檐口、门廊、台阶、建筑接地 | [聚落方案](09-r5-settlement-art.md) · [建筑资产工艺](10-run014-environment-craft.md) |
| 近景资产与材质 | 高低模、UV、Cage 烘焙与 PBR；按栈桥、灯笼、木桶、植物等分类验收 | [近景工艺](11-run016-foreground-pbr.md) · [历史精选画面](12-selected-visuals.md)。局部资产流程不等于全场景完成 |
| 跨工具场景组装 | Three.js 作布局与固定机位迭代；GLB 分模块交换；Blender 做米制可编辑总装与回读；UE 单独做场景接入和水体 | [世界重构](13-world-reconstruction.md)。UE 水体不由 GLB 复现 |
| 运行时与空间验证 | 视觉件与通行碰撞分离，区分鸟瞰路线叠图、UE 实际角色相机、性能测试三类证据 | [UE 接口](07-world-art-002-real-ue-engineering.md) · [工程图板](06-real-engineering-boards.md) · [候选路线与实景](13-world-reconstruction.md)。单条跑过不代表全岛可通行 |
| 角色与交互道具原型 | 起跑、转向、停步与跳跃做正侧面和半速观察；校准台拆底座、旋钮、风向标与标旗，分别验证转轴和状态 | [公开原型记录](../../README.md)。Blender 预演与独立道具回读不是 UE 联动验收 |
| 工具与证据 | 场景账本、差异比较、模型承托复核、独立回读和版本验证 | [工具研发与验证](14-production-tooling.md) |
| 人工美术评审 | 脚本检查与美术审查分开，失败样板保留并作为后续迭代基线 | [证据标准](04-technical-evidence.md) · [历代场景图集](../visual-gallery.md) |

范围：只发布独立 Tidemark 可公开的记录。实验分支、私有源代码、引擎工程、原始资产、内部日志及未公开项目不随这份索引发布。

## 可运行复现样板

[岩岸、栈桥与灯塔：Blender 生成、固定机位与独立回读](../../examples/coast-to-lighthouse/)
