---
title: "寄存器转储与复位值对比：R03 总线场景实战"
description: "按手册核对基址、偏移、复位值、位域与写后读回证据；围绕 SPI Flash 指令与读写擦除（ESP32-S3 / STM32G4 / RP2040）给出步骤、模板、反例与验收证据（第2层 R03，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d05", "round/r03", "AI 辅助调试", "新写", "round/r05", "r05-原位深化"]
category: AI 辅助开发
round: R03
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "ESP-IDF ESP32-S3 SPI Flash 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/storage/spi_flash.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "GDB 文档 · https://sourceware.org/gdb/documentation/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Git bisect 文档 · https://git-scm.com/docs/git-bisect · 2026-12-16 访问 · 核验日期：2026-12-16"
deepened_in_r05: 第2层R05
r05_inplace: true
---

# 寄存器转储与复位值对比：R03 总线场景实战

面对「寄存器转储与复位值对比：R03 总线场景实战」，可靠做法是先固定对象、版本与证据，再讨论工具或模型选择；以下围绕「按手册核对基址、偏移、复位值、位域与写后读回证据；围绕 SPI Flash 指令与读写擦除…」展开。 本页锚点：CS/CLK/MOSI/MISO 或 IO0–IO3，3.3 V 供电，CS 上拉 10 kΩ…；SPI 时钟 ≤40 MHz（按器件规格）…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「读 JEDEC ID（0x9F）返回 3 字节厂商/型号/容量，擦除-写入-回读 4 KB 图案，掉电…」为准（核验日期 2026-12-16，记录 D05-new-007）。

## 对象、参数与验收锚点（D05-new-007）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 / STM32G4 / RP2040（SPI Flash 指令与读写擦除） · 记录 D05-new-007 |
| 主题焦点 | 按手册核对基址、偏移、复位值、位域与写后读回证据；围绕 SPI Flash 指令与读写擦除（ESP32-S3 / STM32G4 / RP2040）给出步骤、模板、反例与验收证据 · 记录 D05-new-007 |
| 关键参数/锚点 | CS/CLK/MOSI/MISO 或 IO0–IO3，3.3 V 供电，CS 上拉 10 kΩ…；SPI 时钟 ≤40 MHz（按器件规格），页编程 ≤256 B，4 KB 扇区擦除典型数十 ms，超时…；记录 D05-new-007 · 记录 D05-new-007 |
| 寄存器/事实/环境 | ESP32-S3 SPI_MEM 控制器与缓存映射（寄存器以 ESP-IDF v5.5 spi_mem_reg.h 为准）；STM32G4 QUADSPI_CR/AR/DLR；RP2040 QSPI 寄存器与 SSI；手册依据：ESP32-S3 TRM SPI/SPI_MEM 章节与 ESP-IDF v5.5 spi_mem_reg.h… · 记录 D05-new-007 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D05-new-007 |
| 验收指标 | 读 JEDEC ID（0x9F）返回 3 字节厂商/型号/容量，擦除-写入-回读 4 KB 图案，掉电/写保护注入；证据可追溯到需求编号与官方手册章节（D05-new-007） · 记录 D05-new-007 |
| 适用版本/核验日期 | ESP32-S3 TRM SPI/SPI_MEM 章节与 ESP-IDF v5.5 spi_mem_reg.h；STM32G4 RM0440 QUADSPI 章节；RP2040 数据手册 QSPI…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D05-new-007 |

## 场景拆解与适用边界（D05-new-007）

这条 R03 页面的唯一标识是 register-dump，主题为「寄存器转储与复位值对比：R03 总线场景实战」。它强调先写清范围与禁止项，再用 按手册核对基址、偏移、复位值、位域与写后读回证据；围绕 SPI Flash 指令与读写擦除（ESP32-S3… 驱动实现，避免把 ESP32-S3 / STM32G4 / RP2040（SPI Flash 指令与读写擦除） 的未验证假设写成既成事实。

若要把本页 register-dump 迁移到新芯片、新 SDK 或新工具版本，先重跑 idf.py set-target esp32s3 && idf.py build 与关键边界样例，确认 未先擦后写、4 字节地址模式未切换导致高地址回卷、写保护引脚悬空 与 规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件 的检查仍然有效，再更新来源日期与适用版本（记录 D05-new-007）。

记录 D05-new-007 的复核提示：把 ESP-IDF ESP32-S3 SPI Flash 文档 的章节号、本地命令输出与失败样本放在同一证据目录；涉及 按手册核对基址、偏移、复位值、位域与写后读回证据；围绕 SPI Flash 指令与读写擦除（ESP32-S3… 的判断要写清输入、预期、实测和差异，便于另一位工程师在干净环境复现 register-dump。

