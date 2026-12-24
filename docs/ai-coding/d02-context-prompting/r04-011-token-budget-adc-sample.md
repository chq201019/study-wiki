---
title: "ADC 采样与校准项目如何做token 预算测算"
description: "按输入输出与工具返回估算 token 并预留重试余量；以 ADC 采样与校准（ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040 ADC）为场景，给出任务书五件套、模板、反例与验收口径（核验日期 2026-12-16）。"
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

# ADC 采样与校准项目如何做token 预算测算

「ADC 采样与校准项目如何做token 预算测算」不假设读者已记住手册细节，因此把对象 ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040… 的关键寄存器/命令、来源版本与失败样例都写在本页。本页记录 D02-new-011：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码…」，核验日期 2026-12-16。

## 工程锚点表：ADC 采样与校准项目如何做toke…（D02-new-011）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040 ADC（ADC 采样与校准） · 记录 D02-new-011 |
| 主题焦点 | 按输入输出与工具返回估算 token 并预留重试余量；以 ADC 采样与校准（ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040 ADC）为场景，给出任务书五件套、模板… · 记录 D02-new-011 |
| 关键参数/锚点 | 模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10 kSPS、采样保持 ≥2 µs、DMA 半缓冲 128 点；输入…；记录 D02-new-011 · 记录 D02-new-011 |
| 寄存器/事实/环境 | STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot 衰减与校准配置；RP2040 ADC_CS/ADC_FIFO（12 位）；手册依据：ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4… · 记录 D02-new-011 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D02-new-011 |
| 验收指标 | 输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码；证据可追溯到需求编号与官方手册章节（D02-new-011） · 记录 D02-new-011 |
| 适用版本/核验日期 | ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节；RP2040 数据手册 ADC 章节；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D02-new-011 |

## 核验事实列表（D02-new-011）

- **事实 1：** 示例采样率 10 kSPS 对应周期 100 µs，采样保持时间设置 ≥2 µs（D02-new-011）（补充：见「ADC 采样与校准项目如何做token 预算测算」）
- **事实 2：** DMA 半缓冲 128 点，12 位单通道双缓冲约 256 B 数据（D02-new-011）（补充：见「ADC 采样与校准项目如何做token 预算测算」）
- **事实 3：** 超量程注入用例：raw=4096（12 位）必须返回参数错误而不是回绕（D02-new-011）（补充：见「ADC 采样与校准项目如何做token 预算测算」）
- **事实 4：** 文档核验日期 2026-12-16，适用 ESP-IDF v5.x、STM32G4 RM0440 与 RP2040 数据手册（D02-new-011）（补充：见「ADC 采样与校准项目如何做token 预算测算」）
- **事实 5：** 验收命令输出必须包含转换次数、丢点计数与测试退出码（D02-new-011）（补充：见「ADC 采样与校准项目如何做token 预算测算」）
- **事实 6：** ESP32-S3 ADC1 通道 CH0–CH9 对应 GPIO1–GPIO10（ESP-IDF esp-adc 文档）（D02-new-011）（补充：见「ADC 采样与校准项目如何做token 预算测算」）
- **事实 7：** ESP32-S3 ADC oneshot 文档给出衰减、位宽与校准接口，默认 12 位结果 0–4095（D02-new-011）（补充：见「ADC 采样与校准项目如何做token 预算测算」）
- **事实 8：** STM32G4 ADC 转换结果位于 ADC_DR，序列由 SQR1/SQR2 配置，可选 DMA 循环搬运（D02-new-011）（补充：见「ADC 采样与校准项目如何做token 预算测算」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 3085/4095、Vref 3300 mV 换算约 2486 mV；PWM 周期 4085 tick、占空比 782‰ 对应比较值 3194（D02-new-011）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 ESP-IDF ESP32-S3 ADC oneshot 文档（https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html），核验日期 2026-12-16（D02-new-011）（补充：见「ADC 采样与校准项目如何做token 预算测算」）

## 场景拆解与适用边界：ADC 采样与校准项目如何做toke…（D02-new-011）

本页处理「ADC 采样与校准项目如何做token 预算测算」中的具体环节——「按输入输出与工具返回估算 token 并预留重试余量；以 ADC 采样与校准…」，所有建议都落到命令、表格、代码块或检查项上。

团队复用时，把 token-budget-adc-sample 对应的任务书、反例与检查清单放入模板库，并在设计评审或合并前核对 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐、规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件与成本口径评审工时、回归测试时间与代理上下文 token 预算（D02-new-011），避免同类问题在 ESP32-S3 ADC1 / STM32G4 ADC1+DMA /… 上重复出现。

