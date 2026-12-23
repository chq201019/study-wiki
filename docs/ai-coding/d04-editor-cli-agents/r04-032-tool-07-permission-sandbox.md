---
title: "权限审批与沙箱实战手册：Windsurf × 锂电池充电与保护"
description: "围绕 Windsurf 的权限审批与沙箱实战（审批档位、白名单/拒绝规则、只读模式与沙箱隔离）：真实版本配置、命令、权限边界、沙箱、失败回退与可复现验证，服务锂电池充电与保护任务（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡", "battery-charge"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
fact_card: true
sources:
  - "Windsurf 文档 · https://docs.windsurf.com/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Windsurf 定价 · https://windsurf.com/pricing · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Model Context Protocol 规范 · https://modelcontextprotocol.io/specification · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Claude Code 文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 权限审批与沙箱实战手册：Windsurf × 锂电池充电与保护

本页从工程落地角度拆解「权限审批与沙箱实战手册：Windsurf × 锂电池充电与保护」，把「围绕 Windsurf 的权限审批与沙箱实战（审批档位、白名单/拒绝规则、只读模式与沙箱隔离）…」转成可执行的输入、动作、产物与证据，覆盖 Windsurf（AI 编辑器 / 代理 IDE · Windsurf (原…。本页记录 D04-new-032：验收命令 `git diff --check && idf.py set-target esp32s3 && idf.py build`，通过标准为「逐项核对 Windsurf 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…」，核验日期 2026-12-16。

## 场景事实卡：权限审批与沙箱实战手册：Windsu…（D04-new-032）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Windsurf（AI 编辑器 / 代理 IDE · Windsurf (原 Codeium)） · 记录 D04-new-032 |
| 主题焦点 | 围绕 Windsurf 的权限审批与沙箱实战（审批档位、白名单/拒绝规则、只读模式与沙箱隔离）：真实版本配置、命令、权限边界、沙箱、失败回退与可复现验证，服务锂电池充电与保护任务 · 记录 D04-new-032 |
| 关键参数/锚点 | 版本：2026-12 当前版本；命令：Cascade 面板快捷键 Ctrl+L（Windows/Linux）/Cmd+L（macOS）；Ctrl+I 内联编辑；终端命令 windsurf .…；计费口径：Free 档含基础补全与额度… · 记录 D04-new-032 |
| 寄存器/事实/环境 | 许可：专有商业软件（Windsurf 服务条款）；客户端闭源。；权限：Cascade 默认询问终端命令与文件写入，可设置 allow/deny 列表与终端安全模式；支持工作区规则与…；上下文：上下文来自代码库索引、Cascade 会话与 Memories；模型窗口决定单轮上限，长任务可新建会话并携带摘要… · 记录 D04-new-032 |
| 主验证命令 | `git diff --check && idf.py set-target esp32s3 && idf.py build` · 记录 D04-new-032 |
| 验收指标 | 逐项核对 Windsurf 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期（D04-new-032） · 记录 D04-new-032 |
| 适用版本/核验日期 | 2026-12 当前版本；核验日期：2026-12-16；核验日期：2026-12-16 · 记录 D04-new-032 |

## 10 条具体事实（D04-new-032）

- **事实 1：** 工具身份：Windsurf 属于AI 编辑器 / 代理 IDE，厂商 Windsurf (原 Codeium)，适用版本 2026-12 当前版本（D04-new-032）（补充：见「权限审批与沙箱实战手册：Windsurf × 锂电池充电与保护」）
- **事实 2：** 计费事实：Free 档含基础补全与额度；Pro 约 15 美元/月、Teams 约 30 美元/用户/月、Enterprise 按席位报价，按 credit/请求计量，以官网为准（D04-new-032）（补充：见「权限审批与沙箱实战手册：Windsurf × 锂电池充电与保护」）
- **事实 3：** 许可事实：专有商业软件（Windsurf 服务条款）；客户端闭源（D04-new-032）（补充：见「权限审批与沙箱实战手册：Windsurf × 锂电池充电与保护」）
- **事实 4：** 数据条款：个人档数据是否用于训练依隐私设置与条款；Teams/Enterprise 提供数据隔离、零留存选项与审计，需企业协议确认（D04-new-032）（补充：见「权限审批与沙箱实战手册：Windsurf × 锂电池充电与保护」）
- **事实 5：** 上下文限制：上下文来自代码库索引、Cascade 会话与 Memories；模型窗口决定单轮上限，长任务可新建会话并携带摘要（D04-new-032）（补充：见「权限审批与沙箱实战手册：Windsurf × 锂电池充电与保护」）
- **事实 6：** 平台与模型：macOS、Linux、Windows；模型含 OpenAI、Anthropic、Google 等与自动路由；提供 JetBrains/VS Code 插件与…（D04-new-032）（补充：见「权限审批与沙箱实战手册：Windsurf × 锂电池充电与保护」）
- **事实 7：** 命令示例：`Cascade 面板快捷键 Ctrl+L（Windows/Linux）/Cmd+L（macOS）；Ctrl+I 内联编辑；终端命令 windsurf . 打开项目`（D04-new-032）（补充：见「权限审批与沙箱实战手册：Windsurf × 锂电池充电与保护」）
- **事实 8：** 权限与沙箱：Cascade 默认询问终端命令与文件写入，可设置 allow/deny 列表与终端安全模式；支持工作区规则与 .windsurfrules（D04-new-032）（补充：见「权限审批与沙箱实战手册：Windsurf × 锂电池充电与保护」）
- **事实 9：** 补充配置事实：支持 Memories、Rules、Workflows 与 MCP；多文件编辑在 Cascade 中以 diff 预览确认；场景锂电池充电与保护：ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840 SAADC…（D04-new-032）（补充：见「权限审批与沙箱实战手册：Windsurf × 锂电池充电与保护」）
- **事实 10：** 官方来源：Windsurf 文档 https://docs.windsurf.com/；核验日期 2026-12-16（D04-new-032）（补充：见「权限审批与沙箱实战手册：Windsurf × 锂电池充电与保护」）

## 场景拆解与适用边界：权限审批与沙箱实战手册：Windsu…（D04-new-032）

这是一页可以照着执行的「权限审批与沙箱实战手册：Windsurf × 锂电池充电与保护」记录：先看事实锚点与边界，再运行示例，最后用检查清单逐项签字。

团队复用时，把 tool-07-permission-sandbox 对应的任务书、反例与检查清单放入模板库，并在设计评审或合并前核对 Cascade 默认询问终端命令与文件写入，可设置 allow/deny 列表与终端安全模式……、个人档数据是否用于训练依隐私设置与条款；Teams/Enterprise 提供数据隔离…… 与成本口径计费口径：Free 档含基础补全与额度；Pro 约 15 美元/月、Teams 约…；按任务记录调用量…，避免同类问题在 Windsurf（AI 编辑器 / 代理 IDE · Windsurf (原… 上重复出现。

记录 D04-new-032 的复核提示：把 Windsurf 文档的章节号、本地命令输出与失败样本放进同一证据目录；涉及围绕 Windsurf 的权限审批与沙箱实战（审批档位、白名单/拒绝规则、只读模式与沙箱隔离… 的判断写清输入、预期、实测和差异，便于另一位工程师复现 tool-07-permission-sandbox。

## 落地步骤要点（D04-new-032）

1. **范围与完成定义。** 处理「权限审批与沙箱实战手册：Windsurf × 锂电池充电与保护」时先把完成定义落成可执行条件：逐项核对 Windsurf 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…；改动范围限定在 Windsurf 的权限审批与沙箱实战与锂电池充电与保护项目落地，不顺手重构无关模块。记录 D04-new-032 的对象为 Windsurf（AI 编辑器 / 代理 IDE · Windsurf (原…，范围为 Windsurf 的权限审批与沙箱实战与锂电池充电与保护项目落地。
2. **输入证据与上下文。** 输入上下文先给路径、章节与版本：主来源 Windsurf 文档，并附许可：专有商业软件（Windsurf 服务条款）；客户端闭源（补充：见「权限审批与沙箱实战手册：Windsurf × 锂电池充电与保护」）。；权限：Cascade 默认询问终端命令与文件写入，可设置 allow/deny 列表与终端安全模式… 的最小事实集；缺失字段先补来源，不让模型凭记忆猜测（补充：见「权限审批与沙箱实战手册：Windsurf × 锂电池充电与保护」）。本页输入标识 tool-07-permission-sandbox，来源锚点 Windsurf 文档，禁止噪声旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图。
3. **事实参数与口径。** 核对参数时同时记录数值、单位与测试条件：版本：2026-12 当前版本；命令：Cascade 面板快捷键 Ctrl+L（Windows/Linux）/Cmd+L…；寄存器/配置项按许可：专有商业软件（Windsurf 服务条款）；客户端闭源（补充：见「权限审批与沙箱实战手册：Windsurf × 锂电池充电与保护」）。；权限：Cascade 默认询问终端命令与文件写入，可设置 allow/deny 列表与终端安全模式… 逐位确认复位值、只读属性与写 1 清除语义（补充：见「权限审批与沙箱实战手册：Windsurf × 锂电池充电与保护」）。核验口径 D04-new-032：参数版本：2026-12 当前版本；命令：Cascade 面板快捷键 Ctrl+L（Windows/Linux）/Cmd+L…；手册依据 2026-12 当前版本；核验日期：2026-12-16。
4. **执行步骤与复现。** 把复现命令写成脚本并固定顺序：`Cascade 面板快捷键 Ctrl+L（Windows/Linux）/Cmd+L（macOS）` 采集基线，修改后执行 `git diff --check && idf.py set-target esp32s3…` 比较修复前后输出，失败则回退到上一可复现点（补充：见「权限审批与沙箱实战手册：Windsurf × 锂电池充电与保护」）。步骤记录 D04-new-032：基线命令 Cascade 面板快捷键 Ctrl+L（Windows/Linux）/Cmd+L（macOS），验证命令 git diff --check && idf.py set-target esp32s3…。
5. **验证方法与通过标准。** 验收时先核对版本与基线，再复跑 `git diff --check && idf.py set-target esp32s3…`：证据需包含 Windsurf 事实卡九项字段（价格/许可/数据/限制/平台/命令/权限/版本/来源）落表并可复核（D04-new-032）、失败日志原文与结论；无法自动验证的部分写明人工步骤、检查人与日期（补充：见「权限审批与沙箱实战手册：Windsurf × 锂电池充电与保护」）。通过标准（D04-new-032）：逐项核对 Windsurf 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…；证据形态官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-new-032）（补充：见「权限审批与沙箱实战手册：Windsurf × 锂电池充电与保护」）。
6. **失败模式与纠偏。** 反例排查从个人档数据是否用于训练依隐私设置与条款；Teams/Enterprise 提供数据隔离…… 开始：若只保留成功日志、删测试或关闭警告换取“变绿”，立即恢复现场并回到 Windsurf 文档核对版本（补充：见「权限审批与沙箱实战手册：Windsurf × 锂电池充电与保护」）。反例记录（D04-new-032）：Cascade 默认询问终端命令与文件写入，可设置 allow/deny 列表与终端安全模式……；次级风险个人档数据是否用于训练依隐私设置与条款；Teams/Enterprise 提供数据隔离……（补充：见「权限审批与沙箱实战手册：Windsurf × 锂电池充电与保护」）。
7. **权限数据与成本边界。** 权限按最小授权处理：只开放完成「权限审批与沙箱实战手册：Windsurf × 锂电池充电与保护」所需的目录、工具与网络端点，写操作与命令执行保留审批，敏感路径与密钥不进入上下文。边界记录（D04-new-032）：个人档数据是否用于训练依隐私设置与条款；Teams/Enterprise 提供数据隔离、零留存选项与审计……；成本口径计费口径：Free 档含基础补全与额度；Pro 约 15 美元/月、Teams 约…；按任务记录调用量…（补充：见「权限审批与沙箱实战手册：Windsurf × 锂电池充电与保护」）。
8. **归档复查与迁移。** 本页结论只适用于已核验的 2026-12 当前版本；核验日期：2026-12-16；升级后先做小样本回归，再更新页面事实、来源日期与相关模板（D04-new-032）（补充：见「权限审批与沙箱实战手册：Windsurf × 锂电池充电与保护」）。复查安排（D04-new-032）：下次重跑 git diff --check && idf.py set-target esp32s3… 并更新 2026-12 当前版本；核验日期：2026-12-16（补充：见「权限审批与沙箱实战手册：Windsurf × 锂电池充电与保护」）。

### 权限审批与沙箱实战实操示例：Windsurf（D04-new-032）

```bash
# 记录 D04-new-032｜工具：Windsurf｜适用版本：2026-12 当前版本
# 1) 只读确认版本与当前生效配置层级
Cascade 面板快捷键 Ctrl+L（Windows/Linux）/Cmd+L（macOS）
# 2) 记录权限/沙箱事实：Cascade 默认询问终端命令与文件写入，可设置 allow/deny 列表与终端安全模式；支持工作区规则与 .windsurfrules。
# 3) 在干净临时分支核对可写目录与危险命令拦截
git switch -c r04-d04-032-perm
git status --short && git diff --stat
# 4) 保存审批与越界检查结果，再执行目标验证命令
grep -n -I -E '(sk-|ghp_|AKIA|BEGIN .*PRIVATE KEY)' -r . --exclude-dir=.git || true
git diff --check && idf.py set-target esp32s3 && idf.py build 2>&1 | tee /tmp/r04_D04-new-032.log
# 官方来源：https://docs.windsurf.com/（核验日期 2026-12-16）
```

### 选型判定矩阵（D04-new-032）

| 维度 | 「权限审批与沙箱实战手册：Windsurf ×…」核对内容 | 证据形式 |
| --- | --- | --- |
| 对象与版本 | Windsurf（AI 编辑器 / 代理 IDE · Windsurf (原 Codeium)） | 适用版本 2026-12 当前版本；记录 D04-new-032 |
| 权限与审批 | Cascade 默认询问终端命令与文件写入，可设置 allow/deny 列表与终端安全模式；支持工作区规则与… | 审批/配置/日志证据 |
| 成本与配额 | Free 档含基础补全与额度；Pro 约 15 美元/月、Teams 约 30 美元/用户/月、Enterprise… | 账单或配额面板 + 人工工时 |
| 数据与合规 | 个人档数据是否用于训练依隐私设置与条款；Teams/Enterprise 提供数据隔离、零留存选项与审计，需企业协议确认。| 隐私条款/DPA/脱敏清单 |
| 退出与迁移 | 导出规则与命令，保留替代工具复跑路径（权限审批与沙箱实战手册：Windsurf ×…） | 迁移清单与回滚提交 |

## 验收判定表：权限审批与沙箱实战手册：Windsu…（D04-new-032）

| 检查维度 | 「权限审批与沙箱实战手册：Windsurf ×…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D04-new-032） |
| 事实来源 | 是否标注 Windsurf 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D04-new-032） |
| 执行复现 | `git diff --check && idf.py set-target esp32s3…` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D04-new-032） |
| 风险样例 | 是否覆盖 Cascade 默认询问终端命令与文件写入，可设置 allow… | 反例、日志或测试用例 | 记录 D04-new-032 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D04-new-032 |

## 常见误区（D04-new-032）

1. **误区（D04-new-032）：** 在「权限审批与沙箱实战手册：Windsurf × 锂电池充电与保护」中把「围绕 Windsurf 的权限审批与沙箱实战（审批档位、白名单/拒绝规则…」当口号，没有写成可执行验收标准（D04-new-032）；**纠正：** 改写为运行 `git diff --check && idf.py set-target esp32s3 &&…` 并通过逐项核对 Windsurf 的价格档位、许可、数据条款、上下文限制、平台模型、命令…，留档输出与未覆盖边界。
2. **误区（D04-new-032）：** 处理「权限审批与沙箱实战手册：Windsurf × 锂电池充电与保护」时忽略 Cascade 默认询问终端命令与文件写入，可设置 allow… 的触发条件，只按顺利路径测试（D04-new-032）；**纠正：** 为 D04-new-032 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D04-new-032）：** 撰写「权限审批与沙箱实战手册：Windsurf × 锂电池充电与保护」时引用未标版本的二手资料或模型自造参数，替代 Windsurf 文档（D04-new-032）；**纠正：** 回到 D04-new-032 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D04-new-032）：** 推进「权限审批与沙箱实战手册：Windsurf × 锂电池充电与保护」时放任范围扩张、密钥进入上下文或无关文件被改写（D04-new-032）；**纠正：** 对 D04-new-032 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D04-new-032）：** 交付「权限审批与沙箱实战手册：Windsurf × 锂电池充电与保护」时只记录成功结果，不保存失败尝试、耗时与成本口径（D04-new-032）；**纠正：** 为 D04-new-032 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 签字清单（D04-new-032）

- [ ] 已写明「权限审批与沙箱实战手册：Windsurf × 锂电池充电与保护」的范围、禁止项与完成定义（D04-new-032）
- [ ] 已核对 Windsurf 文档的版本/章节并记录核验日期 2026-12-16（D04-new-032）（补充：见「权限审批与沙箱实战手册：Windsurf × 锂电池充电与保护」）
- [ ] 已确认关键参数版本：2026-12 当前版本；命令：Cascade 面板快捷键 Ctrl+L… 与 Windsurf（AI 编辑器 / 代理 IDE ·… 实际版本一致（D04-new-032）（补充：见「权限审批与沙箱实战手册：Windsurf × 锂电池充电与保护」）
- [ ] 已运行 `git diff --check && idf.py set-target esp32s3 &&…` 并保存输出、退出码或波形/日志证据（D04-new-032）（补充：见「权限审批与沙箱实战手册：Windsurf × 锂电池充电与保护」）
- [ ] 已为 Cascade 默认询问终端命令与文件写入，可设置 allow… 准备失败注入或反例检查（D04-new-032）（补充：见「权限审批与沙箱实战手册：Windsurf × 锂电池充电与保护」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D04-new-032）（补充：见「权限审批与沙箱实战手册：Windsurf × 锂电池充电与保护」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D04-new-032）（补充：见「权限审批与沙箱实战手册：Windsurf × 锂电池充电与保护」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D04-new-032）（补充：见「权限审批与沙箱实战手册：Windsurf × 锂电池充电与保护」）

## 延伸页面（D04-new-032）

- 配套深化页：[r04-deepen-032-tool-07-permission-sandbox-multifile-conflict.md](r04-deepen-032-tool-07-permission-sandbox-multifile-conflict.md)
- 同模块关联：[r04-017-tool-04-permission-sandbox.md](r04-017-tool-04-permission-sandbox.md)（补充：见「权限审批与沙箱实战手册：Windsurf × 锂电池充电与保护」）
- 跨模块阅读 D07：[r04-001-diff-review-checklist.md](../d07-ai-code-review/r04-001-diff-review-checklist.md)（补充：见「权限审批与沙箱实战手册：Windsurf × 锂电池充电与保护」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「权限审批与沙箱实战手册：Windsurf × 锂电池充电与保护」）

## 来源与核验日期（D04-new-032）

以下来源用于「权限审批与沙箱实战手册：Windsurf ×…」口径核对（记录 D04-new-032），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- Windsurf 文档：[https://docs.windsurf.com/](https://docs.windsurf.com/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-032）（补充：见「权限审批与沙箱实战手册：Windsurf × 锂电池充电与保护」）
- Windsurf 定价：[https://windsurf.com/pricing](https://windsurf.com/pricing)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-032）（补充：见「权限审批与沙箱实战手册：Windsurf × 锂电池充电与保护」）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-032）（补充：见「权限审批与沙箱实战手册：Windsurf × 锂电池充电与保护」）
- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-032）（补充：见「权限审批与沙箱实战手册：Windsurf × 锂电池充电与保护」）

---

**上一篇**：[Windsurf 配置与规则文件实战：Buck 电源树项目落地](./r04-031-tool-07-config-rule.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Windsurf 配置实录：非交互批量与多文件补丁实战（电量计均衡）](./r04-033-tool-07-noninteractive-multifile.md)
