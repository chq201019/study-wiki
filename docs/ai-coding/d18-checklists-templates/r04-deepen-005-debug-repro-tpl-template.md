---
title: "深化：ADC 采样校准项目排错与最小复现清单指南——模板改写与迁移指南"
description: "模板改写与迁移指南：围绕「ADC 采样校准项目排错与最小复现清单指南」补充 ADC 采样与校准场景的失败证据、对比维度、团队清单与可复现记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d18", "清单与模板库", "adc-sample"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d18-checklists-templates/r04-005-debug-repro-tpl.md"
sources:
  - "ESP-IDF ESP32-S3 ADC oneshot 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 提示工程指南 · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Anthropic 上下文工程 · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# ADC 采样校准项目排错与最小复现清单指南——模板改写与迁移指南

「深化：ADC 采样校准项目排错与最小复现清单指南——模板改写与迁移指南」的讨论对象是 ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040…，验收锚点为 `idf.py set-target esp32s3 && idf.py build`；本文把操作顺序、事实来源与反例放在同一页便于复核。本页记录 D18-deepen-005：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码…」，核验日期 2026-12-16。

## 输入与约束锚点：深化：ADC 采样校准项目排错与最小…（D18-deepen-005）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040 ADC（ADC 采样与校准） · 记录 D18-deepen-005 |
| 主题焦点 | 模板改写与迁移指南：围绕「ADC 采样校准项目排错与最小复现清单指南」补充 ADC 采样与校准场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D18-deepen-005 |
| 关键参数/锚点 | 模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10 kSPS、采样保持 ≥2 µs、DMA 半缓冲 128 点；输入…；记录 D18-deepen-005 · 记录 D18-deepen-005 |
| 寄存器/事实/环境 | STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot 衰减与校准配置；RP2040 ADC_CS/ADC_FIFO（12 位）；手册依据：ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4… · 记录 D18-deepen-005 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D18-deepen-005 |
| 验收指标 | 输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码；证据可追溯到需求编号与官方手册章节（D18-deepen-005） · 记录 D18-deepen-005 |
| 适用版本/核验日期 | ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节；RP2040 数据手册 ADC 章节；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D18-deepen-005 |

## 事实与参数记录（D18-deepen-005）

- **事实 1：** 超量程注入用例：raw=4096（12 位）必须返回参数错误而不是回绕（D18-deepen-005）（补充：见「深化：ADC 采样校准项目排错与最小复现清单指南——模板改写与迁移指南」）
- **事实 2：** 文档核验日期 2026-12-16，适用 ESP-IDF v5.x、STM32G4 RM0440 与 RP2040 数据手册（D18-deepen-005）（补充：见「深化：ADC 采样校准项目排错与最小复现清单指南——模板改写与迁移指南」）
- **事实 3：** 验收命令输出必须包含转换次数、丢点计数与测试退出码（D18-deepen-005）（补充：见「深化：ADC 采样校准项目排错与最小复现清单指南——模板改写与迁移指南」）
- **事实 4：** ESP32-S3 ADC1 通道 CH0–CH9 对应 GPIO1–GPIO10（ESP-IDF esp-adc 文档）（D18-deepen-005）（补充：见「深化：ADC 采样校准项目排错与最小复现清单指南——模板改写与迁移指南」）
- **事实 5：** ESP32-S3 ADC oneshot 文档给出衰减、位宽与校准接口，默认 12 位结果 0–4095（D18-deepen-005）（补充：见「深化：ADC 采样校准项目排错与最小复现清单指南——模板改写与迁移指南」）
- **事实 6：** STM32G4 ADC 转换结果位于 ADC_DR，序列由 SQR1/SQR2 配置，可选 DMA 循环搬运（D18-deepen-005）（补充：见「深化：ADC 采样校准项目排错与最小复现清单指南——模板改写与迁移指南」）
- **事实 7：** RP2040 ADC 为 12 位逐次逼近型，输入引脚为 GPIO26–GPIO29，参考为 ADC_AVDD（D18-deepen-005）（补充：见「深化：ADC 采样校准项目排错与最小复现清单指南——模板改写与迁移指南」）
- **事实 8：** VDDA 与 VREF+ 就近放置 100 nF 去耦电容，高阻源源阻抗控制在 10 kΩ 以内（D18-deepen-005）（补充：见「深化：ADC 采样校准项目排错与最小复现清单指南——模板改写与迁移指南」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 495/4095、Vref 3300 mV 换算约 398 mV；PWM 周期 1687 tick、占空比 777‰ 对应比较值 1311（D18-deepen-005）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 ESP-IDF ESP32-S3 ADC oneshot 文档（https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html），核验日期 2026-12-16（D18-deepen-005）（补充：见「深化：ADC 采样校准项目排错与最小复现清单指南——模板改写与迁移指南」）

