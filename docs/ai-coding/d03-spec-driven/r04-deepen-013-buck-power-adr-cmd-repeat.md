---
title: "深化：Buck/LDO 电源树与纹波 ADR 架构决策记录撰写指南——验收命令可复现性"
description: "验收命令可复现性：围绕「Buck/LDO 电源树与纹波 ADR 架构决策记录撰写指南」补规格变更、证据链、追踪矩阵与反例（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d03", "规格驱动开发", "buck-power"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d03-spec-driven/r04-013-buck-power-adr.md"
manual_ref: "STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040 数据手册电源章节；Linux Regulator 文档"
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 Sleep Modes 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux Kernel Regulator 子系统文档 · https://docs.kernel.org/power/regulator/overview.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ADR 官方索引 · https://adr.github.io/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Gherkin 参考 · https://cucumber.io/docs/gherkin/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Buck/LDO 电源树与纹波 ADR 架构决策记录撰写指南——验收命令可复现性

「深化：Buck/LDO 电源树与纹波 ADR 架构决策记录撰写指南——验收命令可复现性」不假设读者已记住手册细节，因此把对象 STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040… 的关键寄存器/命令、来源版本与失败样例都写在本页。本页记录 D03-deepen-013：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序…」，核验日期 2026-12-16。

## 工程锚点表：深化：Buck/LDO 电源树与纹波…（D03-deepen-013）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040 PLL+稳压（Buck/LDO 电源树与纹波） · 记录 D03-deepen-013 |
| 主题焦点 | 验收命令可复现性：围绕「Buck/LDO 电源树与纹波 ADR 架构决策记录撰写指南」补规格变更、证据链、追踪矩阵与反例 · 记录 D03-deepen-013 |
| 关键参数/锚点 | VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步…；开关频率约 500 kHz、软启动 5 ms、负载瞬态恢复 <200 µs、输出纹波目标…；记录 D03-deepen-013 · 记录 D03-deepen-013 |
| 寄存器/事实/环境 | STM32G4 PWR_CR1/PWR_SCR 与 RCC_CR/PLLCFGR；ESP-IDF 电源管理配置；RP2040 PLL_SYS/PLL_PERIPH 与 VREG 配置；手册依据：STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040… · 记录 D03-deepen-013 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D03-deepen-013 |
| 验收指标 | 空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序，注入输入跌落与输出短路；证据可追溯到需求编号与官方手册章节（D03-deepen-013） · 记录 D03-deepen-013 |
| 适用版本/核验日期 | STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040 数据手册电源章节；Linux…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D03-deepen-013 |

## 核验事实列表（D03-deepen-013）

- **事实 1：** STM32G4 RCC_CR/PLLCFGR 配置 HSE/HSI、PLL 倍频与系统时钟源（D03-deepen-013）（补充：见「深化：Buck/LDO 电源树与纹波 ADR 架构决策记录撰写指南——验收命令可复现性」）
- **事实 2：** ESP-IDF Sleep Modes 文档列出 Active/Modem-sleep/Light-sleep/Deep-sleep 模式与唤醒源（D03-deepen-013）（补充：见「深化：Buck/LDO 电源树与纹波 ADR 架构决策记录撰写指南——验收命令可复现性」）
- **事实 3：** RP2040 数据手册电源章节描述片上 1.1 V 稳压器、PLL_SYS 与 PLL_PERIPH 配置（D03-deepen-013）（补充：见「深化：Buck/LDO 电源树与纹波 ADR 架构决策记录撰写指南——验收命令可复现性」）
- **事实 4：** Linux Regulator 子系统文档说明 regulator 设备的电压/电流约束与 consumer 接口（D03-deepen-013）（补充：见「深化：Buck/LDO 电源树与纹波 ADR 架构决策记录撰写指南——验收命令可复现性」）
- **事实 5：** Buck 占空比近似 D=Vout/(Vin×η)，500 kHz 开关频率对应周期 2 µs（D03-deepen-013）（补充：见「深化：Buck/LDO 电源树与纹波 ADR 架构决策记录撰写指南——验收命令可复现性」）
- **事实 6：** 软启动目标 5 ms，可限制输入浪涌电流与输出过冲（D03-deepen-013）（补充：见「深化：Buck/LDO 电源树与纹波 ADR 架构决策记录撰写指南——验收命令可复现性」）
- **事实 7：** 输出纹波目标 <50 mVpp，需用短地弹簧与 20 MHz 带宽限制测量并记录条件（D03-deepen-013）（补充：见「深化：Buck/LDO 电源树与纹波 ADR 架构决策记录撰写指南——验收命令可复现性」）
- **事实 8：** 反馈分压电阻选 1% 精度并核算静态功耗，前馈电容按环路稳定性验证（D03-deepen-013）（补充：见「深化：Buck/LDO 电源树与纹波 ADR 架构决策记录撰写指南——验收命令可复现性」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 205/4095、Vref 3300 mV 换算约 165 mV；PWM 周期 1301 tick、占空比 396‰ 对应比较值 515（D03-deepen-013）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D03-deepen-013）（补充：见「深化：Buck/LDO 电源树与纹波 ADR 架构决策记录撰写指南——验收命令可复现性」）

