---
title: "深化：从需求到证据：ADC 采样校准验收标准与追踪矩阵——错误码超时契约细化"
description: "错误码超时契约细化：围绕「从需求到证据：ADC 采样校准验收标准与追踪矩阵」补规格变更、证据链、追踪矩阵与反例（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d03", "规格驱动开发", "adc-sample"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d03-spec-driven/r04-004-adc-sample-acceptance.md"
manual_ref: "ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节；RP2040 数据手册 ADC 章节"
sources:
  - "ESP-IDF ESP32-S3 ADC oneshot 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ADR 官方索引 · https://adr.github.io/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Gherkin 参考 · https://cucumber.io/docs/gherkin/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 从需求到证据：ADC 采样校准验收标准与追踪矩阵——错误码超时契约细化

「深化：从需求到证据：ADC 采样校准验收标准与追踪矩阵——错误码超时契约细化」的讨论对象是 ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040…，验收锚点为 `idf.py set-target esp32s3 && idf.py build`；本文把操作顺序、事实来源与反例放在同一页便于复核。本页记录 D03-deepen-004：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码…」，核验日期 2026-12-16。

## 场景事实卡：深化：从需求到证据：ADC 采样校准…（D03-deepen-004）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040 ADC（ADC 采样与校准） · 记录 D03-deepen-004 |
| 主题焦点 | 错误码超时契约细化：围绕「从需求到证据：ADC 采样校准验收标准与追踪矩阵」补规格变更、证据链、追踪矩阵与反例 · 记录 D03-deepen-004 |
| 关键参数/锚点 | 模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10 kSPS、采样保持 ≥2 µs、DMA 半缓冲 128 点；输入…；记录 D03-deepen-004 · 记录 D03-deepen-004 |
| 寄存器/事实/环境 | STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot 衰减与校准配置；RP2040 ADC_CS/ADC_FIFO（12 位）；手册依据：ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4… · 记录 D03-deepen-004 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D03-deepen-004 |
| 验收指标 | 输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码；证据可追溯到需求编号与官方手册章节（D03-deepen-004） · 记录 D03-deepen-004 |
| 适用版本/核验日期 | ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节；RP2040 数据手册 ADC 章节；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D03-deepen-004 |

## 10 条具体事实（D03-deepen-004）

- **事实 1：** 文档核验日期 2026-12-16，适用 ESP-IDF v5.x、STM32G4 RM0440 与 RP2040 数据手册（D03-deepen-004）（补充：见「深化：从需求到证据：ADC 采样校准验收标准与追踪矩阵——错误码超时契约细化」）
- **事实 2：** 验收命令输出必须包含转换次数、丢点计数与测试退出码（D03-deepen-004）（补充：见「深化：从需求到证据：ADC 采样校准验收标准与追踪矩阵——错误码超时契约细化」）
- **事实 3：** ESP32-S3 ADC1 通道 CH0–CH9 对应 GPIO1–GPIO10（ESP-IDF esp-adc 文档）（D03-deepen-004）（补充：见「深化：从需求到证据：ADC 采样校准验收标准与追踪矩阵——错误码超时契约细化」）
- **事实 4：** ESP32-S3 ADC oneshot 文档给出衰减、位宽与校准接口，默认 12 位结果 0–4095（D03-deepen-004）（补充：见「深化：从需求到证据：ADC 采样校准验收标准与追踪矩阵——错误码超时契约细化」）
- **事实 5：** STM32G4 ADC 转换结果位于 ADC_DR，序列由 SQR1/SQR2 配置，可选 DMA 循环搬运（D03-deepen-004）（补充：见「深化：从需求到证据：ADC 采样校准验收标准与追踪矩阵——错误码超时契约细化」）
- **事实 6：** RP2040 ADC 为 12 位逐次逼近型，输入引脚为 GPIO26–GPIO29，参考为 ADC_AVDD（D03-deepen-004）（补充：见「深化：从需求到证据：ADC 采样校准验收标准与追踪矩阵——错误码超时契约细化」）
- **事实 7：** VDDA 与 VREF+ 就近放置 100 nF 去耦电容，高阻源源阻抗控制在 10 kΩ 以内（D03-deepen-004）（补充：见「深化：从需求到证据：ADC 采样校准验收标准与追踪矩阵——错误码超时契约细化」）
- **事实 8：** 示例采样率 10 kSPS 对应周期 100 µs，采样保持时间设置 ≥2 µs（D03-deepen-004）（补充：见「深化：从需求到证据：ADC 采样校准验收标准与追踪矩阵——错误码超时契约细化」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 3428/4095、Vref 3300 mV 换算约 2762 mV；PWM 周期 4428 tick、占空比 324‰ 对应比较值 1435（D03-deepen-004）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 ESP-IDF ESP32-S3 ADC oneshot 文档（https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html），核验日期 2026-12-16（D03-deepen-004）（补充：见「深化：从需求到证据：ADC 采样校准验收标准与追踪矩阵——错误码超时契约细化」）

