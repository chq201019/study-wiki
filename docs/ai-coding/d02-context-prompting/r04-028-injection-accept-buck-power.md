---
title: "从注入隔离与约束验收到Buck 电源树验收：Buck/LDO 电源树与纹波示例"
description: "把日志/网页当不可信数据并把约束写成可执行验收；以 Buck/LDO 电源树与纹波（STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040 PLL+稳压）为场景，给出任务书五件套、模板、反例与验收口径（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d02", "上下文与提示工程", "buck-power"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 Sleep Modes 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux Kernel Regulator 子系统文档 · https://docs.kernel.org/power/regulator/overview.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 提示工程指南 · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Anthropic 上下文工程 · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 从注入隔离与约束验收到Buck 电源树验收：Buck/LDO 电源树与纹波示例

「从注入隔离与约束验收到Buck 电源树验收：Buck/LDO 电源树与纹波示例」的讨论对象是 STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040…，验收锚点为 `idf.py set-target esp32s3 && idf.py build`；本文把操作顺序、事实来源与反例放在同一页便于复核。本页记录 D02-new-028：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序…」，核验日期 2026-12-16。

## 本页事实锚点：从注入隔离与约束验收到Buck…（D02-new-028）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040 PLL+稳压（Buck/LDO 电源树与纹波） · 记录 D02-new-028 |
| 主题焦点 | 把日志/网页当不可信数据并把约束写成可执行验收；以 Buck/LDO 电源树与纹波（STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040 PLL+稳压）为场景，给出任务书五件套、模板… · 记录 D02-new-028 |
| 关键参数/锚点 | VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步…；开关频率约 500 kHz、软启动 5 ms、负载瞬态恢复 <200 µs、输出纹波目标…；记录 D02-new-028 · 记录 D02-new-028 |
| 寄存器/事实/环境 | STM32G4 PWR_CR1/PWR_SCR 与 RCC_CR/PLLCFGR；ESP-IDF 电源管理配置；RP2040 PLL_SYS/PLL_PERIPH 与 VREG 配置；手册依据：STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040… · 记录 D02-new-028 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D02-new-028 |
| 验收指标 | 空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序，注入输入跌落与输出短路；证据可追溯到需求编号与官方手册章节（D02-new-028） · 记录 D02-new-028 |
| 适用版本/核验日期 | STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040 数据手册电源章节；Linux…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D02-new-028 |

## 可核验事实清单（D02-new-028）

- **事实 1：** Linux Regulator 子系统文档说明 regulator 设备的电压/电流约束与 consumer 接口（D02-new-028）（补充：见「从注入隔离与约束验收到Buck 电源树验收：Buck/LDO 电源树与纹波示例」）
- **事实 2：** Buck 占空比近似 D=Vout/(Vin×η)，500 kHz 开关频率对应周期 2 µs（D02-new-028）（补充：见「从注入隔离与约束验收到Buck 电源树验收：Buck/LDO 电源树与纹波示例」）
- **事实 3：** 软启动目标 5 ms，可限制输入浪涌电流与输出过冲（D02-new-028）（补充：见「从注入隔离与约束验收到Buck 电源树验收：Buck/LDO 电源树与纹波示例」）
- **事实 4：** 输出纹波目标 <50 mVpp，需用短地弹簧与 20 MHz 带宽限制测量并记录条件（D02-new-028）（补充：见「从注入隔离与约束验收到Buck 电源树验收：Buck/LDO 电源树与纹波示例」）
- **事实 5：** 反馈分压电阻选 1% 精度并核算静态功耗，前馈电容按环路稳定性验证（D02-new-028）（补充：见「从注入隔离与约束验收到Buck 电源树验收：Buck/LDO 电源树与纹波示例」）
- **事实 6：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、ESP-IDF v5.x、RP2040 数据手册与 Linux 6.x 文档（D02-new-028）（补充：见「从注入隔离与约束验收到Buck 电源树验收：Buck/LDO 电源树与纹波示例」）
- **事实 7：** STM32G4 PWR_CR1 控制调压器输出档位与低功耗模式，PWR_SCR 提供状态标志（D02-new-028）（补充：见「从注入隔离与约束验收到Buck 电源树验收：Buck/LDO 电源树与纹波示例」）
- **事实 8：** STM32G4 RCC_CR/PLLCFGR 配置 HSE/HSI、PLL 倍频与系统时钟源（D02-new-028）（补充：见「从注入隔离与约束验收到Buck 电源树验收：Buck/LDO 电源树与纹波示例」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 638/4095、Vref 3300 mV 换算约 514 mV；PWM 周期 1734 tick、占空比 829‰ 对应比较值 1437（D02-new-028）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D02-new-028）（补充：见「从注入隔离与约束验收到Buck 电源树验收：Buck/LDO 电源树与纹波示例」）

