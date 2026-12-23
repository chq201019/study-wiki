---
title: "ADC 采样与校准场景的上下文分层与压缩核对表"
description: "常驻规则、任务输入与按需证据三层上下文与压缩检查点；以 ADC 采样与校准（ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040 ADC）为场景，给出任务书五件套、模板、反例与验收口径（核验日期 2026-12-16）。"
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

# ADC 采样与校准场景的上下文分层与压缩核对表

用「ADC 采样与校准场景的上下文分层与压缩核对表」完成一次闭环交付，需要同时照顾参数正确、证据可追溯与权限可控；下面按这三点组织内容。本页记录 D02-new-006：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码…」，核验日期 2026-12-16。

## 本页信息卡：ADC 采样与校准场景的上下文分层与…（D02-new-006）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040 ADC（ADC 采样与校准） · 记录 D02-new-006 |
| 主题焦点 | 常驻规则、任务输入与按需证据三层上下文与压缩检查点；以 ADC 采样与校准（ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040 ADC）为场景，给出任务书五件套、模板… · 记录 D02-new-006 |
| 关键参数/锚点 | 模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10 kSPS、采样保持 ≥2 µs、DMA 半缓冲 128 点；输入…；记录 D02-new-006 · 记录 D02-new-006 |
| 寄存器/事实/环境 | STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot 衰减与校准配置；RP2040 ADC_CS/ADC_FIFO（12 位）；手册依据：ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4… · 记录 D02-new-006 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D02-new-006 |
| 验收指标 | 输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码；证据可追溯到需求编号与官方手册章节（D02-new-006） · 记录 D02-new-006 |
| 适用版本/核验日期 | ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节；RP2040 数据手册 ADC 章节；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D02-new-006 |

## 可核验事实清单（10 项）（D02-new-006）

- **事实 1：** ESP32-S3 ADC1 通道 CH0–CH9 对应 GPIO1–GPIO10（ESP-IDF esp-adc 文档）（D02-new-006）（补充：见「ADC 采样与校准场景的上下文分层与压缩核对表」）
- **事实 2：** ESP32-S3 ADC oneshot 文档给出衰减、位宽与校准接口，默认 12 位结果 0–4095（D02-new-006）（补充：见「ADC 采样与校准场景的上下文分层与压缩核对表」）
- **事实 3：** STM32G4 ADC 转换结果位于 ADC_DR，序列由 SQR1/SQR2 配置，可选 DMA 循环搬运（D02-new-006）（补充：见「ADC 采样与校准场景的上下文分层与压缩核对表」）
- **事实 4：** RP2040 ADC 为 12 位逐次逼近型，输入引脚为 GPIO26–GPIO29，参考为 ADC_AVDD（D02-new-006）（补充：见「ADC 采样与校准场景的上下文分层与压缩核对表」）
- **事实 5：** VDDA 与 VREF+ 就近放置 100 nF 去耦电容，高阻源源阻抗控制在 10 kΩ 以内（D02-new-006）（补充：见「ADC 采样与校准场景的上下文分层与压缩核对表」）
- **事实 6：** 示例采样率 10 kSPS 对应周期 100 µs，采样保持时间设置 ≥2 µs（D02-new-006）（补充：见「ADC 采样与校准场景的上下文分层与压缩核对表」）
- **事实 7：** DMA 半缓冲 128 点，12 位单通道双缓冲约 256 B 数据（D02-new-006）（补充：见「ADC 采样与校准场景的上下文分层与压缩核对表」）
- **事实 8：** 超量程注入用例：raw=4096（12 位）必须返回参数错误而不是回绕（D02-new-006）（补充：见「ADC 采样与校准场景的上下文分层与压缩核对表」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 2600/4095、Vref 3300 mV 换算约 2095 mV；PWM 周期 3600 tick、占空比 297‰ 对应比较值 1069（D02-new-006）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 ESP-IDF ESP32-S3 ADC oneshot 文档（https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html），核验日期 2026-12-16（D02-new-006）（补充：见「ADC 采样与校准场景的上下文分层与压缩核对表」）

## 场景拆解与适用边界：ADC 采样与校准场景的上下文分层与…（D02-new-006）

面对「ADC 采样与校准场景的上下文分层与压缩核对表」，可靠做法是先固定对象、版本与证据，再讨论工具或模型选择；以下围绕「常驻规则、任务输入与按需证据三层上下文与压缩检查点；以 ADC 采样与校准（ESP32-S3…」展开。

记录 D02-new-006 的成本与权限边界：评审工时、回归测试时间与代理上下文 token 预算（D02-new-006）；只开放完成任务必需的目录与网络端点，敏感日志先脱敏，超出预算先缩小范围而不是无限重试。

场景补充（context-budget-adc-sample）：对象为 ESP32-S3 ADC1 / STM32G4 ADC1+DMA /…，当前核验版本与日期是 ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节…。执行时只开放必要目录与工具，敏感数据先脱敏，预算按评审工时、回归测试时间与代理上下文 token 预算（D02-new-006） 记录（D02-new-006）（补充：见「ADC 采样与校准场景的上下文分层与压缩核对表」）。