## 场景拆解与适用边界：深化：从需求到证据：ADC 采样校准…（D03-deepen-004）

「深化：从需求到证据：ADC 采样校准验收标准与追踪矩阵——错误码超时契约细化」不假设读者已记住手册细节，因此把对象 ESP32-S3 ADC1 / STM32G4 ADC1+DMA /… 的关键寄存器/命令、来源版本与失败样例都写在本页。

交付证据应包括命令、版本、diff、失败日志与复核日期（补充：见「深化：从需求到证据：ADC 采样校准验收标准与追踪矩阵——错误码超时契约细化」）。对 ESP32-S3 ADC1 / STM32G4 ADC1+DMA /… 而言，特别要检查 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐与规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件是否已有对应检查项；无法自动验证的部分写明人工步骤与责任人（D03-deepen-004）（补充：见「深化：从需求到证据：ADC 采样校准验收标准与追踪矩阵——错误码超时契约细化」）。

记录 D03-deepen-004 的复核提示：把 ESP-IDF ESP32-S3 ADC oneshot 文档的章节号、本地命令输出与失败样本放进同一证据目录；涉及错误码超时契约细化：围绕「从需求到证据：ADC 采样校准验收标准与追踪矩阵」补规格变更… 的判断写清输入、预期、实测和差异，便于另一位工程师复现 adc-sample-acceptance-error-timeout。

## 落地步骤要点（D03-deepen-004）

1. **范围与完成定义。** 面向「深化：从需求到证据：ADC 采样校准验收标准与追踪矩阵——错误码超时契约细化」，先签任务卡再动手：完成条件为输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码…，禁止修改与 ADC 采样与校准的规格、实现、测试与验收证据（D03-deepen-004） 无关的文件、配置与依赖。记录 D03-deepen-004 的对象为 ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040…，范围为 ADC 采样与校准的规格、实现、测试与验收证据（D03-deepen-004）。
2. **输入证据与上下文。** 把 ESP-IDF ESP32-S3 ADC oneshot 文档的官方章节与本地命令输出放在同一证据目录，按 ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040… 的版本过滤；与错误码超时契约细化：围绕「从需求到证据：ADC 采样校准验收标准与追踪矩阵」补规格变更… 无关的长日志先裁剪成带路径的索引。本页输入标识 adc-sample-acceptance-error-timeout，来源锚点 ESP-IDF ESP32-S3 ADC oneshot 文档，禁止噪声未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 参数与事实以模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10… 为准，写明单位、位宽与量纲（ms/µs、kHz/MHz、‰/%、十六进制位域）；涉及寄存器时按 STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot 衰减与校准配置；RP2040… 核对复位值与写后读回（补充：见「深化：从需求到证据：ADC 采样校准验收标准与追踪矩阵——错误码超时契约细化」）。核验口径 D03-deepen-004：参数模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10…；手册依据 ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节…。
4. **执行步骤与复现。** 把复现命令写成脚本并固定顺序：`git diff --stat && git diff --check && idf.py…` 采集基线，修改后执行 `idf.py set-target esp32s3 && idf.py build` 比较修复前后输出，失败则回退到上一可复现点（补充：见「深化：从需求到证据：ADC 采样校准验收标准与追踪矩阵——错误码超时契约细化」）。步骤记录 D03-deepen-004：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 「深化：从需求到证据：ADC 采样校准验收标准与追踪矩阵——错误码超时契约细化」的通过标准不是“能跑”，而是输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码… 可重复复现；涉及硬件时明确区分主机模型验证与上板验证，不得混写。通过标准（D03-deepen-004）：输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码…；证据形态规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（ADC 采样与校准）（补充：见「深化：从需求到证据：ADC 采样校准验收标准与追踪矩阵——错误码超时契约细化」）。
6. **失败模式与纠偏。** 重点检查 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐与规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件：前者影响功能正确性，后者影响可追溯性与验收有效性，两者都应有对应检查项或测试用例（补充：见「深化：从需求到证据：ADC 采样校准验收标准与追踪矩阵——错误码超时契约细化」）。反例记录（D03-deepen-004）：VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐；次级风险规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「深化：从需求到证据：ADC 采样校准验收标准与追踪矩阵——错误码超时契约细化」）。
7. **权限数据与成本边界。** 执行前确认工具权限档位、沙箱范围与可写目录；不确定的命令先只读或干跑，再决定是否放行，并保存审批记录（补充：见「深化：从需求到证据：ADC 采样校准验收标准与追踪矩阵——错误码超时契约细化」）。边界记录（D03-deepen-004）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径评审工时、回归测试时间与代理上下文 token 预算（D03-deepen-004）（补充：见「深化：从需求到证据：ADC 采样校准验收标准与追踪矩阵——错误码超时契约细化」）。
8. **归档复查与迁移。** 复盘时保留成功路径、失败尝试与返工轮数，统计人工耗时与证据完整率，用趋势而非单次印象判断改进（补充：见「深化：从需求到证据：ADC 采样校准验收标准与追踪矩阵——错误码超时契约细化」）。复查安排（D03-deepen-004）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节…（补充：见「深化：从需求到证据：ADC 采样校准验收标准与追踪矩阵——错误码超时契约细化」）。

