---
title: "深化：ADC 采样与校准 ADR 架构决策记录撰写指南——测试先行红绿记录"
description: "测试先行红绿记录：围绕「ADC 采样与校准 ADR 架构决策记录撰写指南」补规格变更、证据链、追踪矩阵与反例（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d03", "规格驱动开发", "adc-sample"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d03-spec-driven/r04-003-adc-sample-adr.md"
manual_ref: "ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节；RP2040 数据手册 ADC 章节"
sources:
  - "ESP-IDF ESP32-S3 ADC oneshot 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ADR 官方索引 · https://adr.github.io/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Gherkin 参考 · https://cucumber.io/docs/gherkin/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# ADC 采样与校准 ADR 架构决策记录撰写指南——测试先行红绿记录

「深化：ADC 采样与校准 ADR 架构决策记录撰写指南——测试先行红绿记录」的讨论对象是 ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040…，验收锚点为 `idf.py set-target esp32s3 && idf.py build`；本文把操作顺序、事实来源与反例放在同一页便于复核。本页记录 D03-deepen-003：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码…」，核验日期 2026-12-16。

## 本页信息卡：深化：ADC 采样与校准 ADR…（D03-deepen-003）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040 ADC（ADC 采样与校准） · 记录 D03-deepen-003 |
| 主题焦点 | 测试先行红绿记录：围绕「ADC 采样与校准 ADR 架构决策记录撰写指南」补规格变更、证据链、追踪矩阵与反例 · 记录 D03-deepen-003 |
| 关键参数/锚点 | 模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10 kSPS、采样保持 ≥2 µs、DMA 半缓冲 128 点；输入…；记录 D03-deepen-003 · 记录 D03-deepen-003 |
| 寄存器/事实/环境 | STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot 衰减与校准配置；RP2040 ADC_CS/ADC_FIFO（12 位）；手册依据：ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4… · 记录 D03-deepen-003 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D03-deepen-003 |
| 验收指标 | 输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码；证据可追溯到需求编号与官方手册章节（D03-deepen-003） · 记录 D03-deepen-003 |
| 适用版本/核验日期 | ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节；RP2040 数据手册 ADC 章节；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D03-deepen-003 |

## 可核验事实清单（10 项）（D03-deepen-003）

- **事实 1：** ESP32-S3 ADC oneshot 文档给出衰减、位宽与校准接口，默认 12 位结果 0–4095（D03-deepen-003）（补充：见「深化：ADC 采样与校准 ADR 架构决策记录撰写指南——测试先行红绿记录」）
- **事实 2：** STM32G4 ADC 转换结果位于 ADC_DR，序列由 SQR1/SQR2 配置，可选 DMA 循环搬运（D03-deepen-003）（补充：见「深化：ADC 采样与校准 ADR 架构决策记录撰写指南——测试先行红绿记录」）
- **事实 3：** RP2040 ADC 为 12 位逐次逼近型，输入引脚为 GPIO26–GPIO29，参考为 ADC_AVDD（D03-deepen-003）（补充：见「深化：ADC 采样与校准 ADR 架构决策记录撰写指南——测试先行红绿记录」）
- **事实 4：** VDDA 与 VREF+ 就近放置 100 nF 去耦电容，高阻源源阻抗控制在 10 kΩ 以内（D03-deepen-003）（补充：见「深化：ADC 采样与校准 ADR 架构决策记录撰写指南——测试先行红绿记录」）
- **事实 5：** 示例采样率 10 kSPS 对应周期 100 µs，采样保持时间设置 ≥2 µs（D03-deepen-003）（补充：见「深化：ADC 采样与校准 ADR 架构决策记录撰写指南——测试先行红绿记录」）
- **事实 6：** DMA 半缓冲 128 点，12 位单通道双缓冲约 256 B 数据（D03-deepen-003）（补充：见「深化：ADC 采样与校准 ADR 架构决策记录撰写指南——测试先行红绿记录」）
- **事实 7：** 超量程注入用例：raw=4096（12 位）必须返回参数错误而不是回绕（D03-deepen-003）（补充：见「深化：ADC 采样与校准 ADR 架构决策记录撰写指南——测试先行红绿记录」）
- **事实 8：** 文档核验日期 2026-12-16，适用 ESP-IDF v5.x、STM32G4 RM0440 与 RP2040 数据手册（D03-deepen-003）（补充：见「深化：ADC 采样与校准 ADR 架构决策记录撰写指南——测试先行红绿记录」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 3331/4095、Vref 3300 mV 换算约 2684 mV；PWM 周期 4331 tick、占空比 227‰ 对应比较值 983（D03-deepen-003）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 ESP-IDF ESP32-S3 ADC oneshot 文档（https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html），核验日期 2026-12-16（D03-deepen-003）（补充：见「深化：ADC 采样与校准 ADR 架构决策记录撰写指南——测试先行红绿记录」）

