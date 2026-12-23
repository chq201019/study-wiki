---
title: "深化：PRD 规格包模板：ADC 采样校准驱动规格包——验收证据链审计"
description: "验收证据链审计：围绕「PRD 规格包模板：ADC 采样校准驱动规格包」补规格变更、证据链、追踪矩阵与反例（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d03", "规格驱动开发", "adc-sample"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d03-spec-driven/r04-002-adc-sample-prd.md"
manual_ref: "ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节；RP2040 数据手册 ADC 章节"
sources:
  - "ESP-IDF ESP32-S3 ADC oneshot 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ADR 官方索引 · https://adr.github.io/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Gherkin 参考 · https://cucumber.io/docs/gherkin/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# PRD 规格包模板：ADC 采样校准驱动规格包——验收证据链审计

本页从工程落地角度拆解「深化：PRD 规格包模板：ADC 采样校准驱动规格包——验收证据链审计」，把「验收证据链审计：围绕「PRD 规格包模板：ADC 采样校准驱动规格包」补规格变更、证据链、追踪矩阵与反例」转成可执行的输入、动作、产物与证据，覆盖 ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040…。本页记录 D03-deepen-002：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码…」，核验日期 2026-12-16。

## 本页信息卡：深化：PRD 规格包模板：ADC…（D03-deepen-002）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040 ADC（ADC 采样与校准） · 记录 D03-deepen-002 |
| 主题焦点 | 验收证据链审计：围绕「PRD 规格包模板：ADC 采样校准驱动规格包」补规格变更、证据链、追踪矩阵与反例 · 记录 D03-deepen-002 |
| 关键参数/锚点 | 模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10 kSPS、采样保持 ≥2 µs、DMA 半缓冲 128 点；输入…；记录 D03-deepen-002 · 记录 D03-deepen-002 |
| 寄存器/事实/环境 | STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot 衰减与校准配置；RP2040 ADC_CS/ADC_FIFO（12 位）；手册依据：ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4… · 记录 D03-deepen-002 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D03-deepen-002 |
| 验收指标 | 输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码；证据可追溯到需求编号与官方手册章节（D03-deepen-002） · 记录 D03-deepen-002 |
| 适用版本/核验日期 | ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节；RP2040 数据手册 ADC 章节；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D03-deepen-002 |

## 可核验事实清单（10 项）（D03-deepen-002）

- **事实 1：** VDDA 与 VREF+ 就近放置 100 nF 去耦电容，高阻源源阻抗控制在 10 kΩ 以内（D03-deepen-002）（补充：见「深化：PRD 规格包模板：ADC 采样校准驱动规格包——验收证据链审计」）
- **事实 2：** 示例采样率 10 kSPS 对应周期 100 µs，采样保持时间设置 ≥2 µs（D03-deepen-002）（补充：见「深化：PRD 规格包模板：ADC 采样校准驱动规格包——验收证据链审计」）
- **事实 3：** DMA 半缓冲 128 点，12 位单通道双缓冲约 256 B 数据（D03-deepen-002）（补充：见「深化：PRD 规格包模板：ADC 采样校准驱动规格包——验收证据链审计」）
- **事实 4：** 超量程注入用例：raw=4096（12 位）必须返回参数错误而不是回绕（D03-deepen-002）（补充：见「深化：PRD 规格包模板：ADC 采样校准驱动规格包——验收证据链审计」）
- **事实 5：** 文档核验日期 2026-12-16，适用 ESP-IDF v5.x、STM32G4 RM0440 与 RP2040 数据手册（D03-deepen-002）（补充：见「深化：PRD 规格包模板：ADC 采样校准驱动规格包——验收证据链审计」）
- **事实 6：** 验收命令输出必须包含转换次数、丢点计数与测试退出码（D03-deepen-002）（补充：见「深化：PRD 规格包模板：ADC 采样校准驱动规格包——验收证据链审计」）
- **事实 7：** ESP32-S3 ADC1 通道 CH0–CH9 对应 GPIO1–GPIO10（ESP-IDF esp-adc 文档）（D03-deepen-002）（补充：见「深化：PRD 规格包模板：ADC 采样校准驱动规格包——验收证据链审计」）
- **事实 8：** ESP32-S3 ADC oneshot 文档给出衰减、位宽与校准接口，默认 12 位结果 0–4095（D03-deepen-002）（补充：见「深化：PRD 规格包模板：ADC 采样校准驱动规格包——验收证据链审计」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 3234/4095、Vref 3300 mV 换算约 2606 mV；PWM 周期 4234 tick、占空比 130‰ 对应比较值 550（D03-deepen-002）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 ESP-IDF ESP32-S3 ADC oneshot 文档（https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html），核验日期 2026-12-16（D03-deepen-002）（补充：见「深化：PRD 规格包模板：ADC 采样校准驱动规格包——验收证据链审计」）