页面 D02-new-011 的算例只用于说明口径：本页算例（示例条件，非实测）：12 位原始码 3085/4095、Vref 3300 mV → 2486 mV；周期 4085 tick、占空比 782‰ → 比较值 3194；3285 mA 经 45 mΩ 检流 → 1478 mV；输入 1385 token、输出 585 token 按 0.30/1.20 美元每百万 token 估算 \$0.001118。；涉及硬件实测值时需补充仪器型号、量程、环境与原始波形，不得把示例计算冒充台架实测（补充：见「ADC 采样与校准项目如何做token 预算测算」）。

## 交付要点（8 条）（D02-new-011）

1. **范围与完成定义。** 在「ADC 采样与校准项目如何做token 预算测算」开始前固定范围：对象是 ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040…，验收以「输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码…」为唯一完成定义，超出部分记录到后续清单。记录 D02-new-011 的对象为 ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040…，范围为 ADC 采样与校准的规格、实现、测试与验收证据（D02-new-011）。
2. **输入证据与上下文。** 把 ESP-IDF ESP32-S3 ADC oneshot 文档的官方章节与本地命令输出放在同一证据目录，按 ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040… 的版本过滤；与按输入输出与工具返回估算 token 并预留重试余量；以 ADC 采样与校准… 无关的长日志先裁剪成带路径的索引。本页输入标识 token-budget-adc-sample，来源锚点 ESP-IDF ESP32-S3 ADC oneshot 文档，禁止噪声未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 核对参数时同时记录数值、单位与测试条件：模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10…；寄存器/配置项按 STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot 衰减与校准配置；RP2040… 逐位确认复位值、只读属性与写 1 清除语义（补充：见「ADC 采样与校准项目如何做token 预算测算」）。核验口径 D02-new-011：参数模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10…；手册依据 ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节…。
4. **执行步骤与复现。** 把复现命令写成脚本并固定顺序：`git diff --stat && git diff --check && idf.py…` 采集基线，修改后执行 `idf.py set-target esp32s3 && idf.py build` 比较修复前后输出，失败则回退到上一可复现点（补充：见「ADC 采样与校准项目如何做token 预算测算」）。步骤记录 D02-new-011：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 对「ADC 采样与校准项目如何做token 预算测算」的验收把输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码转成可执行断言或观测步骤，预期值、实测值、差异与三态结论（通过/需复核/驳回）写入规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（ADC 采样与校准）。通过标准（D02-new-011）：输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码…；证据形态规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（ADC 采样与校准）（补充：见「ADC 采样与校准项目如何做token 预算测算」）。
6. **失败模式与纠偏。** 最常见失误是把 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐当成小问题跳过，结果在 ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040… 上表现为间歇性故障、重复返工或无法复现的回归；把它写成反例与失败注入（补充：见「ADC 采样与校准项目如何做token 预算测算」）。反例记录（D02-new-011）：VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐；次级风险规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「ADC 采样与校准项目如何做token 预算测算」）。
7. **权限数据与成本边界。** 把权限、脱敏与预算检查写入任务书与 hooks 门禁；不可逆操作（eFuse、量产烧录、写保护、签名密钥使用）必须人工确认并留痕（补充：见「ADC 采样与校准项目如何做token 预算测算」）。边界记录（D02-new-011）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径评审工时、回归测试时间与代理上下文 token 预算（D02-new-011）（补充：见「ADC 采样与校准项目如何做token 预算测算」）。
8. **归档复查与迁移。** 跨芯片、SDK、模型或工具版本迁移前，重跑 `idf.py set-target esp32s3 && idf.py build` 与关键边界样例，确认验收标准逐条可执行，证据映射覆盖 100%，关键寄存器/时序按 ESP32-S3 ADC1 / STM32G4 ADC1+DMA… 未退化后再切换并保留回滚路径（补充：见「ADC 采样与校准项目如何做token 预算测算」）。复查安排（D02-new-011）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节…（补充：见「ADC 采样与校准项目如何做token 预算测算」）。

### 任务书五件套与预算测算：ADC 采样校准（D02-new-011）

