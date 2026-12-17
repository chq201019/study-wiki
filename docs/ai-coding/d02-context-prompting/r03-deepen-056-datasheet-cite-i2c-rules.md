---
title: "深化：数据手册引用规范：I2C 总线驱动 R03 实战——跨工具规则迁移"
description: "跨工具规则迁移：把同一约束在 AGENTS.md、Rules、系统提示与任务书之间映射并处理冲突；围绕「数据手册引用规范：I2C 总线驱动 R03 实战」给出对比表、模板与验收证据（第2层 R03，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d02", "round/r03", "上下文与提示工程", "深化", "I2C 总线驱动"]
category: AI 辅助开发
round: R03
updated: 2026-12-16
verified_at: 2026-12-16
deepened_in: 第2层R03
base_page: "d02-context-prompting/r03-056-datasheet-cite-i2c.md"
sources:
  - "ESP-IDF ESP32-S3 I2C 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 提示工程指南 · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Anthropic 上下文工程 · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 深化：数据手册引用规范：I2C 总线驱动 R03 实战——跨工具规则迁移

本页从工程落地角度处理「深化：数据手册引用规范：I2C 总线驱动 R03 实战——跨工具规则迁移」，重点是把「跨工具规则迁移：把同一约束在 AGENTS.md、Rules、系统提示与任务书之间映射并处理冲突…」变成可验证的动作、参数与证据，覆盖 ESP32-S3 / STM32G4 / RP2040（I2C 传感器读写驱动）。 本页锚点：SCL/SDA 各 4.7 kΩ 上拉至 3.3 V，注明 7 位地址（如 0x76）与 GPIO…；100 kHz/400 kHz…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「抓包 START/ADDR/REG/DATA/STOP 完整帧，注入 NACK/超时验证重试与恢复，检查…」为准（核验日期 2026-12-16，记录 D02-deepen-056）。

## 本页事实速查（D02-deepen-056）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 / STM32G4 / RP2040（I2C 传感器读写驱动） · 记录 D02-deepen-056 |
| 主题焦点 | 跨工具规则迁移：把同一约束在 AGENTS.md、Rules、系统提示与任务书之间映射并处理冲突；围绕「数据手册引用规范：I2C 总线驱动 R03 实战」给出对比表、模板与验收证据 · 记录 D02-deepen-056 |
| 关键参数/锚点 | SCL/SDA 各 4.7 kΩ 上拉至 3.3 V，注明 7 位地址（如 0x76）与 GPIO…；100 kHz/400 kHz，单次读超时 10 ms，NACK 重试 ≤3 次，总线恢复 9 个 SCL…；记录… · 记录 D02-deepen-056 |
| 寄存器/事实/环境 | ESP32-S3 I2C 控制器（基址 0x60013000 与 0x60027000，寄存器偏移以 ESP-IDF v5.5 i2c_reg.h 为准）；STM32G4 I2C_CR1/CR2/ISR/RXDR…；手册依据：ESP32-S3 TRM（最新版，2026-12-16 核对）I2C 控制器章节；ESP-IDF v5.5… · 记录 D02-deepen-056 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D02-deepen-056 |
| 验收指标 | 抓包 START/ADDR/REG/DATA/STOP 完整帧，注入 NACK/超时验证重试与恢复，检查 CRC/长度…；证据可追溯到需求编号与官方手册章节（D02-deepen-056） · 记录 D02-deepen-056 |
| 适用版本/核验日期 | ESP32-S3 TRM（最新版，2026-12-16 核对）I2C 控制器章节；ESP-IDF v5.5 i2c_reg.h 基址 0x60013000/0x60027000；STM32G4…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D02-deepen-056 |

## 场景拆解与适用边界（D02-deepen-056）

在标识 datasheet-cite-i2c-rules 的 R03 记录中，我们围绕「深化：数据手册引用规范：I2C 总线驱动 R03 实战——跨工具规则迁移」给出一条可复跑路径：先固定 ESP32-S3 / STM32G4 / RP2040（I2C 传感器读写驱动） 的版本，再把 跨工具规则迁移：把同一约束在 AGENTS.md、Rules、系统提示与任务书之间映射并处理冲突… 拆成最小步骤，最后用证据表判断通过还是驳回。