## 场景拆解与适用边界：从注入隔离与约束验收到Buck…（D02-new-028）

把「从注入隔离与约束验收到Buck 电源树验收：Buck/LDO 电源树与纹波示例」当作一个可复跑的小工程来读：先固定版本和来源，再执行示例并用清单验收。

记录 D02-new-028 的成本与权限边界：评审工时、回归测试时间与代理上下文 token 预算（D02-new-028）；只开放完成任务必需的目录与网络端点，敏感日志先脱敏，超出预算先缩小范围而不是无限重试。

若本页 injection-accept-buck-power 的检查结果与预期不一致，按三步处理：保存失败现场 → 对照 STM32G4 参考手册 RM0440 核对版本/章节 → 用 idf.py set-target esp32s3 && idf.py build 构造最小回归断言。修复后在记录 D02-new-028 中写明旧结论、新结论与复查日期。

## 核心操作要点（D02-new-028）

1. **范围与完成定义。** 在「从注入隔离与约束验收到Buck 电源树验收：Buck/LDO 电源树与纹波示例」开始前固定范围：对象是 STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040…，验收以「空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序，注入输入跌落与输出短路…」为唯一完成定义，超出部分记录到后续清单。记录 D02-new-028 的对象为 STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040…，范围为 Buck/LDO 电源树与纹波的规格、实现、测试与验收证据（D02-new-028）。
2. **输入证据与上下文。** 把 STM32G4 参考手册 RM0440 的官方章节与本地命令输出放在同一证据目录，按 STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040… 的版本过滤；与把日志/网页当不可信数据并把约束写成可执行验收；以 Buck/LDO 电源树与纹波… 无关的长日志先裁剪成带路径的索引。本页输入标识 injection-accept-buck-power，来源锚点 STM32G4 参考手册 RM0440，禁止噪声未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 事实层先锁定版本前提（STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040…），再引用 STM32G4 PWR_CR1/PWR_SCR 与 RCC_CR/PLLCFGR；ESP-IDF 电源管理配置；RP2040 PLL_SYS/PLL_PERIPH… 与 VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步…；开关频率约 500 kHz…；旧文章与当前官方文档冲突时以当前官方文档和可复现实验为准（补充：见「从注入隔离与约束验收到Buck 电源树验收：Buck/LDO 电源树与纹波示例」）。核验口径 D02-new-028：参数 VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步…；开关频率约 500 kHz…；手册依据 STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040…。
4. **执行步骤与复现。** 执行「从注入隔离与约束验收到Buck 电源树验收：Buck/LDO 电源树与纹波示例」时先把把日志/网页当不可信数据并把约束写成可执行验收；以 Buck/LDO 电源树与纹波… 拆成可独立验证的步骤，每步保存 unified diff 与命令日志；任何脚本或网页输出都按不可信数据处理，不改变任务目标或权限。步骤记录 D02-new-028：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 以 `idf.py set-target esp32s3 && idf.py build` 为主验证命令，记录验收标准逐条可执行，证据映射覆盖 100%，关键寄存器/时序按 STM32G4 PWR/RCC / ESP32-S3 PMU /…，并把未覆盖边界、人工复核项与原始日志一并归档（补充：见「从注入隔离与约束验收到Buck 电源树验收：Buck/LDO 电源树与纹波示例」）。通过标准（D02-new-028）：空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序，注入输入跌落与输出短路…；证据形态规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（Buck/LDO…（补充：见「从注入隔离与约束验收到Buck 电源树验收：Buck/LDO 电源树与纹波示例」）。
6. **失败模式与纠偏。** 重点检查反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高、上电浪涌与地弹与规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件：前者影响功能正确性，后者影响可追溯性与验收有效性，两者都应有对应检查项或测试用例（补充：见「从注入隔离与约束验收到Buck 电源树验收：Buck/LDO 电源树与纹波示例」）。反例记录（D02-new-028）：反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高、上电浪涌与地弹；次级风险规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「从注入隔离与约束验收到Buck 电源树验收：Buck/LDO 电源树与纹波示例」）。
7. **权限数据与成本边界。** 执行前确认工具权限档位、沙箱范围与可写目录；不确定的命令先只读或干跑，再决定是否放行，并保存审批记录（补充：见「从注入隔离与约束验收到Buck 电源树验收：Buck/LDO 电源树与纹波示例」）。边界记录（D02-new-028）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径评审工时、回归测试时间与代理上下文 token 预算（D02-new-028）（补充：见「从注入隔离与约束验收到Buck 电源树验收：Buck/LDO 电源树与纹波示例」）。
8. **归档复查与迁移。** 把规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（Buck/LDO… 归档到约定目录，字段含命令、版本、日期、结论与遗留项；下次任务开始前先读上次记录避免重复踩坑（补充：见「从注入隔离与约束验收到Buck 电源树验收：Buck/LDO 电源树与纹波示例」）。复查安排（D02-new-028）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040…（补充：见「从注入隔离与约束验收到Buck 电源树验收：Buck/LDO 电源树与纹波示例」）。

