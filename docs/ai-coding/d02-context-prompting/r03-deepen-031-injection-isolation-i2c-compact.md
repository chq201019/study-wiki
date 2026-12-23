---
title: "深化：提示注入隔离：I2C 总线驱动实战——长上下文压缩检查点"
description: "长上下文压缩检查点：把长会话与日志压缩为检查点并保留决策、命令与未解决项；围绕「提示注入隔离：I2C 总线驱动实战」给出对比表、模板与验收证据（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d02", "上下文与提示工程", "I2C 总线驱动"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d02-context-prompting/r03-031-injection-isolation-i2c.md"
sources:
  - "ESP-IDF ESP32-S3 I2C 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 提示工程指南 · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Anthropic 上下文工程 · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 提示注入隔离：I2C 总线驱动实战——长上下文压缩检查点

围绕「深化：提示注入隔离：I2C 总线驱动实战——长上下文压缩检查点」，下面给出可直接复用的输入、示例、核对表与验收口径，核心焦点是「长上下文压缩检查点：把长会话与日志压缩为检查点并保留决策、命令与未解决项；围绕「提示注入隔离：I2C…」。本页锚点：SCL/SDA 各 4.7 kΩ 上拉至 3.3 V，注明 7 位地址（如 0x76）与 GPIO…；100 kHz/400 kHz…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「抓包 START/ADDR/REG/DATA/STOP 完整帧，注入 NACK/超时验证重试与恢复，检查…」为准（核验日期 2026-12-16，记录 D02-deepen-031）。

## 事实锚点（D02-deepen-031）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 / STM32G4 / RP2040（I2C 传感器读写驱动） · 记录 D02-deepen-031 |
| 主题焦点 | 长上下文压缩检查点：把长会话与日志压缩为检查点并保留决策、命令与未解决项；围绕「提示注入隔离：I2C 总线驱动实战」给出对比表、模板与验收证据 · 记录 D02-deepen-031 |
| 关键参数/锚点 | SCL/SDA 各 4.7 kΩ 上拉至 3.3 V，注明 7 位地址（如 0x76）与 GPIO…；100 kHz/400 kHz，单次读超时 10 ms，NACK 重试 ≤3 次，总线恢复 9 个 SCL…；记录… · 记录 D02-deepen-031 |
| 寄存器/事实/环境 | ESP32-S3 I2C 控制器（基址 0x60013000 与 0x60027000，寄存器偏移以 ESP-IDF v5.5 i2c_reg.h 为准）；STM32G4 I2C_CR1/CR2/ISR/RXDR…；手册依据：ESP32-S3 TRM（最新版，2026-12-16 核对）I2C 控制器章节；ESP-IDF v5.5… · 记录 D02-deepen-031 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D02-deepen-031 |
| 验收指标 | 抓包 START/ADDR/REG/DATA/STOP 完整帧，注入 NACK/超时验证重试与恢复，检查 CRC/长度…；证据可追溯到需求编号与官方手册章节（D02-deepen-031） · 记录 D02-deepen-031 |
| 适用版本/核验日期 | ESP32-S3 TRM（最新版，2026-12-16 核对）I2C 控制器章节；ESP-IDF v5.5 i2c_reg.h 基址 0x60013000/0x60027000；STM32G4…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D02-deepen-031 |

## 场景拆解与适用边界（D02-deepen-031）

本页标识 injection-isolation-i2c-compact（记录 D02-deepen-031）对应的工程场景是：深化：提示注入隔离：I2C 总线驱动实战——长上下文压缩检查点。它的价值不在于堆叠术语，而在于把长上下文压缩检查点：把长会话与日志压缩为检查点并保留决策、命令与未解决项；围绕「提示注入隔离：I2C… 拆成可执行的输入、动作、证据与回滚，并明确 ESP32-S3 / STM32G4 / RP2040（I2C 传感器读写驱动） 上的适用版本与边界。

本页 injection-isolation-i2c-compact 强调证据层级：编译通过不等于测试通过，主机模型通过更不等于上板通过；涉及长上下文压缩检查点：把长会话与日志压缩为检查点并保留决策、命令与未解决项；围绕「提示注入隔离：I2C… 的寄存器、时序或电气参数必须回到 ESP-IDF ESP32-S3 I2C 文档核对并标注验证方式（记录 D02-deepen-031）。