## 关键结论与口径（D02-new-006）

1. **范围与完成定义。** 把「ADC 采样与校准场景的上下文分层与压缩核对表」当作一次可回滚的小工程：目标、禁止项与回滚点先写入任务卡，再启动任何命令或补丁。记录 D02-new-006 的对象为 ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040…，范围为 ADC 采样与校准的规格、实现、测试与验收证据（D02-new-006）。
2. **输入证据与上下文。** 上下文从 ESP-IDF ESP32-S3 ADC oneshot 文档和当前工作区状态构建：先贴版本输出与文件清单，再按需引用与常驻规则、任务输入与按需证据三层上下文与压缩检查点；以 ADC 采样与校准（ESP32-S3… 直接相关的行号窗口。本页输入标识 context-budget-adc-sample，来源锚点 ESP-IDF ESP32-S3 ADC oneshot 文档，禁止噪声未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 参数与事实以模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10… 为准，写明单位、位宽与量纲（ms/µs、kHz/MHz、‰/%、十六进制位域）；涉及寄存器时按 STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot 衰减与校准配置；RP2040… 核对复位值与写后读回（补充：见「ADC 采样与校准场景的上下文分层与压缩核对表」）。核验口径 D02-new-006：参数模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10…；手册依据 ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节…。
4. **执行步骤与复现。** 用 `git diff --stat && git diff --check && idf.py…` 确认起始状态后，仅修改允许目录内文件；每次修改立即运行 `idf.py set-target esp32s3 && idf.py build` 并记录耗时与失败原因，连续两轮不收敛就回到最小复现（补充：见「ADC 采样与校准场景的上下文分层与压缩核对表」）。步骤记录 D02-new-006：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 验收时先核对版本与基线，再复跑 `idf.py set-target esp32s3 && idf.py build`：证据需包含验收标准逐条可执行，证据映射覆盖 100%，关键寄存器/时序按 ESP32-S3 ADC1 / STM32G4 ADC1+DMA…、失败日志原文与结论；无法自动验证的部分写明人工步骤、检查人与日期（补充：见「ADC 采样与校准场景的上下文分层与压缩核对表」）。通过标准（D02-new-006）：输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码…；证据形态规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（ADC 采样与校准）（补充：见「ADC 采样与校准场景的上下文分层与压缩核对表」）。
6. **失败模式与纠偏。** 反例排查从规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件开始：若只保留成功日志、删测试或关闭警告换取“变绿”，立即恢复现场并回到 ESP-IDF ESP32-S3 ADC oneshot 文档核对版本（补充：见「ADC 采样与校准场景的上下文分层与压缩核对表」）。反例记录（D02-new-006）：VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐；次级风险规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「ADC 采样与校准场景的上下文分层与压缩核对表」）。
7. **权限数据与成本边界。** 把权限、脱敏与预算检查写入任务书与 hooks 门禁；不可逆操作（eFuse、量产烧录、写保护、签名密钥使用）必须人工确认并留痕（补充：见「ADC 采样与校准场景的上下文分层与压缩核对表」）。边界记录（D02-new-006）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径评审工时、回归测试时间与代理上下文 token 预算（D02-new-006）（补充：见「ADC 采样与校准场景的上下文分层与压缩核对表」）。
8. **归档复查与迁移。** 本页结论只适用于已核验的 ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节…；升级后先做小样本回归，再更新页面事实、来源日期与相关模板（D02-new-006）（补充：见「ADC 采样与校准场景的上下文分层与压缩核对表」）。复查安排（D02-new-006）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节…（补充：见「ADC 采样与校准场景的上下文分层与压缩核对表」）。

### 任务书五件套与预算测算：ADC 采样校准（D02-new-006）