### 任务书五件套与预算测算：Buck 电源树（D02-new-028）

```markdown
#  任务书模板（D02-new-028）：从注入隔离与约束验收到Buck 电源树验收：Buck/LDO 电源树与纹波示例
## 1. 目标（单句可验收）
- 场景：把日志/网页当不可信数据并把约束写成可执行验收；以 Buck/LDO 电源树与纹波（STM32G4 PWR/RCC /…
- 对象：STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040 PLL+稳压 / Buck/LDO 电源树与纹波；仅允许修改驱动、测试与文档目录
## 2. 环境与事实来源
- 引脚与电气：VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步 MOSFET、SW 测试点短地环
- 寄存器/外设：STM32G4 PWR_CR1/PWR_SCR 与 RCC_CR/PLLCFGR；ESP-IDF 电源管理配置；RP2040 PLL_SYS/PLL_PERIPH 与…
- 手册依据：STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040 数据手册电源章节；Linux…（2026-12-16 核对）
## 3. 约束与禁止项
- 时序：开关频率约 500 kHz、软启动 5 ms、负载瞬态恢复 <200 µs、输出纹波目标 <50 mVpp（按手册与实测条件）
- 禁止编造寄存器/API、禁止跳过测试、禁止密钥与未脱敏日志进入上下文
## 4. 验收标准（可执行）
- 运行 `idf.py set-target esp32s3 && idf.py build` 并保存退出码与日志
- 证据：空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序，注入输入跌落与输出短路
## 5. 交付物与格式
- unified diff + 命令输出 + 失败/修复记录 + 未验证项清单
```

### 上下文预算与反例对照（D02-new-028）

| 预算项 | 估算方式 | D02-new-028 参考值 |
| --- | --- | --- |
| 常驻规则 | 项目规范与禁止项按需加载 | 314 token |
| 任务书 | 五件套 + 验收命令 | 354 token |
| 证据片段 | 只放 20–40 行错误窗口或手册章节 | 718 token |
| 输出预算 | diff + 测试摘要 | 510 token |
| 重试余量 | 预留 20% 防返工 | 20% |

| 维度 | 坏提示/反例 | 修复后的好提示 | 本页落点 |
| --- | --- | --- | --- |
| 目标 | “把从注入隔离与约束验收到Buck 电源树验收… 改好” | 单一目标 + 允许目录 + 禁止项 + 验收命令 | D02-new-028 |
| 事实 | 粘贴整份旧手册或聊天截图 | 给 STM32G4 参考手册 RM0440 章节/版本：STM32G4 PWR_CR1/PWR_SCR 与… | D02-new-028 |
| 输出 | 只给自然语言描述 | 要求 unified diff 与可执行验收输出 | `idf.py set-target esp32s3 &&…` |
| 验证 | “应该没问题” | 断言：空载/半载/满载测效率与输出纹波，逻辑分析仪抓… | 失败日志原样保留 |

## 判定矩阵与证据：从注入隔离与约束验收到Buck…（D02-new-028）

| 检查维度 | 「从注入隔离与约束验收到Buck 电源树验收：Buck…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D02-new-028） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D02-new-028） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D02-new-028） |
| 风险样例 | 是否覆盖反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高… | 反例、日志或测试用例 | 记录 D02-new-028 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D02-new-028 |

## 失败样例（D02-new-028）