## 场景拆解与适用边界：深化：Buck/LDO 电源树与纹波…（D03-deepen-013）

「深化：Buck/LDO 电源树与纹波 ADR 架构决策记录撰写指南——验收命令可复现性」面向需要交付结果的读者：读完应能说清对象 STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040…、关键参数 VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步…；开关频率约 500 kHz… 与如何证明结果正确。

交付证据应包括命令、版本、diff、失败日志与复核日期（补充：见「深化：Buck/LDO 电源树与纹波 ADR 架构决策记录撰写指南——验收命令可复现性」）。对 STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040… 而言，特别要检查反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高、上电浪涌与地弹与规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件是否已有对应检查项；无法自动验证的部分写明人工步骤与责任人（D03-deepen-013）（补充：见「深化：Buck/LDO 电源树与纹波 ADR 架构决策记录撰写指南——验收命令可复现性」）。

记录 D03-deepen-013 的复核提示：把 STM32G4 参考手册 RM0440 的章节号、本地命令输出与失败样本放进同一证据目录；涉及验收命令可复现性：围绕「Buck/LDO 电源树与纹波 ADR… 的判断写清输入、预期、实测和差异，便于另一位工程师复现 buck-power-adr-cmd-repeat。

## 交付要点（8 条）（D03-deepen-013）