## 场景拆解与适用边界：深化：ADC 采样校准项目排错与最小…（D18-deepen-005）

这是一页可以照着执行的「深化：ADC 采样校准项目排错与最小复现清单指南——模板改写与迁移指南」记录：先看事实锚点与边界，再运行示例，最后用检查清单逐项签字。

本页 debug-repro-tpl-template 强调证据层级：编译通过不等于测试通过，主机模型通过也不等于上板通过；涉及模板改写与迁移指南：围绕「ADC 采样校准项目排错与最小复现清单指南」补充 ADC… 的寄存器、时序或电气参数必须回到 ESP-IDF ESP32-S3 ADC oneshot 文档核对并标注验证方式（D18-deepen-005）。

对 debug-repro-tpl-template 的后续维护：关注 ESP-IDF ESP32-S3 ADC oneshot 文档的版本更新与条款变化，定期检查 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步模板（D18-deepen-005）。

## 操作要点（8 条）（D18-deepen-005）

1. **范围与完成定义。** 面向「深化：ADC 采样校准项目排错与最小复现清单指南——模板改写与迁移指南」，先签任务卡再动手：完成条件为输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码…，禁止修改与 ADC 采样与校准的规格、实现、测试与验收证据（D18-deepen-005） 无关的文件、配置与依赖。记录 D18-deepen-005 的对象为 ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040…，范围为 ADC 采样与校准的规格、实现、测试与验收证据（D18-deepen-005）。
2. **输入证据与上下文。** 整理「深化：ADC 采样校准项目排错与最小复现清单指南——模板改写与迁移指南」输入时区分常驻规则、任务输入与按需证据三层：常驻层放 STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot 衰减与校准配置；RP2040…，按需层只给与模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10… 相关的片段，未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据全部排除。本页输入标识 debug-repro-tpl-template，来源锚点 ESP-IDF ESP32-S3 ADC oneshot 文档，禁止噪声未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 「深化：ADC 采样校准项目排错与最小复现清单指南——模板改写与迁移指南」涉及的核心事实包括模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10… 与 STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot 衰减与校准配置；RP2040…；引用官方手册时保留版本、章节、URL 与核验日期 2026-12-16，无法核验的标为待上板/待手册核对。核验口径 D18-deepen-005：参数模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10…；手册依据 ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节…。
4. **执行步骤与复现。** 把复现命令写成脚本并固定顺序：`git diff --stat && git diff --check && idf.py…` 采集基线，修改后执行 `idf.py set-target esp32s3 && idf.py build` 比较修复前后输出，失败则回退到上一可复现点（补充：见「深化：ADC 采样校准项目排错与最小复现清单指南——模板改写与迁移指南」）。步骤记录 D18-deepen-005：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 「深化：ADC 采样校准项目排错与最小复现清单指南——模板改写与迁移指南」的通过标准不是“能跑”，而是输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码… 可重复复现；涉及硬件时明确区分主机模型验证与上板验证，不得混写。通过标准（D18-deepen-005）：输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码…；证据形态规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（ADC 采样与校准）（补充：见「深化：ADC 采样校准项目排错与最小复现清单指南——模板改写与迁移指南」）。
6. **失败模式与纠偏。** 失败模式按现象、假设、证据、修复、回归五栏记录；针对 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐做一次故障注入，确认失败可复现且修复真实生效（补充：见「深化：ADC 采样校准项目排错与最小复现清单指南——模板改写与迁移指南」）。反例记录（D18-deepen-005）：VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐；次级风险规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「深化：ADC 采样校准项目排错与最小复现清单指南——模板改写与迁移指南」）。
7. **权限数据与成本边界。** 把权限、脱敏与预算检查写入任务书与 hooks 门禁；不可逆操作（eFuse、量产烧录、写保护、签名密钥使用）必须人工确认并留痕（补充：见「深化：ADC 采样校准项目排错与最小复现清单指南——模板改写与迁移指南」）。边界记录（D18-deepen-005）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径评审工时、回归测试时间与代理上下文 token 预算（D18-deepen-005）（补充：见「深化：ADC 采样校准项目排错与最小复现清单指南——模板改写与迁移指南」）。
8. **归档复查与迁移。** 把规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（ADC 采样与校准） 归档到约定目录，字段含命令、版本、日期、结论与遗留项；下次任务开始前先读上次记录避免重复踩坑（补充：见「深化：ADC 采样校准项目排错与最小复现清单指南——模板改写与迁移指南」）。复查安排（D18-deepen-005）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节…（补充：见「深化：ADC 采样校准项目排错与最小复现清单指南——模板改写与迁移指南」）。

