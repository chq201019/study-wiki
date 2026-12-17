---
title: "排错与最小复现清单：R03 总线场景实战"
description: "现象、环境、假设、命令、日志与下一步记录模板；围绕 I2C 传感器读写驱动（ESP32-S3 / STM32G4 / RP2040）给出步骤、模板、反例与验收证据（第2层 R03，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d18", "round/r03", "清单与模板库", "新写"]
category: AI 辅助开发
round: R03
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "ESP-IDF ESP32-S3 I2C 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 提示工程指南 · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Anthropic 上下文工程 · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 排错与最小复现清单：R03 总线场景实战

本页从工程落地角度处理「排错与最小复现清单：R03 总线场景实战」，重点是把「现象、环境、假设、命令、日志与下一步记录模板；围绕 I2C 传感器读写驱动（ESP32-S3 /…」变成可验证的动作、参数与证据，覆盖 ESP32-S3 / STM32G4 / RP2040（I2C 传感器读写驱动）。 本页锚点：SCL/SDA 各 4.7 kΩ 上拉至 3.3 V，注明 7 位地址（如 0x76）与 GPIO…；100 kHz/400 kHz…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「抓包 START/ADDR/REG/DATA/STOP 完整帧，注入 NACK/超时验证重试与恢复，检查…」为准（核验日期 2026-12-16，记录 D18-new-005）。

## 事实锚点（D18-new-005）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 / STM32G4 / RP2040（I2C 传感器读写驱动） · 记录 D18-new-005 |
| 主题焦点 | 现象、环境、假设、命令、日志与下一步记录模板；围绕 I2C 传感器读写驱动（ESP32-S3 / STM32G4 / RP2040）给出步骤、模板、反例与验收证据 · 记录 D18-new-005 |
| 关键参数/锚点 | SCL/SDA 各 4.7 kΩ 上拉至 3.3 V，注明 7 位地址（如 0x76）与 GPIO…；100 kHz/400 kHz，单次读超时 10 ms，NACK 重试 ≤3 次，总线恢复 9 个 SCL…；记录 D18-new-005 · 记录 D18-new-005 |
| 寄存器/事实/环境 | ESP32-S3 I2C 控制器（基址 0x60013000 与 0x60027000，寄存器偏移以 ESP-IDF v5.5 i2c_reg.h 为准）；STM32G4 I2C_CR1/CR2/ISR/RXDR…；手册依据：ESP32-S3 TRM（最新版，2026-12-16 核对）I2C 控制器章节；ESP-IDF v5.5… · 记录 D18-new-005 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D18-new-005 |
| 验收指标 | 抓包 START/ADDR/REG/DATA/STOP 完整帧，注入 NACK/超时验证重试与恢复，检查 CRC/长度…；证据可追溯到需求编号与官方手册章节（D18-new-005） · 记录 D18-new-005 |
| 适用版本/核验日期 | ESP32-S3 TRM（最新版，2026-12-16 核对）I2C 控制器章节；ESP-IDF v5.5 i2c_reg.h 基址 0x60013000/0x60027000；STM32G4…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D18-new-005 |

## 场景拆解与适用边界（D18-new-005）

本页标识 debug（记录 D18-new-005）对应的工程场景是：排错与最小复现清单：R03 总线场景实战。它的价值不在于堆叠术语，而在于把 现象、环境、假设、命令、日志与下一步记录模板；围绕 I2C 传感器读写驱动（ESP32-S3 /… 拆成可执行的输入、动作、证据与回滚，并明确 ESP32-S3 / STM32G4 / RP2040（I2C 传感器读写驱动） 上的适用版本与边界。

本页 debug 强调证据层级：编译通过不等于测试通过，主机模型通过更不等于上板通过；涉及 现象、环境、假设、命令、日志与下一步记录模板；围绕 I2C 传感器读写驱动（ESP32-S3 /… 的寄存器、时序或电气参数必须回到 ESP-IDF ESP32-S3 I2C 文档 核对并标注验证方式（记录 D18-new-005）。

对 debug 的后续维护：关注 ESP-IDF ESP32-S3 I2C 文档 的版本更新与条款变化，定期检查 地址左移右移混淆、无上拉或电平不匹配、从机卡死未做总线恢复 相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步相关模板（记录 D18-new-005）。

## 实践要点速览（D18-new-005）