## 方法要点（8 条）（D05-new-007）

1. **目标与边界。** 「寄存器转储与复位值对比：R03 总线场景实战」的目标不是堆叠术语，而是把「按手册核对基址、偏移、复位值、位域与写后读回证据；围绕 SPI Flash 指令与读写擦除…」变成可复跑的动作、参数与证据，默认只改允许目录。 对象是 ESP32-S3 / STM32G4 / RP2040（SPI Flash 指令与读写擦除），所有结论都要落到 CS/CLK/MOSI/MISO 或 IO0–IO3，3.3 V 供电，CS 上拉 10 kΩ…；SPI 时钟 ≤40 MHz（按器件规格），页编程… 与一条可执行的验收命令上，而不是停留在概念解释（记录 D05-new-007）。 对于 D05-new-007，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核。
2. **输入与上下文。** 输入先准备 ESP-IDF ESP32-S3 SPI Flash 文档 的版本/章节/访问记录，以及 ESP32-S3 SPI_MEM 控制器与缓存映射（寄存器以 ESP-IDF v5.5 spi_mem_reg.h 为准）；STM32G4 QUADSPI_CR/AR/DLR；RP2040 QSPI… 的最小事实集；资料缺失时先补来源，不让模型凭记忆填空（记录 D05-new-007）。 长材料只保留与「按手册核对基址、偏移、复位值、位域与写后读回证据；围绕 SPI Flash 指令与读写擦除…」直接相关的窗口，其他内容做成可检索索引；未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户数据 不进入主提示词。 围绕 D05-new-007 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移。
3. **事实与参数。** 关键事实以 CS/CLK/MOSI/MISO 或 IO0–IO3，3.3 V 供电，CS 上拉 10 kΩ…；SPI 时钟 ≤40 MHz（按器件规格），页编程… 为准，核对时同时写明单位与位宽（ms/µs、kHz/MHz、µA/mA、十六进制位域），避免数值正确但量纲错误（记录 D05-new-007）。 涉及 ESP32-S3 / STM32G4 / RP2040（SPI Flash 指令与读写擦除） 的运行环境与版本前提（ESP32-S3 TRM SPI/SPI_MEM 章节与 ESP-IDF v5.5 spi_mem_reg.h；STM32G4 RM0440 QUADSPI 章节；RP2040…）要在页内显式写出；与旧文章冲突时以当前官方文档和实测结果为准（记录 D05-new-007）。 本页记录 D05-new-007 要求把「寄存器转储与复位值对比：R03 总线场景实战」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
4. **执行与步骤。** 执行按小步推进：先用 `git diff --stat && idf.py set-target esp32s3 && idf.py build` 建立基线，再完成「按手册核对基址、偏移、复位值、位域与写后读回证据；围绕 SPI Flash 指令与读写擦除…」的最小改动，每一步运行 `idf.py set-target esp32s3 && idf.py build` 并保存退出码、输出摘要与耗时。 每个小步只改一个变量，提交信息写清目的、范围与验证命令；若连续多轮未收敛，停止叠加补丁，回到最小复现与「SPI Flash 指令与读写擦除 的规格、任务拆解、实现与验收证据（D05-new-007）」的原始目标重新拆分。 在 D05-new-007 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实。
5. **验证与证据。** 对「寄存器转储与复位值对比：R03 总线场景实战」的验收要把 读 JEDEC ID（0x9F）返回 3 字节厂商/型号/容量，擦除-写入-回读 4 KB 图案，掉电/写保护注入 转成可执行断言或观测步骤，预期结果、实测值、差异与结论写入 规格 YAML/Markdown、命令输出、测试计数、上板日志或波形（SPI Flash 指令与读写擦除）。 若无法自动验证，写明人工检查步骤、检查人、日期与结论，并将该项保留在「寄存器转储与复位值对比：R03 总线场景实战」的遗留清单中跟踪到关闭；证据存放位置统一。 本页记录 D05-new-007 要求把「寄存器转储与复位值对比：R03 总线场景实战」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
6. **风险与反例。** 风险侧重点检查 未先擦后写、4 字节地址模式未切换导致高地址回卷、写保护引脚悬空 与 规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件：前者影响功能正确性，后者影响可追溯性与验收有效性（记录 D05-new-007）。 反例：只改代码不补验证，或为了让结果变绿而删测试/削弱断言；纠正方式是恢复失败现场，并针对「按手册核对基址、偏移、复位值、位域与写后读回证据；围绕 SPI Flash 指令与读写擦除…」补一条回归用例。 本页记录 D05-new-007 要求把「寄存器转储与复位值对比：R03 总线场景实战」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
7. **权限、合规与成本。** 安全边界要先于效率设置：本页任务只允许访问完成「按手册核对基址、偏移、复位值、位域与写后读回证据；围绕 SPI Flash 指令与读写擦除…」所需的文件与端点，其他网络与外发默认拒绝，并留下审批记录。 把权限、脱敏与预算检查写入任务书和 hooks 门禁，任何一项未记录时不得进入自动执行阶段（记录 D05-new-007）。 本页记录 D05-new-007 要求把「寄存器转储与复位值对比：R03 总线场景实战」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
8. **复盘与迁移。** 交付后在记录中写清「寄存器转储与复位值对比：R03 总线场景实战」的适用边界、按手册核对基址、偏移、复位值、位域与写后读回证据；围绕 SPI Flash 指令与读写擦除… 的遗留项与下次复查日期，并把有效做法回写到团队模板与检查清单。 跨工具或跨版本迁移前，把「按手册核对基址、偏移、复位值、位域与写后读回证据；围绕 SPI Flash 指令与读写擦除…」的规则、命令与验收项映射到新环境，逐项确认等价后再切换，保留旧方案回滚路径。 本页记录 D05-new-007 要求把「寄存器转储与复位值对比：R03 总线场景实战」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。