记录 D02-deepen-031 的复核提示：把 ESP-IDF ESP32-S3 I2C 文档的章节号、本地命令输出与失败样本放在同一证据目录；涉及长上下文压缩检查点：把长会话与日志压缩为检查点并保留决策、命令与未解决项；围绕「提示注入隔离：I2C… 的判断要写清输入、预期、实测和差异，便于另一位工程师在干净环境复现 injection-isolation-i2c-compact。

## 实践要点速览（D02-deepen-031）

1. **目标与边界。** 处理「深化：提示注入隔离：I2C 总线驱动实战——长上下文压缩检查点」时先把「长上下文压缩检查点：把长会话与日志压缩为检查点并保留决策、命令与未解决项；围绕「提示注入隔离…」的完成定义写清：抓包 START/ADDR/REG/DATA/STOP 完整帧，注入 NACK/超时验证重试与恢复，检查 CRC/长度……；范围之外的优化另开任务并保留基线。在 ESP32-S3 / STM32G4 / RP2040（I2C 传感器读写驱动） 上执行前先固定版本与基线：SCL/SDA 各 4.7 kΩ 上拉至 3.3 V，注明 7 位地址（如 0x76）与 GPIO…；100 kHz/400 kHz，单次读超时 10 ms…，并在任务卡写明退出条件、责任人、证据位置与回滚方式（记录 D02-deepen-031）。对于 D02-deepen-031，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D02-deepen-031）。
2. **输入与上下文。** 上下文从 ESP-IDF ESP32-S3 I2C 文档与本地仓库/日志窗口构建，先给出事实索引、文件路径与版本号，避免把整份手册或整段会话倾倒进去（记录 D02-deepen-031）。与本页无关的内容如未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户数据应裁剪或摘要成带路径的索引；长材料只保留与「长上下文压缩检查点：把长会话与日志压缩为检查点并保留决策、命令与未解决项；围绕「提示注入隔离…」直接相关的片段。围绕 D02-deepen-031 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D02-deepen-031）。
3. **事实与参数。** 本页涉及的事实字段包括 SCL/SDA 各 4.7 kΩ 上拉至 3.3 V，注明 7 位地址（如 0x76）与 GPIO…；100 kHz/400 kHz，单次读超时 10 ms… 与 ESP32-S3 I2C 控制器（基址 0x60013000 与 0x60027000，寄存器偏移以 ESP-IDF v5.5 i2c_reg.h 为准）；STM32G4 I2C_CR1/CR2…；引用官方文档时保留章节、版本、URL 与核验日期 2026-12-16（记录 D02-deepen-031）。涉及 ESP32-S3 / STM32G4 / RP2040（I2C 传感器读写驱动） 的运行环境与版本前提（ESP32-S3 TRM（最新版，2026-12-16 核对）I2C 控制器章节；ESP-IDF v5.5 i2c_reg.h 基址 0x60013000/0x60027000…）要在页内显式写出；与旧文章冲突时以当前官方文档和实测结果为准（记录 D02-deepen-031）。对于 D02-deepen-031，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D02-deepen-031）。
4. **执行与步骤。** 把操作拆成可独立验证的步骤：预检 → 执行「长上下文压缩检查点：把长会话与日志压缩为检查点并保留决策、命令与未解决项；围绕「提示注入隔离…」→ 运行 `idf.py set-target esp32s3 && idf.py build` → 归档证据；`git diff --stat && idf.py set-target esp32s3 && idf.py build` 用于确认工作区与基线状态。每个小步只改一个变量，提交信息写清目的、范围与验证命令；若连续多轮未收敛，停止叠加补丁，回到最小复现与「I2C 传感器读写驱动的规格、任务拆解、实现与验收证据（D02-deepen-031）」的原始目标重新拆分。围绕 D02-deepen-031 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D02-deepen-031）。
5. **验证与证据。** 验收证据必须覆盖抓包 START/ADDR/REG/DATA/STOP 完整帧，注入 NACK/超时验证重试与恢复，检查 CRC/长度……：抓包 START/ADDR/REG/DATA/STOP 完整帧，注入 NACK/超时验证重试与恢复，检查 CRC/长度/丢包=0；口头“应该可以”不算通过，命令输出、测试计数、寄存器读回或波形才是证据（记录 D02-deepen-031）。验证结论按“通过/需复核/驳回”三态记录，附原始命令与日期；任何一步失败都不得用删除测试或关闭警告的方式变绿（记录 D02-deepen-031）。对于 D02-deepen-031，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D02-deepen-031）。
6. **风险与反例。** 风险侧重点检查地址左移右移混淆、无上拉或电平不匹配、从机卡死未做总线恢复与规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件：前者影响功能正确性，后者影响可追溯性与验收有效性（记录 D02-deepen-031）。反例：把规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件留到交付后再说；纠正方式是在任务卡与检查清单中前置该项，并指定证据位置与负责人（记录 D02-deepen-031）。围绕 D02-deepen-031 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D02-deepen-031）。
7. **权限、合规与成本。** 安全边界要先于效率设置：本页任务只允许访问完成「长上下文压缩检查点：把长会话与日志压缩为检查点并保留决策、命令与未解决项；围绕「提示注入隔离…」所需的文件与端点，其他网络与外发默认拒绝，并留下审批记录。成本口径同步记录：评审工时、回归测试时间与代理上下文 token 预算（D02-deepen-031）；若调用量或工时超出预算，先压缩上下文、换更小模型或缩小任务，而不是无上限重试。围绕 D02-deepen-031 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D02-deepen-031）。
8. **复盘与迁移。** 复盘「长上下文压缩检查点：把长会话与日志压缩为检查点并保留决策、命令与未解决项；围绕「提示注入隔离…」时保留成功路径与失败尝试，统计人工耗时、返工轮数与证据完整率，用趋势而不是单次印象判断改进。跨工具或跨版本迁移前，把「长上下文压缩检查点：把长会话与日志压缩为检查点并保留决策、命令与未解决项；围绕「提示注入隔离…」的规则、命令与验收项映射到新环境，逐项确认等价后再切换，保留旧方案回滚路径。对于 D02-deepen-031，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D02-deepen-031）。

