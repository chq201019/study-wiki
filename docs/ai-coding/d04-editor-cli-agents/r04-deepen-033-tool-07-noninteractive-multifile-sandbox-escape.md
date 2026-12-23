---
title: "深化：Windsurf 配置实录：非交互批量与多文件补丁实战（电量计均衡）——沙箱逃逸检查"
description: "沙箱逃逸检查：对象 Windsurf 的非交互批量与多文件补丁实战，补权限实测、失败回退、成本耗时与选型清单（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡", "bms-gauge"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d04-editor-cli-agents/r04-033-tool-07-noninteractive-multifile.md"
fact_card: true
sources:
  - "Windsurf 文档 · https://docs.windsurf.com/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Windsurf 定价 · https://windsurf.com/pricing · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Model Context Protocol 规范 · https://modelcontextprotocol.io/specification · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Claude Code 文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Windsurf 配置实录：非交互批量与多文件补丁实战（电量计均衡）——沙箱逃逸检查

面对「深化：Windsurf 配置实录：非交互批量与多文件补丁实战（电量计均衡）——沙箱逃逸检查」，可靠做法是先固定对象、版本与证据，再讨论工具或模型选择；以下围绕「沙箱逃逸检查：对象 Windsurf 的非交互批量与多文件补丁实战，补权限实测、失败回退…」展开。本页记录 D04-deepen-033：验收命令 `git diff --check && idf.py set-target esp32s3 && idf.py build`，通过标准为「逐项核对 Windsurf 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…」，核验日期 2026-12-16。

## 输入与约束锚点：深化：Windsurf 配置实录…（D04-deepen-033）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Windsurf（AI 编辑器 / 代理 IDE · Windsurf (原 Codeium)） · 记录 D04-deepen-033 |
| 主题焦点 | 沙箱逃逸检查：对象 Windsurf 的非交互批量与多文件补丁实战，补权限实测、失败回退、成本耗时与选型清单 · 记录 D04-deepen-033 |
| 关键参数/锚点 | 版本：2026-12 当前版本；命令：Cascade 面板快捷键 Ctrl+L（Windows/Linux）/Cmd+L（macOS）；Ctrl+I 内联编辑；终端命令 windsurf .…；计费口径：Free 档含基础补全与额度… · 记录 D04-deepen-033 |
| 寄存器/事实/环境 | 许可：专有商业软件（Windsurf 服务条款）；客户端闭源。；权限：Cascade 默认询问终端命令与文件写入，可设置 allow/deny 列表与终端安全模式；支持工作区规则与…；上下文：上下文来自代码库索引、Cascade 会话与 Memories；模型窗口决定单轮上限，长任务可新建会话并携带摘要… · 记录 D04-deepen-033 |
| 主验证命令 | `git diff --check && idf.py set-target esp32s3 && idf.py build` · 记录 D04-deepen-033 |
| 验收指标 | 逐项核对 Windsurf 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期（D04-deepen-033） · 记录 D04-deepen-033 |
| 适用版本/核验日期 | 2026-12 当前版本；核验日期：2026-12-16；核验日期：2026-12-16 · 记录 D04-deepen-033 |

## 事实与参数记录（D04-deepen-033）

