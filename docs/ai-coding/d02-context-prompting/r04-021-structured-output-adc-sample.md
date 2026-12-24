---
title: "从结构化输出 schema到ADC 采样校准验收：ADC 采样与校准示例"
description: "用 JSON Schema/YAML 约束字段、枚举与必填项；以 ADC 采样与校准（ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040 ADC）为场景，给出任务书五件套、模板、反例与验收口径（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d02", "上下文与提示工程", "adc-sample"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "ESP-IDF ESP32-S3 ADC oneshot 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 提示工程指南 · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Anthropic 上下文工程 · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 从结构化输出 schema到ADC 采样校准验收：ADC 采样与校准示例

这是一页可以照着执行的「从结构化输出 schema到ADC 采样校准验收：ADC 采样与校准示例」记录：先看事实锚点与边界，再运行示例，最后用检查清单逐项签字。本页记录 D02-new-021：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码…」，核验日期 2026-12-16。

## 场景事实卡：从结构化输出 schema到ADC…（D02-new-021）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040 ADC（ADC 采样与校准） · 记录 D02-new-021 |
| 主题焦点 | 用 JSON Schema/YAML 约束字段、枚举与必填项；以 ADC 采样与校准（ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040 ADC）为场景，给出任务书五件套、模板… · 记录 D02-new-021 |
| 关键参数/锚点 | 模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10 kSPS、采样保持 ≥2 µs、DMA 半缓冲 128 点；输入…；记录 D02-new-021 · 记录 D02-new-021 |
| 寄存器/事实/环境 | STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot 衰减与校准配置；RP2040 ADC_CS/ADC_FIFO（12 位）；手册依据：ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4… · 记录 D02-new-021 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D02-new-021 |
| 验收指标 | 输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码；证据可追溯到需求编号与官方手册章节（D02-new-021） · 记录 D02-new-021 |
| 适用版本/核验日期 | ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节；RP2040 数据手册 ADC 章节；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D02-new-021 |

## 10 条具体事实（D02-new-021）

- **事实 1：** 示例采样率 10 kSPS 对应周期 100 µs，采样保持时间设置 ≥2 µs（D02-new-021）（补充：见「从结构化输出 schema到ADC 采样校准验收：ADC 采样与校准示例」）
- **事实 2：** DMA 半缓冲 128 点，12 位单通道双缓冲约 256 B 数据（D02-new-021）（补充：见「从结构化输出 schema到ADC 采样校准验收：ADC 采样与校准示例」）
- **事实 3：** 超量程注入用例：raw=4096（12 位）必须返回参数错误而不是回绕（D02-new-021）（补充：见「从结构化输出 schema到ADC 采样校准验收：ADC 采样与校准示例」）
- **事实 4：** 文档核验日期 2026-12-16，适用 ESP-IDF v5.x、STM32G4 RM0440 与 RP2040 数据手册（D02-new-021）（补充：见「从结构化输出 schema到ADC 采样校准验收：ADC 采样与校准示例」）
- **事实 5：** 验收命令输出必须包含转换次数、丢点计数与测试退出码（D02-new-021）（补充：见「从结构化输出 schema到ADC 采样校准验收：ADC 采样与校准示例」）
- **事实 6：** ESP32-S3 ADC1 通道 CH0–CH9 对应 GPIO1–GPIO10（ESP-IDF esp-adc 文档）（D02-new-021）（补充：见「从结构化输出 schema到ADC 采样校准验收：ADC 采样与校准示例」）
- **事实 7：** ESP32-S3 ADC oneshot 文档给出衰减、位宽与校准接口，默认 12 位结果 0–4095（D02-new-021）（补充：见「从结构化输出 schema到ADC 采样校准验收：ADC 采样与校准示例」）
- **事实 8：** STM32G4 ADC 转换结果位于 ADC_DR，序列由 SQR1/SQR2 配置，可选 DMA 循环搬运（D02-new-021）（补充：见「从结构化输出 schema到ADC 采样校准验收：ADC 采样与校准示例」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 4055/4095、Vref 3300 mV 换算约 3267 mV；PWM 周期 1055 tick、占空比 150‰ 对应比较值 158（D02-new-021）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 ESP-IDF ESP32-S3 ADC oneshot 文档（https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html），核验日期 2026-12-16（D02-new-021）（补充：见「从结构化输出 schema到ADC 采样校准验收：ADC 采样与校准示例」）