## 任务书五件套模板（D02-deepen-031）

```markdown
#  任务书模板：深化：提示注入隔离：I2C 总线驱动  实战——长上下文压缩检查点（记录 D02-deepen-031）
## 1. 目标（唯一可验收目标）
- 焦点：长上下文压缩检查点：把长会话与日志压缩为检查点并保留决策、命令与未解决项；围绕「提示注入隔离：I2C 总线驱动  实战」给出对比表…
- 对象：ESP32-S3 / STM32G4 / RP2040 / I2C 传感器读写驱动；只允许修改驱动与测试目录
## 2. 环境与事实源
- 引脚与复用：SCL/SDA 各 4.7 kΩ 上拉至 3.3 V，注明 7 位地址（如 0x76）与 GPIO 编号
- 寄存器/外设：ESP32-S3 I2C 控制器（基址 0x60013000 与 0x60027000，寄存器偏移以 ESP-IDF v5.5 i2c_reg.h 为准…
- 官方来源：ESP32-S3 TRM（最新版，2026-12-16 核对）I2C 控制器章节；ESP-IDF v5.5 i2c_reg.h 基址 0x60013000…（2026-12-16 核对）
## 3. 约束与边界
- 时序：100 kHz/400 kHz，单次读超时 10 ms，NACK 重试 ≤3 次，总线恢复 9 个 SCL 脉冲
- 禁止编造寄存器/API；禁止在 ISR 阻塞；禁止跳过测试；禁止输出密钥
## 4. 验收标准
- 运行 `idf.py set-target esp32s3 && idf.py build` 并保存退出码
- 证据：抓包 START/ADDR/REG/DATA/STOP 完整帧，注入 NACK/超时验证重试与恢复，检查 CRC/长度/丢包=0
## 5. 交付物与格式
- unified diff + 命令输出 + 失败/修复记录 + 未验证项清单
```

## 反例对照与上下文预算（D02-deepen-031）

| 维度 | 坏提示/反例 | 好提示/修复 | 本页落点 |
| --- | --- | --- | --- |
| 目标句 | “帮我把深化：提示注入隔离：I2C 总线驱动 … 改好” | 写清单一目标、允许目录、禁止项与验收命令 | D02-deepen-031 |
| 上下文 | 粘贴整份日志与无关手册截图 | 给路径+章节+版本：ESP32-S3 I2C 控制器（基址 0x60013000… | D02-deepen-031 |
| 输出 | 只给自然语言描述 | 要求 unified diff + 可执行验收输出 | `idf.py set-target esp32s3 &&…` |
| 验收 | “应该没问题” | 断言：抓包 START/ADDR/REG/DATA/STOP 完整帧，注入… | 失败日志原样保留 |