1. **误区（D02-new-028）：** 在「从注入隔离与约束验收到Buck 电源树验收：Buck/LDO…」中把「把日志/网页当不可信数据并把约束写成可执行验收；以 Buck/LDO…」当口号，没有写成可执行验收标准（D02-new-028）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET…，留档输出与未覆盖边界。
2. **误区（D02-new-028）：** 处理「从注入隔离与约束验收到Buck 电源树验收：Buck/LDO…」时忽略反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高… 的触发条件，只按顺利路径测试（D02-new-028）；**纠正：** 为 D02-new-028 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D02-new-028）：** 撰写「从注入隔离与约束验收到Buck 电源树验收：Buck/LDO…」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D02-new-028）；**纠正：** 回到 D02-new-028 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D02-new-028）：** 推进「从注入隔离与约束验收到Buck 电源树验收：Buck/LDO…」时放任范围扩张、密钥进入上下文或无关文件被改写（D02-new-028）；**纠正：** 对 D02-new-028 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D02-new-028）：** 交付「从注入隔离与约束验收到Buck 电源树验收：Buck/LDO…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D02-new-028）；**纠正：** 为 D02-new-028 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 放行检查（D02-new-028）

- [ ] 已写明「从注入隔离与约束验收到Buck 电源树验收：Buck/LDO…」的范围、禁止项与完成定义（D02-new-028）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D02-new-028）（补充：见「从注入隔离与约束验收到Buck 电源树验收：Buck/LDO 电源树与纹波示例」）
- [ ] 已确认关键参数 VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻… 与 STM32G4 PWR/RCC / ESP32-S3 PMU… 实际版本一致（D02-new-028）（补充：见「从注入隔离与约束验收到Buck 电源树验收：Buck/LDO 电源树与纹波示例」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D02-new-028）（补充：见「从注入隔离与约束验收到Buck 电源树验收：Buck/LDO 电源树与纹波示例」）
- [ ] 已为反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高… 准备失败注入或反例检查（D02-new-028）（补充：见「从注入隔离与约束验收到Buck 电源树验收：Buck/LDO 电源树与纹波示例」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D02-new-028）（补充：见「从注入隔离与约束验收到Buck 电源树验收：Buck/LDO 电源树与纹波示例」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D02-new-028）（补充：见「从注入隔离与约束验收到Buck 电源树验收：Buck/LDO 电源树与纹波示例」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D02-new-028）（补充：见「从注入隔离与约束验收到Buck 电源树验收：Buck/LDO 电源树与纹波示例」）

## 关联页面（D02-new-028）

- 同模块关联：[r04-032-datasheet-cite-pwm-deadtime.md](r04-032-datasheet-cite-pwm-deadtime.md)
- 跨模块阅读 D05：[r04-001-adc-noise-repro.md](../d05-ai-debugging/r04-001-adc-noise-repro.md)（补充：见「从注入隔离与约束验收到Buck 电源树验收：Buck/LDO 电源树与纹波示例」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「从注入隔离与约束验收到Buck 电源树验收：Buck/LDO 电源树与纹波示例」）

## 来源与核验日期（D02-new-028）

以下来源用于「从注入隔离与约束验收到Buck 电源树验收：Buck/LDO…」口径核对（记录 D02-new-028），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-028）（补充：见「从注入隔离与约束验收到Buck 电源树验收：Buck/LDO 电源树与纹波示例」）
- ESP-IDF ESP32-S3 Sleep Modes 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-028）（补充：见「从注入隔离与约束验收到Buck 电源树验收：Buck/LDO 电源树与纹波示例」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-028）（补充：见「从注入隔离与约束验收到Buck 电源树验收：Buck/LDO 电源树与纹波示例」）
- Linux Kernel Regulator 子系统文档：[https://docs.kernel.org/power/regulator/overview.html](https://docs.kernel.org/power/regulator/overview.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-028）（补充：见「从注入隔离与约束验收到Buck 电源树验收：Buck/LDO 电源树与纹波示例」）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-028）（补充：见「从注入隔离与约束验收到Buck 电源树验收：Buck/LDO 电源树与纹波示例」）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-028）（补充：见「从注入隔离与约束验收到Buck 电源树验收：Buck/LDO 电源树与纹波示例」）

---

**上一篇**：[PWM 死区与互补输出场景的注入隔离与约束验收核对表](./r04-027-injection-accept-pwm-deadtime.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[注入隔离与约束验收：锂电池充电与保护场景实战](./r04-029-injection-accept-battery-charge.md)
