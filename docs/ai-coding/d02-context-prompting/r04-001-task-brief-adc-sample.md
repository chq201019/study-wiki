---
title: "任务书五件套：ADC 采样与校准场景实战"
description: "把目标、环境、约束、验收、交付物写成可复制任务书；以 ADC 采样与校准（ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040 ADC）为场景，给出任务书五件套、模板、反例与验收口径（核验日期 2026-12-16）。"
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

# 任务书五件套：ADC 采样与校准场景实战

本页从工程落地角度拆解「任务书五件套：ADC 采样与校准场景实战」，把「把目标、环境、约束、验收、交付物写成可复制任务书；以 ADC 采样与校准（ESP32-S3 ADC1 /…」转成可执行的输入、动作、产物与证据，覆盖 ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040…。本页记录 D02-new-001：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码…」，核验日期 2026-12-16。

## 本页信息卡：任务书五件套：ADC 采样与校准场景…（D02-new-001）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040 ADC（ADC 采样与校准） · 记录 D02-new-001 |
| 主题焦点 | 把目标、环境、约束、验收、交付物写成可复制任务书；以 ADC 采样与校准（ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040 ADC）为场景，给出任务书五件套、模板、反例与验收口径 · 记录 D02-new-001 |
| 关键参数/锚点 | 模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10 kSPS、采样保持 ≥2 µs、DMA 半缓冲 128 点；输入…；记录 D02-new-001 · 记录 D02-new-001 |
| 寄存器/事实/环境 | STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot 衰减与校准配置；RP2040 ADC_CS/ADC_FIFO（12 位）；手册依据：ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4… · 记录 D02-new-001 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D02-new-001 |
| 验收指标 | 输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码；证据可追溯到需求编号与官方手册章节（D02-new-001） · 记录 D02-new-001 |
| 适用版本/核验日期 | ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节；RP2040 数据手册 ADC 章节；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D02-new-001 |

## 可核验事实清单（10 项）（D02-new-001）

- **事实 1：** 示例采样率 10 kSPS 对应周期 100 µs，采样保持时间设置 ≥2 µs（D02-new-001）（补充：见「任务书五件套：ADC 采样与校准场景实战」）
- **事实 2：** DMA 半缓冲 128 点，12 位单通道双缓冲约 256 B 数据（D02-new-001）（补充：见「任务书五件套：ADC 采样与校准场景实战」）
- **事实 3：** 超量程注入用例：raw=4096（12 位）必须返回参数错误而不是回绕（D02-new-001）（补充：见「任务书五件套：ADC 采样与校准场景实战」）
- **事实 4：** 文档核验日期 2026-12-16，适用 ESP-IDF v5.x、STM32G4 RM0440 与 RP2040 数据手册（D02-new-001）（补充：见「任务书五件套：ADC 采样与校准场景实战」）
- **事实 5：** 验收命令输出必须包含转换次数、丢点计数与测试退出码（D02-new-001）（补充：见「任务书五件套：ADC 采样与校准场景实战」）
- **事实 6：** ESP32-S3 ADC1 通道 CH0–CH9 对应 GPIO1–GPIO10（ESP-IDF esp-adc 文档）（D02-new-001）（补充：见「任务书五件套：ADC 采样与校准场景实战」）
- **事实 7：** ESP32-S3 ADC oneshot 文档给出衰减、位宽与校准接口，默认 12 位结果 0–4095（D02-new-001）（补充：见「任务书五件套：ADC 采样与校准场景实战」）
- **事实 8：** STM32G4 ADC 转换结果位于 ADC_DR，序列由 SQR1/SQR2 配置，可选 DMA 循环搬运（D02-new-001）（补充：见「任务书五件套：ADC 采样与校准场景实战」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 2115/4095、Vref 3300 mV 换算约 1704 mV；PWM 周期 3115 tick、占空比 613‰ 对应比较值 1909（D02-new-001）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 ESP-IDF ESP32-S3 ADC oneshot 文档（https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html），核验日期 2026-12-16（D02-new-001）（补充：见「任务书五件套：ADC 采样与校准场景实战」）

## 场景拆解与适用边界：任务书五件套：ADC 采样与校准场景…（D02-new-001）

围绕「任务书五件套：ADC 采样与校准场景实战」，下面给出可直接复制的示例、参数表、反例与验收口径，核心焦点是「把目标、环境、约束、验收、交付物写成可复制任务书；以 ADC 采样与校准（ESP32-S3…」。

团队复用时，把 task-brief-adc-sample 对应的任务书、反例与检查清单放入模板库，并在设计评审或合并前核对 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐、规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件与成本口径评审工时、回归测试时间与代理上下文 token 预算（D02-new-001），避免同类问题在 ESP32-S3 ADC1 / STM32G4 ADC1+DMA /… 上重复出现。