### 模板与检查清单（D18-deepen-005）

```markdown
#  清单模板（D18-deepen-005）
- [ ] 范围与禁止项已写清：模板改写与迁移指南：围绕「ADC 采样校准项目排错与最小复现清单指南」补充 ADC 采样与校准 场景的失败证据、对比维度…
- [ ] 对象版本已记录：ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040 ADC（ADC…
- [ ] 引脚/寄存器/时序已对照来源：模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10 kSPS、采样保持…
- [ ] 主验证命令可运行：`idf.py set-target esp32s3 && idf.py build`
- [ ] 失败注入覆盖：VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐
- [ ] 证据归档：命令输出 + diff + 日志/波形 + 来源日期
- [ ] 权限最小化与数据脱敏已确认
- [ ] 验收结论：通过 / 需复核 / 驳回（附负责人与日期）
```

| 模板字段 | 必填/可选 | 填写口径 | 证据位置（D18-deepen-005） |
| --- | --- | --- | --- |
| 目标与边界 | 必填 | 单一目标+禁止项 | 任务卡（D18-deepen-005） |
| 环境与版本 | 必填 | OS/工具/芯片/手册版本 | 页内事实表 |
| 验收命令 | 必填 | 可复跑且附退出码 | 命令日志 |
| 风险与回滚 | 必填 | 失败注入+回滚提交 | 记录 D18-deepen-005 |

## 记录与判定表：深化：ADC 采样校准项目排错与最小…（D18-deepen-005）

| 检查维度 | 「深化：ADC 采样校准项目排错与最小复现清单指南——模板…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D18-deepen-005） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 ADC oneshot 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D18-deepen-005） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D18-deepen-005） |
| 风险样例 | 是否覆盖 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… | 反例、日志或测试用例 | 记录 D18-deepen-005 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D18-deepen-005 |

## 反例与修正（D18-deepen-005）

1. **误区（D18-deepen-005）：** 在「深化：ADC 采样校准项目排错与最小复现清单指南——模板改写与迁…」中把「模板改写与迁移指南：围绕「ADC 采样校准项目排错与最小复现清单指南」补充…」当口号，没有写成可执行验收标准（D18-deepen-005）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA…，留档输出与未覆盖边界。
2. **误区（D18-deepen-005）：** 处理「深化：ADC 采样校准项目排错与最小复现清单指南——模板改写与迁…」时忽略 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… 的触发条件，只按顺利路径测试（D18-deepen-005）；**纠正：** 为 D18-deepen-005 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D18-deepen-005）：** 撰写「深化：ADC 采样校准项目排错与最小复现清单指南——模板改写与迁…」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 ADC oneshot 文档（D18-deepen-005）；**纠正：** 回到 D18-deepen-005 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D18-deepen-005）：** 推进「深化：ADC 采样校准项目排错与最小复现清单指南——模板改写与迁…」时放任范围扩张、密钥进入上下文或无关文件被改写（D18-deepen-005）；**纠正：** 对 D18-deepen-005 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D18-deepen-005）：** 交付「深化：ADC 采样校准项目排错与最小复现清单指南——模板改写与迁…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D18-deepen-005）；**纠正：** 为 D18-deepen-005 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 自查清单（D18-deepen-005）