## 场景拆解与适用边界：从结构化输出 schema到ADC…（D02-new-021）

用「从结构化输出 schema到ADC 采样校准验收：ADC 采样与校准示例」完成一次闭环交付，需要同时照顾参数正确、证据可追溯与权限可控；下面按这三点组织内容。

记录 D02-new-021 的成本与权限边界：评审工时、回归测试时间与代理上下文 token 预算（D02-new-021）；只开放完成任务必需的目录与网络端点，敏感日志先脱敏，超出预算先缩小范围而不是无限重试。

页面 D02-new-021 的算例只用于说明口径：本页算例（示例条件，非实测）：12 位原始码 4055/4095、Vref 3300 mV → 3267 mV；周期 1055 tick、占空比 150‰ → 比较值 158；4255 mA 经 15 mΩ 检流 → 638 mV；输入 2355 token、输出 655 token 按 0.30/1.20 美元每百万 token 估算 \$0.001492。；涉及硬件实测值时需补充仪器型号、量程、环境与原始波形，不得把示例计算冒充台架实测（补充：见「从结构化输出 schema到ADC 采样校准验收：ADC 采样与校准示例」）。

## 落地步骤要点（D02-new-021）

1. **范围与完成定义。** 面向「从结构化输出 schema到ADC 采样校准验收：ADC 采样与校准示例」，先签任务卡再动手：完成条件为输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码…，禁止修改与 ADC 采样与校准的规格、实现、测试与验收证据（D02-new-021） 无关的文件、配置与依赖。记录 D02-new-021 的对象为 ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040…，范围为 ADC 采样与校准的规格、实现、测试与验收证据（D02-new-021）。
2. **输入证据与上下文。** 输入上下文先给路径、章节与版本：主来源 ESP-IDF ESP32-S3 ADC oneshot 文档，并附 STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot 衰减与校准配置；RP2040… 的最小事实集；缺失字段先补来源，不让模型凭记忆猜测（补充：见「从结构化输出 schema到ADC 采样校准验收：ADC 采样与校准示例」）。本页输入标识 structured-output-adc-sample，来源锚点 ESP-IDF ESP32-S3 ADC oneshot 文档，禁止噪声未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 参数与事实以模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10… 为准，写明单位、位宽与量纲（ms/µs、kHz/MHz、‰/%、十六进制位域）；涉及寄存器时按 STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot 衰减与校准配置；RP2040… 核对复位值与写后读回（补充：见「从结构化输出 schema到ADC 采样校准验收：ADC 采样与校准示例」）。核验口径 D02-new-021：参数模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10…；手册依据 ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节…。
4. **执行步骤与复现。** 用 `git diff --stat && git diff --check && idf.py…` 确认起始状态后，仅修改允许目录内文件；每次修改立即运行 `idf.py set-target esp32s3 && idf.py build` 并记录耗时与失败原因，连续两轮不收敛就回到最小复现（补充：见「从结构化输出 schema到ADC 采样校准验收：ADC 采样与校准示例」）。步骤记录 D02-new-021：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 验证证据必须覆盖输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码…：保留规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（ADC 采样与校准），口头“应该可以”不算通过；命令输出、测试计数、寄存器读回或波形才是验收依据（补充：见「从结构化输出 schema到ADC 采样校准验收：ADC 采样与校准示例」）。通过标准（D02-new-021）：输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码…；证据形态规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（ADC 采样与校准）（补充：见「从结构化输出 schema到ADC 采样校准验收：ADC 采样与校准示例」）。
6. **失败模式与纠偏。** 最常见失误是把 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐当成小问题跳过，结果在 ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040… 上表现为间歇性故障、重复返工或无法复现的回归；把它写成反例与失败注入（补充：见「从结构化输出 schema到ADC 采样校准验收：ADC 采样与校准示例」）。反例记录（D02-new-021）：VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐；次级风险规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「从结构化输出 schema到ADC 采样校准验收：ADC 采样与校准示例」）。
7. **权限数据与成本边界。** 成本口径按评审工时、回归测试时间与代理上下文 token 预算（D02-new-021） 记录；调用量或工时超限时先压缩上下文、缩小任务或切换更小模型，而不是无上限重试（补充：见「从结构化输出 schema到ADC 采样校准验收：ADC 采样与校准示例」）。边界记录（D02-new-021）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径评审工时、回归测试时间与代理上下文 token 预算（D02-new-021）（补充：见「从结构化输出 schema到ADC 采样校准验收：ADC 采样与校准示例」）。
8. **归档复查与迁移。** 本页结论只适用于已核验的 ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节…；升级后先做小样本回归，再更新页面事实、来源日期与相关模板（D02-new-021）（补充：见「从结构化输出 schema到ADC 采样校准验收：ADC 采样与校准示例」）。复查安排（D02-new-021）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节…（补充：见「从结构化输出 schema到ADC 采样校准验收：ADC 采样与校准示例」）。