### 规格模板：验收标准与追踪矩阵（D03-deepen-004）

```gherkin
Feature: 深化：从需求到证据：ADC 采样校准 验收标准与追踪矩阵——错误码超时契约细化（D03-deepen-004）
  Scenario: 正常路径（AC-01）
    Given ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040 ADC 已按 模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应… 接线并记录 SDK/手册版本
    When 运行 idf.py set-target esp32s3 && idf.py build 并触发 ADC 采样与校准 场景
    Then 输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码
    And 保存命令输出、退出码与证据文件到记录 D03-deepen-004 对应目录
  Scenario: 边界与故障（AC-02）
    Given 注入 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐
    When 重复执行 50 次并记录时间戳
    Then 失败可复现且修复后回归通过
    And 需求 ID REQ-004 与测试 ID 在追踪矩阵中双向可查
```

### Spec→Plan→Tasks→Implement→Verify 与手册核对（D03-deepen-004）

| 阶段 | 「深化：从需求到证据：ADC 采样校准…」产物 | 记录 |
| --- | --- | --- |
| Spec | 规格对象：ADC 采样与校准（ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040 ADC），手册：ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4… | 记录 D03-deepen-004 |
| Plan | 先核对 STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC… 与官方章节/版本，无法核验标待上板/待手册核对 | 记录 D03-deepen-004 |
| Tasks | 拆成接线/寄存器/时序/测试 4 类小任务，验收命令 `idf.py set-target esp32s3 && idf.py build` | 记录 D03-deepen-004 |
| Implement | 仅改允许目录，保留 diff、失败日志与版本说明 | 记录 D03-deepen-004 |
| Verify | 输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码；人工复核 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… | 记录 D03-deepen-004 |

| 寄存器/引脚/时序项 | 官方手册章节与版本（2026-12-16 核对） |
| --- | --- |
| 引脚与复用 | 模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10、RP2040 GPIO26–GPIO29），VDDA/VREF+ 就近 100 nF 去耦…（D03-deepen-004） |
| 寄存器/地址/位域 | STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot 衰减与校准配置；RP2040 ADC_CS/ADC_FIFO（12 位）（D03-deepen-004） |
| 时序约束 | 12 位转换、目标 10 kSPS、采样保持 ≥2 µs、DMA 半缓冲 128 点；输入 0–VREF 不得超量程（D03-deepen-004） |
| 手册依据与版本 | ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节；RP2040 数据手册 ADC 章节（D03-deepen-004） |
| 上板验证状态 | 主机模型/静态核对不等于上板；波形、寄存器读回与电气参数需在目标板复核并归档（D03-deepen-004） |

## 验收判定表：深化：从需求到证据：ADC 采样校准…（D03-deepen-004）

| 检查维度 | 「深化：从需求到证据：ADC 采样校准…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D03-deepen-004） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 ADC oneshot 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D03-deepen-004） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D03-deepen-004） |
| 风险样例 | 是否覆盖 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… | 反例、日志或测试用例 | 记录 D03-deepen-004 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D03-deepen-004 |

## 易错点对照（D03-deepen-004）

