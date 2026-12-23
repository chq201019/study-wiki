---
title: "ADC 采样与校准 ADR 架构决策记录撰写指南"
description: "为 ADC 采样与校准（ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040 ADC）编写 ADR 架构决策记录：方案决策、替代方案、后果与回滚；寄存器/引脚/时序逐条附官方手册章节与版本（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d03", "规格驱动开发", "adc-sample"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
manual_ref: "ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节；RP2040 数据手册 ADC 章节"
sources:
  - "ESP-IDF ESP32-S3 ADC oneshot 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ADR 官方索引 · https://adr.github.io/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Gherkin 参考 · https://cucumber.io/docs/gherkin/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# ADC 采样与校准 ADR 架构决策记录撰写指南

「ADC 采样与校准 ADR 架构决策记录撰写指南」的讨论对象是 ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040…，验收锚点为 `idf.py set-target esp32s3 && idf.py build`；本文把操作顺序、事实来源与反例放在同一页便于复核。本页记录 D03-new-003：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码…」，核验日期 2026-12-16。

## 对象、参数与验收锚点：ADC 采样与校准 ADR…（D03-new-003）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040 ADC（ADC 采样与校准） · 记录 D03-new-003 |
| 主题焦点 | 为 ADC 采样与校准（ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040 ADC）编写 ADR 架构决策记录：方案决策、替代方案、后果与回滚；寄存器/引脚… · 记录 D03-new-003 |
| 关键参数/锚点 | 模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10 kSPS、采样保持 ≥2 µs、DMA 半缓冲 128 点；输入…；记录 D03-new-003 · 记录 D03-new-003 |
| 寄存器/事实/环境 | STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot 衰减与校准配置；RP2040 ADC_CS/ADC_FIFO（12 位）；手册依据：ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4… · 记录 D03-new-003 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D03-new-003 |
| 验收指标 | 输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码；证据可追溯到需求编号与官方手册章节（D03-new-003） · 记录 D03-new-003 |
| 适用版本/核验日期 | ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节；RP2040 数据手册 ADC 章节；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D03-new-003 |

## 数据与来源事实（D03-new-003）

- **事实 1：** 文档核验日期 2026-12-16，适用 ESP-IDF v5.x、STM32G4 RM0440 与 RP2040 数据手册（D03-new-003）（补充：见「ADC 采样与校准 ADR 架构决策记录撰写指南」）
- **事实 2：** 验收命令输出必须包含转换次数、丢点计数与测试退出码（D03-new-003）（补充：见「ADC 采样与校准 ADR 架构决策记录撰写指南」）
- **事实 3：** ESP32-S3 ADC1 通道 CH0–CH9 对应 GPIO1–GPIO10（ESP-IDF esp-adc 文档）（D03-new-003）（补充：见「ADC 采样与校准 ADR 架构决策记录撰写指南」）
- **事实 4：** ESP32-S3 ADC oneshot 文档给出衰减、位宽与校准接口，默认 12 位结果 0–4095（D03-new-003）（补充：见「ADC 采样与校准 ADR 架构决策记录撰写指南」）
- **事实 5：** STM32G4 ADC 转换结果位于 ADC_DR，序列由 SQR1/SQR2 配置，可选 DMA 循环搬运（D03-new-003）（补充：见「ADC 采样与校准 ADR 架构决策记录撰写指南」）
- **事实 6：** RP2040 ADC 为 12 位逐次逼近型，输入引脚为 GPIO26–GPIO29，参考为 ADC_AVDD（D03-new-003）（补充：见「ADC 采样与校准 ADR 架构决策记录撰写指南」）
- **事实 7：** VDDA 与 VREF+ 就近放置 100 nF 去耦电容，高阻源源阻抗控制在 10 kΩ 以内（D03-new-003）（补充：见「ADC 采样与校准 ADR 架构决策记录撰写指南」）
- **事实 8：** 示例采样率 10 kSPS 对应周期 100 µs，采样保持时间设置 ≥2 µs（D03-new-003）（补充：见「ADC 采样与校准 ADR 架构决策记录撰写指南」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 3318/4095、Vref 3300 mV 换算约 2673 mV；PWM 周期 4318 tick、占空比 214‰ 对应比较值 924（D03-new-003）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 ESP-IDF ESP32-S3 ADC oneshot 文档（https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html），核验日期 2026-12-16（D03-new-003）（补充：见「ADC 采样与校准 ADR 架构决策记录撰写指南」）