- [ ] 已写明「深化：ADC 采样校准项目排错与最小复现清单指南——模板改写与迁移指南」的范围、禁止项与完成定义（D18-deepen-005）
- [ ] 已核对 ESP-IDF ESP32-S3 ADC oneshot 文档的版本/章节并记录核验日期 2026-12-16（D18-deepen-005）（补充：见「深化：ADC 采样校准项目排错与最小复现清单指南——模板改写与迁移指南」）
- [ ] 已确认关键参数模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应… 与 ESP32-S3 ADC1 / STM32G4… 实际版本一致（D18-deepen-005）（补充：见「深化：ADC 采样校准项目排错与最小复现清单指南——模板改写与迁移指南」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D18-deepen-005）（补充：见「深化：ADC 采样校准项目排错与最小复现清单指南——模板改写与迁移指南」）
- [ ] 已为 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… 准备失败注入或反例检查（D18-deepen-005）（补充：见「深化：ADC 采样校准项目排错与最小复现清单指南——模板改写与迁移指南」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D18-deepen-005）（补充：见「深化：ADC 采样校准项目排错与最小复现清单指南——模板改写与迁移指南」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D18-deepen-005）（补充：见「深化：ADC 采样校准项目排错与最小复现清单指南——模板改写与迁移指南」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D18-deepen-005）（补充：见「深化：ADC 采样校准项目排错与最小复现清单指南——模板改写与迁移指南」）

## 相关条目（D18-deepen-005）

- 基础页：[r04-005-debug-repro-tpl.md](r04-005-debug-repro-tpl.md)
- 同模块关联：[r04-deepen-002-spec-adr-tpl-cross-tool.md](r04-deepen-002-spec-adr-tpl-cross-tool.md)（补充：见「深化：ADC 采样校准项目排错与最小复现清单指南——模板改写与迁移指南」）
- 跨模块阅读 D01：[r04-001-tool-01-capability.md](../d01-overview-tools/r04-001-tool-01-capability.md)（补充：见「深化：ADC 采样校准项目排错与最小复现清单指南——模板改写与迁移指南」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：ADC 采样校准项目排错与最小复现清单指南——模板改写与迁移指南」）

## 来源与核验日期（D18-deepen-005）

以下来源用于「深化：ADC 采样校准项目排错与最小复现清单指南——模板改写…」口径核对（记录 D18-deepen-005），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 ADC oneshot 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-deepen-005）（补充：见「深化：ADC 采样校准项目排错与最小复现清单指南——模板改写与迁移指南」）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-deepen-005）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-deepen-005）（补充：见「深化：ADC 采样校准项目排错与最小复现清单指南——模板改写与迁移指南」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-deepen-005）（补充：见「深化：ADC 采样校准项目排错与最小复现清单指南——模板改写与迁移指南」）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-deepen-005）（补充：见「深化：ADC 采样校准项目排错与最小复现清单指南——模板改写与迁移指南」）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-deepen-005）（补充：见「深化：ADC 采样校准项目排错与最小复现清单指南——模板改写与迁移指南」）

---

**上一篇**：[专题：测试与验收证据清单（电源保护）——实测数据与验证记录](./r04-deepen-004-test-evidence-tpl-measured-note.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[上线与回滚检查清单：电池充电实战——检查清单与验收门禁](./r04-deepen-006-release-rollback-tpl-checklist.md)
