---
title: "深化：R04 专题：规则文件与 hooks 模板（Buck 电源树）——版本升级与兼容性"
description: "版本升级与兼容性：围绕「R04 专题：规则文件与 hooks 模板（Buck 电源树）」补充 Buck/LDO 电源树与纹波 场景的失败证据、对比维度、团队清单与可复现记录（第2层 R04，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d18", "round/r04", "清单与模板库", "深化", "buck-power"]
category: AI 辅助开发
round: R04
updated: 2026-12-16
verified_at: 2026-12-16
deepened_in: 第2层R04
base_page: "d18-checklists-templates/r04-009-rules-hooks-tpl.md"
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 Sleep Modes 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux Kernel Regulator 子系统文档 · https://docs.kernel.org/power/regulator/overview.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 提示工程指南 · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Anthropic 上下文工程 · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 深化：R04 专题：规则文件与 hooks 模板（Buck 电源树）——版本升级与兼容性

「深化：R04 专题：规则文件与 hooks 模板（Buck 电源树）——版本升级与兼容性」面向需要交付结果的读者：读完应能说清对象 STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040…、关键参数 VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步…；开关频率约… 与如何证明结果正确。 本页记录 D18-deepen-009：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序…」，核验日期 2026-12-16。

## 场景事实卡：深化：R04 专题：规则文件与…（D18-deepen-009）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040 PLL+稳压（Buck/LDO 电源树与纹波） · 记录 D18-deepen-009 |
| 主题焦点 | 版本升级与兼容性：围绕「R04 专题：规则文件与 hooks 模板（Buck 电源树）」补充 Buck/LDO 电源树与纹波 场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D18-deepen-009 |
| 关键参数/锚点 | VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步…；开关频率约 500 kHz、软启动 5 ms、负载瞬态恢复 <200 µs、输出纹波目标…；记录 D18-deepen-009 · 记录 D18-deepen-009 |
| 寄存器/事实/环境 | STM32G4 PWR_CR1/PWR_SCR 与 RCC_CR/PLLCFGR；ESP-IDF 电源管理配置；RP2040 PLL_SYS/PLL_PERIPH 与 VREG 配置；手册依据：STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040… · 记录 D18-deepen-009 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D18-deepen-009 |
| 验收指标 | 空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序，注入输入跌落与输出短路；证据可追溯到需求编号与官方手册章节（D18-deepen-009） · 记录 D18-deepen-009 |
| 适用版本/核验日期 | STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040 数据手册电源章节；Linux…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D18-deepen-009 |

## 10 条具体事实（D18-deepen-009）

- **事实 1：** Buck 占空比近似 D=Vout/(Vin×η)，500 kHz 开关频率对应周期 2 µs（D18-deepen-009）（补充：见「深化：R04 专题：规则文件与 hooks 模板（Buck 电源树）——版本升级与兼容性」）
- **事实 2：** 软启动目标 5 ms，可限制输入浪涌电流与输出过冲（D18-deepen-009）（补充：见「深化：R04 专题：规则文件与 hooks 模板（Buck 电源树）——版本升级与兼容性」）
- **事实 3：** 输出纹波目标 <50 mVpp，需用短地弹簧与 20 MHz 带宽限制测量并记录条件（D18-deepen-009）（补充：见「深化：R04 专题：规则文件与 hooks 模板（Buck 电源树）——版本升级与兼容性」）
- **事实 4：** 反馈分压电阻选 1% 精度并核算静态功耗，前馈电容按环路稳定性验证（D18-deepen-009）（补充：见「深化：R04 专题：规则文件与 hooks 模板（Buck 电源树）——版本升级与兼容性」）
- **事实 5：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、ESP-IDF v5.x、RP2040 数据手册与 Linux 6.x 文档（D18-deepen-009）（补充：见「深化：R04 专题：规则文件与 hooks 模板（Buck 电源树）——版本升级与兼容性」）
- **事实 6：** STM32G4 PWR_CR1 控制调压器输出档位与低功耗模式，PWR_SCR 提供状态标志（D18-deepen-009）（补充：见「深化：R04 专题：规则文件与 hooks 模板（Buck 电源树）——版本升级与兼容性」）
- **事实 7：** STM32G4 RCC_CR/PLLCFGR 配置 HSE/HSI、PLL 倍频与系统时钟源（D18-deepen-009）（补充：见「深化：R04 专题：规则文件与 hooks 模板（Buck 电源树）——版本升级与兼容性」）
- **事实 8：** ESP-IDF Sleep Modes 文档列出 Active/Modem-sleep/Light-sleep/Deep-sleep 模式与唤醒源（D18-deepen-009）（补充：见「深化：R04 专题：规则文件与 hooks 模板（Buck 电源树）——版本升级与兼容性」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 883/4095、Vref 3300 mV 换算约 711 mV；PWM 周期 2075 tick、占空比 364‰ 对应比较值 755（D18-deepen-009）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D18-deepen-009）（补充：见「深化：R04 专题：规则文件与 hooks 模板（Buck 电源树）——版本升级与兼容性」）