## 场景拆解与适用边界：ADC 采样与校准 ADR…（D03-new-003）

面对「ADC 采样与校准 ADR 架构决策记录撰写指南」，可靠做法是先固定对象、版本与证据，再讨论工具或模型选择；以下围绕「为 ADC 采样与校准（ESP32-S3 ADC1 / STM32G4 ADC1+DMA /…」展开。

实施时先记录基线：运行 idf.py set-target esp32s3 && idf.py build 保存退出码、输出摘要与时间；再按单变量原则处理为 ADC 采样与校准（ESP32-S3 ADC1 / STM32G4 ADC1+DMA /…。若出现 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐，停止叠加补丁，回到最小复现并对照官方来源修正（adc-sample-adr）。

场景补充（adc-sample-adr）：对象为 ESP32-S3 ADC1 / STM32G4 ADC1+DMA /…，当前核验版本与日期是 ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节…。执行时只开放必要目录与工具，敏感数据先脱敏，预算按评审工时、回归测试时间与代理上下文 token 预算（D03-new-003） 记录（D03-new-003）（补充：见「ADC 采样与校准 ADR 架构决策记录撰写指南」）。

## 方法要点（8 条）（D03-new-003）

1. **范围与完成定义。** 把「ADC 采样与校准 ADR 架构决策记录撰写指南」当作一次可回滚的小工程：目标、禁止项与回滚点先写入任务卡，再启动任何命令或补丁。记录 D03-new-003 的对象为 ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040…，范围为 ADC 采样与校准的规格、实现、测试与验收证据（D03-new-003）。
2. **输入证据与上下文。** 上下文从 ESP-IDF ESP32-S3 ADC oneshot 文档和当前工作区状态构建：先贴版本输出与文件清单，再按需引用与为 ADC 采样与校准（ESP32-S3 ADC1 / STM32G4 ADC1+DMA /… 直接相关的行号窗口。本页输入标识 adc-sample-adr，来源锚点 ESP-IDF ESP32-S3 ADC oneshot 文档，禁止噪声未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 参数与事实以模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10… 为准，写明单位、位宽与量纲（ms/µs、kHz/MHz、‰/%、十六进制位域）；涉及寄存器时按 STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot 衰减与校准配置；RP2040… 核对复位值与写后读回（补充：见「ADC 采样与校准 ADR 架构决策记录撰写指南」）。核验口径 D03-new-003：参数模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10…；手册依据 ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节…。
4. **执行步骤与复现。** 用 `git diff --stat && git diff --check && idf.py…` 确认起始状态后，仅修改允许目录内文件；每次修改立即运行 `idf.py set-target esp32s3 && idf.py build` 并记录耗时与失败原因，连续两轮不收敛就回到最小复现（补充：见「ADC 采样与校准 ADR 架构决策记录撰写指南」）。步骤记录 D03-new-003：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 验收时先核对版本与基线，再复跑 `idf.py set-target esp32s3 && idf.py build`：证据需包含验收标准逐条可执行，证据映射覆盖 100%，关键寄存器/时序按 ESP32-S3 ADC1 / STM32G4 ADC1+DMA…、失败日志原文与结论；无法自动验证的部分写明人工步骤、检查人与日期（补充：见「ADC 采样与校准 ADR 架构决策记录撰写指南」）。通过标准（D03-new-003）：输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码…；证据形态规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（ADC 采样与校准）（补充：见「ADC 采样与校准 ADR 架构决策记录撰写指南」）。
6. **失败模式与纠偏。** 「ADC 采样与校准 ADR 架构决策记录撰写指南」的风险清单至少包含 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐；纠正方式是在最小复现中复现该风险、修复后补回归断言并保留失败日志。反例记录（D03-new-003）：VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐；次级风险规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「ADC 采样与校准 ADR 架构决策记录撰写指南」）。
7. **权限数据与成本边界。** 成本口径按评审工时、回归测试时间与代理上下文 token 预算（D03-new-003） 记录；调用量或工时超限时先压缩上下文、缩小任务或切换更小模型，而不是无上限重试（补充：见「ADC 采样与校准 ADR 架构决策记录撰写指南」）。边界记录（D03-new-003）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径评审工时、回归测试时间与代理上下文 token 预算（D03-new-003）（补充：见「ADC 采样与校准 ADR 架构决策记录撰写指南」）。
8. **归档复查与迁移。** 跨芯片、SDK、模型或工具版本迁移前，重跑 `idf.py set-target esp32s3 && idf.py build` 与关键边界样例，确认验收标准逐条可执行，证据映射覆盖 100%，关键寄存器/时序按 ESP32-S3 ADC1 / STM32G4 ADC1+DMA… 未退化后再切换并保留回滚路径（补充：见「ADC 采样与校准 ADR 架构决策记录撰写指南」）。复查安排（D03-new-003）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节…（补充：见「ADC 采样与校准 ADR 架构决策记录撰写指南」）。