若要把本页 datasheet-cite-i2c-rules 迁移到新芯片、新 SDK 或新工具版本，先重跑 idf.py set-target esp32s3 && idf.py build 与关键边界样例，确认 地址左移右移混淆、无上拉或电平不匹配、从机卡死未做总线恢复 与 规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件 的检查仍然有效，再更新来源日期与适用版本（记录 D02-deepen-056）。

场景补充（datasheet-cite-i2c-rules）：对象为 ESP32-S3 / STM32G4 / RP2040（I2C 传感器读写驱动），当前核验的版本与日期是 ESP32-S3 TRM（最新版，2026-12-16 核对）I2C 控制器章节；ESP-IDF v5.5 i2c_reg.h 基址 0x60013000…。执行时只开放必要目录与工具，敏感数据先脱敏，预算按 评审工时、回归测试时间与代理上下文 token 预算（D02-deepen-056） 记录，超过上限先缩小任务或压缩上下文（记录 D02-deepen-056）。

## 关键要点与操作口径（D02-deepen-056）

1. **目标与边界。** 围绕「深化：数据手册引用规范：I2C 总线驱动 R03 实战——跨工具规则迁移」，本页把「跨工具规则迁移：把同一约束在 AGENTS.md、Rules、系统提示与任务书之间映射并处理冲突…」落成可检查的输入、动作、产物与验收四段闭环，范围限定在 I2C 传感器读写驱动 的规格、任务拆解、实现与验收证据（D02-deepen-056），不顺手改写无关模块。 对象是 ESP32-S3 / STM32G4 / RP2040（I2C 传感器读写驱动），所有结论都要落到 SCL/SDA 各 4.7 kΩ 上拉至 3.3 V，注明 7 位地址（如 0x76）与 GPIO…；100 kHz/400 kHz，单次读超时 10 ms… 与一条可执行的验收命令上，而不是停留在概念解释（记录 D02-deepen-056）。 在 D02-deepen-056 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D02-deepen-056）。
2. **输入与上下文。** 输入先准备 ESP-IDF ESP32-S3 I2C 文档 的版本/章节/访问记录，以及 ESP32-S3 I2C 控制器（基址 0x60013000 与 0x60027000，寄存器偏移以 ESP-IDF v5.5 i2c_reg.h 为准）；STM32G4 I2C_CR1/CR2… 的最小事实集；资料缺失时先补来源，不让模型凭记忆填空（记录 D02-deepen-056）。 把 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户数据 排除在主上下文之外，用文件路径和行号按需引用，保证「深化：数据手册引用规范：I2C 总线驱动 R03 实战——跨工具规则迁移」的每次判断都能回溯到原始证据。 对于 D02-deepen-056，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核。
3. **事实与参数。** 本页涉及的事实字段包括 SCL/SDA 各 4.7 kΩ 上拉至 3.3 V，注明 7 位地址（如 0x76）与 GPIO…；100 kHz/400 kHz，单次读超时 10 ms… 与 ESP32-S3 I2C 控制器（基址 0x60013000 与 0x60027000，寄存器偏移以 ESP-IDF v5.5 i2c_reg.h 为准）；STM32G4 I2C_CR1/CR2…；引用官方文档时保留章节、版本、URL 与核验日期 2026-12-16（记录 D02-deepen-056）。 涉及 ESP32-S3 / STM32G4 / RP2040（I2C 传感器读写驱动） 的运行环境与版本前提（ESP32-S3 TRM（最新版，2026-12-16 核对）I2C 控制器章节；ESP-IDF v5.5 i2c_reg.h 基址 0x60013000/0x60027000…）要在页内显式写出；与旧文章冲突时以当前官方文档和实测结果为准（记录 D02-deepen-056）。 围绕 D02-deepen-056 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D02-deepen-056）。
4. **执行与步骤。** 把操作拆成可独立验证的步骤：预检 → 执行「跨工具规则迁移：把同一约束在 AGENTS.md、Rules、系统提示与任务书之间映射并处理冲突…」→ 运行 `idf.py set-target esp32s3 && idf.py build` → 归档证据；`git diff --stat && idf.py set-target esp32s3 && idf.py build` 用于确认工作区与基线状态（记录 D02-deepen-056）。 每个小步只改一个变量，提交信息写清目的、范围与验证命令；若连续多轮未收敛，停止叠加补丁，回到最小复现与「I2C 传感器读写驱动 的规格、任务拆解、实现与验收证据（D02-deepen-056）」的原始目标重新拆分。 在 D02-deepen-056 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D02-deepen-056）。
5. **验证与证据。** 对「深化：数据手册引用规范：I2C 总线驱动 R03 实战——跨工具规则迁移」的验收要把 抓包 START/ADDR/REG/DATA/STOP 完整帧，注入 NACK/超时验证重试与恢复，检查 CRC/长度/丢包=0 转成可执行断言或观测步骤，预期结果、实测值、差异与结论写入 规格 YAML/Markdown、命令输出、测试计数、上板日志或波形（I2C 传感器读写驱动）。 若无法自动验证，写明人工检查步骤、检查人、日期与结论，并将该项保留在「深化：数据手册引用规范：I2C 总线驱动 R03 实战——跨工具规则迁移」的遗留清单中跟踪到关闭；证据存放位置统一。 在 D02-deepen-056 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D02-deepen-056）。
6. **风险与反例。** 风险侧重点检查 地址左移右移混淆、无上拉或电平不匹配、从机卡死未做总线恢复 与 规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件：前者影响功能正确性，后者影响可追溯性与验收有效性（记录 D02-deepen-056）。 反例：只改代码不补验证，或为了让结果变绿而删测试/削弱断言；纠正方式是恢复失败现场，并针对「跨工具规则迁移：把同一约束在 AGENTS.md、Rules、系统提示与任务书之间映射并处理冲突…」补一条回归用例（记录 D02-deepen-056）。 在 D02-deepen-056 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D02-deepen-056）。
7. **权限、合规与成本。** 安全边界要先于效率设置：本页任务只允许访问完成「跨工具规则迁移：把同一约束在 AGENTS.md、Rules、系统提示与任务书之间映射并处理冲突…」所需的文件与端点，其他网络与外发默认拒绝，并留下审批记录（记录 D02-deepen-056）。 把权限、脱敏与预算检查写入任务书和 hooks 门禁，任何一项未记录时不得进入自动执行阶段（记录 D02-deepen-056）。 围绕 D02-deepen-056 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D02-deepen-056）。
8. **复盘与迁移。** 将本页的 规格 YAML/Markdown、命令输出、测试计数、上板日志或波形（I2C 传感器读写驱动） 归档到约定位置，字段包含命令、版本、日期、结论与遗留项，供下次任务开始前先读（记录 D02-deepen-056）。 本页结论只适用于已核验的 ESP32-S3 TRM（最新版，2026-12-16 核对）I2C 控制器章节；ESP-IDF v5.5 i2c_reg.h 基址 0x60013000/0x60027000…；升级后先做小样本回归，再更新页面中的事实、来源与适用版本（记录 D02-deepen-056）。 围绕 D02-deepen-056 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D02-deepen-056）。

