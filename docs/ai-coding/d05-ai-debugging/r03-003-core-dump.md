---
title: "core dump 与 GDB 回溯证据包：R03 总线场景实战"
description: "采集 core、bt full、寄存器与反汇编片段并要求符号表可复现；围绕 I2C 多路复用器通道切换（ESP32-S3 / STM32G4 / nRF52840）给出步骤、模板、反例与验收证据（第2层 R03，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d05", "round/r03", "AI 辅助调试", "新写"]
category: AI 辅助开发
round: R03
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "ESP-IDF ESP32-S3 I2C 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "GDB 文档 · https://sourceware.org/gdb/documentation/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Git bisect 文档 · https://git-scm.com/docs/git-bisect · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# core dump 与 GDB 回溯证据包：R03 总线场景实战

围绕「core dump 与 GDB 回溯证据包：R03 总线场景实战」，下面给出可直接复用的输入、示例、核对表与验收口径，核心焦点是「采集 core、bt full、寄存器与反汇编片段并要求符号表可复现；围绕 I2C 多路复用器通道切换…」。 本页锚点：主总线 SCL/SDA 上拉 4.7 kΩ，TCA9548A 复位引脚与地址配置 A0–A2 接地…；通道切换后等待 ≥100 µs…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「依次切换 8 个通道读写唯一 ID，验证通道互斥、错误通道回退与超时，记录切换次数与失败恢复次数…」为准（核验日期 2026-12-16，记录 D05-new-003）。

## 场景锚点与输入事实（D05-new-003）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 / STM32G4 / nRF52840（I2C 多路复用器通道切换） · 记录 D05-new-003 |
| 主题焦点 | 采集 core、bt full、寄存器与反汇编片段并要求符号表可复现；围绕 I2C 多路复用器通道切换（ESP32-S3 / STM32G4 / nRF52840）给出步骤、模板、反例与验收证据 · 记录 D05-new-003 |
| 关键参数/锚点 | 主总线 SCL/SDA 上拉 4.7 kΩ，TCA9548A 复位引脚与地址配置 A0–A2 接地…；通道切换后等待 ≥100 µs 再发起传输，切换失败恢复主通道，同一时刻仅选通一个子通道；记录 D05-new-003 · 记录 D05-new-003 |
| 寄存器/事实/环境 | ESP32-S3 I2C 控制器 + 外部 TCA9548A 控制寄存器（写 0x70 选择通道位图）；STM32G4 I2C_CR2 从机地址位域；nRF52840 TWIM 地址寄存器；手册依据：ESP32-S3 TRM I2C 控制器章节与 ESP-IDF v5.5 i2c_reg.h；TCA9548A 数据手册（Texas… · 记录 D05-new-003 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D05-new-003 |
| 验收指标 | 依次切换 8 个通道读写唯一 ID，验证通道互斥、错误通道回退与超时，记录切换次数与失败恢复次数；证据可追溯到需求编号与官方手册章节（D05-new-003） · 记录 D05-new-003 |
| 适用版本/核验日期 | ESP32-S3 TRM I2C 控制器章节与 ESP-IDF v5.5 i2c_reg.h；TCA9548A 数据手册（Texas Instruments，2026-12-16 核对）…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D05-new-003 |

## 场景拆解与适用边界（D05-new-003）

本页标识 core-dump（记录 D05-new-003）对应的工程场景是：core dump 与 GDB 回溯证据包：R03 总线场景实战。它的价值不在于堆叠术语，而在于把 采集 core、bt full、寄存器与反汇编片段并要求符号表可复现；围绕 I2C 多路复用器通道切换… 拆成可执行的输入、动作、证据与回滚，并明确 ESP32-S3 / STM32G4 / nRF52840（I2C 多路复用器通道切换） 上的适用版本与边界。

若要把本页 core-dump 迁移到新芯片、新 SDK 或新工具版本，先重跑 idf.py set-target esp32s3 && idf.py build 与关键边界样例，确认 通道位图写错导致多个子通道同时选通、上拉不足导致高电平异常、切换后未延时 与 规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件 的检查仍然有效，再更新来源日期与适用版本（记录 D05-new-003）。

