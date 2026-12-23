---
title: "围绕ADC 采样与校准的few-shot 与反例对照写法"
description: "最小正常/边界/错误示例集合与期望输出；以 ADC 采样与校准（ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040 ADC）为场景，给出任务书五件套、模板、反例与验收口径（核验日期 2026-12-16）。"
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

# 围绕ADC 采样与校准的few-shot 与反例对照写法

面对「围绕ADC 采样与校准的few-shot 与反例对照写法」，可靠做法是先固定对象、版本与证据，再讨论工具或模型选择；以下围绕「最小正常/边界/错误示例集合与期望输出；以 ADC 采样与校准（ESP32-S3 ADC1 /…」展开。本页记录 D02-new-016：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码…」，核验日期 2026-12-16。

## 本页信息卡：围绕ADC 采样与校准的few-sh…（D02-new-016）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040 ADC（ADC 采样与校准） · 记录 D02-new-016 |
| 主题焦点 | 最小正常/边界/错误示例集合与期望输出；以 ADC 采样与校准（ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040 ADC）为场景，给出任务书五件套、模板、反例与验收口径 · 记录 D02-new-016 |
| 关键参数/锚点 | 模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10 kSPS、采样保持 ≥2 µs、DMA 半缓冲 128 点；输入…；记录 D02-new-016 · 记录 D02-new-016 |
| 寄存器/事实/环境 | STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot 衰减与校准配置；RP2040 ADC_CS/ADC_FIFO（12 位）；手册依据：ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4… · 记录 D02-new-016 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D02-new-016 |
| 验收指标 | 输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码；证据可追溯到需求编号与官方手册章节（D02-new-016） · 记录 D02-new-016 |
| 适用版本/核验日期 | ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节；RP2040 数据手册 ADC 章节；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D02-new-016 |

## 可核验事实清单（10 项）（D02-new-016）

- **事实 1：** ESP32-S3 ADC1 通道 CH0–CH9 对应 GPIO1–GPIO10（ESP-IDF esp-adc 文档）（D02-new-016）（补充：见「围绕ADC 采样与校准的few-shot 与反例对照写法」）
- **事实 2：** ESP32-S3 ADC oneshot 文档给出衰减、位宽与校准接口，默认 12 位结果 0–4095（D02-new-016）（补充：见「围绕ADC 采样与校准的few-shot 与反例对照写法」）
- **事实 3：** STM32G4 ADC 转换结果位于 ADC_DR，序列由 SQR1/SQR2 配置，可选 DMA 循环搬运（D02-new-016）（补充：见「围绕ADC 采样与校准的few-shot 与反例对照写法」）
- **事实 4：** RP2040 ADC 为 12 位逐次逼近型，输入引脚为 GPIO26–GPIO29，参考为 ADC_AVDD（D02-new-016）（补充：见「围绕ADC 采样与校准的few-shot 与反例对照写法」）
- **事实 5：** VDDA 与 VREF+ 就近放置 100 nF 去耦电容，高阻源源阻抗控制在 10 kΩ 以内（D02-new-016）（补充：见「围绕ADC 采样与校准的few-shot 与反例对照写法」）
- **事实 6：** 示例采样率 10 kSPS 对应周期 100 µs，采样保持时间设置 ≥2 µs（D02-new-016）（补充：见「围绕ADC 采样与校准的few-shot 与反例对照写法」）
- **事实 7：** DMA 半缓冲 128 点，12 位单通道双缓冲约 256 B 数据（D02-new-016）（补充：见「围绕ADC 采样与校准的few-shot 与反例对照写法」）
- **事实 8：** 超量程注入用例：raw=4096（12 位）必须返回参数错误而不是回绕（D02-new-016）（补充：见「围绕ADC 采样与校准的few-shot 与反例对照写法」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 3570/4095、Vref 3300 mV 换算约 2876 mV；PWM 周期 4570 tick、占空比 466‰ 对应比较值 2130（D02-new-016）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 ESP-IDF ESP32-S3 ADC oneshot 文档（https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html），核验日期 2026-12-16（D02-new-016）（补充：见「围绕ADC 采样与校准的few-shot 与反例对照写法」）

## 场景拆解与适用边界：围绕ADC 采样与校准的few-sh…（D02-new-016）

这是一页可以照着执行的「围绕ADC 采样与校准的few-shot 与反例对照写法」记录：先看事实锚点与边界，再运行示例，最后用检查清单逐项签字。

若要把本页 few-shot-adc-sample 迁移到新芯片、新 SDK 或新工具版本，先重跑 idf.py set-target esp32s3 && idf.py build 与关键边界样例，确认 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐与规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件的检查仍然有效，再更新来源日期与适用版本（D02-new-016）。

