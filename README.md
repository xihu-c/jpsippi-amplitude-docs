# docs/ 索引

## 第一层看血统，第二层看内容

血统回答"能不能当依据"，内容回答"去哪找"。

| 目录 | 血统 | 装什么 |
|---|---|---|
| `requirements/` | 人的裁定 | 必须满足的约定及其作用域。**可据以改代码** |
| `physics/` | 人的文档 | 物理原理与推导。可作为理论依据 |
| `paper/` | 人的文档 | 论文附录（tex） |
| `tools/` | 工具说明 | 怎么跑、产物长什么样 |
| `ai/design/` | AI 产出 | 设计与实现说明。生效，但结论要对照代码核 |
| `ai/devlog/` | AI 产出 | 开发日志：代码改动的批次记录。过程文档，可按批删除 |
| `ai/runlog/` | AI 产出 | 运行日志：实验设计、读数、结论。过程文档 |
| `ai/notes/` | AI 产出 | 脑洞与讨论备忘。**未经核验，不得据以改代码** |
| `ai/handover/` | AI 产出 | 跨会话交接 |

## 文档等级制度

- `requirements/`：**人审定过的**。它写什么就是什么。
- `physics/`、`tools/`：**人读过的**。程序开发中应予以采信；遇到与程序体不兼容的地方应及时报告。
- `ai/`：**绝对不能作为开发时的依据**。它往往代表一时的结果和设计，且有可能是 AI 抽风的产物。

`ai/` 里的东西要生效，必须有人把它写进 `requirements/` 或代码里；在那之前它只是记录，不是依据。

`physics/` 的准入门槛：那里只放**给人看的**文档。AI 写的报告一律进 `ai/`；只有用户明确要求"写一篇给人看的"，才放进 `physics/`。

## 入口

**参数表**：旧版 `docs/physics/amplitude-parameters.md`；新版 `docs/physics/amplitude-parameters-june2026.md`

**CP 模型**：`docs/ai/design/cp_uni.md`（设计）、`docs/ai/design/cp_null_test.md`（零检验与分辨能力）、
`docs/ai/design/cp_parameterizations.md`（五种实现的参数化对照、δ 语义与审查清单）、
`docs/ai/design/interference_cp_observable.md`（fit fraction 的干涉结构，以及 $\chi$、形状重叠与两侧 CP 判据的原理）

**标度与相位参考**：`docs/requirements/scale-reference.md`（`N1535_p1p1` 固定 1+0i 的约定与作用域）；为什么这里必须钉一个参考，见 `docs/ai/design/scale_phase_observability.md`（解释性阅读，非依据）

**跑次编排**：`docs/tools/fit_strategy.md`（随机起点扫描、择优判据、失败重试；不改代码）

**拟合输出格式**：`docs/tools/fit_output.md`

**func 文件工具**：`docs/tools/func_tools.md`