记录 D05-new-003 的复核提示：把 ESP-IDF ESP32-S3 I2C 文档 的章节号、本地命令输出与失败样本放在同一证据目录；涉及 采集 core、bt full、寄存器与反汇编片段并要求符号表可复现；围绕 I2C 多路复用器通道切换… 的判断要写清输入、预期、实测和差异，便于另一位工程师在干净环境复现 core-dump。

## 关键结论（8 条）（D05-new-003）

1. **目标与边界。** 处理「core dump 与 GDB 回溯证据包：R03 总线场景实战」时先把「采集 core、bt full、寄存器与反汇编片段并要求符号表可复现；围绕 I2C…」的完成定义写清：依次切换 8 个通道读写唯一 ID，验证通道互斥、错误通道回退与超时，记录切换次数与失败恢复次数；证据可追溯到需求编号与官方手册章节…；范围之外的优化另开任务并保留基线。 对象是 ESP32-S3 / STM32G4 / nRF52840（I2C 多路复用器通道切换），所有结论都要落到 主总线 SCL/SDA 上拉 4.7 kΩ，TCA9548A 复位引脚与地址配置 A0–A2 接地…；通道切换后等待 ≥100 µs 再发起传输… 与一条可执行的验收命令上，而不是停留在概念解释（记录 D05-new-003）。 对于 D05-new-003，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D05-new-003）。
2. **输入与上下文。** 为「core dump 与 GDB 回溯证据包：R03 总线场景实战」收集证据时优先给路径、章节号与版本：ESP-IDF ESP32-S3 I2C 文档 为主来源，ESP32-S3 I2C 控制器 + 外部 TCA9548A 控制寄存器（写 0x70 选择通道位图）；STM32G4 I2C_CR2 从机地址位域；nRF52840 TWIM 地址寄存器；手册依据… 作为核对字段与反例来源。 把 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户数据 排除在主上下文之外，用文件路径和行号按需引用，保证「core dump 与 GDB 回溯证据包：R03 总线场景实战」的每次判断都能回溯到原始证据。 对于 D05-new-003，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D05-new-003）。
3. **事实与参数。** 本页涉及的事实字段包括 主总线 SCL/SDA 上拉 4.7 kΩ，TCA9548A 复位引脚与地址配置 A0–A2 接地…；通道切换后等待 ≥100 µs 再发起传输… 与 ESP32-S3 I2C 控制器 + 外部 TCA9548A 控制寄存器（写 0x70 选择通道位图）；STM32G4 I2C_CR2 从机地址位域；nRF52840 TWIM 地址寄存器；手册依据…；引用官方文档时保留章节、版本、URL 与核验日期 2026-12-16（记录 D05-new-003）。 在本页场景下，先确认 ESP32-S3 TRM I2C 控制器章节与 ESP-IDF v5.5 i2c_reg.h；TCA9548A 数据手册（Texas Instruments，2026-12-16 核对… 与硬件/仓库实际版本一致，再引用 主总线 SCL/SDA 上拉 4.7 kΩ，TCA9548A 复位引脚与地址配置 A0–A2 接地…；通道切换后等待 ≥100 µs 再发起传输… 的数字、章节或条款；无法核验的项标注待上板/待手册核对（记录 D05-new-003）。 围绕 D05-new-003 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D05-new-003）。
4. **执行与步骤。** 落地「core dump 与 GDB 回溯证据包：R03 总线场景实战」时先运行 `git diff --stat && idf.py set-target esp32s3 && idf.py build` 记录当前状态，再按单变量原则修改；每次修改后用 `idf.py set-target esp32s3 && idf.py build` 验证，失败则回到上一个可复现点。 改动范围与禁止项在任务开始前写明；配置、命令、diff 与输出摘要一起留档，保证另一位工程师在干净环境可复现「core dump 与 GDB 回溯证据包：R03 总线场景实战」的结果。 围绕 D05-new-003 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D05-new-003）。
5. **验证与证据。** 对「core dump 与 GDB 回溯证据包：R03 总线场景实战」的验收要把 依次切换 8 个通道读写唯一 ID，验证通道互斥、错误通道回退与超时，记录切换次数与失败恢复次数 转成可执行断言或观测步骤，预期结果、实测值、差异与结论写入 规格 YAML/Markdown、命令输出、测试计数、上板日志或波形（I2C 多路复用器通道切换）。 复验时对照 验收标准逐条可执行、证据映射覆盖 100%，关键寄存器与时序按 ESP32-S3 / STM32G4 / nRF52840 官方手册核对并记录核验日期…；涉及硬件的页面必须补充上板/寄存器读回/示波器证据，或明确写“仅主机模型验证，未上板”，不得混淆验证层级（记录 D05-new-003）。 围绕 D05-new-003 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D05-new-003）。
6. **风险与反例。** 在「core dump 与 GDB 回溯证据包：R03 总线场景实战」中最容易踩的坑是 通道位图写错导致多个子通道同时选通、上拉不足导致高电平异常、切换后未延时；把它写成页内反例与检查项，比事后追加口头提醒更有效。 反例：未经核验就采信模型生成的命令、寄存器或参数；纠正方式是回到 ESP-IDF ESP32-S3 I2C 文档 对照版本，再运行 `idf.py set-target esp32s3 && idf.py build` 或人工复核（记录 D05-new-003）。 围绕 D05-new-003 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D05-new-003）。
7. **权限、合规与成本。** 执行「采集 core、bt full、寄存器与反汇编片段并要求符号表可复现；围绕 I2C…」时先确认工具权限档位、沙箱与可写范围；不确定的命令先只读/干跑，再决定是否放行。 成本口径同步记录：评审工时、回归测试时间与代理上下文 token 预算（D05-new-003）；若调用量或工时超出预算，先压缩上下文、换更小模型或缩小任务，而不是无上限重试。 本页记录 D05-new-003 要求把「core dump 与 GDB 回溯证据包：R03 总线场景实战」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
8. **复盘与迁移。** 将本页的 规格 YAML/Markdown、命令输出、测试计数、上板日志或波形（I2C 多路复用器通道切换） 归档到约定位置，字段包含命令、版本、日期、结论与遗留项，供下次任务开始前先读（记录 D05-new-003）。 本页结论只适用于已核验的 ESP32-S3 TRM I2C 控制器章节与 ESP-IDF v5.5 i2c_reg.h；TCA9548A 数据手册（Texas Instruments，2026-12-16 核对…；升级后先做小样本回归，再更新页面中的事实、来源与适用版本（记录 D05-new-003）。 围绕 D05-new-003 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D05-new-003）。