对 few-shot-adc-sample 的后续维护：关注 ESP-IDF ESP32-S3 ADC oneshot 文档的版本更新与条款变化，定期检查 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步模板（D02-new-016）。

## 关键结论与口径（D02-new-016）

1. **范围与完成定义。** 在「围绕ADC 采样与校准的few-shot 与反例对照写法」开始前固定范围：对象是 ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040…，验收以「输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码…」为唯一完成定义，超出部分记录到后续清单。记录 D02-new-016 的对象为 ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040…，范围为 ADC 采样与校准的规格、实现、测试与验收证据（D02-new-016）。
2. **输入证据与上下文。** 整理「围绕ADC 采样与校准的few-shot 与反例对照写法」输入时区分常驻规则、任务输入与按需证据三层：常驻层放 STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot 衰减与校准配置；RP2040…，按需层只给与模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10… 相关的片段，未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据全部排除。本页输入标识 few-shot-adc-sample，来源锚点 ESP-IDF ESP32-S3 ADC oneshot 文档，禁止噪声未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 核对参数时同时记录数值、单位与测试条件：模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10…；寄存器/配置项按 STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot 衰减与校准配置；RP2040… 逐位确认复位值、只读属性与写 1 清除语义（补充：见「围绕ADC 采样与校准的few-shot 与反例对照写法」）。核验口径 D02-new-016：参数模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10…；手册依据 ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节…。
4. **执行步骤与复现。** 执行「围绕ADC 采样与校准的few-shot 与反例对照写法」时先把最小正常/边界/错误示例集合与期望输出；以 ADC 采样与校准（ESP32-S3 ADC1… 拆成可独立验证的步骤，每步保存 unified diff 与命令日志；任何脚本或网页输出都按不可信数据处理，不改变任务目标或权限。步骤记录 D02-new-016：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 验证证据必须覆盖输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码…：保留规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（ADC 采样与校准），口头“应该可以”不算通过；命令输出、测试计数、寄存器读回或波形才是验收依据（补充：见「围绕ADC 采样与校准的few-shot 与反例对照写法」）。通过标准（D02-new-016）：输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码…；证据形态规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（ADC 采样与校准）（补充：见「围绕ADC 采样与校准的few-shot 与反例对照写法」）。
6. **失败模式与纠偏。** 失败模式按现象、假设、证据、修复、回归五栏记录；针对 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐做一次故障注入，确认失败可复现且修复真实生效（补充：见「围绕ADC 采样与校准的few-shot 与反例对照写法」）。反例记录（D02-new-016）：VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐；次级风险规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「围绕ADC 采样与校准的few-shot 与反例对照写法」）。
7. **权限数据与成本边界。** 成本口径按评审工时、回归测试时间与代理上下文 token 预算（D02-new-016） 记录；调用量或工时超限时先压缩上下文、缩小任务或切换更小模型，而不是无上限重试（补充：见「围绕ADC 采样与校准的few-shot 与反例对照写法」）。边界记录（D02-new-016）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径评审工时、回归测试时间与代理上下文 token 预算（D02-new-016）（补充：见「围绕ADC 采样与校准的few-shot 与反例对照写法」）。
8. **归档复查与迁移。** 复盘时保留成功路径、失败尝试与返工轮数，统计人工耗时与证据完整率，用趋势而非单次印象判断改进（补充：见「围绕ADC 采样与校准的few-shot 与反例对照写法」）。复查安排（D02-new-016）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节…（补充：见「围绕ADC 采样与校准的few-shot 与反例对照写法」）。

### 任务书五件套与预算测算：ADC 采样校准（D02-new-016）