### 任务书五件套与预算测算：ADC 采样校准（D02-new-021）

```markdown
#  任务书模板（D02-new-021）：从结构化输出 schema到ADC 采样校准验收：ADC 采样与校准示例
## 1. 目标（单句可验收）
- 场景：用 JSON Schema/YAML 约束字段、枚举与必填项；以 ADC 采样与校准（ESP32-S3 ADC1 / STM32G4…
- 对象：ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040 ADC / ADC 采样与校准；仅允许修改驱动、测试与文档目录
## 2. 环境与事实来源
- 引脚与电气：模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10、RP2040 GPIO26–GPIO29），VDDA/VREF+…
- 寄存器/外设：STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot 衰减与校准配置；RP2040 ADC_CS…
- 手册依据：ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节；RP2040 数据手册…（2026-12-16 核对）
## 3. 约束与禁止项
- 时序：12 位转换、目标 10 kSPS、采样保持 ≥2 µs、DMA 半缓冲 128 点；输入 0–VREF 不得超量程
- 禁止编造寄存器/API、禁止跳过测试、禁止密钥与未脱敏日志进入上下文
## 4. 验收标准（可执行）
- 运行 `idf.py set-target esp32s3 && idf.py build` 并保存退出码与日志
- 证据：输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码
## 5. 交付物与格式
- unified diff + 命令输出 + 失败/修复记录 + 未验证项清单
```

### 上下文预算与反例对照（D02-new-021）

| 预算项 | 估算方式 | D02-new-021 参考值 |
| --- | --- | --- |
| 常驻规则 | 项目规范与禁止项按需加载 | 355 token |
| 任务书 | 五件套 + 验收命令 | 305 token |
| 证据片段 | 只放 20–40 行错误窗口或手册章节 | 765 token |
| 输出预算 | diff + 测试摘要 | 475 token |
| 重试余量 | 预留 20% 防返工 | 20% |

| 维度 | 坏提示/反例 | 修复后的好提示 | 本页落点 |
| --- | --- | --- | --- |
| 目标 | “把从结构化输出 schema到ADC 采样校准验收… 改好” | 单一目标 + 允许目录 + 禁止项 + 验收命令 | D02-new-021 |
| 事实 | 粘贴整份旧手册或聊天截图 | 给 ESP-IDF ESP32-S3 ADC oneshot 文档章节/版本：STM32G4 ADC_CR/CFGR/SQR1/DR 与… | D02-new-021 |
| 输出 | 只给自然语言描述 | 要求 unified diff 与可执行验收输出 | `idf.py set-target esp32s3 &&…` |
| 验证 | “应该没问题” | 断言：输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA… | 失败日志原样保留 |

## 验收判定表：从结构化输出 schema到ADC…（D02-new-021）

| 检查维度 | 「从结构化输出 schema到ADC 采样校准验收：ADC…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D02-new-021） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 ADC oneshot 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D02-new-021） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D02-new-021） |
| 风险样例 | 是否覆盖 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… | 反例、日志或测试用例 | 记录 D02-new-021 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D02-new-021 |

## 误区与纠正（D02-new-021）