## 场景拆解与适用边界：深化：ADC 采样与校准 ADR…（D03-deepen-003）

「深化：ADC 采样与校准 ADR 架构决策记录撰写指南——测试先行红绿记录」不假设读者已记住手册细节，因此把对象 ESP32-S3 ADC1 / STM32G4 ADC1+DMA /… 的关键寄存器/命令、来源版本与失败样例都写在本页。

团队复用时，把 adc-sample-adr-red-green 对应的任务书、反例与检查清单放入模板库，并在设计评审或合并前核对 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐、规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件与成本口径评审工时、回归测试时间与代理上下文 token 预算（D03-deepen-003），避免同类问题在 ESP32-S3 ADC1 / STM32G4 ADC1+DMA /… 上重复出现。

对 adc-sample-adr-red-green 的后续维护：关注 ESP-IDF ESP32-S3 ADC oneshot 文档的版本更新与条款变化，定期检查 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步模板（D03-deepen-003）。

## 关键结论与口径（D03-deepen-003）

1. **范围与完成定义。** 「深化：ADC 采样与校准 ADR 架构决策记录撰写指南——测试先行红绿记录」的第一项约束是写清目标与禁止项：只围绕测试先行红绿记录：围绕「ADC 采样与校准 ADR 架构决策记录撰写指南」补规格变更、证据链… 交付可复查改动，任何范围外优化另开任务并留存基线。记录 D03-deepen-003 的对象为 ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040…，范围为 ADC 采样与校准的规格、实现、测试与验收证据（D03-deepen-003）。
2. **输入证据与上下文。** 输入上下文先给路径、章节与版本：主来源 ESP-IDF ESP32-S3 ADC oneshot 文档，并附 STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot 衰减与校准配置；RP2040… 的最小事实集；缺失字段先补来源，不让模型凭记忆猜测（补充：见「深化：ADC 采样与校准 ADR 架构决策记录撰写指南——测试先行红绿记录」）。本页输入标识 adc-sample-adr-red-green，来源锚点 ESP-IDF ESP32-S3 ADC oneshot 文档，禁止噪声未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 核对参数时同时记录数值、单位与测试条件：模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10…；寄存器/配置项按 STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot 衰减与校准配置；RP2040… 逐位确认复位值、只读属性与写 1 清除语义（补充：见「深化：ADC 采样与校准 ADR 架构决策记录撰写指南——测试先行红绿记录」）。核验口径 D03-deepen-003：参数模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10…；手册依据 ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节…。
4. **执行步骤与复现。** 用 `git diff --stat && git diff --check && idf.py…` 确认起始状态后，仅修改允许目录内文件；每次修改立即运行 `idf.py set-target esp32s3 && idf.py build` 并记录耗时与失败原因，连续两轮不收敛就回到最小复现（补充：见「深化：ADC 采样与校准 ADR 架构决策记录撰写指南——测试先行红绿记录」）。步骤记录 D03-deepen-003：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 对「深化：ADC 采样与校准 ADR 架构决策记录撰写指南——测试先行红绿记录」的验收把输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码转成可执行断言或观测步骤，预期值、实测值、差异与三态结论（通过/需复核/驳回）写入规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（ADC 采样与校准）。通过标准（D03-deepen-003）：输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码…；证据形态规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（ADC 采样与校准）（补充：见「深化：ADC 采样与校准 ADR 架构决策记录撰写指南——测试先行红绿记录」）。
6. **失败模式与纠偏。** 最常见失误是把 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐当成小问题跳过，结果在 ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040… 上表现为间歇性故障、重复返工或无法复现的回归；把它写成反例与失败注入（补充：见「深化：ADC 采样与校准 ADR 架构决策记录撰写指南——测试先行红绿记录」）。反例记录（D03-deepen-003）：VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐；次级风险规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「深化：ADC 采样与校准 ADR 架构决策记录撰写指南——测试先行红绿记录」）。
7. **权限数据与成本边界。** 数据侧注意：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；规则文件、提示词、提交信息与日志中不得出现密钥、令牌、未脱敏客户资料或整段固件镜像（补充：见「深化：ADC 采样与校准 ADR 架构决策记录撰写指南——测试先行红绿记录」）。边界记录（D03-deepen-003）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径评审工时、回归测试时间与代理上下文 token 预算（D03-deepen-003）（补充：见「深化：ADC 采样与校准 ADR 架构决策记录撰写指南——测试先行红绿记录」）。
8. **归档复查与迁移。** 把规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（ADC 采样与校准） 归档到约定目录，字段含命令、版本、日期、结论与遗留项；下次任务开始前先读上次记录避免重复踩坑（补充：见「深化：ADC 采样与校准 ADR 架构决策记录撰写指南——测试先行红绿记录」）。复查安排（D03-deepen-003）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节…（补充：见「深化：ADC 采样与校准 ADR 架构决策记录撰写指南——测试先行红绿记录」）。