## 场景拆解与适用边界：深化：R04 专题：规则文件与…（D18-deepen-009）

用「深化：R04 专题：规则文件与 hooks 模板（Buck 电源树）——版本升级与兼容性」完成一次闭环交付，需要同时照顾参数正确、证据可追溯与权限可控；下面按这三点组织内容。

若要把本页 rules-hooks-tpl-version 迁移到新芯片、新 SDK 或新工具版本，先重跑 idf.py set-target esp32s3 && idf.py build 与关键边界样例，确认 反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高、上电浪涌与地弹 与 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件 的检查仍然有效，再更新来源日期与适用版本（D18-deepen-009）。

场景补充（rules-hooks-tpl-version）：对象为 STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040…，当前核验版本与日期是 STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040…。执行时只开放必要目录与工具，敏感数据先脱敏，预算按 评审工时、回归测试时间与代理上下文 token 预算（D18-deepen-009） 记录（D18-deepen-009）（补充：见「深化：R04 专题：规则文件与 hooks 模板（Buck 电源树）——版本升级与兼容性」）。

## 落地步骤要点（D18-deepen-009）

1. **范围与完成定义。** 在「深化：R04 专题：规则文件与 hooks 模板（Buck 电源树）——版本升级与兼容性」开始前固定范围：对象是 STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040…，验收以「空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序，注入输入跌落与输出短路…」为唯一完成定义，超出部分记录到后续清单。 记录 D18-deepen-009 的对象为 STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040…，范围为 Buck/LDO 电源树与纹波 的规格、实现、测试与验收证据（D18-deepen-009）。
2. **输入证据与上下文。** 为「深化：R04 专题：规则文件与 hooks 模板（Buck 电源树）——版本升级与兼容性」准备证据索引时，先列 STM32G4 参考手册 RM0440 的版本/章节/日期与本地仓库路径，再把 VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步…；开关频率约 500 kHz… 作为必带事实，避免整本手册倾倒进上下文。 本页输入标识 rules-hooks-tpl-version，来源锚点 STM32G4 参考手册 RM0440，禁止噪声 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 核对参数时同时记录数值、单位与测试条件：VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步…；开关频率约 500 kHz…；寄存器/配置项按 STM32G4 PWR_CR1/PWR_SCR 与 RCC_CR/PLLCFGR；ESP-IDF 电源管理配置；RP2040 PLL_SYS/PLL_PERIPH… 逐位确认复位值、只读属性与写 1 清除语义（补充：见「深化：R04 专题：规则文件与 hooks 模板（Buck 电源树）——版本升级与兼容性」）。 核验口径 D18-deepen-009：参数 VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步…；开关频率约 500 kHz…；手册依据 STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040…。
4. **执行步骤与复现。** 执行按小步推进：先运行 `git diff --stat && git diff --check && idf.py…` 记录基线，再实施与 版本升级与兼容性：围绕「R04 专题：规则文件与 hooks 模板（Buck 电源树）」补充… 相关的最小改动，每步运行 `idf.py set-target esp32s3 && idf.py build` 并保存退出码、输出摘要与耗时。 步骤记录 D18-deepen-009：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 以 `idf.py set-target esp32s3 && idf.py build` 为主验证命令，记录 验收标准逐条可执行，证据映射覆盖 100%，关键寄存器/时序按 STM32G4 PWR/RCC / ESP32-S3 PMU /…，并把未覆盖边界、人工复核项与原始日志一并归档（补充：见「深化：R04 专题：规则文件与 hooks 模板（Buck 电源树）——版本升级与兼容性」）。 通过标准（D18-deepen-009）：空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序，注入输入跌落与输出短路…；证据形态 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（Buck/LDO…（补充：见「深化：R04 专题：规则文件与 hooks 模板（Buck 电源树）——版本升级与兼容性」）。
6. **失败模式与纠偏。** 反例排查从 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件 开始：若只保留成功日志、删测试或关闭警告换取“变绿”，立即恢复现场并回到 STM32G4 参考手册 RM0440 核对版本（补充：见「深化：R04 专题：规则文件与 hooks 模板（Buck 电源树）——版本升级与兼容性」）。 反例记录（D18-deepen-009）：反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高、上电浪涌与地弹；次级风险 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「深化：R04 专题：规则文件与 hooks 模板（Buck 电源树）——版本升级与兼容性」）。
7. **权限数据与成本边界。** 权限按最小授权处理：只开放完成「深化：R04 专题：规则文件与 hooks 模板（Buck 电源树）——版本升级与兼容性」所需的目录、工具与网络端点，写操作与命令执行保留审批，敏感路径与密钥不进入上下文。 边界记录（D18-deepen-009）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径 评审工时、回归测试时间与代理上下文 token 预算（D18-deepen-009）（补充：见「深化：R04 专题：规则文件与 hooks 模板（Buck 电源树）——版本升级与兼容性」）。
8. **归档复查与迁移。** 交付后写清「深化：R04 专题：规则文件与 hooks 模板（Buck 电源树）——版本升级与兼容性」的适用边界、版本升级与兼容性：围绕「R04 专题：规则文件与 hooks 模板（Buck 电源树）」补充… 的遗留项与下次复查日期，把有效做法回写团队模板与检查清单。 复查安排（D18-deepen-009）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040…（补充：见「深化：R04 专题：规则文件与 hooks 模板（Buck 电源树）——版本升级与兼容性」）。