- **事实 1：** 工具身份：Windsurf 属于AI 编辑器 / 代理 IDE，厂商 Windsurf (原 Codeium)，适用版本 2026-12 当前版本（D04-deepen-033）（补充：见「深化：Windsurf 配置实录：非交互批量与多文件补丁实战（电量计均衡）——沙箱逃逸检查」）
- **事实 2：** 计费事实：Free 档含基础补全与额度；Pro 约 15 美元/月、Teams 约 30 美元/用户/月、Enterprise 按席位报价，按 credit/请求计量，以官网为准（D04-deepen-033）（补充：见「深化：Windsurf 配置实录：非交互批量与多文件补丁实战（电量计均衡）——沙箱逃逸检查」）
- **事实 3：** 许可事实：专有商业软件（Windsurf 服务条款）；客户端闭源（D04-deepen-033）（补充：见「深化：Windsurf 配置实录：非交互批量与多文件补丁实战（电量计均衡）——沙箱逃逸检查」）
- **事实 4：** 数据条款：个人档数据是否用于训练依隐私设置与条款；Teams/Enterprise 提供数据隔离、零留存选项与审计，需企业协议确认（D04-deepen-033）（补充：见「深化：Windsurf 配置实录：非交互批量与多文件补丁实战（电量计均衡）——沙箱逃逸检查」）
- **事实 5：** 上下文限制：上下文来自代码库索引、Cascade 会话与 Memories；模型窗口决定单轮上限，长任务可新建会话并携带摘要（D04-deepen-033）（补充：见「深化：Windsurf 配置实录：非交互批量与多文件补丁实战（电量计均衡）——沙箱逃逸检查」）
- **事实 6：** 平台与模型：macOS、Linux、Windows；模型含 OpenAI、Anthropic、Google 等与自动路由；提供 JetBrains/VS Code 插件与…（D04-deepen-033）（补充：见「深化：Windsurf 配置实录：非交互批量与多文件补丁实战（电量计均衡）——沙箱逃逸检查」）
- **事实 7：** 命令示例：`Cascade 面板快捷键 Ctrl+L（Windows/Linux）/Cmd+L（macOS）；Ctrl+I 内联编辑；终端命令 windsurf . 打开项目`（D04-deepen-033）（补充：见「深化：Windsurf 配置实录：非交互批量与多文件补丁实战（电量计均衡）——沙箱逃逸检查」）
- **事实 8：** 权限与沙箱：Cascade 默认询问终端命令与文件写入，可设置 allow/deny 列表与终端安全模式；支持工作区规则与 .windsurfrules（D04-deepen-033）（补充：见「深化：Windsurf 配置实录：非交互批量与多文件补丁实战（电量计均衡）——沙箱逃逸检查」）
- **事实 9：** 补充配置事实：支持 Memories、Rules、Workflows 与 MCP；多文件编辑在 Cascade 中以 diff 预览确认；场景电量计与电池均衡：SAADC 通道与增益配置、ADC 序列、库仑计中断/计数、均衡 GPIO 掩码与温度采样通道（D04-deepen-033）（补充：见「深化：Windsurf 配置实录：非交互批量与多文件补丁实战（电量计均衡）——沙箱逃逸检查」）
- **事实 10：** 官方来源：Windsurf 文档 https://docs.windsurf.com/；核验日期 2026-12-16（D04-deepen-033）（补充：见「深化：Windsurf 配置实录：非交互批量与多文件补丁实战（电量计均衡）——沙箱逃逸检查」）

## 场景拆解与适用边界：深化：Windsurf 配置实录…（D04-deepen-033）