1. **误区（D03-deepen-004）：** 在「深化：从需求到证据：ADC 采样校准验收标准与追踪矩阵——错误…」中把「错误码超时契约细化：围绕「从需求到证据：ADC 采样校准…」当口号，没有写成可执行验收标准（D03-deepen-004）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA…，留档输出与未覆盖边界。
2. **误区（D03-deepen-004）：** 处理「深化：从需求到证据：ADC 采样校准验收标准与追踪矩阵——错误…」时忽略 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… 的触发条件，只按顺利路径测试（D03-deepen-004）；**纠正：** 为 D03-deepen-004 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D03-deepen-004）：** 撰写「深化：从需求到证据：ADC 采样校准验收标准与追踪矩阵——错误…」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 ADC oneshot 文档（D03-deepen-004）；**纠正：** 回到 D03-deepen-004 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D03-deepen-004）：** 推进「深化：从需求到证据：ADC 采样校准验收标准与追踪矩阵——错误…」时放任范围扩张、密钥进入上下文或无关文件被改写（D03-deepen-004）；**纠正：** 对 D03-deepen-004 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D03-deepen-004）：** 交付「深化：从需求到证据：ADC 采样校准验收标准与追踪矩阵——错误…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D03-deepen-004）；**纠正：** 为 D03-deepen-004 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 放行检查（D03-deepen-004）

- [ ] 已写明「深化：从需求到证据：ADC 采样校准验收标准与追踪矩阵——错误码超时契约细…」的范围、禁止项与完成定义（D03-deepen-004）
- [ ] 已核对 ESP-IDF ESP32-S3 ADC oneshot 文档的版本/章节并记录核验日期 2026-12-16（D03-deepen-004）（补充：见「深化：从需求到证据：ADC 采样校准验收标准与追踪矩阵——错误码超时契约细化」）
- [ ] 已确认关键参数模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应… 与 ESP32-S3 ADC1 / STM32G4… 实际版本一致（D03-deepen-004）（补充：见「深化：从需求到证据：ADC 采样校准验收标准与追踪矩阵——错误码超时契约细化」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D03-deepen-004）（补充：见「深化：从需求到证据：ADC 采样校准验收标准与追踪矩阵——错误码超时契约细化」）
- [ ] 已为 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… 准备失败注入或反例检查（D03-deepen-004）（补充：见「深化：从需求到证据：ADC 采样校准验收标准与追踪矩阵——错误码超时契约细化」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D03-deepen-004）（补充：见「深化：从需求到证据：ADC 采样校准验收标准与追踪矩阵——错误码超时契约细化」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D03-deepen-004）（补充：见「深化：从需求到证据：ADC 采样校准验收标准与追踪矩阵——错误码超时契约细化」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D03-deepen-004）（补充：见「深化：从需求到证据：ADC 采样校准验收标准与追踪矩阵——错误码超时契约细化」）

## 延伸页面（D03-deepen-004）

- 基础页：[r04-004-adc-sample-acceptance.md](r04-004-adc-sample-acceptance.md)
- 同模块关联：[r04-deepen-015-buck-power-testplan-nfr-quant.md](r04-deepen-015-buck-power-testplan-nfr-quant.md)（补充：见「深化：从需求到证据：ADC 采样校准验收标准与追踪矩阵——错误码超时契约细化」）
- 跨模块阅读 D06：[r04-001-adc-unit-tests.md](../d06-ai-testing/r04-001-adc-unit-tests.md)（补充：见「深化：从需求到证据：ADC 采样校准验收标准与追踪矩阵——错误码超时契约细化」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：从需求到证据：ADC 采样校准验收标准与追踪矩阵——错误码超时契约细化」）

## 来源与核验日期（D03-deepen-004）

以下来源用于「深化：从需求到证据：ADC 采样校准验收标准与追踪矩阵——…」口径核对（记录 D03-deepen-004），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 ADC oneshot 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-004）（补充：见「深化：从需求到证据：ADC 采样校准验收标准与追踪矩阵——错误码超时契约细化」）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-004）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-004）（补充：见「深化：从需求到证据：ADC 采样校准验收标准与追踪矩阵——错误码超时契约细化」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-004）（补充：见「深化：从需求到证据：ADC 采样校准验收标准与追踪矩阵——错误码超时契约细化」）
- ADR 官方索引：[https://adr.github.io/](https://adr.github.io/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-004）（补充：见「深化：从需求到证据：ADC 采样校准验收标准与追踪矩阵——错误码超时契约细化」）
- Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-004）（补充：见「深化：从需求到证据：ADC 采样校准验收标准与追踪矩阵——错误码超时契约细化」）

---

**上一篇**：[ADC 采样与校准 ADR 架构决策记录撰写指南——测试先行红绿记录](./r04-deepen-003-adc-sample-adr-red-green.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ADC 采样校准项目测试计划与红绿记录字段与判定表——时序预算边界核对](./r04-deepen-005-adc-sample-testplan-timing-budget.md)