### 模板与检查清单（D18-deepen-009）

```markdown
# R04 清单模板（D18-deepen-009）
- [ ] 范围与禁止项已写清：版本升级与兼容性：围绕「R04 专题：规则文件与 hooks 模板（Buck 电源树）」补充 Buck/LDO…
- [ ] 对象版本已记录：STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040 PLL+稳压…
- [ ] 引脚/寄存器/时序已对照来源：VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步…；开关频率约 500 kHz、软启动 5 ms…
- [ ] 主验证命令可运行：`idf.py set-target esp32s3 && idf.py build`
- [ ] 失败注入覆盖：反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高、上电浪涌与地弹
- [ ] 证据归档：命令输出 + diff + 日志/波形 + 来源日期
- [ ] 权限最小化与数据脱敏已确认
- [ ] 验收结论：通过 / 需复核 / 驳回（附负责人与日期）
```

| 模板字段 | 必填/可选 | 填写口径 | 证据位置（D18-deepen-009） |
| --- | --- | --- | --- |
| 目标与边界 | 必填 | 单一目标+禁止项 | 任务卡（D18-deepen-009） |
| 环境与版本 | 必填 | OS/工具/芯片/手册版本 | 页内事实表 |
| 验收命令 | 必填 | 可复跑且附退出码 | 命令日志 |
| 风险与回滚 | 必填 | 失败注入+回滚提交 | 记录 D18-deepen-009 |

## 验收判定表：深化：R04 专题：规则文件与…（D18-deepen-009）

| 检查维度 | 「深化：R04 专题：规则文件与 hooks 模板…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D18-deepen-009） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D18-deepen-009） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D18-deepen-009） |
| 风险样例 | 是否覆盖 反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高… | 反例、日志或测试用例 | 记录 D18-deepen-009 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D18-deepen-009 |

## 反例与修正（D18-deepen-009）