1. **范围与完成定义。** 把「深化：Buck/LDO 电源树与纹波 ADR 架构决策记录撰写指南——验收命令可复现性」当作一次可回滚的小工程：目标、禁止项与回滚点先写入任务卡，再启动任何命令或补丁。记录 D03-deepen-013 的对象为 STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040…，范围为 Buck/LDO 电源树与纹波的规格、实现、测试与验收证据（D03-deepen-013）。
2. **输入证据与上下文。** 输入上下文先给路径、章节与版本：主来源 STM32G4 参考手册 RM0440，并附 STM32G4 PWR_CR1/PWR_SCR 与 RCC_CR/PLLCFGR；ESP-IDF 电源管理配置；RP2040 PLL_SYS/PLL_PERIPH… 的最小事实集；缺失字段先补来源，不让模型凭记忆猜测（补充：见「深化：Buck/LDO 电源树与纹波 ADR 架构决策记录撰写指南——验收命令可复现性」）。本页输入标识 buck-power-adr-cmd-repeat，来源锚点 STM32G4 参考手册 RM0440，禁止噪声未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 核对参数时同时记录数值、单位与测试条件：VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步…；开关频率约 500 kHz…；寄存器/配置项按 STM32G4 PWR_CR1/PWR_SCR 与 RCC_CR/PLLCFGR；ESP-IDF 电源管理配置；RP2040 PLL_SYS/PLL_PERIPH… 逐位确认复位值、只读属性与写 1 清除语义（补充：见「深化：Buck/LDO 电源树与纹波 ADR 架构决策记录撰写指南——验收命令可复现性」）。核验口径 D03-deepen-013：参数 VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步…；开关频率约 500 kHz…；手册依据 STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040…。
4. **执行步骤与复现。** 执行按小步推进：先运行 `git diff --stat && git diff --check && idf.py…` 记录基线，再实施与验收命令可复现性：围绕「Buck/LDO 电源树与纹波 ADR… 相关的最小改动，每步运行 `idf.py set-target esp32s3 && idf.py build` 并保存退出码、输出摘要与耗时。步骤记录 D03-deepen-013：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 「深化：Buck/LDO 电源树与纹波 ADR 架构决策记录撰写指南——验收命令可复现性」的通过标准不是“能跑”，而是空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序，注入输入跌落与输出短路… 可重复复现；涉及硬件时明确区分主机模型验证与上板验证，不得混写。通过标准（D03-deepen-013）：空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序，注入输入跌落与输出短路…；证据形态规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（Buck/LDO…（补充：见「深化：Buck/LDO 电源树与纹波 ADR 架构决策记录撰写指南——验收命令可复现性」）。
6. **失败模式与纠偏。** 重点检查反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高、上电浪涌与地弹与规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件：前者影响功能正确性，后者影响可追溯性与验收有效性，两者都应有对应检查项或测试用例（补充：见「深化：Buck/LDO 电源树与纹波 ADR 架构决策记录撰写指南——验收命令可复现性」）。反例记录（D03-deepen-013）：反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高、上电浪涌与地弹；次级风险规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「深化：Buck/LDO 电源树与纹波 ADR 架构决策记录撰写指南——验收命令可复现性」）。
7. **权限数据与成本边界。** 把权限、脱敏与预算检查写入任务书与 hooks 门禁；不可逆操作（eFuse、量产烧录、写保护、签名密钥使用）必须人工确认并留痕（补充：见「深化：Buck/LDO 电源树与纹波 ADR 架构决策记录撰写指南——验收命令可复现性」）。边界记录（D03-deepen-013）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径评审工时、回归测试时间与代理上下文 token 预算（D03-deepen-013）（补充：见「深化：Buck/LDO 电源树与纹波 ADR 架构决策记录撰写指南——验收命令可复现性」）。
8. **归档复查与迁移。** 跨芯片、SDK、模型或工具版本迁移前，重跑 `idf.py set-target esp32s3 && idf.py build` 与关键边界样例，确认验收标准逐条可执行，证据映射覆盖 100%，关键寄存器/时序按 STM32G4 PWR/RCC / ESP32-S3 PMU /… 未退化后再切换并保留回滚路径（补充：见「深化：Buck/LDO 电源树与纹波 ADR 架构决策记录撰写指南——验收命令可复现性」）。复查安排（D03-deepen-013）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040…（补充：见「深化：Buck/LDO 电源树与纹波 ADR 架构决策记录撰写指南——验收命令可复现性」）。

### 规格模板：ADR 架构决策记录（D03-deepen-013）

```markdown
# ADR-013：深化：Buck/LDO 电源树与纹波 ADR 架构决策记录撰写指南——验收命令可复现性（D03-deepen-013）
- 状态：验收命令可复现性
- 背景：Buck/LDO 电源树与纹波 需要在 STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040 PLL+稳压 上落地并形成可复核证据
- 决策：采用厂商 SDK + 最小寄存器核对，主验收命令 `idf.py set-target esp32s3 && idf.py build`
- 替代方案：纯阻塞轮询 / 未核验的第三方库 / 跳过上板验证
- 关键事实：STM32G4 PWR_CR1/PWR_SCR 与 RCC_CR/PLLCFGR；ESP-IDF 电源管理配置；RP2040…；时序 开关频率约 500 kHz、软启动 5 ms、负载瞬态恢复 <200 µs、输出纹波目标 <50 mVpp…
- 后果与风险：需补上板证据；若 反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高… 出现则回滚到基线提交
- 回滚方式：保留基线分支与黄金输出，状态异常时恢复上一稳定版本
```