### 规格模板：ADR 架构决策记录（D03-deepen-003）

```markdown
# ADR-003：深化：ADC 采样与校准 ADR 架构决策记录撰写指南——测试先行红绿记录（D03-deepen-003）
- 状态：测试先行红绿记录
- 背景：ADC 采样与校准 需要在 ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040 ADC 上落地并形成可复核证据
- 决策：采用厂商 SDK + 最小寄存器核对，主验收命令 `idf.py set-target esp32s3 && idf.py build`
- 替代方案：纯阻塞轮询 / 未核验的第三方库 / 跳过上板验证
- 关键事实：STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot…；时序 12 位转换、目标 10 kSPS、采样保持 ≥2 µs、DMA 半缓冲 128 点；输入 0–VREF…
- 后果与风险：需补上板证据；若 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… 出现则回滚到基线提交
- 回滚方式：保留基线分支与黄金输出，状态异常时恢复上一稳定版本
```

### Spec→Plan→Tasks→Implement→Verify 与手册核对（D03-deepen-003）

| 阶段 | 「深化：ADC 采样与校准 ADR 架构决策记录撰写指…」产物 | 记录 |
| --- | --- | --- |
| Spec | 规格对象：ADC 采样与校准（ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040 ADC），手册：ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4… | 记录 D03-deepen-003 |
| Plan | 先核对 STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC… 与官方章节/版本，无法核验标待上板/待手册核对 | 记录 D03-deepen-003 |
| Tasks | 拆成接线/寄存器/时序/测试 4 类小任务，验收命令 `idf.py set-target esp32s3 && idf.py build` | 记录 D03-deepen-003 |
| Implement | 仅改允许目录，保留 diff、失败日志与版本说明 | 记录 D03-deepen-003 |
| Verify | 输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码；人工复核 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… | 记录 D03-deepen-003 |

| 寄存器/引脚/时序项 | 官方手册章节与版本（2026-12-16 核对） |
| --- | --- |
| 引脚与复用 | 模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10、RP2040 GPIO26–GPIO29），VDDA/VREF+ 就近 100 nF 去耦…（D03-deepen-003） |
| 寄存器/地址/位域 | STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot 衰减与校准配置；RP2040 ADC_CS/ADC_FIFO（12 位）（D03-deepen-003） |
| 时序约束 | 12 位转换、目标 10 kSPS、采样保持 ≥2 µs、DMA 半缓冲 128 点；输入 0–VREF 不得超量程（D03-deepen-003） |
| 手册依据与版本 | ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节；RP2040 数据手册 ADC 章节（D03-deepen-003） |
| 上板验证状态 | 主机模型/静态核对不等于上板；波形、寄存器读回与电气参数需在目标板复核并归档（D03-deepen-003） |

## 检查维度对照：深化：ADC 采样与校准 ADR…（D03-deepen-003）

| 检查维度 | 「深化：ADC 采样与校准 ADR 架构决策记录撰写指南—…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D03-deepen-003） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 ADC oneshot 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D03-deepen-003） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D03-deepen-003） |
| 风险样例 | 是否覆盖 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… | 反例、日志或测试用例 | 记录 D03-deepen-003 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D03-deepen-003 |

## 失败样例（D03-deepen-003）