1. **目标与边界。** 围绕「排错与最小复现清单：R03 总线场景实战」，本页把「现象、环境、假设、命令、日志与下一步记录模板；围绕 I2C 传感器读写驱动（ESP32-S3 /…」落成可检查的输入、动作、产物与验收四段闭环，范围限定在 I2C 传感器读写驱动 的规格、任务拆解、实现与验收证据（D18-new-005），不顺手改写无关模块。 在 ESP32-S3 / STM32G4 / RP2040（I2C 传感器读写驱动） 上执行前先固定版本与基线：SCL/SDA 各 4.7 kΩ 上拉至 3.3 V，注明 7 位地址（如 0x76）与 GPIO…；100 kHz/400 kHz，单次读超时 10 ms…，并在任务卡写明退出条件、责任人、证据位置与回滚方式（记录 D18-new-005）。 对于 D18-new-005，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D18-new-005）。
2. **输入与上下文。** 上下文从 ESP-IDF ESP32-S3 I2C 文档 与本地仓库/日志窗口构建，先给出事实索引、文件路径与版本号，避免把整份手册或整段会话倾倒进去（记录 D18-new-005）。 把 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户数据 排除在主上下文之外，用文件路径和行号按需引用，保证「排错与最小复现清单：R03 总线场景实战」的每次判断都能回溯到原始证据。 本页记录 D18-new-005 要求把「排错与最小复现清单：R03 总线场景实战」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
3. **事实与参数。** 本页涉及的事实字段包括 SCL/SDA 各 4.7 kΩ 上拉至 3.3 V，注明 7 位地址（如 0x76）与 GPIO…；100 kHz/400 kHz，单次读超时 10 ms… 与 ESP32-S3 I2C 控制器（基址 0x60013000 与 0x60027000，寄存器偏移以 ESP-IDF v5.5 i2c_reg.h 为准）；STM32G4 I2C_CR1/CR2…；引用官方文档时保留章节、版本、URL 与核验日期 2026-12-16（记录 D18-new-005）。 所有易变事实（价格、许可、模型、寄存器地址、工具行为）都要标注适用版本与复查日期，不把某一时点信息当永久结论；本页记录 D18-new-005。 围绕 D18-new-005 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D18-new-005）。
4. **执行与步骤。** 落地「排错与最小复现清单：R03 总线场景实战」时先运行 `git diff --stat && idf.py set-target esp32s3 && idf.py build` 记录当前状态，再按单变量原则修改；每次修改后用 `idf.py set-target esp32s3 && idf.py build` 验证，失败则回到上一个可复现点。 改动范围与禁止项在任务开始前写明；配置、命令、diff 与输出摘要一起留档，保证另一位工程师在干净环境可复现「排错与最小复现清单：R03 总线场景实战」的结果。 围绕 D18-new-005 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D18-new-005）。
5. **验证与证据。** 对「排错与最小复现清单：R03 总线场景实战」的验收要把 抓包 START/ADDR/REG/DATA/STOP 完整帧，注入 NACK/超时验证重试与恢复，检查 CRC/长度/丢包=0 转成可执行断言或观测步骤，预期结果、实测值、差异与结论写入 规格 YAML/Markdown、命令输出、测试计数、上板日志或波形（I2C 传感器读写驱动）。 验证结论按“通过/需复核/驳回”三态记录，附原始命令与日期；任何一步失败都不得用删除测试或关闭警告的方式变绿（记录 D18-new-005）。 在 D18-new-005 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实。
6. **风险与反例。** 在「排错与最小复现清单：R03 总线场景实战」中最容易踩的坑是 地址左移右移混淆、无上拉或电平不匹配、从机卡死未做总线恢复；把它写成页内反例与检查项，比事后追加口头提醒更有效。 反例：把 规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件 留到交付后再说；纠正方式是在任务卡与检查清单中前置该项，并指定证据位置与负责人（记录 D18-new-005）。 围绕 D18-new-005 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D18-new-005）。
7. **权限、合规与成本。** 权限按最小授权处理：围绕「排错与最小复现清单：R03 总线场景实战」只开放必要目录与工具，写操作与命令执行保留审批，敏感路径与密钥排除在上下文之外。 成本口径同步记录：评审工时、回归测试时间与代理上下文 token 预算（D18-new-005）；若调用量或工时超出预算，先压缩上下文、换更小模型或缩小任务，而不是无上限重试。 对于 D18-new-005，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D18-new-005）。
8. **复盘与迁移。** 交付后在记录中写清「排错与最小复现清单：R03 总线场景实战」的适用边界、现象、环境、假设、命令、日志与下一步记录模板；围绕 I2C 传感器读写驱动（ESP32-S3 /… 的遗留项与下次复查日期，并把有效做法回写到团队模板与检查清单。 换芯片、模型或工具版本时，先重跑 `idf.py set-target esp32s3 && idf.py build` 与关键样例，对比 验收标准逐条可执行、证据映射覆盖 100%，关键寄存器与时序按 ESP32-S3 / STM32G4 / RP2040 官方手册核对并记录核验日期… 是否退化，再决定是否迁移并更新来源日期（记录 D18-new-005）。 对于 D18-new-005，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D18-new-005）。

## 模板与检查清单（D18-new-005）