1. **误区（D02-new-021）：** 在「从结构化输出 schema到ADC 采样校准验收：ADC…」中把「用 JSON Schema/YAML 约束字段、枚举与必填项；以 ADC…」当口号，没有写成可执行验收标准（D02-new-021）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA…，留档输出与未覆盖边界。
2. **误区（D02-new-021）：** 处理「从结构化输出 schema到ADC 采样校准验收：ADC…」时忽略 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… 的触发条件，只按顺利路径测试（D02-new-021）；**纠正：** 为 D02-new-021 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D02-new-021）：** 撰写「从结构化输出 schema到ADC 采样校准验收：ADC…」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 ADC oneshot 文档（D02-new-021）；**纠正：** 回到 D02-new-021 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D02-new-021）：** 推进「从结构化输出 schema到ADC 采样校准验收：ADC…」时放任范围扩张、密钥进入上下文或无关文件被改写（D02-new-021）；**纠正：** 对 D02-new-021 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D02-new-021）：** 交付「从结构化输出 schema到ADC 采样校准验收：ADC…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D02-new-021）；**纠正：** 为 D02-new-021 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收核对表（D02-new-021）

- [ ] 已写明「从结构化输出 schema到ADC 采样校准验收：ADC 采样与校准示例」的范围、禁止项与完成定义（D02-new-021）
- [ ] 已核对 ESP-IDF ESP32-S3 ADC oneshot 文档的版本/章节并记录核验日期 2026-12-16（D02-new-021）（补充：见「从结构化输出 schema到ADC 采样校准验收：ADC 采样与校准示例」）
- [ ] 已确认关键参数模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应… 与 ESP32-S3 ADC1 / STM32G4… 实际版本一致（D02-new-021）（补充：见「从结构化输出 schema到ADC 采样校准验收：ADC 采样与校准示例」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D02-new-021）（补充：见「从结构化输出 schema到ADC 采样校准验收：ADC 采样与校准示例」）
- [ ] 已为 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… 准备失败注入或反例检查（D02-new-021）（补充：见「从结构化输出 schema到ADC 采样校准验收：ADC 采样与校准示例」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D02-new-021）（补充：见「从结构化输出 schema到ADC 采样校准验收：ADC 采样与校准示例」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D02-new-021）（补充：见「从结构化输出 schema到ADC 采样校准验收：ADC 采样与校准示例」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D02-new-021）（补充：见「从结构化输出 schema到ADC 采样校准验收：ADC 采样与校准示例」）

## 延伸页面（D02-new-021）

- 配套深化页：[r04-deepen-021-structured-output-adc-sample-terminology-check.md](r04-deepen-021-structured-output-adc-sample-terminology-check.md)
- 同模块关联：[r04-010-context-budget-motor-encoder.md](r04-010-context-budget-motor-encoder.md)
- 跨模块阅读 D05：[r04-001-adc-noise-repro.md](../d05-ai-debugging/r04-001-adc-noise-repro.md)（补充：见「从结构化输出 schema到ADC 采样校准验收：ADC 采样与校准示例」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「从结构化输出 schema到ADC 采样校准验收：ADC 采样与校准示例」）

## 来源与核验日期（D02-new-021）

以下来源用于「从结构化输出 schema到ADC 采样校准验收：ADC…」口径核对（记录 D02-new-021），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 ADC oneshot 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-021）（补充：见「从结构化输出 schema到ADC 采样校准验收：ADC 采样与校准示例」）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-021）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-021）（补充：见「从结构化输出 schema到ADC 采样校准验收：ADC 采样与校准示例」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-021）（补充：见「从结构化输出 schema到ADC 采样校准验收：ADC 采样与校准示例」）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-021）（补充：见「从结构化输出 schema到ADC 采样校准验收：ADC 采样与校准示例」）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-021）（补充：见「从结构化输出 schema到ADC 采样校准验收：ADC 采样与校准示例」）

---

**上一篇**：[电机编码器与速度环场景的few-shot 与反例对照核对表](./r04-020-few-shot-motor-encoder.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[结构化输出 schema：PWM 死区与互补输出场景实战](./r04-022-structured-output-pwm-deadtime.md)