1. **误区（D03-deepen-003）：** 在「深化：ADC 采样与校准 ADR 架构决策记录撰写指南——测试先…」中把「测试先行红绿记录：围绕「ADC 采样与校准 ADR…」当口号，没有写成可执行验收标准（D03-deepen-003）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA…，留档输出与未覆盖边界。
2. **误区（D03-deepen-003）：** 处理「深化：ADC 采样与校准 ADR 架构决策记录撰写指南——测试先…」时忽略 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… 的触发条件，只按顺利路径测试（D03-deepen-003）；**纠正：** 为 D03-deepen-003 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D03-deepen-003）：** 撰写「深化：ADC 采样与校准 ADR 架构决策记录撰写指南——测试先…」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 ADC oneshot 文档（D03-deepen-003）；**纠正：** 回到 D03-deepen-003 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D03-deepen-003）：** 推进「深化：ADC 采样与校准 ADR 架构决策记录撰写指南——测试先…」时放任范围扩张、密钥进入上下文或无关文件被改写（D03-deepen-003）；**纠正：** 对 D03-deepen-003 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D03-deepen-003）：** 交付「深化：ADC 采样与校准 ADR 架构决策记录撰写指南——测试先…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D03-deepen-003）；**纠正：** 为 D03-deepen-003 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 自查清单（D03-deepen-003）

- [ ] 已写明「深化：ADC 采样与校准 ADR 架构决策记录撰写指南——测试先行红绿记录」的范围、禁止项与完成定义（D03-deepen-003）
- [ ] 已核对 ESP-IDF ESP32-S3 ADC oneshot 文档的版本/章节并记录核验日期 2026-12-16（D03-deepen-003）（补充：见「深化：ADC 采样与校准 ADR 架构决策记录撰写指南——测试先行红绿记录」）
- [ ] 已确认关键参数模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应… 与 ESP32-S3 ADC1 / STM32G4… 实际版本一致（D03-deepen-003）（补充：见「深化：ADC 采样与校准 ADR 架构决策记录撰写指南——测试先行红绿记录」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D03-deepen-003）（补充：见「深化：ADC 采样与校准 ADR 架构决策记录撰写指南——测试先行红绿记录」）
- [ ] 已为 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… 准备失败注入或反例检查（D03-deepen-003）（补充：见「深化：ADC 采样与校准 ADR 架构决策记录撰写指南——测试先行红绿记录」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D03-deepen-003）（补充：见「深化：ADC 采样与校准 ADR 架构决策记录撰写指南——测试先行红绿记录」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D03-deepen-003）（补充：见「深化：ADC 采样与校准 ADR 架构决策记录撰写指南——测试先行红绿记录」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D03-deepen-003）（补充：见「深化：ADC 采样与校准 ADR 架构决策记录撰写指南——测试先行红绿记录」）

## 深化与延伸（D03-deepen-003）

- 基础页：[r04-003-adc-sample-adr.md](r04-003-adc-sample-adr.md)
- 同模块关联：[r04-deepen-012-buck-power-prd-reg-source.md](r04-deepen-012-buck-power-prd-reg-source.md)（补充：见「深化：ADC 采样与校准 ADR 架构决策记录撰写指南——测试先行红绿记录」）
- 跨模块阅读 D06：[r04-001-adc-unit-tests.md](../d06-ai-testing/r04-001-adc-unit-tests.md)（补充：见「深化：ADC 采样与校准 ADR 架构决策记录撰写指南——测试先行红绿记录」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：ADC 采样与校准 ADR 架构决策记录撰写指南——测试先行红绿记录」）

## 来源与核验日期（D03-deepen-003）

以下来源用于「深化：ADC 采样与校准 ADR 架构决策记录撰写指南——测…」口径核对（记录 D03-deepen-003），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 ADC oneshot 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-003）（补充：见「深化：ADC 采样与校准 ADR 架构决策记录撰写指南——测试先行红绿记录」）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-003）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-003）（补充：见「深化：ADC 采样与校准 ADR 架构决策记录撰写指南——测试先行红绿记录」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-003）（补充：见「深化：ADC 采样与校准 ADR 架构决策记录撰写指南——测试先行红绿记录」）
- ADR 官方索引：[https://adr.github.io/](https://adr.github.io/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-003）（补充：见「深化：ADC 采样与校准 ADR 架构决策记录撰写指南——测试先行红绿记录」）
- Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-003）（补充：见「深化：ADC 采样与校准 ADR 架构决策记录撰写指南——测试先行红绿记录」）

---

**上一篇**：[PRD 规格包模板：ADC 采样校准驱动规格包——验收证据链审计](./r04-deepen-002-adc-sample-prd-evidence-audit.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[从需求到证据：ADC 采样校准验收标准与追踪矩阵——错误码超时契约细化](./r04-deepen-004-adc-sample-acceptance-error-timeout.md)