### Spec→Plan→Tasks→Implement→Verify 与手册核对（D03-deepen-013）

| 阶段 | 「深化：Buck/LDO 电源树与纹波 ADR…」产物 | 记录 |
| --- | --- | --- |
| Spec | 规格对象：Buck/LDO 电源树与纹波（STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040 PLL+稳压），手册：STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档… | 记录 D03-deepen-013 |
| Plan | 先核对 STM32G4 PWR_CR1/PWR_SCR 与 RCC_CR/PLLCFGR；ESP-IDF 电源管理配置；RP2040… 与官方章节/版本，无法核验标待上板/待手册核对 | 记录 D03-deepen-013 |
| Tasks | 拆成接线/寄存器/时序/测试 4 类小任务，验收命令 `idf.py set-target esp32s3 && idf.py build` | 记录 D03-deepen-013 |
| Implement | 仅改允许目录，保留 diff、失败日志与版本说明 | 记录 D03-deepen-013 |
| Verify | 空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序…；人工复核反馈电阻或前馈电容选错、电感饱和、输入电容 ESR… | 记录 D03-deepen-013 |

| 寄存器/引脚/时序项 | 官方手册章节与版本（2026-12-16 核对） |
| --- | --- |
| 引脚与复用 | VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步 MOSFET、SW 测试点短地环（D03-deepen-013） |
| 寄存器/地址/位域 | STM32G4 PWR_CR1/PWR_SCR 与 RCC_CR/PLLCFGR；ESP-IDF 电源管理配置；RP2040 PLL_SYS/PLL_PERIPH 与 VREG 配置（D03-deepen-013） |
| 时序约束 | 开关频率约 500 kHz、软启动 5 ms、负载瞬态恢复 <200 µs、输出纹波目标 <50 mVpp（按手册与实测条件）（D03-deepen-013） |
| 手册依据与版本 | STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040 数据手册电源章节；Linux Regulator 文档（D03-deepen-013） |
| 上板验证状态 | 主机模型/静态核对不等于上板；波形、寄存器读回与电气参数需在目标板复核并归档（D03-deepen-013） |

## 风险矩阵：深化：Buck/LDO 电源树与纹波…（D03-deepen-013）

| 检查维度 | 「深化：Buck/LDO 电源树与纹波 ADR…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D03-deepen-013） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D03-deepen-013） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D03-deepen-013） |
| 风险样例 | 是否覆盖反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高… | 反例、日志或测试用例 | 记录 D03-deepen-013 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D03-deepen-013 |

## 误区与纠正（D03-deepen-013）

1. **误区（D03-deepen-013）：** 在「深化：Buck/LDO 电源树与纹波 ADR…」中把「验收命令可复现性：围绕「Buck/LDO 电源树与纹波 ADR…」当口号，没有写成可执行验收标准（D03-deepen-013）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET…，留档输出与未覆盖边界。
2. **误区（D03-deepen-013）：** 处理「深化：Buck/LDO 电源树与纹波 ADR…」时忽略反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高… 的触发条件，只按顺利路径测试（D03-deepen-013）；**纠正：** 为 D03-deepen-013 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D03-deepen-013）：** 撰写「深化：Buck/LDO 电源树与纹波 ADR…」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D03-deepen-013）；**纠正：** 回到 D03-deepen-013 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D03-deepen-013）：** 推进「深化：Buck/LDO 电源树与纹波 ADR…」时放任范围扩张、密钥进入上下文或无关文件被改写（D03-deepen-013）；**纠正：** 对 D03-deepen-013 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D03-deepen-013）：** 交付「深化：Buck/LDO 电源树与纹波 ADR…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D03-deepen-013）；**纠正：** 为 D03-deepen-013 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 放行检查（D03-deepen-013）