记录 D02-new-001 的复核提示：把 ESP-IDF ESP32-S3 ADC oneshot 文档的章节号、本地命令输出与失败样本放进同一证据目录；涉及把目标、环境、约束、验收、交付物写成可复制任务书；以 ADC 采样与校准（ESP32-S3… 的判断写清输入、预期、实测和差异，便于另一位工程师复现 task-brief-adc-sample。

## 关键结论与口径（D02-new-001）

1. **范围与完成定义。** 处理「任务书五件套：ADC 采样与校准场景实战」时先把完成定义落成可执行条件：输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码…；改动范围限定在 ADC 采样与校准的规格、实现、测试与验收证据（D02-new-001），不顺手重构无关模块。记录 D02-new-001 的对象为 ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040…，范围为 ADC 采样与校准的规格、实现、测试与验收证据（D02-new-001）。
2. **输入证据与上下文。** 输入上下文先给路径、章节与版本：主来源 ESP-IDF ESP32-S3 ADC oneshot 文档，并附 STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot 衰减与校准配置；RP2040… 的最小事实集；缺失字段先补来源，不让模型凭记忆猜测（补充：见「任务书五件套：ADC 采样与校准场景实战」）。本页输入标识 task-brief-adc-sample，来源锚点 ESP-IDF ESP32-S3 ADC oneshot 文档，禁止噪声未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 「任务书五件套：ADC 采样与校准场景实战」涉及的核心事实包括模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10… 与 STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot 衰减与校准配置；RP2040…；引用官方手册时保留版本、章节、URL 与核验日期 2026-12-16，无法核验的标为待上板/待手册核对。核验口径 D02-new-001：参数模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10…；手册依据 ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节…。
4. **执行步骤与复现。** 用 `git diff --stat && git diff --check && idf.py…` 确认起始状态后，仅修改允许目录内文件；每次修改立即运行 `idf.py set-target esp32s3 && idf.py build` 并记录耗时与失败原因，连续两轮不收敛就回到最小复现（补充：见「任务书五件套：ADC 采样与校准场景实战」）。步骤记录 D02-new-001：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 「任务书五件套：ADC 采样与校准场景实战」的通过标准不是“能跑”，而是输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码… 可重复复现；涉及硬件时明确区分主机模型验证与上板验证，不得混写。通过标准（D02-new-001）：输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码…；证据形态规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（ADC 采样与校准）（补充：见「任务书五件套：ADC 采样与校准场景实战」）。
6. **失败模式与纠偏。** 重点检查 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐与规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件：前者影响功能正确性，后者影响可追溯性与验收有效性，两者都应有对应检查项或测试用例（补充：见「任务书五件套：ADC 采样与校准场景实战」）。反例记录（D02-new-001）：VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐；次级风险规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「任务书五件套：ADC 采样与校准场景实战」）。
7. **权限数据与成本边界。** 权限按最小授权处理：只开放完成「任务书五件套：ADC 采样与校准场景实战」所需的目录、工具与网络端点，写操作与命令执行保留审批，敏感路径与密钥不进入上下文。边界记录（D02-new-001）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径评审工时、回归测试时间与代理上下文 token 预算（D02-new-001）（补充：见「任务书五件套：ADC 采样与校准场景实战」）。
8. **归档复查与迁移。** 跨芯片、SDK、模型或工具版本迁移前，重跑 `idf.py set-target esp32s3 && idf.py build` 与关键边界样例，确认验收标准逐条可执行，证据映射覆盖 100%，关键寄存器/时序按 ESP32-S3 ADC1 / STM32G4 ADC1+DMA… 未退化后再切换并保留回滚路径（补充：见「任务书五件套：ADC 采样与校准场景实战」）。复查安排（D02-new-001）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节…（补充：见「任务书五件套：ADC 采样与校准场景实战」）。

### 任务书五件套与预算测算：ADC 采样校准（D02-new-001）