### 规格模板：ADR 架构决策记录（D03-new-003）

```markdown
# ADR-003：ADC 采样与校准 ADR 架构决策记录撰写指南（D03-new-003）
- 状态：提议 / 待评审
- 背景：ADC 采样与校准 需要在 ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040 ADC 上落地并形成可复核证据
- 决策：采用厂商 SDK + 最小寄存器核对，主验收命令 `idf.py set-target esp32s3 && idf.py build`
- 替代方案：纯阻塞轮询 / 未核验的第三方库 / 跳过上板验证
- 关键事实：STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot…；时序 12 位转换、目标 10 kSPS、采样保持 ≥2 µs、DMA 半缓冲 128 点；输入 0–VREF…
- 后果与风险：需补上板证据；若 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… 出现则回滚到基线提交
- 回滚方式：保留基线分支与黄金输出，状态异常时恢复上一稳定版本
```

### Spec→Plan→Tasks→Implement→Verify 与手册核对（D03-new-003）

| 阶段 | 「ADC 采样与校准 ADR 架构决策记录撰写指南」产物 | 记录 |
| --- | --- | --- |
| Spec | 规格对象：ADC 采样与校准（ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040 ADC），手册：ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4… | 记录 D03-new-003 |
| Plan | 先核对 STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC… 与官方章节/版本，无法核验标待上板/待手册核对 | 记录 D03-new-003 |
| Tasks | 拆成接线/寄存器/时序/测试 4 类小任务，验收命令 `idf.py set-target esp32s3 && idf.py build` | 记录 D03-new-003 |
| Implement | 仅改允许目录，保留 diff、失败日志与版本说明 | 记录 D03-new-003 |
| Verify | 输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码；人工复核 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… | 记录 D03-new-003 |

| 寄存器/引脚/时序项 | 官方手册章节与版本（2026-12-16 核对） |
| --- | --- |
| 引脚与复用 | 模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10、RP2040 GPIO26–GPIO29），VDDA/VREF+ 就近 100 nF 去耦…（D03-new-003） |
| 寄存器/地址/位域 | STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot 衰减与校准配置；RP2040 ADC_CS/ADC_FIFO（12 位）（D03-new-003） |
| 时序约束 | 12 位转换、目标 10 kSPS、采样保持 ≥2 µs、DMA 半缓冲 128 点；输入 0–VREF 不得超量程（D03-new-003） |
| 手册依据与版本 | ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节；RP2040 数据手册 ADC 章节（D03-new-003） |
| 上板验证状态 | 主机模型/静态核对不等于上板；波形、寄存器读回与电气参数需在目标板复核并归档（D03-new-003） |

## 风险与证据矩阵：ADC 采样与校准 ADR…（D03-new-003）

| 检查维度 | 「ADC 采样与校准 ADR 架构决策记录撰写指南」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D03-new-003） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 ADC oneshot 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D03-new-003） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D03-new-003） |
| 风险样例 | 是否覆盖 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… | 反例、日志或测试用例 | 记录 D03-new-003 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D03-new-003 |