## 任务书五件套模板（D02-deepen-056）

```markdown
# R03 任务书模板：深化：数据手册引用规范：I2C 总线驱动 R03 实战——跨工具规则迁移（记录 D02-deepen-056）
## 1. 目标（唯一可验收目标）
- 焦点：跨工具规则迁移：把同一约束在 AGENTS.md、Rules、系统提示与任务书之间映射并处理冲突；围绕「数据手册引用规范：I2C 总线驱动…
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

## 反例对照与上下文预算（D02-deepen-056）

| 维度 | 坏提示/反例 | 好提示/修复 | 本页落点 |
| --- | --- | --- | --- |
| 目标句 | “帮我把 深化：数据手册引用规范：I2C 总线驱动 R03… 改好” | 写清单一目标、允许目录、禁止项与验收命令 | D02-deepen-056 |
| 上下文 | 粘贴整份日志与无关手册截图 | 给路径+章节+版本：ESP32-S3 I2C 控制器（基址 0x60013000… | D02-deepen-056 |
| 输出 | 只给自然语言描述 | 要求 unified diff + 可执行验收输出 | `idf.py set-target esp32s3 &&…` |
| 验收 | “应该没问题” | 断言：抓包 START/ADDR/REG/DATA/STOP 完整帧，注入… | 失败日志原样保留 |

| 预算项 | 估算方式 | D02-deepen-056 参考值 |
| --- | --- | --- |
| 常驻规则 | 项目规则文件按需加载 | 347 token |
| 任务书 | 五件套 + 验收命令 | 347 token |
| 证据片段 | 只放 20–40 行错误窗口/手册章节 | 931 token |
| 输出预算 | diff + 测试摘要，不输出整份日志 | 649 token |
| 重试余量 | 预留 20% 防止返工超限 | 20% |

## 检查维度对照表（D02-deepen-056）

| 检查维度 | 「深化：数据手册引用规范：I2C 总线驱动 R03…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D02-deepen-056） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 I2C 文档 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D02-deepen-056） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D02-deepen-056） |
| 风险样例 | 是否覆盖 地址左移右移混淆、无上拉或电平不匹配、从机卡死未做总线恢复 | 反例、日志或测试用例 | 记录 D02-deepen-056 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D02-deepen-056 |

## 反模式与修正（D02-deepen-056）

1. **误区（D02-deepen-056）：** 在「深化：数据手册引用规范：I2C 总线驱动 R03…」中把「跨工具规则迁移：把同一约束在 AGENTS.md、Rules…」当成口号，没有写成可执行验收标准（D02-deepen-056）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 抓包 START/ADDR/REG/DATA/STOP 完整帧，注入 NACK…，留档输出与未覆盖边界。
2. **误区（D02-deepen-056）：** 处理「深化：数据手册引用规范：I2C 总线驱动 R03…」时忽略 地址左移右移混淆、无上拉或电平不匹配、从机卡死未做总线恢复 的触发条件，只按顺利路径测试（D02-deepen-056）；**纠正：** 为 D02-deepen-056 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D02-deepen-056）：** 撰写「深化：数据手册引用规范：I2C 总线驱动 R03…」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 I2C 文档（D02-deepen-056）；**纠正：** 回到 D02-deepen-056 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D02-deepen-056）：** 推进「深化：数据手册引用规范：I2C 总线驱动 R03…」时放任范围扩张、密钥进入上下文或无关文件被改写（D02-deepen-056）；**纠正：** 对 D02-deepen-056 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D02-deepen-056）：** 交付「深化：数据手册引用规范：I2C 总线驱动 R03…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D02-deepen-056）；**纠正：** 为 D02-deepen-056 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收核对清单（D02-deepen-056）

- [ ] 已写明「深化：数据手册引用规范：I2C 总线驱动 R03 实战——跨工具规则迁移」的范围、禁止项与完成定义（D02-deepen-056）
- [ ] 已核对 ESP-IDF ESP32-S3 I2C 文档 的版本/章节并记录核验日期 2026-12-16（D02-deepen-056）
- [ ] 已确认关键参数 SCL/SDA 各 4.7 kΩ 上拉至 3.3 V，注明 7 位地址（如 0x76）与… 与 ESP32-S3 / STM32G4 / RP2040（I2C… 实际版本一致（D02-deepen-056）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D02-deepen-056）
- [ ] 已为 地址左移右移混淆、无上拉或电平不匹配、从机卡死未做总线恢复 准备失败注入或反例检查（D02-deepen-056）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D02-deepen-056）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D02-deepen-056）
- [ ] 已将本页与相关 R03 页面互链并在团队模板/记录中归档（D02-deepen-056）

## 相关页面与深化（D02-deepen-056）

- R03 基础页：[r03-056-datasheet-cite-i2c.md](r03-056-datasheet-cite-i2c.md)
- 同模块关联：[r03-deepen-007-context-layers-spi-budget.md](r03-deepen-007-context-layers-spi-budget.md)
- 跨模块阅读 D05：[r03-001-min-repro.md](../d05-ai-debugging/r03-001-min-repro.md)（记录 D02-deepen-056）
- 专栏入口：[index.mdx](../index.mdx)（记录 D02-deepen-056）

## 来源核验（D02-deepen-056）

以下来源用于「深化：数据手册引用规范：I2C 总线驱动 R03…」口径核对（记录 D02-deepen-056），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 I2C 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-056）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-056）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-056）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-056）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-056）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-056）