## 调试最小闭环与假设记录（D05-new-003）

```bash
# R03 调试最小闭环（记录 D05-new-003）
# 1) 固定环境与版本，保存基线输出
uname -a; git rev-parse --short HEAD; git diff --stat && idf.py set-target esp32s3 && idf.py build
# 2) 运行失败用例并保存原始日志（不要只贴最后一行）
idf.py set-target esp32s3 && idf.py build > /tmp/r03_D05-new-003.before.log 2>&1; echo before_rc=$?
# 3) 只提取首个错误、时间戳窗口与相关寄存器/调用栈
grep -n -m 20 -E 'ERROR|FAIL|HardFault|panic|timeout|NACK|ORE' /tmp/r03_D05-new-003.before.log || true
# 4) 单变量修复后复验并对比 diff 与耗时
idf.py set-target esp32s3 && idf.py build > /tmp/r03_D05-new-003.after.log 2>&1; echo after_rc=$?
git diff --stat && git diff --check
```

| 假设编号 | 预测 | 验证命令 | 实测结论 |
| --- | --- | --- | --- |
| H1-03 | 最可能是 通道位图写错导致多个子通道同时选通、上拉不足导致高电平异常… | `idf.py set-target esp32s3 &&…` | 失败可复现（D05-new-003） |
| H2-03 | 边界输入触发错误路径 | 注入边界与超时 | 记录 D05-new-003 |
| H3-03 | 环境/版本差异导致 | 对照官方文档与版本 | 待复核时保留证据 |