```markdown
#  任务书模板（D02-new-001）：任务书五件套：ADC 采样与校准场景实战
## 1. 目标（单句可验收）
- 场景：把目标、环境、约束、验收、交付物写成可复制任务书；以 ADC 采样与校准（ESP32-S3 ADC1 / STM32G4…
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

### 上下文预算与反例对照（D02-new-001）

| 预算项 | 估算方式 | D02-new-001 参考值 |
| --- | --- | --- |
| 常驻规则 | 项目规范与禁止项按需加载 | 335 token |
| 任务书 | 五件套 + 验收命令 | 345 token |
| 证据片段 | 只放 20–40 行错误窗口或手册章节 | 1105 token |
| 输出预算 | diff + 测试摘要 | 375 token |
| 重试余量 | 预留 20% 防返工 | 20% |

| 维度 | 坏提示/反例 | 修复后的好提示 | 本页落点 |
| --- | --- | --- | --- |
| 目标 | “把任务书五件套：ADC 采样与校准场景实战改好” | 单一目标 + 允许目录 + 禁止项 + 验收命令 | D02-new-001 |
| 事实 | 粘贴整份旧手册或聊天截图 | 给 ESP-IDF ESP32-S3 ADC oneshot 文档章节/版本：STM32G4 ADC_CR/CFGR/SQR1/DR 与… | D02-new-001 |
| 输出 | 只给自然语言描述 | 要求 unified diff 与可执行验收输出 | `idf.py set-target esp32s3 &&…` |
| 验证 | “应该没问题” | 断言：输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA… | 失败日志原样保留 |

## 检查维度对照：任务书五件套：ADC 采样与校准场景…（D02-new-001）

| 检查维度 | 「任务书五件套：ADC 采样与校准场景实战」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D02-new-001） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 ADC oneshot 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D02-new-001） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D02-new-001） |
| 风险样例 | 是否覆盖 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… | 反例、日志或测试用例 | 记录 D02-new-001 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D02-new-001 |

## 反模式提醒（D02-new-001）

1. **误区（D02-new-001）：** 在「任务书五件套：ADC 采样与校准场景实战」中把「把目标、环境、约束、验收、交付物写成可复制任务书；以 ADC 采样与校准…」当口号，没有写成可执行验收标准（D02-new-001）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA…，留档输出与未覆盖边界。
2. **误区（D02-new-001）：** 处理「任务书五件套：ADC 采样与校准场景实战」时忽略 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… 的触发条件，只按顺利路径测试（D02-new-001）；**纠正：** 为 D02-new-001 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D02-new-001）：** 撰写「任务书五件套：ADC 采样与校准场景实战」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 ADC oneshot 文档（D02-new-001）；**纠正：** 回到 D02-new-001 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D02-new-001）：** 推进「任务书五件套：ADC 采样与校准场景实战」时放任范围扩张、密钥进入上下文或无关文件被改写（D02-new-001）；**纠正：** 对 D02-new-001 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D02-new-001）：** 交付「任务书五件套：ADC 采样与校准场景实战」时只记录成功结果，不保存失败尝试、耗时与成本口径（D02-new-001）；**纠正：** 为 D02-new-001 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收检查清单（D02-new-001）

- [ ] 已写明「任务书五件套：ADC 采样与校准场景实战」的范围、禁止项与完成定义（D02-new-001）
- [ ] 已核对 ESP-IDF ESP32-S3 ADC oneshot 文档的版本/章节并记录核验日期 2026-12-16（D02-new-001）（补充：见「任务书五件套：ADC 采样与校准场景实战」）
- [ ] 已确认关键参数模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应… 与 ESP32-S3 ADC1 / STM32G4… 实际版本一致（D02-new-001）（补充：见「任务书五件套：ADC 采样与校准场景实战」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D02-new-001）（补充：见「任务书五件套：ADC 采样与校准场景实战」）
- [ ] 已为 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… 准备失败注入或反例检查（D02-new-001）（补充：见「任务书五件套：ADC 采样与校准场景实战」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D02-new-001）（补充：见「任务书五件套：ADC 采样与校准场景实战」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D02-new-001）（补充：见「任务书五件套：ADC 采样与校准场景实战」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D02-new-001）（补充：见「任务书五件套：ADC 采样与校准场景实战」）

## 深化与延伸（D02-new-001）

- 配套深化页：[r04-deepen-001-task-brief-adc-sample-counterexample.md](r04-deepen-001-task-brief-adc-sample-counterexample.md)
- 同模块关联：[r04-019-few-shot-battery-charge.md](r04-019-few-shot-battery-charge.md)（补充：见「任务书五件套：ADC 采样与校准场景实战」）
- 跨模块阅读 D05：[r04-001-adc-noise-repro.md](../d05-ai-debugging/r04-001-adc-noise-repro.md)（补充：见「任务书五件套：ADC 采样与校准场景实战」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「任务书五件套：ADC 采样与校准场景实战」）

## 来源与核验日期（D02-new-001）

以下来源用于「任务书五件套：ADC 采样与校准场景实战」口径核对（记录 D02-new-001），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 ADC oneshot 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-001）（补充：见「任务书五件套：ADC 采样与校准场景实战」）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-001）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-001）（补充：见「任务书五件套：ADC 采样与校准场景实战」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-001）（补充：见「任务书五件套：ADC 采样与校准场景实战」）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-001）（补充：见「任务书五件套：ADC 采样与校准场景实战」）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-001）（补充：见「任务书五件套：ADC 采样与校准场景实战」）

---

**上一篇**：[需求澄清问答：UART 串口协议实战——模型与工具版本复核](./r03-deepen-078-clarify-uart-version.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[围绕PWM 死区与互补输出的任务书五件套写法](./r04-002-task-brief-pwm-deadtime.md)