```markdown
#  任务书模板（D02-new-011）：ADC 采样与校准项目如何做token 预算测算
## 1. 目标（单句可验收）
- 场景：按输入输出与工具返回估算 token 并预留重试余量；以 ADC 采样与校准（ESP32-S3 ADC1 / STM32G4…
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

### 上下文预算与反例对照（D02-new-011）

| 预算项 | 估算方式 | D02-new-011 参考值 |
| --- | --- | --- |
| 常驻规则 | 项目规范与禁止项按需加载 | 345 token |
| 任务书 | 五件套 + 验收命令 | 325 token |
| 证据片段 | 只放 20–40 行错误窗口或手册章节 | 1175 token |
| 输出预算 | diff + 测试摘要 | 425 token |
| 重试余量 | 预留 20% 防返工 | 20% |

| 维度 | 坏提示/反例 | 修复后的好提示 | 本页落点 |
| --- | --- | --- | --- |
| 目标 | “把 ADC 采样与校准项目如何做token 预算测算改好” | 单一目标 + 允许目录 + 禁止项 + 验收命令 | D02-new-011 |
| 事实 | 粘贴整份旧手册或聊天截图 | 给 ESP-IDF ESP32-S3 ADC oneshot 文档章节/版本：STM32G4 ADC_CR/CFGR/SQR1/DR 与… | D02-new-011 |
| 输出 | 只给自然语言描述 | 要求 unified diff 与可执行验收输出 | `idf.py set-target esp32s3 &&…` |
| 验证 | “应该没问题” | 断言：输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA… | 失败日志原样保留 |

## 风险矩阵：ADC 采样与校准项目如何做toke…（D02-new-011）

| 检查维度 | 「ADC 采样与校准项目如何做token 预算测算」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D02-new-011） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 ADC oneshot 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D02-new-011） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D02-new-011） |
| 风险样例 | 是否覆盖 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… | 反例、日志或测试用例 | 记录 D02-new-011 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D02-new-011 |

## 易错点对照（D02-new-011）

1. **误区（D02-new-011）：** 在「ADC 采样与校准项目如何做token 预算测算」中把「按输入输出与工具返回估算 token 并预留重试余量；以 ADC 采样与校准…」当口号，没有写成可执行验收标准（D02-new-011）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA…，留档输出与未覆盖边界。
2. **误区（D02-new-011）：** 处理「ADC 采样与校准项目如何做token 预算测算」时忽略 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… 的触发条件，只按顺利路径测试（D02-new-011）；**纠正：** 为 D02-new-011 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D02-new-011）：** 撰写「ADC 采样与校准项目如何做token 预算测算」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 ADC oneshot 文档（D02-new-011）；**纠正：** 回到 D02-new-011 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D02-new-011）：** 推进「ADC 采样与校准项目如何做token 预算测算」时放任范围扩张、密钥进入上下文或无关文件被改写（D02-new-011）；**纠正：** 对 D02-new-011 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D02-new-011）：** 交付「ADC 采样与校准项目如何做token 预算测算」时只记录成功结果，不保存失败尝试、耗时与成本口径（D02-new-011）；**纠正：** 为 D02-new-011 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 放行检查（D02-new-011）

- [ ] 已写明「ADC 采样与校准项目如何做token 预算测算」的范围、禁止项与完成定义（D02-new-011）
- [ ] 已核对 ESP-IDF ESP32-S3 ADC oneshot 文档的版本/章节并记录核验日期 2026-12-16（D02-new-011）（补充：见「ADC 采样与校准项目如何做token 预算测算」）
- [ ] 已确认关键参数模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应… 与 ESP32-S3 ADC1 / STM32G4… 实际版本一致（D02-new-011）（补充：见「ADC 采样与校准项目如何做token 预算测算」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D02-new-011）（补充：见「ADC 采样与校准项目如何做token 预算测算」）
- [ ] 已为 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… 准备失败注入或反例检查（D02-new-011）（补充：见「ADC 采样与校准项目如何做token 预算测算」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D02-new-011）（补充：见「ADC 采样与校准项目如何做token 预算测算」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D02-new-011）（补充：见「ADC 采样与校准项目如何做token 预算测算」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D02-new-011）（补充：见「ADC 采样与校准项目如何做token 预算测算」）

## 参考与互链（D02-new-011）

- 配套深化页：[r04-deepen-011-token-budget-adc-sample-postmortem-cause.md](r04-deepen-011-token-budget-adc-sample-postmortem-cause.md)
- 同模块关联：[r04-015-token-budget-motor-encoder.md](r04-015-token-budget-motor-encoder.md)（补充：见「ADC 采样与校准项目如何做token 预算测算」）
- 跨模块阅读 D05：[r04-001-adc-noise-repro.md](../d05-ai-debugging/r04-001-adc-noise-repro.md)（补充：见「ADC 采样与校准项目如何做token 预算测算」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「ADC 采样与校准项目如何做token 预算测算」）

## 来源与核验日期（D02-new-011）

以下来源用于「ADC 采样与校准项目如何做token 预算测算」口径核对（记录 D02-new-011），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 ADC oneshot 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-011）（补充：见「ADC 采样与校准项目如何做token 预算测算」）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-011）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-011）（补充：见「ADC 采样与校准项目如何做token 预算测算」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-011）（补充：见「ADC 采样与校准项目如何做token 预算测算」）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-011）（补充：见「ADC 采样与校准项目如何做token 预算测算」）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-011）（补充：见「ADC 采样与校准项目如何做token 预算测算」）

---

**上一篇**：[上下文分层与压缩模板：电机编码器与速度环任务单](./r04-010-context-budget-motor-encoder.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[token 预算测算——面向PWM 死区与互补输出的可验收写法](./r04-012-token-budget-pwm-deadtime.md)