## 调试最小闭环与假设记录（D05-new-007）

```bash
# R03 调试最小闭环（记录 D05-new-007）
# 1) 固定环境与版本，保存基线输出
uname -a; git rev-parse --short HEAD; git diff --stat && idf.py set-target esp32s3 && idf.py build
# 2) 运行失败用例并保存原始日志（不要只贴最后一行）
idf.py set-target esp32s3 && idf.py build > /tmp/r03_D05-new-007.before.log 2>&1; echo before_rc=$?
# 3) 只提取首个错误、时间戳窗口与相关寄存器/调用栈
grep -n -m 20 -E 'ERROR|FAIL|HardFault|panic|timeout|NACK|ORE' /tmp/r03_D05-new-007.before.log || true
# 4) 单变量修复后复验并对比 diff 与耗时
idf.py set-target esp32s3 && idf.py build > /tmp/r03_D05-new-007.after.log 2>&1; echo after_rc=$?
git diff --stat && git diff --check
```

| 假设编号 | 预测 | 验证命令 | 实测结论 |
| --- | --- | --- | --- |
| H1-07 | 最可能是 未先擦后写、4 字节地址模式未切换导致高地址回卷、写保护引脚悬空 | `idf.py set-target esp32s3 &&…` | 失败可复现（D05-new-007） |
| H2-07 | 边界输入触发错误路径 | 注入边界与超时 | 记录 D05-new-007 |
| H3-07 | 环境/版本差异导致 | 对照官方文档与版本 | 待复核时保留证据 |

## 风险与证据矩阵（D05-new-007）

| 检查维度 | 「寄存器转储与复位值对比：R03 总线场景实战」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D05-new-007） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 SPI Flash 文档 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D05-new-007） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D05-new-007） |
| 风险样例 | 是否覆盖 未先擦后写、4 字节地址模式未切换导致高地址回卷、写保护引脚悬空 | 反例、日志或测试用例 | 记录 D05-new-007 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D05-new-007 |

## 常见误区（D05-new-007）

1. **误区（D05-new-007）：** 在「寄存器转储与复位值对比：R03 总线场景实战」中把「按手册核对基址、偏移、复位值、位域与写后读回证据；围绕 SPI Flash…」当成口号，没有写成可执行验收标准（D05-new-007）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 读 JEDEC ID（0x9F）返回 3 字节厂商/型号/容量，擦除-写入-回读 4…，留档输出与未覆盖边界。
2. **误区（D05-new-007）：** 处理「寄存器转储与复位值对比：R03 总线场景实战」时忽略 未先擦后写、4 字节地址模式未切换导致高地址回卷、写保护引脚悬空 的触发条件，只按顺利路径测试（D05-new-007）；**纠正：** 为 D05-new-007 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D05-new-007）：** 撰写「寄存器转储与复位值对比：R03 总线场景实战」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 SPI Flash 文档（D05-new-007）；**纠正：** 回到 D05-new-007 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D05-new-007）：** 推进「寄存器转储与复位值对比：R03 总线场景实战」时放任范围扩张、密钥进入上下文或无关文件被改写（D05-new-007）；**纠正：** 对 D05-new-007 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D05-new-007）：** 交付「寄存器转储与复位值对比：R03 总线场景实战」时只记录成功结果，不保存失败尝试、耗时与成本口径（D05-new-007）；**纠正：** 为 D05-new-007 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 自查清单（D05-new-007）