```markdown
#  任务书模板（D02-new-016）：围绕ADC 采样与校准的few-shot 与反例对照写法
## 1. 目标（单句可验收）
- 场景：最小正常/边界/错误示例集合与期望输出；以 ADC 采样与校准（ESP32-S3 ADC1 / STM32G4 ADC1+DMA /…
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

### 上下文预算与反例对照（D02-new-016）

| 预算项 | 估算方式 | D02-new-016 参考值 |
| --- | --- | --- |
| 常驻规则 | 项目规范与禁止项按需加载 | 350 token |
| 任务书 | 五件套 + 验收命令 | 360 token |
| 证据片段 | 只放 20–40 行错误窗口或手册章节 | 730 token |
| 输出预算 | diff + 测试摘要 | 450 token |
| 重试余量 | 预留 20% 防返工 | 20% |

| 维度 | 坏提示/反例 | 修复后的好提示 | 本页落点 |
| --- | --- | --- | --- |
| 目标 | “把围绕ADC 采样与校准的few-shot… 改好” | 单一目标 + 允许目录 + 禁止项 + 验收命令 | D02-new-016 |
| 事实 | 粘贴整份旧手册或聊天截图 | 给 ESP-IDF ESP32-S3 ADC oneshot 文档章节/版本：STM32G4 ADC_CR/CFGR/SQR1/DR 与… | D02-new-016 |
| 输出 | 只给自然语言描述 | 要求 unified diff 与可执行验收输出 | `idf.py set-target esp32s3 &&…` |
| 验证 | “应该没问题” | 断言：输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA… | 失败日志原样保留 |

## 检查维度对照：围绕ADC 采样与校准的few-sh…（D02-new-016）

| 检查维度 | 「围绕ADC 采样与校准的few-shot 与反例对照写法」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D02-new-016） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 ADC oneshot 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D02-new-016） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D02-new-016） |
| 风险样例 | 是否覆盖 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… | 反例、日志或测试用例 | 记录 D02-new-016 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D02-new-016 |

## 常见误区（D02-new-016）

1. **误区（D02-new-016）：** 在「围绕ADC 采样与校准的few-shot 与反例对照写法」中把「最小正常/边界/错误示例集合与期望输出；以 ADC 采样与校准…」当口号，没有写成可执行验收标准（D02-new-016）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA…，留档输出与未覆盖边界。
2. **误区（D02-new-016）：** 处理「围绕ADC 采样与校准的few-shot 与反例对照写法」时忽略 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… 的触发条件，只按顺利路径测试（D02-new-016）；**纠正：** 为 D02-new-016 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D02-new-016）：** 撰写「围绕ADC 采样与校准的few-shot 与反例对照写法」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 ADC oneshot 文档（D02-new-016）；**纠正：** 回到 D02-new-016 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D02-new-016）：** 推进「围绕ADC 采样与校准的few-shot 与反例对照写法」时放任范围扩张、密钥进入上下文或无关文件被改写（D02-new-016）；**纠正：** 对 D02-new-016 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D02-new-016）：** 交付「围绕ADC 采样与校准的few-shot 与反例对照写法」时只记录成功结果，不保存失败尝试、耗时与成本口径（D02-new-016）；**纠正：** 为 D02-new-016 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 自查清单（D02-new-016）

- [ ] 已写明「围绕ADC 采样与校准的few-shot 与反例对照写法」的范围、禁止项与完成定义（D02-new-016）
- [ ] 已核对 ESP-IDF ESP32-S3 ADC oneshot 文档的版本/章节并记录核验日期 2026-12-16（D02-new-016）（补充：见「围绕ADC 采样与校准的few-shot 与反例对照写法」）
- [ ] 已确认关键参数模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应… 与 ESP32-S3 ADC1 / STM32G4… 实际版本一致（D02-new-016）（补充：见「围绕ADC 采样与校准的few-shot 与反例对照写法」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D02-new-016）（补充：见「围绕ADC 采样与校准的few-shot 与反例对照写法」）
- [ ] 已为 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… 准备失败注入或反例检查（D02-new-016）（补充：见「围绕ADC 采样与校准的few-shot 与反例对照写法」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D02-new-016）（补充：见「围绕ADC 采样与校准的few-shot 与反例对照写法」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D02-new-016）（补充：见「围绕ADC 采样与校准的few-shot 与反例对照写法」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D02-new-016）（补充：见「围绕ADC 采样与校准的few-shot 与反例对照写法」）

## 深化与延伸（D02-new-016）

- 配套深化页：[r04-deepen-016-few-shot-adc-sample-role-boundary.md](r04-deepen-016-few-shot-adc-sample-role-boundary.md)
- 同模块关联：[r04-030-injection-accept-motor-encoder.md](r04-030-injection-accept-motor-encoder.md)
- 跨模块阅读 D05：[r04-001-adc-noise-repro.md](../d05-ai-debugging/r04-001-adc-noise-repro.md)（补充：见「围绕ADC 采样与校准的few-shot 与反例对照写法」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「围绕ADC 采样与校准的few-shot 与反例对照写法」）

## 来源与核验日期（D02-new-016）

以下来源用于「围绕ADC 采样与校准的few-shot 与反例对照写法」口径核对（记录 D02-new-016），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 ADC oneshot 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-016）（补充：见「围绕ADC 采样与校准的few-shot 与反例对照写法」）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-016）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-016）（补充：见「围绕ADC 采样与校准的few-shot 与反例对照写法」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-016）（补充：见「围绕ADC 采样与校准的few-shot 与反例对照写法」）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-016）（补充：见「围绕ADC 采样与校准的few-shot 与反例对照写法」）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-016）（补充：见「围绕ADC 采样与校准的few-shot 与反例对照写法」）

---

**上一篇**：[token 预算测算：电机编码器与速度环场景实战](./r04-015-token-budget-motor-encoder.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[few-shot 与反例对照模板：PWM 死区与互补输出任务单](./r04-017-few-shot-pwm-deadtime.md)