1. **误区（D18-deepen-009）：** 在「深化：R04 专题：规则文件与 hooks 模板（Buck…」中把「版本升级与兼容性：围绕「R04 专题：规则文件与 hooks 模板（Buck…」当口号，没有写成可执行验收标准（D18-deepen-009）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET…，留档输出与未覆盖边界。
2. **误区（D18-deepen-009）：** 处理「深化：R04 专题：规则文件与 hooks 模板（Buck…」时忽略 反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高… 的触发条件，只按顺利路径测试（D18-deepen-009）；**纠正：** 为 D18-deepen-009 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D18-deepen-009）：** 撰写「深化：R04 专题：规则文件与 hooks 模板（Buck…」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D18-deepen-009）；**纠正：** 回到 D18-deepen-009 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D18-deepen-009）：** 推进「深化：R04 专题：规则文件与 hooks 模板（Buck…」时放任范围扩张、密钥进入上下文或无关文件被改写（D18-deepen-009）；**纠正：** 对 D18-deepen-009 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D18-deepen-009）：** 交付「深化：R04 专题：规则文件与 hooks 模板（Buck…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D18-deepen-009）；**纠正：** 为 D18-deepen-009 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 签字清单（D18-deepen-009）

- [ ] 已写明「深化：R04 专题：规则文件与 hooks 模板（Buck 电源树…」的范围、禁止项与完成定义（D18-deepen-009）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D18-deepen-009）（补充：见「深化：R04 专题：规则文件与 hooks 模板（Buck 电源树）——版本升级与兼容性」）
- [ ] 已确认关键参数 VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻… 与 STM32G4 PWR/RCC / ESP32-S3 PMU… 实际版本一致（D18-deepen-009）（补充：见「深化：R04 专题：规则文件与 hooks 模板（Buck 电源树）——版本升级与兼容性」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D18-deepen-009）（补充：见「深化：R04 专题：规则文件与 hooks 模板（Buck 电源树）——版本升级与兼容性」）
- [ ] 已为 反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高… 准备失败注入或反例检查（D18-deepen-009）（补充：见「深化：R04 专题：规则文件与 hooks 模板（Buck 电源树）——版本升级与兼容性」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D18-deepen-009）（补充：见「深化：R04 专题：规则文件与 hooks 模板（Buck 电源树）——版本升级与兼容性」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D18-deepen-009）（补充：见「深化：R04 专题：规则文件与 hooks 模板（Buck 电源树）——版本升级与兼容性」）
- [ ] 已将本页与相关 R04 页面互链并在团队模板/记录中归档（D18-deepen-009）（补充：见「深化：R04 专题：规则文件与 hooks 模板（Buck 电源树）——版本升级与兼容性」）

## 延伸页面（D18-deepen-009）

- R04 基础页：[r04-009-rules-hooks-tpl.md](r04-009-rules-hooks-tpl.md)
- 同模块关联：[r04-deepen-002-spec-adr-tpl-cross-tool.md](r04-deepen-002-spec-adr-tpl-cross-tool.md)（补充：见「深化：R04 专题：规则文件与 hooks 模板（Buck 电源树）——版本升级与兼容性」）
- 跨模块阅读 D01：[r04-001-tool-01-capability.md](../d01-overview-tools/r04-001-tool-01-capability.md)（补充：见「深化：R04 专题：规则文件与 hooks 模板（Buck 电源树）——版本升级与兼容性」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：R04 专题：规则文件与 hooks 模板（Buck 电源树）——版本升级与兼容性」）

## 来源与核验日期（D18-deepen-009）

以下来源用于「深化：R04 专题：规则文件与 hooks 模板（Buck…」口径核对（记录 D18-deepen-009），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-deepen-009）（补充：见「深化：R04 专题：规则文件与 hooks 模板（Buck 电源树）——版本升级与兼容性」）
- ESP-IDF ESP32-S3 Sleep Modes 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-deepen-009）（补充：见「深化：R04 专题：规则文件与 hooks 模板（Buck 电源树）——版本升级与兼容性」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-deepen-009）（补充：见「深化：R04 专题：规则文件与 hooks 模板（Buck 电源树）——版本升级与兼容性」）
- Linux Kernel Regulator 子系统文档：[https://docs.kernel.org/power/regulator/overview.html](https://docs.kernel.org/power/regulator/overview.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-deepen-009）（补充：见「深化：R04 专题：规则文件与 hooks 模板（Buck 电源树）——版本升级与兼容性」）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-deepen-009）（补充：见「深化：R04 专题：规则文件与 hooks 模板（Buck 电源树）——版本升级与兼容性」）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-deepen-009）（补充：见「深化：R04 专题：规则文件与 hooks 模板（Buck 电源树）——版本升级与兼容性」）