- [ ] 已写明「寄存器转储与复位值对比：R03 总线场景实战」的范围、禁止项与完成定义（D05-new-007）
- [ ] 已核对 ESP-IDF ESP32-S3 SPI Flash 文档 的版本/章节并记录核验日期 2026-12-16（D05-new-007）
- [ ] 已确认关键参数 CS/CLK/MOSI/MISO 或 IO0–IO3，3.3 V 供电，CS 上拉 10… 与 ESP32-S3 / STM32G4 / RP2040（SPI… 实际版本一致（D05-new-007）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D05-new-007）
- [ ] 已为 未先擦后写、4 字节地址模式未切换导致高地址回卷、写保护引脚悬空 准备失败注入或反例检查（D05-new-007）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D05-new-007）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D05-new-007）
- [ ] 已将本页与相关 R03 页面互链并在团队模板/记录中归档（D05-new-007）

## 关联阅读（D05-new-007）

- R03 配套深化页：[r03-deepen-007-register-dump-cost.md](r03-deepen-007-register-dump-cost.md)
- 同模块关联：[r03-009-debug-pack.md](r03-009-debug-pack.md)（记录 D05-new-007）
- 跨模块阅读 D08：[r03-001-large-split.md](../d08-ai-refactoring/r03-001-large-split.md)（记录 D05-new-007）
- 专栏入口：[index.mdx](../index.mdx)（记录 D05-new-007）

## 资料来源（D05-new-007）