| 预算项 | 估算方式 | D02-deepen-031 参考值 |
| --- | --- | --- |
| 常驻规则 | 项目规则文件按需加载 | 322 token |
| 任务书 | 五件套 + 验收命令 | 322 token |
| 证据片段 | 只放 20–40 行错误窗口/手册章节 | 1026 token |
| 输出预算 | diff + 测试摘要，不输出整份日志 | 734 token |
| 重试余量 | 预留 20% 防止返工超限 | 20% |

## 核验对照表（D02-deepen-031）

| 检查维度 | 「深化：提示注入隔离：I2C 总线驱动 …」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D02-deepen-031） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 I2C 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D02-deepen-031） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D02-deepen-031） |
| 风险样例 | 是否覆盖地址左移右移混淆、无上拉或电平不匹配、从机卡死未做总线恢复 | 反例、日志或测试用例 | 记录 D02-deepen-031 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D02-deepen-031 |

## 典型失败与纠正（D02-deepen-031）

1. **误区（D02-deepen-031）：** 在「深化：提示注入隔离：I2C 总线驱动 …」中把「长上下文压缩检查点：把长会话与日志压缩为检查点并保留决策、命令与未解决项…」当成口号，没有写成可执行验收标准（D02-deepen-031）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过抓包 START/ADDR/REG/DATA/STOP 完整帧，注入 NACK…，留档输出与未覆盖边界。
2. **误区（D02-deepen-031）：** 处理「深化：提示注入隔离：I2C 总线驱动 …」时忽略地址左移右移混淆、无上拉或电平不匹配、从机卡死未做总线恢复的触发条件，只按顺利路径测试（D02-deepen-031）；**纠正：** 为 D02-deepen-031 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D02-deepen-031）：** 撰写「深化：提示注入隔离：I2C 总线驱动 …」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 I2C 文档（D02-deepen-031）；**纠正：** 回到 D02-deepen-031 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D02-deepen-031）：** 推进「深化：提示注入隔离：I2C 总线驱动 …」时放任范围扩张、密钥进入上下文或无关文件被改写（D02-deepen-031）；**纠正：** 对 D02-deepen-031 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D02-deepen-031）：** 交付「深化：提示注入隔离：I2C 总线驱动 …」时只记录成功结果，不保存失败尝试、耗时与成本口径（D02-deepen-031）；**纠正：** 为 D02-deepen-031 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 交付前检查清单（D02-deepen-031）

- [ ] 已写明「深化：提示注入隔离：I2C 总线驱动实战——长上下文压缩检查点」的范围、禁止项与完成定义（D02-deepen-031）
- [ ] 已核对 ESP-IDF ESP32-S3 I2C 文档的版本/章节并记录核验日期 2026-12-16（D02-deepen-031）
- [ ] 已确认关键参数 SCL/SDA 各 4.7 kΩ 上拉至 3.3 V，注明 7 位地址（如 0x76）与… 与 ESP32-S3 / STM32G4 / RP2040（I2C… 实际版本一致（D02-deepen-031）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D02-deepen-031）
- [ ] 已为地址左移右移混淆、无上拉或电平不匹配、从机卡死未做总线恢复准备失败注入或反例检查（D02-deepen-031）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D02-deepen-031）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D02-deepen-031）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D02-deepen-031）

## 延伸与互链（D02-deepen-031）

- 基础页：[r03-031-injection-isolation-i2c.md](r03-031-injection-isolation-i2c.md)
- 同模块关联：[r03-deepen-009-context-layers-can-fewshot.md](r03-deepen-009-context-layers-can-fewshot.md)（记录 D02-deepen-031）
- 跨模块阅读 D05：[r03-001-min-repro.md](../d05-ai-debugging/r03-001-min-repro.md)（记录 D02-deepen-031）
- 专栏入口：[index.mdx](../index.mdx)（记录 D02-deepen-031）

## 参考来源（D02-deepen-031）

以下来源用于「深化：提示注入隔离：I2C 总线驱动 …」口径核对（记录 D02-deepen-031），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 I2C 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-031）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-031）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-031）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-031）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-031）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-031）

---

**上一篇**：[约束与验收标准：嵌入式固件仓库实战——跨工具规则迁移](./r03-deepen-030-constraints-accept-generic-rules.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[提示注入隔离：SPI 外设驱动实战——提示注入红队样例](./r03-deepen-032-injection-isolation-spi-injection.md)