## 场景拆解与适用边界：深化：PRD 规格包模板：ADC…（D03-deepen-002）

「深化：PRD 规格包模板：ADC 采样校准驱动规格包——验收证据链审计」不假设读者已记住手册细节，因此把对象 ESP32-S3 ADC1 / STM32G4 ADC1+DMA /… 的关键寄存器/命令、来源版本与失败样例都写在本页。

从风险控制看，VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐必须前置检查；同时要防止规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「深化：PRD 规格包模板：ADC 采样校准驱动规格包——验收证据链审计」）。建议把两项写成失败注入或反例，并在 idf.py set-target esp32s3 && idf.py build 的复验记录中附上原始输出与结论（D03-deepen-002）（补充：见「深化：PRD 规格包模板：ADC 采样校准驱动规格包——验收证据链审计」）。

场景补充（adc-sample-prd-evidence-audit）：对象为 ESP32-S3 ADC1 / STM32G4 ADC1+DMA /…，当前核验版本与日期是 ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节…。执行时只开放必要目录与工具，敏感数据先脱敏，预算按评审工时、回归测试时间与代理上下文 token 预算（D03-deepen-002） 记录（D03-deepen-002）（补充：见「深化：PRD 规格包模板：ADC 采样校准驱动规格包——验收证据链审计」）。

## 关键结论与口径（D03-deepen-002）

1. **范围与完成定义。** 把「深化：PRD 规格包模板：ADC 采样校准驱动规格包——验收证据链审计」当作一次可回滚的小工程：目标、禁止项与回滚点先写入任务卡，再启动任何命令或补丁。记录 D03-deepen-002 的对象为 ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040…，范围为 ADC 采样与校准的规格、实现、测试与验收证据（D03-deepen-002）。
2. **输入证据与上下文。** 为「深化：PRD 规格包模板：ADC 采样校准驱动规格包——验收证据链审计」准备证据索引时，先列 ESP-IDF ESP32-S3 ADC oneshot 文档的版本/章节/日期与本地仓库路径，再把模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10… 作为必带事实，避免整本手册倾倒进上下文。本页输入标识 adc-sample-prd-evidence-audit，来源锚点 ESP-IDF ESP32-S3 ADC oneshot 文档，禁止噪声未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 「深化：PRD 规格包模板：ADC 采样校准驱动规格包——验收证据链审计」涉及的核心事实包括模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10… 与 STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot 衰减与校准配置；RP2040…；引用官方手册时保留版本、章节、URL 与核验日期 2026-12-16，无法核验的标为待上板/待手册核对。核验口径 D03-deepen-002：参数模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10…；手册依据 ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节…。
4. **执行步骤与复现。** 用 `git diff --stat && git diff --check && idf.py…` 确认起始状态后，仅修改允许目录内文件；每次修改立即运行 `idf.py set-target esp32s3 && idf.py build` 并记录耗时与失败原因，连续两轮不收敛就回到最小复现（补充：见「深化：PRD 规格包模板：ADC 采样校准驱动规格包——验收证据链审计」）。步骤记录 D03-deepen-002：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 验证证据必须覆盖输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码…：保留规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（ADC 采样与校准），口头“应该可以”不算通过；命令输出、测试计数、寄存器读回或波形才是验收依据（补充：见「深化：PRD 规格包模板：ADC 采样校准驱动规格包——验收证据链审计」）。通过标准（D03-deepen-002）：输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码…；证据形态规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（ADC 采样与校准）（补充：见「深化：PRD 规格包模板：ADC 采样校准驱动规格包——验收证据链审计」）。
6. **失败模式与纠偏。** 失败模式按现象、假设、证据、修复、回归五栏记录；针对 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐做一次故障注入，确认失败可复现且修复真实生效（补充：见「深化：PRD 规格包模板：ADC 采样校准驱动规格包——验收证据链审计」）。反例记录（D03-deepen-002）：VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐；次级风险规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「深化：PRD 规格包模板：ADC 采样校准驱动规格包——验收证据链审计」）。
7. **权限数据与成本边界。** 成本口径按评审工时、回归测试时间与代理上下文 token 预算（D03-deepen-002） 记录；调用量或工时超限时先压缩上下文、缩小任务或切换更小模型，而不是无上限重试（补充：见「深化：PRD 规格包模板：ADC 采样校准驱动规格包——验收证据链审计」）。边界记录（D03-deepen-002）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径评审工时、回归测试时间与代理上下文 token 预算（D03-deepen-002）（补充：见「深化：PRD 规格包模板：ADC 采样校准驱动规格包——验收证据链审计」）。
8. **归档复查与迁移。** 本页结论只适用于已核验的 ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节…；升级后先做小样本回归，再更新页面事实、来源日期与相关模板（D03-deepen-002）（补充：见「深化：PRD 规格包模板：ADC 采样校准驱动规格包——验收证据链审计」）。复查安排（D03-deepen-002）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节…（补充：见「深化：PRD 规格包模板：ADC 采样校准驱动规格包——验收证据链审计」）。