## 误区与纠正（D03-new-003）

1. **误区（D03-new-003）：** 在「ADC 采样与校准 ADR 架构决策记录撰写指南」中把「为 ADC 采样与校准（ESP32-S3 ADC1 / STM32G4…」当口号，没有写成可执行验收标准（D03-new-003）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA…，留档输出与未覆盖边界。
2. **误区（D03-new-003）：** 处理「ADC 采样与校准 ADR 架构决策记录撰写指南」时忽略 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… 的触发条件，只按顺利路径测试（D03-new-003）；**纠正：** 为 D03-new-003 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D03-new-003）：** 撰写「ADC 采样与校准 ADR 架构决策记录撰写指南」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 ADC oneshot 文档（D03-new-003）；**纠正：** 回到 D03-new-003 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D03-new-003）：** 推进「ADC 采样与校准 ADR 架构决策记录撰写指南」时放任范围扩张、密钥进入上下文或无关文件被改写（D03-new-003）；**纠正：** 对 D03-new-003 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D03-new-003）：** 交付「ADC 采样与校准 ADR 架构决策记录撰写指南」时只记录成功结果，不保存失败尝试、耗时与成本口径（D03-new-003）；**纠正：** 为 D03-new-003 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 签字清单（D03-new-003）

- [ ] 已写明「ADC 采样与校准 ADR 架构决策记录撰写指南」的范围、禁止项与完成定义（D03-new-003）
- [ ] 已核对 ESP-IDF ESP32-S3 ADC oneshot 文档的版本/章节并记录核验日期 2026-12-16（D03-new-003）（补充：见「ADC 采样与校准 ADR 架构决策记录撰写指南」）
- [ ] 已确认关键参数模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应… 与 ESP32-S3 ADC1 / STM32G4… 实际版本一致（D03-new-003）（补充：见「ADC 采样与校准 ADR 架构决策记录撰写指南」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D03-new-003）（补充：见「ADC 采样与校准 ADR 架构决策记录撰写指南」）
- [ ] 已为 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… 准备失败注入或反例检查（D03-new-003）（补充：见「ADC 采样与校准 ADR 架构决策记录撰写指南」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D03-new-003）（补充：见「ADC 采样与校准 ADR 架构决策记录撰写指南」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D03-new-003）（补充：见「ADC 采样与校准 ADR 架构决策记录撰写指南」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D03-new-003）（补充：见「ADC 采样与校准 ADR 架构决策记录撰写指南」）

## 关联阅读（D03-new-003）

- 配套深化页：[r04-deepen-003-adc-sample-adr-red-green.md](r04-deepen-003-adc-sample-adr-red-green.md)
- 同模块关联：[r04-009-pwm-deadtime-acceptance.md](r04-009-pwm-deadtime-acceptance.md)
- 跨模块阅读 D06：[r04-001-adc-unit-tests.md](../d06-ai-testing/r04-001-adc-unit-tests.md)（补充：见「ADC 采样与校准 ADR 架构决策记录撰写指南」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「ADC 采样与校准 ADR 架构决策记录撰写指南」）

## 来源与核验日期（D03-new-003）

以下来源用于「ADC 采样与校准 ADR 架构决策记录撰写指南」口径核对（记录 D03-new-003），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 ADC oneshot 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-003）（补充：见「ADC 采样与校准 ADR 架构决策记录撰写指南」）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-003）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-003）（补充：见「ADC 采样与校准 ADR 架构决策记录撰写指南」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-003）（补充：见「ADC 采样与校准 ADR 架构决策记录撰写指南」）
- ADR 官方索引：[https://adr.github.io/](https://adr.github.io/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-003）（补充：见「ADC 采样与校准 ADR 架构决策记录撰写指南」）
- Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-003）（补充：见「ADC 采样与校准 ADR 架构决策记录撰写指南」）

---

**上一篇**：[PRD 规格包模板：ADC 采样校准驱动规格包](./r04-002-adc-sample-prd.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[从需求到证据：ADC 采样校准验收标准与追踪矩阵](./r04-004-adc-sample-acceptance.md)