## 判定矩阵（D05-new-003）

| 检查维度 | 「core dump 与 GDB 回溯证据包：R03…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D05-new-003） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 I2C 文档 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D05-new-003） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D05-new-003） |
| 风险样例 | 是否覆盖 通道位图写错导致多个子通道同时选通、上拉不足导致高电平异常、切换后未延时 | 反例、日志或测试用例 | 记录 D05-new-003 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D05-new-003 |

## 反例与纠偏（D05-new-003）

1. **误区（D05-new-003）：** 在「core dump 与 GDB 回溯证据包：R03 总线场景实战」中把「采集 core、bt full、寄存器与反汇编片段并要求符号表可复现；围绕…」当成口号，没有写成可执行验收标准（D05-new-003）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 依次切换 8 个通道读写唯一 ID，验证通道互斥、错误通道回退与超时…，留档输出与未覆盖边界。
2. **误区（D05-new-003）：** 处理「core dump 与 GDB 回溯证据包：R03 总线场景实战」时忽略 通道位图写错导致多个子通道同时选通、上拉不足导致高电平异常… 的触发条件，只按顺利路径测试（D05-new-003）；**纠正：** 为 D05-new-003 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D05-new-003）：** 撰写「core dump 与 GDB 回溯证据包：R03 总线场景实战」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 I2C 文档（D05-new-003）；**纠正：** 回到 D05-new-003 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D05-new-003）：** 推进「core dump 与 GDB 回溯证据包：R03 总线场景实战」时放任范围扩张、密钥进入上下文或无关文件被改写（D05-new-003）；**纠正：** 对 D05-new-003 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D05-new-003）：** 交付「core dump 与 GDB 回溯证据包：R03 总线场景实战」时只记录成功结果，不保存失败尝试、耗时与成本口径（D05-new-003）；**纠正：** 为 D05-new-003 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收清单（D05-new-003）

- [ ] 已写明「core dump 与 GDB 回溯证据包：R03 总线场景实战」的范围、禁止项与完成定义（D05-new-003）
- [ ] 已核对 ESP-IDF ESP32-S3 I2C 文档 的版本/章节并记录核验日期 2026-12-16（D05-new-003）
- [ ] 已确认关键参数 主总线 SCL/SDA 上拉 4.7 kΩ，TCA9548A 复位引脚与地址配置… 与 ESP32-S3 / STM32G4 / nRF52840（I2C… 实际版本一致（D05-new-003）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D05-new-003）
- [ ] 已为 通道位图写错导致多个子通道同时选通、上拉不足导致高电平异常… 准备失败注入或反例检查（D05-new-003）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D05-new-003）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D05-new-003）
- [ ] 已将本页与相关 R03 页面互链并在团队模板/记录中归档（D05-new-003）

## 相关页面（D05-new-003）

- R03 配套深化页：[r03-deepen-003-core-dump-team.md](r03-deepen-003-core-dump-team.md)
- 同模块关联：[r03-006-log-align.md](r03-006-log-align.md)
- 跨模块阅读 D08：[r03-001-large-split.md](../d08-ai-refactoring/r03-001-large-split.md)（记录 D05-new-003）
- 专栏入口：[index.mdx](../index.mdx)（记录 D05-new-003）

## 来源与核验日期（D05-new-003）

以下来源用于「core dump 与 GDB 回溯证据包：R03 总线场景实战」口径核对（记录 D05-new-003），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 I2C 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-003）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-003）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-003）
- GDB 文档：[https://sourceware.org/gdb/documentation/](https://sourceware.org/gdb/documentation/)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-003）
- Git bisect 文档：[https://git-scm.com/docs/git-bisect](https://git-scm.com/docs/git-bisect)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-003）