### 规格模板：PRD 规格包（D03-deepen-002）

```markdown
# PRD 规格包（D03-deepen-002）：深化：PRD 规格包模板：ADC 采样校准驱动规格包——验收证据链审计
## 背景与目标
- 目标：ADC 采样与校准 在 ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040 ADC 上可重复验证
- 非目标：不修改与「验收证据链审计：围绕「PRD 规格包模板：ADC…」无关的模块
## 需求与事实
- 引脚/电气：模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…
- 寄存器/外设：STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3…
- 手册依据：ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节…
- 时序：12 位转换、目标 10 kSPS、采样保持 ≥2 µs、DMA 半缓冲 128 点；输入…
## 约束、风险与范围
- 只改允许目录；风险清单：VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐
- 数据与权限：不外发固件与密钥，不可逆操作人工确认
## 验收与交付
- 主验证命令 `idf.py set-target esp32s3 && idf.py build`；证据：输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码
```

### Spec→Plan→Tasks→Implement→Verify 与手册核对（D03-deepen-002）

| 阶段 | 「深化：PRD 规格包模板：ADC 采样校准驱动规格包…」产物 | 记录 |
| --- | --- | --- |
| Spec | 规格对象：ADC 采样与校准（ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040 ADC），手册：ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4… | 记录 D03-deepen-002 |
| Plan | 先核对 STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC… 与官方章节/版本，无法核验标待上板/待手册核对 | 记录 D03-deepen-002 |
| Tasks | 拆成接线/寄存器/时序/测试 4 类小任务，验收命令 `idf.py set-target esp32s3 && idf.py build` | 记录 D03-deepen-002 |
| Implement | 仅改允许目录，保留 diff、失败日志与版本说明 | 记录 D03-deepen-002 |
| Verify | 输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码；人工复核 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… | 记录 D03-deepen-002 |

| 寄存器/引脚/时序项 | 官方手册章节与版本（2026-12-16 核对） |
| --- | --- |
| 引脚与复用 | 模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10、RP2040 GPIO26–GPIO29），VDDA/VREF+ 就近 100 nF 去耦…（D03-deepen-002） |
| 寄存器/地址/位域 | STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot 衰减与校准配置；RP2040 ADC_CS/ADC_FIFO（12 位）（D03-deepen-002） |
| 时序约束 | 12 位转换、目标 10 kSPS、采样保持 ≥2 µs、DMA 半缓冲 128 点；输入 0–VREF 不得超量程（D03-deepen-002） |
| 手册依据与版本 | ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节；RP2040 数据手册 ADC 章节（D03-deepen-002） |
| 上板验证状态 | 主机模型/静态核对不等于上板；波形、寄存器读回与电气参数需在目标板复核并归档（D03-deepen-002） |

## 检查维度对照：深化：PRD 规格包模板：ADC…（D03-deepen-002）

| 检查维度 | 「深化：PRD 规格包模板：ADC 采样校准驱动规格包——…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D03-deepen-002） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 ADC oneshot 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D03-deepen-002） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D03-deepen-002） |
| 风险样例 | 是否覆盖 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… | 反例、日志或测试用例 | 记录 D03-deepen-002 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D03-deepen-002 |

## 反模式提醒（D03-deepen-002）