以下来源用于「寄存器转储与复位值对比：R03 总线场景实战」口径核对（记录 D05-new-007），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 SPI Flash 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/storage/spi_flash.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/storage/spi_flash.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-007）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-007）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-007）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-007）
- GDB 文档：[https://sourceware.org/gdb/documentation/](https://sourceware.org/gdb/documentation/)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-007）
- Git bisect 文档：[https://git-scm.com/docs/git-bisect](https://git-scm.com/docs/git-bisect)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-007）


---

## 第 2 层 R05 深化说明（AI 辅助调试 · D05-inplace-010）

> **第 2 层 R05 原位深化说明（核验日期：2026-12-16）**：本区块为「寄存器转储与复位值对比：R03 总线场景实战」的 R05 原位补充，保留上方 R01–R04 全部正文与原 URL 不变；围绕无线/网络/协议调试的「以太网 PHY/RJ45 链路与 RMII 场景下的寄存器/配置差异对比：复现步骤、观测命令、日志/抓包证据、假设表…」追加 10 条可核验事实、8 条新要点、寄存器/配置差异对比 模板、反例与检查清单，并与 [R05 对应页](r05-079-register-diff-eth-phy.md) 双向互链。

「寄存器转储与复位值对比：R03 总线场景实战」不假设读者已记住手册细节，因此把对象「以太网 PHY/RJ45 链路与 RMII」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D05-inplace-010）。 本页按 寄存器/配置差异对比 组织：验收命令为 `ip link show eth0 && cat /sys/class/net/eth0/carrier`，通过标准为「保存正常与异常场景下的完整寄存器/配置 dump 及时间点（补充：见「寄存器转储与复位值对比：R03 总线场景实战」）。」，核验日期 2026-12-16；算例口径 种子 6044 示例：帧长 52 B、CRC16=0x0EDC、RSSI -89 dBm、退避 16 s、输入约 764 token/输出约 404 token（示例单价折算 USD 0.000714）。

### 场景事实卡：寄存器转储与复位值对比：R03…（D05-inplace-010）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 以太网 PHY/RJ45 链路与 RMII · 记录 D05-inplace-010 |
| 主题焦点 | 以太网 PHY/RJ45 链路与 RMII 场景下的寄存器/配置差异对比：复现步骤、观测命令、日志/抓包证据、假设表、修复验证与回归清单（核验日期 2026-12-16）；在既有页「寄存器转储与复位值对比：R03… · 记录 D05-inplace-010 |
| 关键参数/锚点 | 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN… · 记录 D05-inplace-010 |
| 寄存器/环境/约束 | BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03… · 记录 D05-inplace-010 |
| 主验证命令 | `ip link show eth0 && cat /sys/class/net/eth0/carrier` · 记录 D05-inplace-010 |
| 验收指标 | 保存正常与异常场景下的完整寄存器/配置 dump 及时间点。 · 记录 D05-inplace-010 |
| 适用版本/核验日期 | STM32G4+LAN8720A (RMII) / STM32G4+W5500 (SPI) / ESP32-S3+LAN8720 (RMII) /…；核验日期：2026-12-16 · 记录 D05-inplace-010 |

### 关键字段与命令速查表：寄存器转储与复位值对比：R03 总线场景实战（D05-inplace-010）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | STM32G4+LAN8720A (RMII) / STM32G4+W5500 (SPI) / ESP32-S3+LAN8720 (RMII) / RTL8211F (RGMII 千兆) | 页面对象 以太网 PHY（D05-inplace-010） |
| 关键参数与范围 | 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522 B） | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | RMII REF_CLK 50 MHz±50 ppm；MDC ≤2.5 MHz（IEEE 802.3）；自协商 1–3 s；链路 up 后 1–2 s 稳定；复位保持 ≥10 ms | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | RMII：TX_EN/TXD0/TXD1/RXD0/RXD1/CRS_DV/REF_CLK + MDIO/MDC；RJ45 引脚 1(TX+)/2(TX−)/3(RX+)/6(RX−)；变压器中心抽头 3.3 V 100 nF+10 µF；屏蔽壳 1 nF/2 kV+1 MΩ… | 按板级设计与数据手册检查 |
| 常用命令 | ip link show eth0 && cat /sys/class/net/eth0/carrier ; ethtool eth0 \| grep -E 'Speed\|Duplex\|Link detected\|Auto-negotiation' ; ethtool -S eth0 \| grep… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1200) esp_eth: link up, speed 100 Mbps, duplex full ; E (3400) eth: phy read timeout addr=0 ; W (5200) lan8720: BMCR=0x3100 BMSR=0x782d | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | STM32/ESP32 开发板 + LAN8720 模块 + 网线 + 交换机 + 示波器（50 MHz 时钟/眼图）+ 网络测试仪/iperf3 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 6044 示例：帧长 52 B、CRC16=0x0EDC、RSSI -89 dBm、退避 16 s、输入约 764 token/输出约 404 token（示例单价折算 USD 0.000714） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-eth；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D05-inplace-010 的版本、链接与复查周期 |

### 数据与来源事实（D05-inplace-010）

- **事实 1：** RMII 接口使用 50 MHz 参考时钟，信号包括 TX_EN、TXD0、TXD1、RXD0、RXD1、CRS_DV 以及 MDIO/MDC 管理接口。（D05-inplace-010）
- **事实 2：** 100BASE-TX 使用两对双绞线：RJ45 引脚 1(TX+)、2(TX−)、3(RX+)、6(RX−)；1000BASE-T 使用全部 4 对 8 芯。（D05-inplace-010）
- **事实 3：** PHY 标准寄存器 BMCR 0x00 bit15 软复位（自清除）、bit12 自动协商使能、bit9 重启协商；BMSR 0x01 bit2 链路状态、bit5 协商完成。（D05-inplace-010）
- **事实 4：** 以太网帧最小 64 字节（含 4 字节 FCS），最大 1518 字节（不含 802.1Q 标签），带 VLAN 标签为 1522 字节。（D05-inplace-010）
- **事实 5：** 以太网 FCS 使用 CRC-32 多项式 0x04C11DB7（反射形式 0xEDB88320），初值 0xFFFFFFFF，结果取反并低字节先发送。（D05-inplace-010）
- **事实 6：** 寄存器检查需记录芯片型号、SDK 版本、地址、复位值、当前值与读写属性。（D05-inplace-010）
- **事实 7：** 只读/写 1 清除（W1C）/自清除位不能按普通读写理解，写回读值可能误清中断。（D05-inplace-010）
- **事实 8：** 对比两份配置（正常 vs 异常）时按功能块分组：射频、时钟、GPIO、DMA、协议栈选项。（D05-inplace-010）
- **事实 9：** 读回寄存器后要回读确认，特别是间接寻址/页切换寄存器（如 SPI 屏、射频芯片 bank）。（D05-inplace-010）
- **事实 10：** 种子 2748 示例：帧长 116 B、CRC16=0x47FC、RSSI -93 dBm、退避 8 s、输入约 1668 token/输出约 468 token（示例单价折算 USD 0.001062）（D05-inplace-010）

### 工程场景与边界条件（D05-inplace-010）

本页 D05-inplace-010 的讨论边界限定在 以太网 PHY/RJ45 链路与 RMII：不做无关 refactor，只围绕 寄存器/配置差异对比 收集可验证证据，种子 6044 示例：帧长 52 B、CRC16=0x0EDC、RSSI -89 dBm、退避 16 s、输入约 764 token/输出约 404 token（示例单价折算 USD 0.000714）。（记录 S2748-0477/1） 把正常与异常现象都转为可判定条目，并保存到 以太网 PHY/RJ45 链路与 RMII 的证据目录；参数 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522…。（记录 S2748-0477/2）

本页证据要求写明：以太网 FCS 使用 CRC-32 多项式 0x04C11DB7（反射形式 0xEDB88320），初值 0xFFFFFFFF，结果取反并低字节先发送。（D05-inplace-010），并据此记录 S2748-0477。 在 D05-inplace-010 的证据表中补一行：只读/写 1 清除（W1C）/自清除位不能按普通读写理解，写回读值可能误清中断。（D05-inplace-010）（编号 S2748-0477）。 现场核对项（D05-inplace-010）：读回寄存器后要回读确认，特别是间接寻址/页切换寄存器（如 SPI 屏、射频芯片 bank）。（D05-inplace-010），同时保留 S2748-0477 的原始输出。

另一条可核验信息：种子 2748 示例：帧长 116 B、CRC16=0x47FC、RSSI -93 dBm、退避 8 s、输入约 1668 token/输出约 468 token（示例单价折算 USD 0.001062）（D05-inplace-010）；它决定 以太网 PHY/RJ45 链路与 RMII 的排错顺序与回退点（D05-inplace-010 / S2748-0477）。 面向 以太网 PHY/RJ45 链路与 RMII，BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03、ANAR 0x04、ANLPAR 0x05；若偏差超阈值，按 D05-inplace-010 的步骤回退（S2748-0477）。 对 D05-inplace-010 的预算口径（S2748-0477）：输入 764 token、输出 404 token、折算 USD 0.000714；伴随 0x0EDC/52 B/-89 dBm/16 s 的复算参数。

团队复用时把本页的检查清单和模板放入 以太网 PHY/RJ45 链路与 RMII 的证据包，并在合并前核对权限、脱敏与成本口径（补充：见「寄存器转储与复位值对比：R03 总线场景实战」）。（记录 S2748-0477/3） 验收以「保存正常与异常场景下的完整寄存器/配置 dump 及时间点。」为硬条件，未通过不得标记完成；遗留项写清负责人、复查日期与回退路径（补充：见「寄存器转储与复位值对比：R03 总线场景实战」）。（记录 S2748-0477/4）

对 D05-inplace-010 的验收而言，STM32/ESP32 开发板 + LAN8720 模块 + 网线 + 交换机 + 示波器（50 MHz 时钟/眼图）+ 网络测试仪/iperf3；核对通过后登记 S2748-0477。 从 以太网 PHY/RJ45 链路与 RMII 的观测点出发，典型故障现象：link up 但 ping 不通；D05-inplace-010 的复跑结果记入 S2748-0477。 复核 D05-inplace-010 时逐字确认：日志样例：I (1200) esp_eth: link up, speed 100 Mbps, duplex full（S2748-0477）。 编号 S2748-0477（D05-inplace-010）的算例条件：CRC16=0x0EDC，帧长 52 B，信号 -89 dBm，重试退避 16 s，预算 764+404 token（USD 0.000714）。

D05-inplace-010 记录的对象为 以太网 PHY/RJ45 链路与 RMII，主验证命令 `ip link show eth0 && cat /sys/class/net/eth0/carrier`；本文用 寄存器/配置差异对比 组织事实、操作与反例，种子 6044 示例：帧长 52 B、CRC16=0x0EDC、RSSI -89 dBm、退避 16 s、输入约 764 token/输出约 404 token（示例单价折算 USD 0.000714）。（记录 S2748-0477/5） 编号 S2748-0477（D05-inplace-010）的算例条件：CRC16=0x0EDC，帧长 52 B，信号 -89 dBm，重试退避 16 s，预算 764+404 token（USD 0.000714）。 复查周期：易变信息（价格/版本/许可/API）按 30–90 天复核，链接与手册版本在变更时同步更新（补充：见「寄存器转储与复位值对比：R03 总线场景实战」）。（记录 S2748-0477/6）

对 D05-inplace-010 而言，日志样例：W (5200) lan8720: BMCR=0x3100 BMSR=0x782d，这是后续判定与回归的依据（S2748-0477）。 结合 寄存器/配置差异对比，PHY 地址 strap 冲突；若与预期不符，按 S2748-0477 回到原始证据定位（D05-inplace-010）。 具体到 D05-inplace-010：页切换寄存器未切页读错地址；未区分复位值与运行值；写 1 清除位误操作。

### 落地步骤要点（8 条）（D05-inplace-010）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `ip link show eth0 && cat /sys/class/net/eth0/carrier` 的退出码/摘要，再决定是否修改配置或代码。 记录 D05-inplace-010：对象 以太网 PHY/RJ45 链路与 RMII，方法 寄存器/配置差异对比，验收命令 `ip link show eth0 && cat /sys/class/net/eth0/carrier`。
2. **输入证据与上下文。** 把 ESP-IDF Ethernet 文档 的适用版本、章节与本地 `ip link show eth0 && cat /sys/class/net/eth0/carrier` 输出放在同一证据目录，抓包导出摘要字段并脱敏。 本页输入标识 register-diff-eth-phy，来源锚点 ESP-IDF Ethernet 文档，算例/预算 种子 6044 示例：帧长 52 B、CRC16=0x0EDC、RSSI -89 dBm、退避 16 s、输入约 764 token/输出约 404 token（示例单价折算 USD 0.000714）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例 种子 6044 示例：帧长 52 B、CRC16=0x0EDC、RSSI -89 dBm、退避 16 s、输入约 764 token/输出约 404 token（示例单价折算 USD 0.000714） 仅用于说明计算口径。 核验口径 D05-inplace-010：10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522…；寄存器/字段 BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `ip link show eth0 && cat /sys/class/net/eth0/carrier` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。 步骤记录 D05-inplace-010：先执行 `ip link show eth0 && cat /sys/class/net/eth0/carrier` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。 通过标准（D05-inplace-010）：保存正常与异常场景下的完整寄存器/配置 dump 及时间点。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。 反例记录（D05-inplace-010）：RMII 50 MHz 时钟未由 PHY/外部提供或频率偏差大；次级风险 PHY 地址 strap 冲突。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。 边界记录（D05-inplace-010）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。 复查安排（D05-inplace-010）：下次重跑 `ip link show eth0 && cat /sys/class/net/eth0/carrier`，更新来源日期与遗留项清单。

## 命令与模板实操记录（D05-inplace-010）

以下命令按 以太网 PHY/RJ45 链路与 RMII 与 寄存器/配置差异对比 的路径改写后执行，输出与版本需保存到证据目录（记录 D05-inplace-010）（补充：见「寄存器转储与复位值对比：R03 总线场景实战」）。

```bash
ip link show eth0 && cat /sys/class/net/eth0/carrier
ethtool eth0 | grep -E 'Speed|Duplex|Link detected|Auto-negotiation'
ethtool -S eth0 | grep -Ei 'err|drop|crc|collision'
ip -s link show eth0
ping -I eth0 -c 100 -i 0.01 192.168.1.1
# 寄存器/配置差异对比 记录：保存正常与异常场景下的完整寄存器/配置 dump 及时间点。
git diff --stat && git rev-parse --short HEAD
# 证据保存与校验：种子 6044 示例：帧长 52 B、CRC16=0x0EDC、RSSI -89 dBm、退避 16 s、输入约 764 token/输出约 404 token（示例单价折算 USD 0.000714）
sha256sum evidence_D05-inplace-010.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 现场证据采集骨架（D05-inplace-010）

```text
# 观测点：STM32/ESP32 开发板 + LAN8720 模块 + 网线 + 交换机 + 示波器（50 MHz 时钟/眼图）+ 网络测试仪/iperf3
# 假设 1：RMII 50 MHz 时钟未由 PHY/外部提供或频率偏差大
# 假设 2：PHY 地址 strap 冲突
# 预期日志样例：I (1200) esp_eth: link up, speed 100 Mbps, duplex full
# 注入/回退：拔网线观察 carrier → 采集证据 → 恢复环境
# 判定：上电 3 s 内 link up 且速率/双工符合预期
# 方法要点：保存正常与异常场景下的完整寄存器/配置 dump 及时间点。；按模块分组 diff，标注地址、字段、期望值与实际值。
```

## 核对、判定与证据矩阵（D05-inplace-010）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「寄存器转储与复位值对比：R03 总线场景实战」核对：link down | 差分对/变压器/时钟/复位或 PHY 地址错 | 示波器看 50 MHz+MDIO 读 PHYID | PHYID 读回非 0xFFFF 且 BMSR link=1 |
| 检查维度 2 | 「寄存器转储与复位值对比：R03 总线场景实战」核对：link up 但不通 | IP/网关/ARP 或 MAC 配置错误 | tcpdump arp + ip addr/route | ARP 请求有应答且路由正确 |
| 检查维度 3 | 「寄存器转储与复位值对比：R03 总线场景实战」核对：丢包/CRC 错 | 阻抗不连续、变压器不良或时钟抖动 | ethtool -S crc + 眼图 | crc 错误 0 增长且 1000 包 ping 丢包 0 |
| 检查维度 4 | 「寄存器转储与复位值对比：R03 总线场景实战」核对：保存正常与异常场景下的完整寄存器/配置 dump 及时间点。 | 是否满足「保存正常与异常场景下的完整寄存器/配置 dump 及时间点。」 | 命令 `ip link show eth0 && cat /sys/class/net/eth0… | 通过 / 需复核（D05-inplace-010） |
| 检查维度 5 | 「寄存器转储与复位值对比：R03 总线场景实战」核对：按模块分组 diff，标注地址、字段、期望值与实际值。 | 是否满足「按模块分组 diff，标注地址、字段、期望值与实际值。」 | 命令 `ip link show eth0 && cat /sys/class/net/eth0… | 通过 / 需复核（D05-inplace-010） |

## 成本与时间口径（D05-inplace-010）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 764 token / 输出约 404 token | 按示例单价折算 USD 0.000714；种子 6044 示例：帧长 52 B、CRC16=0x0EDC、RSSI -89 dBm、退避 16 s、输入约 764 token/输出约 404 token（示例单价折算 USD 0.000714） |
| 重试/退避 | 指数退避示例 16 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -89 dBm，帧长 52 B，CRC16=0x0EDC | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D05-inplace-010 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

### 反例与修正（D05-inplace-010）

- **误区 1：** 把「RMII 50 MHz 时钟未由 PHY/外部提供或频率偏差大」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D05-inplace-010）。 纠正：PHY 地址 strap 冲突（记录 D05-inplace-010）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF Ethernet 文档 的适用版本/章节需与 以太网 PHY/RJ45 链路与 RMII 匹配（D05-inplace-010）。 纠正：网络变压器中心抽头未正确去耦或差分对反接（记录 D05-inplace-010）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 PHY 地址 strap 冲突，必须保留失败输出与 diff（D05-inplace-010）。 纠正：页切换寄存器未切页读错地址；未区分复位值与运行值；写 1 清除位误操作（记录 D05-inplace-010）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 6044 示例：帧长 52 B、CRC16=0x0EDC、RSSI -89 dBm、退避 16 s、输入约 764 token/输出约 404 token（示例单价折算 USD 0.000714） 仅作口径说明，上板需仪器与环境记录（D05-inplace-010）。 纠正：RMII 50 MHz 时钟未由 PHY/外部提供或频率偏差大（记录 D05-inplace-010）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D05-inplace-010）。 纠正：PHY 地址 strap 冲突（记录 D05-inplace-010）。

### 验收核对表（D05-inplace-010）

- [ ] 保存正常与异常场景下的完整寄存器/配置 dump 及时间点。（D05-inplace-010）
- [ ] 按模块分组 diff，标注地址、字段、期望值与实际值。（D05-inplace-010）
- [ ] 对照数据手册/参考手册确认复位值、位域与副作用。（D05-inplace-010）
- [ ] 修改单个字段验证因果关系并回读确认。（D05-inplace-010）
- [ ] 上电 3 s 内 link up 且速率/双工符合预期（D05-inplace-010）
- [ ] 1000 包 ping 0 丢包、RTT 稳定（D05-inplace-010）
- [ ] 已保存 `ip link show eth0 && cat /sys/class/net/eth0/carrier` 的原始输出、退出码与版本/日期（2026-12-16）（D05-inplace-010）
- [ ] 已核对 ESP-IDF Ethernet 文档 的适用版本/章节并标注来源（D05-inplace-010）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D05-inplace-010）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D05-inplace-010）

### 相关页面（D05-inplace-010）

- R05 对应新增页：[r05-079-register-diff-eth-phy.md](r05-079-register-diff-eth-phy.md)
- 同模块关联：[r01-008-logs-uart.md](r01-008-logs-uart.md)
- 跨模块阅读 D08：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 跨模块入口（D10）：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)

### 来源与核验日期（D05-inplace-010）

以下来源用于「寄存器转储与复位值对比：R03 总线场景实战」R05 原位补充的口径核对（记录 D05-inplace-010），核验日期统一为 2026-12-16；价格、许可、版本与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF Ethernet 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-inplace-010）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-inplace-010）
- RFC 894 IP over Ethernet：[https://www.rfc-editor.org/rfc/rfc894.html](https://www.rfc-editor.org/rfc/rfc894.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-inplace-010）
- RFC 1071 Internet 校验和：[https://www.rfc-editor.org/rfc/rfc1071.html](https://www.rfc-editor.org/rfc/rfc1071.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-inplace-010）
- Linux 内核网络文档：[https://docs.kernel.org/networking/index.html](https://docs.kernel.org/networking/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-inplace-010）