- [ ] 已写明「深化：Buck/LDO 电源树与纹波 ADR 架构决策记录撰写指南——验收命…」的范围、禁止项与完成定义（D03-deepen-013）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D03-deepen-013）（补充：见「深化：Buck/LDO 电源树与纹波 ADR 架构决策记录撰写指南——验收命令可复现性」）
- [ ] 已确认关键参数 VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻… 与 STM32G4 PWR/RCC / ESP32-S3 PMU… 实际版本一致（D03-deepen-013）（补充：见「深化：Buck/LDO 电源树与纹波 ADR 架构决策记录撰写指南——验收命令可复现性」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D03-deepen-013）（补充：见「深化：Buck/LDO 电源树与纹波 ADR 架构决策记录撰写指南——验收命令可复现性」）
- [ ] 已为反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高… 准备失败注入或反例检查（D03-deepen-013）（补充：见「深化：Buck/LDO 电源树与纹波 ADR 架构决策记录撰写指南——验收命令可复现性」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D03-deepen-013）（补充：见「深化：Buck/LDO 电源树与纹波 ADR 架构决策记录撰写指南——验收命令可复现性」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D03-deepen-013）（补充：见「深化：Buck/LDO 电源树与纹波 ADR 架构决策记录撰写指南——验收命令可复现性」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D03-deepen-013）（补充：见「深化：Buck/LDO 电源树与纹波 ADR 架构决策记录撰写指南——验收命令可复现性」）

## 参考与互链（D03-deepen-013）

- 基础页：[r04-013-buck-power-adr.md](r04-013-buck-power-adr.md)
- 同模块关联：[r04-deepen-005-adc-sample-testplan-timing-budget.md](r04-deepen-005-adc-sample-testplan-timing-budget.md)（补充：见「深化：Buck/LDO 电源树与纹波 ADR 架构决策记录撰写指南——验收命令可复现性」）
- 跨模块阅读 D06：[r04-001-adc-unit-tests.md](../d06-ai-testing/r04-001-adc-unit-tests.md)（补充：见「深化：Buck/LDO 电源树与纹波 ADR 架构决策记录撰写指南——验收命令可复现性」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：Buck/LDO 电源树与纹波 ADR 架构决策记录撰写指南——验收命令可复现性」）

## 来源与核验日期（D03-deepen-013）

以下来源用于「深化：Buck/LDO 电源树与纹波 ADR…」口径核对（记录 D03-deepen-013），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-013）（补充：见「深化：Buck/LDO 电源树与纹波 ADR 架构决策记录撰写指南——验收命令可复现性」）
- ESP-IDF ESP32-S3 Sleep Modes 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-013）（补充：见「深化：Buck/LDO 电源树与纹波 ADR 架构决策记录撰写指南——验收命令可复现性」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-013）（补充：见「深化：Buck/LDO 电源树与纹波 ADR 架构决策记录撰写指南——验收命令可复现性」）
- Linux Kernel Regulator 子系统文档：[https://docs.kernel.org/power/regulator/overview.html](https://docs.kernel.org/power/regulator/overview.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-013）（补充：见「深化：Buck/LDO 电源树与纹波 ADR 架构决策记录撰写指南——验收命令可复现性」）
- ADR 官方索引：[https://adr.github.io/](https://adr.github.io/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-013）（补充：见「深化：Buck/LDO 电源树与纹波 ADR 架构决策记录撰写指南——验收命令可复现性」）
- Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-013）（补充：见「深化：Buck/LDO 电源树与纹波 ADR 架构决策记录撰写指南——验收命令可复现性」）

---

**上一篇**：[PRD 规格包模板：Buck 电源树驱动规格包——寄存器来源核对](./r04-deepen-012-buck-power-prd-reg-source.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[从需求到证据：Buck 电源树验收标准与追踪矩阵——故障注入场景设计](./r04-deepen-014-buck-power-acceptance-fault-scenarios.md)