```markdown
# R03 清单模板（记录 D18-new-005）
- [ ] 范围与禁止项已写清：现象、环境、假设、命令、日志与下一步记录模板；围绕 I2C 传感器读写驱动（ESP32-S3 / STM32G4 /…
- [ ] 对象版本已记录：ESP32-S3 / STM32G4 / RP2040（I2C 传感器读写驱动）
- [ ] 引脚/寄存器/时序已对照来源：SCL/SDA 各 4.7 kΩ 上拉至 3.3 V，注明 7 位地址（如 0x76）与 GPIO…；100 kHz/400 kHz，单次读超时…
- [ ] 主验证命令可运行：`idf.py set-target esp32s3 && idf.py build`
- [ ] 失败注入覆盖：地址左移右移混淆、无上拉或电平不匹配、从机卡死未做总线恢复
- [ ] 证据归档：命令输出 + diff + 日志/波形 + 来源日期
- [ ] 权限最小化与数据脱敏已确认
- [ ] 验收结论：通过 / 需复核 / 驳回（附负责人与日期）
```

| 模板字段 | 必填/可选 | 填写口径 | 证据位置（D18-new-005） |
| --- | --- | --- | --- |
| 目标与边界 | 必填 | 单一目标+禁止项 | 任务卡（D18-new-005） |
| 环境与版本 | 必填 | OS/工具/芯片/手册版本 | 页内事实表 |
| 验收命令 | 必填 | 可复跑且附退出码 | 命令日志 |
| 风险与回滚 | 必填 | 失败注入+回滚提交 | 记录 D18-new-005 |

## 核验对照表（D18-new-005）

| 检查维度 | 「排错与最小复现清单：R03 总线场景实战」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D18-new-005） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 I2C 文档 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D18-new-005） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D18-new-005） |
| 风险样例 | 是否覆盖 地址左移右移混淆、无上拉或电平不匹配、从机卡死未做总线恢复 | 反例、日志或测试用例 | 记录 D18-new-005 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D18-new-005 |

## 典型失败与纠正（D18-new-005）

1. **误区（D18-new-005）：** 在「排错与最小复现清单：R03 总线场景实战」中把「现象、环境、假设、命令、日志与下一步记录模板；围绕 I2C 传感器读写驱动…」当成口号，没有写成可执行验收标准（D18-new-005）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 抓包 START/ADDR/REG/DATA/STOP 完整帧，注入 NACK…，留档输出与未覆盖边界。
2. **误区（D18-new-005）：** 处理「排错与最小复现清单：R03 总线场景实战」时忽略 地址左移右移混淆、无上拉或电平不匹配、从机卡死未做总线恢复 的触发条件，只按顺利路径测试（D18-new-005）；**纠正：** 为 D18-new-005 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D18-new-005）：** 撰写「排错与最小复现清单：R03 总线场景实战」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 I2C 文档（D18-new-005）；**纠正：** 回到 D18-new-005 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D18-new-005）：** 推进「排错与最小复现清单：R03 总线场景实战」时放任范围扩张、密钥进入上下文或无关文件被改写（D18-new-005）；**纠正：** 对 D18-new-005 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D18-new-005）：** 交付「排错与最小复现清单：R03 总线场景实战」时只记录成功结果，不保存失败尝试、耗时与成本口径（D18-new-005）；**纠正：** 为 D18-new-005 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 交付前检查清单（D18-new-005）

- [ ] 已写明「排错与最小复现清单：R03 总线场景实战」的范围、禁止项与完成定义（D18-new-005）
- [ ] 已核对 ESP-IDF ESP32-S3 I2C 文档 的版本/章节并记录核验日期 2026-12-16（D18-new-005）
- [ ] 已确认关键参数 SCL/SDA 各 4.7 kΩ 上拉至 3.3 V，注明 7 位地址（如 0x76）与… 与 ESP32-S3 / STM32G4 / RP2040（I2C… 实际版本一致（D18-new-005）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D18-new-005）
- [ ] 已为 地址左移右移混淆、无上拉或电平不匹配、从机卡死未做总线恢复 准备失败注入或反例检查（D18-new-005）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D18-new-005）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D18-new-005）
- [ ] 已将本页与相关 R03 页面互链并在团队模板/记录中归档（D18-new-005）

## 延伸与互链（D18-new-005）

- R03 配套深化页：[r03-deepen-005-debug-template.md](r03-deepen-005-debug-template.md)
- 同模块关联：[r03-006-release.md](r03-006-release.md)（记录 D18-new-005）
- 跨模块阅读 D01：[r03-001-tool-01-selection.md](../d01-overview-tools/r03-001-tool-01-selection.md)（记录 D18-new-005）
- 专栏入口：[index.mdx](../index.mdx)（记录 D18-new-005）

## 参考来源（D18-new-005）

以下来源用于「排错与最小复现清单：R03 总线场景实战」口径核对（记录 D18-new-005），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 I2C 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-new-005）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-new-005）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-new-005）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-new-005）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-new-005）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-new-005）