「深化：Windsurf 配置实录：非交互批量与多文件补丁实战（电量计均衡）——沙箱逃逸检查」的讨论对象是 Windsurf（AI 编辑器 / 代理 IDE · Windsurf (原…，验收锚点为 `git diff --check && idf.py set-target esp32s3…`；本文把操作顺序、事实来源与反例放在同一页便于复核。

团队复用时，把 tool-07-noninteractive-multifile-sandbox-escape 对应的任务书、反例与检查清单放入模板库，并在设计评审或合并前核对 Cascade 默认询问终端命令与文件写入，可设置 allow/deny 列表与终端安全模式……、个人档数据是否用于训练依隐私设置与条款；Teams/Enterprise 提供数据隔离…… 与成本口径计费口径：Free 档含基础补全与额度；Pro 约 15 美元/月、Teams 约…；按任务记录调用量…，避免同类问题在 Windsurf（AI 编辑器 / 代理 IDE · Windsurf (原… 上重复出现。

场景补充（tool-07-noninteractive-multifile-sandbox-escape）：对象为 Windsurf（AI 编辑器 / 代理 IDE · Windsurf (原…，当前核验版本与日期是 2026-12 当前版本；核验日期：2026-12-16。执行时只开放必要目录与工具，敏感数据先脱敏，预算按计费口径：Free 档含基础补全与额度；Pro 约 15 美元/月、Teams 约…；按任务记录调用量… 记录（D04-deepen-033）（补充：见「深化：Windsurf 配置实录：非交互批量与多文件补丁实战（电量计均衡）——沙箱逃逸检查」）。

## 操作要点（8 条）（D04-deepen-033）

1. **范围与完成定义。** 「深化：Windsurf 配置实录：非交互批量与多文件补丁实战（电量计均衡）——沙箱逃逸检查」的第一项约束是写清目标与禁止项：只围绕沙箱逃逸检查：对象 Windsurf 的非交互批量与多文件补丁实战，补权限实测、失败回退… 交付可复查改动，任何范围外优化另开任务并留存基线。记录 D04-deepen-033 的对象为 Windsurf（AI 编辑器 / 代理 IDE · Windsurf (原…，范围为 Windsurf 的非交互批量与多文件补丁实战与电量计与电池均衡项目落地。
2. **输入证据与上下文。** 把 Windsurf 文档的官方章节与本地命令输出放在同一证据目录，按 Windsurf（AI 编辑器 / 代理 IDE · Windsurf (原… 的版本过滤；与沙箱逃逸检查：对象 Windsurf 的非交互批量与多文件补丁实战，补权限实测、失败回退… 无关的长日志先裁剪成带路径的索引。本页输入标识 tool-07-noninteractive-multifile-sandbox-escape，来源锚点 Windsurf 文档，禁止噪声旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图。
3. **事实参数与口径。** 核对参数时同时记录数值、单位与测试条件：版本：2026-12 当前版本；命令：Cascade 面板快捷键 Ctrl+L（Windows/Linux）/Cmd+L…；寄存器/配置项按许可：专有商业软件（Windsurf 服务条款）；客户端闭源（补充：见「深化：Windsurf 配置实录：非交互批量与多文件补丁实战（电量计均衡）——沙箱逃逸检查」）。；权限：Cascade 默认询问终端命令与文件写入，可设置 allow/deny 列表与终端安全模式… 逐位确认复位值、只读属性与写 1 清除语义（补充：见「深化：Windsurf 配置实录：非交互批量与多文件补丁实战（电量计均衡）——沙箱逃逸检查」）。核验口径 D04-deepen-033：参数版本：2026-12 当前版本；命令：Cascade 面板快捷键 Ctrl+L（Windows/Linux）/Cmd+L…；手册依据 2026-12 当前版本；核验日期：2026-12-16。
4. **执行步骤与复现。** 把复现命令写成脚本并固定顺序：`Cascade 面板快捷键 Ctrl+L（Windows/Linux）/Cmd+L（macOS）` 采集基线，修改后执行 `git diff --check && idf.py set-target esp32s3…` 比较修复前后输出，失败则回退到上一可复现点（补充：见「深化：Windsurf 配置实录：非交互批量与多文件补丁实战（电量计均衡）——沙箱逃逸检查」）。步骤记录 D04-deepen-033：基线命令 Cascade 面板快捷键 Ctrl+L（Windows/Linux）/Cmd+L（macOS），验证命令 git diff --check && idf.py set-target esp32s3…。
5. **验证方法与通过标准。** 验证证据必须覆盖逐项核对 Windsurf 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…：保留官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-deepen-033），口头“应该可以”不算通过；命令输出、测试计数、寄存器读回或波形才是验收依据（补充：见「深化：Windsurf 配置实录：非交互批量与多文件补丁实战（电量计均衡）——沙箱逃逸检查」）。通过标准（D04-deepen-033）：逐项核对 Windsurf 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…；证据形态官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-deepen-033）（补充：见「深化：Windsurf 配置实录：非交互批量与多文件补丁实战（电量计均衡）——沙箱逃逸检查」）。
6. **失败模式与纠偏。** 「深化：Windsurf 配置实录：非交互批量与多文件补丁实战（电量计均衡）——沙箱逃逸检查」的风险清单至少包含 Cascade 默认询问终端命令与文件写入，可设置 allow/deny 列表与终端安全模式……；纠正方式是在最小复现中复现该风险、修复后补回归断言并保留失败日志。反例记录（D04-deepen-033）：Cascade 默认询问终端命令与文件写入，可设置 allow/deny 列表与终端安全模式……；次级风险个人档数据是否用于训练依隐私设置与条款；Teams/Enterprise 提供数据隔离……（补充：见「深化：Windsurf 配置实录：非交互批量与多文件补丁实战（电量计均衡）——沙箱逃逸检查」）。
7. **权限数据与成本边界。** 把权限、脱敏与预算检查写入任务书与 hooks 门禁；不可逆操作（eFuse、量产烧录、写保护、签名密钥使用）必须人工确认并留痕（补充：见「深化：Windsurf 配置实录：非交互批量与多文件补丁实战（电量计均衡）——沙箱逃逸检查」）。边界记录（D04-deepen-033）：个人档数据是否用于训练依隐私设置与条款；Teams/Enterprise 提供数据隔离、零留存选项与审计……；成本口径计费口径：Free 档含基础补全与额度；Pro 约 15 美元/月、Teams 约…；按任务记录调用量…（补充：见「深化：Windsurf 配置实录：非交互批量与多文件补丁实战（电量计均衡）——沙箱逃逸检查」）。
8. **归档复查与迁移。** 跨芯片、SDK、模型或工具版本迁移前，重跑 `git diff --check && idf.py set-target esp32s3…` 与关键边界样例，确认 Windsurf 事实卡九项字段（价格/许可/数据/限制/平台/命令/权限/版本/来源）落表并可复核… 未退化后再切换并保留回滚路径。复查安排（D04-deepen-033）：下次重跑 git diff --check && idf.py set-target esp32s3… 并更新 2026-12 当前版本；核验日期：2026-12-16（补充：见「深化：Windsurf 配置实录：非交互批量与多文件补丁实战（电量计均衡）——沙箱逃逸检查」）。

### 非交互批量与多文件补丁实战实操示例：Windsurf（D04-deepen-033）

```bash
# 记录 D04-deepen-033｜工具：Windsurf｜适用版本：2026-12 当前版本
# 1) 核对版本与非交互命令行入口
Cascade 面板快捷键 Ctrl+L（Windows/Linux）/Cmd+L（macOS）
# 2) 限定任务目录与超时，生成补丁后由人工审查
mkdir -p /tmp/r04_D04-deepen-033 && cp -a . /tmp/r04_D04-deepen-033/work
# 工具命令示例：Cascade 面板快捷键 Ctrl+L（Windows/Linux）/Cmd+L（macOS）；Ctrl+I 内联编辑；终端命令 windsurf . 打开项目。
# 3) 仅接受显式文件范围的 diff，检查空白与越界文件
git diff --stat && git diff --check
git diff --check && idf.py set-target esp32s3 && idf.py build 2>&1 | tee /tmp/r04_D04-deepen-033.log
# 4) 失败时回滚到基线提交，保留失败日志与退出码
# git reset --hard HEAD
# 官方来源：https://docs.windsurf.com/（核验日期 2026-12-16）
```

### 选型判定矩阵（D04-deepen-033）

| 维度 | 「深化：Windsurf 配置实录…」核对内容 | 证据形式 |
| --- | --- | --- |
| 对象与版本 | Windsurf（AI 编辑器 / 代理 IDE · Windsurf (原 Codeium)） | 适用版本 2026-12 当前版本；记录 D04-deepen-033 |
| 权限与审批 | Cascade 默认询问终端命令与文件写入，可设置 allow/deny 列表与终端安全模式；支持工作区规则与… | 审批/配置/日志证据 |
| 成本与配额 | Free 档含基础补全与额度；Pro 约 15 美元/月、Teams 约 30 美元/用户/月、Enterprise… | 账单或配额面板 + 人工工时 |
| 数据与合规 | 个人档数据是否用于训练依隐私设置与条款；Teams/Enterprise 提供数据隔离、零留存选项与审计，需企业协议确认。| 隐私条款/DPA/脱敏清单 |
| 退出与迁移 | 导出规则与命令，保留替代工具复跑路径（深化：Windsurf 配置实录…） | 迁移清单与回滚提交 |

## 记录与判定表：深化：Windsurf 配置实录…（D04-deepen-033）

| 检查维度 | 「深化：Windsurf 配置实录：非交互批量与多文件补丁…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D04-deepen-033） |
| 事实来源 | 是否标注 Windsurf 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D04-deepen-033） |
| 执行复现 | `git diff --check && idf.py set-target esp32s3…` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D04-deepen-033） |
| 风险样例 | 是否覆盖 Cascade 默认询问终端命令与文件写入，可设置 allow… | 反例、日志或测试用例 | 记录 D04-deepen-033 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D04-deepen-033 |

## 失败样例（D04-deepen-033）

1. **误区（D04-deepen-033）：** 在「深化：Windsurf 配置实录：非交互批量与多文件补丁实战…」中把「沙箱逃逸检查：对象 Windsurf 的非交互批量与多文件补丁实战…」当口号，没有写成可执行验收标准（D04-deepen-033）；**纠正：** 改写为运行 `git diff --check && idf.py set-target esp32s3 &&…` 并通过逐项核对 Windsurf 的价格档位、许可、数据条款、上下文限制、平台模型、命令…，留档输出与未覆盖边界。
2. **误区（D04-deepen-033）：** 处理「深化：Windsurf 配置实录：非交互批量与多文件补丁实战…」时忽略 Cascade 默认询问终端命令与文件写入，可设置 allow… 的触发条件，只按顺利路径测试（D04-deepen-033）；**纠正：** 为 D04-deepen-033 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D04-deepen-033）：** 撰写「深化：Windsurf 配置实录：非交互批量与多文件补丁实战…」时引用未标版本的二手资料或模型自造参数，替代 Windsurf 文档（D04-deepen-033）；**纠正：** 回到 D04-deepen-033 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D04-deepen-033）：** 推进「深化：Windsurf 配置实录：非交互批量与多文件补丁实战…」时放任范围扩张、密钥进入上下文或无关文件被改写（D04-deepen-033）；**纠正：** 对 D04-deepen-033 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D04-deepen-033）：** 交付「深化：Windsurf 配置实录：非交互批量与多文件补丁实战…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D04-deepen-033）；**纠正：** 为 D04-deepen-033 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 签字清单（D04-deepen-033）

- [ ] 已写明「深化：Windsurf 配置实录：非交互批量与多文件补丁实战（电量计均衡…」的范围、禁止项与完成定义（D04-deepen-033）
- [ ] 已核对 Windsurf 文档的版本/章节并记录核验日期 2026-12-16（D04-deepen-033）（补充：见「深化：Windsurf 配置实录：非交互批量与多文件补丁实战（电量计均衡）——沙箱逃逸检查」）
- [ ] 已确认关键参数版本：2026-12 当前版本；命令：Cascade 面板快捷键 Ctrl+L… 与 Windsurf（AI 编辑器 / 代理 IDE ·… 实际版本一致（D04-deepen-033）（补充：见「深化：Windsurf 配置实录：非交互批量与多文件补丁实战（电量计均衡）——沙箱逃逸检查」）
- [ ] 已运行 `git diff --check && idf.py set-target esp32s3 &&…` 并保存输出、退出码或波形/日志证据（D04-deepen-033）（补充：见「深化：Windsurf 配置实录：非交互批量与多文件补丁实战（电量计均衡）——沙箱逃逸检查」）
- [ ] 已为 Cascade 默认询问终端命令与文件写入，可设置 allow… 准备失败注入或反例检查（D04-deepen-033）（补充：见「深化：Windsurf 配置实录：非交互批量与多文件补丁实战（电量计均衡）——沙箱逃逸检查」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D04-deepen-033）（补充：见「深化：Windsurf 配置实录：非交互批量与多文件补丁实战（电量计均衡）——沙箱逃逸检查」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D04-deepen-033）（补充：见「深化：Windsurf 配置实录：非交互批量与多文件补丁实战（电量计均衡）——沙箱逃逸检查」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D04-deepen-033）（补充：见「深化：Windsurf 配置实录：非交互批量与多文件补丁实战（电量计均衡）——沙箱逃逸检查」）

## 相关条目（D04-deepen-033）

- 基础页：[r04-033-tool-07-noninteractive-multifile.md](r04-033-tool-07-noninteractive-multifile.md)
- 同模块关联：[r04-deepen-017-tool-04-permission-sandbox-team-admission.md](r04-deepen-017-tool-04-permission-sandbox-team-admission.md)（补充：见「深化：Windsurf 配置实录：非交互批量与多文件补丁实战（电量计均衡）——沙箱逃逸检查」）
- 跨模块阅读 D07：[r04-001-diff-review-checklist.md](../d07-ai-code-review/r04-001-diff-review-checklist.md)（补充：见「深化：Windsurf 配置实录：非交互批量与多文件补丁实战（电量计均衡）——沙箱逃逸检查」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：Windsurf 配置实录：非交互批量与多文件补丁实战（电量计均衡）——沙箱逃逸检查」）

## 来源与核验日期（D04-deepen-033）

以下来源用于「深化：Windsurf 配置实录：非交互批量与多文件补丁实战…」口径核对（记录 D04-deepen-033），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- Windsurf 文档：[https://docs.windsurf.com/](https://docs.windsurf.com/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-033）（补充：见「深化：Windsurf 配置实录：非交互批量与多文件补丁实战（电量计均衡）——沙箱逃逸检查」）
- Windsurf 定价：[https://windsurf.com/pricing](https://windsurf.com/pricing)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-033）（补充：见「深化：Windsurf 配置实录：非交互批量与多文件补丁实战（电量计均衡）——沙箱逃逸检查」）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-033）（补充：见「深化：Windsurf 配置实录：非交互批量与多文件补丁实战（电量计均衡）——沙箱逃逸检查」）
- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-033）（补充：见「深化：Windsurf 配置实录：非交互批量与多文件补丁实战（电量计均衡）——沙箱逃逸检查」）

---

**上一篇**：[权限审批与沙箱实战手册：Windsurf × 锂电池充电与保护——多文件冲突复盘](./r04-deepen-032-tool-07-permission-sandbox-multifile-conflict.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[在电机编码器与速度环任务中核验 Windsurf 的hooks 自定义命令与门禁实战——迁](./r04-deepen-034-tool-07-hooks-gates-migration-drill.md)