```markdown
#  任务书模板（D02-new-006）：ADC 采样与校准场景的上下文分层与压缩核对表
## 1. 目标（单句可验收）
- 场景：常驻规则、任务输入与按需证据三层上下文与压缩检查点；以 ADC 采样与校准（ESP32-S3 ADC1 / STM32G4…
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

### 上下文预算与反例对照（D02-new-006）

| 预算项 | 估算方式 | D02-new-006 参考值 |
| --- | --- | --- |
| 常驻规则 | 项目规范与禁止项按需加载 | 340 token |
| 任务书 | 五件套 + 验收命令 | 380 token |
| 证据片段 | 只放 20–40 行错误窗口或手册章节 | 1140 token |
| 输出预算 | diff + 测试摘要 | 400 token |
| 重试余量 | 预留 20% 防返工 | 20% |

| 维度 | 坏提示/反例 | 修复后的好提示 | 本页落点 |
| --- | --- | --- | --- |
| 目标 | “把 ADC 采样与校准场景的上下文分层与压缩核对表改好” | 单一目标 + 允许目录 + 禁止项 + 验收命令 | D02-new-006 |
| 事实 | 粘贴整份旧手册或聊天截图 | 给 ESP-IDF ESP32-S3 ADC oneshot 文档章节/版本：STM32G4 ADC_CR/CFGR/SQR1/DR 与… | D02-new-006 |
| 输出 | 只给自然语言描述 | 要求 unified diff 与可执行验收输出 | `idf.py set-target esp32s3 &&…` |
| 验证 | “应该没问题” | 断言：输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA… | 失败日志原样保留 |

## 检查维度对照：ADC 采样与校准场景的上下文分层与…（D02-new-006）

| 检查维度 | 「ADC 采样与校准场景的上下文分层与压缩核对表」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D02-new-006） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 ADC oneshot 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D02-new-006） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D02-new-006） |
| 风险样例 | 是否覆盖 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… | 反例、日志或测试用例 | 记录 D02-new-006 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D02-new-006 |

## 误区与纠正（D02-new-006）

1. **误区（D02-new-006）：** 在「ADC 采样与校准场景的上下文分层与压缩核对表」中把「常驻规则、任务输入与按需证据三层上下文与压缩检查点；以 ADC 采样与校准…」当口号，没有写成可执行验收标准（D02-new-006）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA…，留档输出与未覆盖边界。
2. **误区（D02-new-006）：** 处理「ADC 采样与校准场景的上下文分层与压缩核对表」时忽略 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… 的触发条件，只按顺利路径测试（D02-new-006）；**纠正：** 为 D02-new-006 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D02-new-006）：** 撰写「ADC 采样与校准场景的上下文分层与压缩核对表」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 ADC oneshot 文档（D02-new-006）；**纠正：** 回到 D02-new-006 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D02-new-006）：** 推进「ADC 采样与校准场景的上下文分层与压缩核对表」时放任范围扩张、密钥进入上下文或无关文件被改写（D02-new-006）；**纠正：** 对 D02-new-006 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D02-new-006）：** 交付「ADC 采样与校准场景的上下文分层与压缩核对表」时只记录成功结果，不保存失败尝试、耗时与成本口径（D02-new-006）；**纠正：** 为 D02-new-006 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收检查清单（D02-new-006）

- [ ] 已写明「ADC 采样与校准场景的上下文分层与压缩核对表」的范围、禁止项与完成定义（D02-new-006）
- [ ] 已核对 ESP-IDF ESP32-S3 ADC oneshot 文档的版本/章节并记录核验日期 2026-12-16（D02-new-006）（补充：见「ADC 采样与校准场景的上下文分层与压缩核对表」）
- [ ] 已确认关键参数模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应… 与 ESP32-S3 ADC1 / STM32G4… 实际版本一致（D02-new-006）（补充：见「ADC 采样与校准场景的上下文分层与压缩核对表」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D02-new-006）（补充：见「ADC 采样与校准场景的上下文分层与压缩核对表」）
- [ ] 已为 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… 准备失败注入或反例检查（D02-new-006）（补充：见「ADC 采样与校准场景的上下文分层与压缩核对表」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D02-new-006）（补充：见「ADC 采样与校准场景的上下文分层与压缩核对表」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D02-new-006）（补充：见「ADC 采样与校准场景的上下文分层与压缩核对表」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D02-new-006）（补充：见「ADC 采样与校准场景的上下文分层与压缩核对表」）

## 深化与延伸（D02-new-006）

- 配套深化页：[r04-deepen-006-context-budget-adc-sample-budget-review.md](r04-deepen-006-context-budget-adc-sample-budget-review.md)
- 同模块关联：[r04-034-datasheet-cite-battery-charge.md](r04-034-datasheet-cite-battery-charge.md)
- 跨模块阅读 D05：[r04-001-adc-noise-repro.md](../d05-ai-debugging/r04-001-adc-noise-repro.md)（补充：见「ADC 采样与校准场景的上下文分层与压缩核对表」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「ADC 采样与校准场景的上下文分层与压缩核对表」）

## 来源与核验日期（D02-new-006）

以下来源用于「ADC 采样与校准场景的上下文分层与压缩核对表」口径核对（记录 D02-new-006），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 ADC oneshot 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-006）（补充：见「ADC 采样与校准场景的上下文分层与压缩核对表」）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-006）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-006）（补充：见「ADC 采样与校准场景的上下文分层与压缩核对表」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-006）（补充：见「ADC 采样与校准场景的上下文分层与压缩核对表」）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-006）（补充：见「ADC 采样与校准场景的上下文分层与压缩核对表」）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-006）（补充：见「ADC 采样与校准场景的上下文分层与压缩核对表」）

---

**上一篇**：[任务书五件套——面向电机编码器与速度环的可验收写法](./r04-005-task-brief-motor-encoder.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[从上下文分层与压缩到PWM 死区验收：PWM 死区与互补输出示例](./r04-007-context-budget-pwm-deadtime.md)