1. **误区（D03-deepen-002）：** 在「深化：PRD 规格包模板：ADC 采样校准驱动规格包——验收证据…」中把「验收证据链审计：围绕「PRD 规格包模板：ADC…」当口号，没有写成可执行验收标准（D03-deepen-002）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA…，留档输出与未覆盖边界。
2. **误区（D03-deepen-002）：** 处理「深化：PRD 规格包模板：ADC 采样校准驱动规格包——验收证据…」时忽略 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… 的触发条件，只按顺利路径测试（D03-deepen-002）；**纠正：** 为 D03-deepen-002 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D03-deepen-002）：** 撰写「深化：PRD 规格包模板：ADC 采样校准驱动规格包——验收证据…」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 ADC oneshot 文档（D03-deepen-002）；**纠正：** 回到 D03-deepen-002 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D03-deepen-002）：** 推进「深化：PRD 规格包模板：ADC 采样校准驱动规格包——验收证据…」时放任范围扩张、密钥进入上下文或无关文件被改写（D03-deepen-002）；**纠正：** 对 D03-deepen-002 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D03-deepen-002）：** 交付「深化：PRD 规格包模板：ADC 采样校准驱动规格包——验收证据…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D03-deepen-002）；**纠正：** 为 D03-deepen-002 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 自查清单（D03-deepen-002）

- [ ] 已写明「深化：PRD 规格包模板：ADC 采样校准驱动规格包——验收证据链审计」的范围、禁止项与完成定义（D03-deepen-002）
- [ ] 已核对 ESP-IDF ESP32-S3 ADC oneshot 文档的版本/章节并记录核验日期 2026-12-16（D03-deepen-002）（补充：见「深化：PRD 规格包模板：ADC 采样校准驱动规格包——验收证据链审计」）
- [ ] 已确认关键参数模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应… 与 ESP32-S3 ADC1 / STM32G4… 实际版本一致（D03-deepen-002）（补充：见「深化：PRD 规格包模板：ADC 采样校准驱动规格包——验收证据链审计」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D03-deepen-002）（补充：见「深化：PRD 规格包模板：ADC 采样校准驱动规格包——验收证据链审计」）
- [ ] 已为 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… 准备失败注入或反例检查（D03-deepen-002）（补充：见「深化：PRD 规格包模板：ADC 采样校准驱动规格包——验收证据链审计」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D03-deepen-002）（补充：见「深化：PRD 规格包模板：ADC 采样校准驱动规格包——验收证据链审计」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D03-deepen-002）（补充：见「深化：PRD 规格包模板：ADC 采样校准驱动规格包——验收证据链审计」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D03-deepen-002）（补充：见「深化：PRD 规格包模板：ADC 采样校准驱动规格包——验收证据链审计」）

## 深化与延伸（D03-deepen-002）

- 基础页：[r04-002-adc-sample-prd.md](r04-002-adc-sample-prd.md)
- 同模块关联：[r04-deepen-009-pwm-deadtime-acceptance-trace-matrix.md](r04-deepen-009-pwm-deadtime-acceptance-trace-matrix.md)（补充：见「深化：PRD 规格包模板：ADC 采样校准驱动规格包——验收证据链审计」）
- 跨模块阅读 D06：[r04-001-adc-unit-tests.md](../d06-ai-testing/r04-001-adc-unit-tests.md)（补充：见「深化：PRD 规格包模板：ADC 采样校准驱动规格包——验收证据链审计」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：PRD 规格包模板：ADC 采样校准驱动规格包——验收证据链审计」）

## 来源与核验日期（D03-deepen-002）

以下来源用于「深化：PRD 规格包模板：ADC 采样校准驱动规格包——验收…」口径核对（记录 D03-deepen-002），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 ADC oneshot 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-002）（补充：见「深化：PRD 规格包模板：ADC 采样校准驱动规格包——验收证据链审计」）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-002）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-002）（补充：见「深化：PRD 规格包模板：ADC 采样校准驱动规格包——验收证据链审计」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-002）（补充：见「深化：PRD 规格包模板：ADC 采样校准驱动规格包——验收证据链审计」）
- ADR 官方索引：[https://adr.github.io/](https://adr.github.io/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-002）（补充：见「深化：PRD 规格包模板：ADC 采样校准驱动规格包——验收证据链审计」）
- Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-002）（补充：见「深化：PRD 规格包模板：ADC 采样校准驱动规格包——验收证据链审计」）

---

**上一篇**：[ADC 采样与校准接口契约规格：规格与验收——规格变更影响分析](./r04-deepen-001-adc-sample-contract-change-impact.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ADC 采样与校准 ADR 架构决策记录撰写指南——测试先行红绿记录](./r04-deepen-003-adc-sample-adr-red-green.md)
