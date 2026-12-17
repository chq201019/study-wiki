---
title: "Buck/LDO 电源树与纹波 接口契约规格：R04 规格与验收"
description: "为 Buck/LDO 电源树与纹波（STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040 PLL+稳压）编写 接口契约规格：引脚、寄存器、时序、错误码与 schema 契约；寄存器/引脚/时序逐条附官方手册章节与版（第2层 R04，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d03", "round/r04", "规格驱动开发", "新写", "buck-power"]
category: AI 辅助开发
round: R04
updated: 2026-12-16
verified_at: 2026-12-16
manual_ref: "STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040 数据手册电源章节；Linux Regulator 文档"
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 Sleep Modes 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux Kernel Regulator 子系统文档 · https://docs.kernel.org/power/regulator/overview.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ADR 官方索引 · https://adr.github.io/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Gherkin 参考 · https://cucumber.io/docs/gherkin/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Buck/LDO 电源树与纹波 接口契约规格：R04 规格与验收

用「Buck/LDO 电源树与纹波 接口契约规格：R04 规格与验收」完成一次闭环交付，需要同时照顾参数正确、证据可追溯与权限可控；下面按这三点组织内容。 本页记录 D03-new-011：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序…」，核验日期 2026-12-16。

## 场景事实卡：Buck/LDO 电源树与纹波…（D03-new-011）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040 PLL+稳压（Buck/LDO 电源树与纹波） · 记录 D03-new-011 |
| 主题焦点 | 为 Buck/LDO 电源树与纹波（STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040 PLL+稳压）编写 接口契约规格：引脚、寄存器、时序、错误码与 schema 契约；寄存器/引脚… · 记录 D03-new-011 |
| 关键参数/锚点 | VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步…；开关频率约 500 kHz、软启动 5 ms、负载瞬态恢复 <200 µs、输出纹波目标…；记录 D03-new-011 · 记录 D03-new-011 |
| 寄存器/事实/环境 | STM32G4 PWR_CR1/PWR_SCR 与 RCC_CR/PLLCFGR；ESP-IDF 电源管理配置；RP2040 PLL_SYS/PLL_PERIPH 与 VREG 配置；手册依据：STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040… · 记录 D03-new-011 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D03-new-011 |
| 验收指标 | 空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序，注入输入跌落与输出短路；证据可追溯到需求编号与官方手册章节（D03-new-011） · 记录 D03-new-011 |
| 适用版本/核验日期 | STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040 数据手册电源章节；Linux…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D03-new-011 |

## 10 条具体事实（D03-new-011）

- **事实 1：** Linux Regulator 子系统文档说明 regulator 设备的电压/电流约束与 consumer 接口（D03-new-011）（补充：见「Buck/LDO 电源树与纹波 接口契约规格：R04 规格与验收」）
- **事实 2：** Buck 占空比近似 D=Vout/(Vin×η)，500 kHz 开关频率对应周期 2 µs（D03-new-011）（补充：见「Buck/LDO 电源树与纹波 接口契约规格：R04 规格与验收」）
- **事实 3：** 软启动目标 5 ms，可限制输入浪涌电流与输出过冲（D03-new-011）（补充：见「Buck/LDO 电源树与纹波 接口契约规格：R04 规格与验收」）
- **事实 4：** 输出纹波目标 <50 mVpp，需用短地弹簧与 20 MHz 带宽限制测量并记录条件（D03-new-011）（补充：见「Buck/LDO 电源树与纹波 接口契约规格：R04 规格与验收」）
- **事实 5：** 反馈分压电阻选 1% 精度并核算静态功耗，前馈电容按环路稳定性验证（D03-new-011）（补充：见「Buck/LDO 电源树与纹波 接口契约规格：R04 规格与验收」）
- **事实 6：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、ESP-IDF v5.x、RP2040 数据手册与 Linux 6.x 文档（D03-new-011）（补充：见「Buck/LDO 电源树与纹波 接口契约规格：R04 规格与验收」）
- **事实 7：** STM32G4 PWR_CR1 控制调压器输出档位与低功耗模式，PWR_SCR 提供状态标志（D03-new-011）（补充：见「Buck/LDO 电源树与纹波 接口契约规格：R04 规格与验收」）
- **事实 8：** STM32G4 RCC_CR/PLLCFGR 配置 HSE/HSI、PLL 倍频与系统时钟源（D03-new-011）（补充：见「Buck/LDO 电源树与纹波 接口契约规格：R04 规格与验收」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 4094/4095、Vref 3300 mV 换算约 3299 mV；PWM 周期 1094 tick、占空比 189‰ 对应比较值 207（D03-new-011）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D03-new-011）（补充：见「Buck/LDO 电源树与纹波 接口契约规格：R04 规格与验收」）

## 场景拆解与适用边界：Buck/LDO 电源树与纹波…（D03-new-011）

「Buck/LDO 电源树与纹波 接口契约规格：R04 规格与验收」不假设读者已记住手册细节，因此把对象 STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040… 的关键寄存器/命令、来源版本与失败样例都写在本页。

交付证据应包括命令、版本、diff、失败日志与复核日期（补充：见「Buck/LDO 电源树与纹波 接口契约规格：R04 规格与验收」）。对 STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040… 而言，特别要检查 反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高、上电浪涌与地弹 与 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件 是否已有对应检查项；无法自动验证的部分写明人工步骤与责任人（D03-new-011）（补充：见「Buck/LDO 电源树与纹波 接口契约规格：R04 规格与验收」）。

场景补充（buck-power-contract）：对象为 STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040…，当前核验版本与日期是 STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040…。执行时只开放必要目录与工具，敏感数据先脱敏，预算按 评审工时、回归测试时间与代理上下文 token 预算（D03-new-011） 记录（D03-new-011）（补充：见「Buck/LDO 电源树与纹波 接口契约规格：R04 规格与验收」）。

## 落地步骤要点（D03-new-011）

1. **范围与完成定义。** 「Buck/LDO 电源树与纹波 接口契约规格：R04 规格与验收」的第一项约束是写清目标与禁止项：只围绕 为 Buck/LDO 电源树与纹波（STM32G4 PWR/RCC / ESP32-S3… 交付可复查改动，任何范围外优化另开任务并留存基线。 记录 D03-new-011 的对象为 STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040…，范围为 Buck/LDO 电源树与纹波 的规格、实现、测试与验收证据（D03-new-011）。
2. **输入证据与上下文。** 上下文从 STM32G4 参考手册 RM0440 和当前工作区状态构建：先贴版本输出与文件清单，再按需引用与 为 Buck/LDO 电源树与纹波（STM32G4 PWR/RCC / ESP32-S3… 直接相关的行号窗口。 本页输入标识 buck-power-contract，来源锚点 STM32G4 参考手册 RM0440，禁止噪声 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 「Buck/LDO 电源树与纹波 接口契约规格：R04 规格与验收」涉及的核心事实包括 VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步…；开关频率约 500 kHz… 与 STM32G4 PWR_CR1/PWR_SCR 与 RCC_CR/PLLCFGR；ESP-IDF 电源管理配置；RP2040 PLL_SYS/PLL_PERIPH…；引用官方手册时保留版本、章节、URL 与核验日期 2026-12-16，无法核验的标为待上板/待手册核对。 核验口径 D03-new-011：参数 VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步…；开关频率约 500 kHz…；手册依据 STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040…。
4. **执行步骤与复现。** 把复现命令写成脚本并固定顺序：`git diff --stat && git diff --check && idf.py…` 采集基线，修改后执行 `idf.py set-target esp32s3 && idf.py build` 比较修复前后输出，失败则回退到上一可复现点（补充：见「Buck/LDO 电源树与纹波 接口契约规格：R04 规格与验收」）。 步骤记录 D03-new-011：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 以 `idf.py set-target esp32s3 && idf.py build` 为主验证命令，记录 验收标准逐条可执行，证据映射覆盖 100%，关键寄存器/时序按 STM32G4 PWR/RCC / ESP32-S3 PMU /…，并把未覆盖边界、人工复核项与原始日志一并归档（补充：见「Buck/LDO 电源树与纹波 接口契约规格：R04 规格与验收」）。 通过标准（D03-new-011）：空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序，注入输入跌落与输出短路…；证据形态 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（Buck/LDO…（补充：见「Buck/LDO 电源树与纹波 接口契约规格：R04 规格与验收」）。
6. **失败模式与纠偏。** 「Buck/LDO 电源树与纹波 接口契约规格：R04 规格与验收」的风险清单至少包含 反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高、上电浪涌与地弹；纠正方式是在最小复现中复现该风险、修复后补回归断言并保留失败日志。 反例记录（D03-new-011）：反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高、上电浪涌与地弹；次级风险 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「Buck/LDO 电源树与纹波 接口契约规格：R04 规格与验收」）。
7. **权限数据与成本边界。** 数据侧注意：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；规则文件、提示词、提交信息与日志中不得出现密钥、令牌、未脱敏客户资料或整段固件镜像（补充：见「Buck/LDO 电源树与纹波 接口契约规格：R04 规格与验收」）。 边界记录（D03-new-011）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径 评审工时、回归测试时间与代理上下文 token 预算（D03-new-011）（补充：见「Buck/LDO 电源树与纹波 接口契约规格：R04 规格与验收」）。
8. **归档复查与迁移。** 复盘时保留成功路径、失败尝试与返工轮数，统计人工耗时与证据完整率，用趋势而非单次印象判断改进（补充：见「Buck/LDO 电源树与纹波 接口契约规格：R04 规格与验收」）。 复查安排（D03-new-011）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040…（补充：见「Buck/LDO 电源树与纹波 接口契约规格：R04 规格与验收」）。

### 规格模板：接口契约规格（D03-new-011）

```yaml
# R04 接口契约（D03-new-011）：Buck/LDO 电源树与纹波 接口契约规格：R04 规格与验收
spec_id: R04-D03-011
interface:
  chip: "STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040 PLL+稳压"
  pins: "VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步 MOSFET…"
  registers: "STM32G4 PWR_CR1/PWR_SCR 与 RCC_CR/PLLCFGR；ESP-IDF 电源管理配置；RP2040 PLL_SYS…"
  manual_ref: "STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040 数据手册电源章节；Linux…"
  timing: "开关频率约 500 kHz、软启动 5 ms、负载瞬态恢复 <200 µs、输出纹波目标 <50 mVpp（按手册与实测条件…"
  error_contract:
    codes: [E_TIMEOUT, E_INVALID_ARG, E_BUSY, E_RANGE, E_HW_FAULT]
    retry: 3
acceptance:
  - id: AC-230
    given: "目标板与 SDK/手册版本已记录在 D03-new-011"
    when: "运行 idf.py set-target esp32s3 && idf.py build"
    then: "空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序…"
  - id: AC-231
    given: "注入 反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高…"
    when: "重复执行 50 次并保存日志/波形"
    then: "失败可复现、返回约定错误码且修复后回归通过"
verify_plan: ["idf.py set-target esp32s3 && idf.py build", "对照 STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes…"]
```

### Spec→Plan→Tasks→Implement→Verify 与手册核对（D03-new-011）

| 阶段 | 「Buck/LDO 电源树与纹波 接口契约规格：R04…」产物 | 记录 |
| --- | --- | --- |
| Spec | 规格对象：Buck/LDO 电源树与纹波（STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040 PLL+稳压），手册：STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档… | 记录 D03-new-011 |
| Plan | 先核对 STM32G4 PWR_CR1/PWR_SCR 与 RCC_CR/PLLCFGR；ESP-IDF 电源管理配置；RP2040… 与官方章节/版本，无法核验标待上板/待手册核对 | 记录 D03-new-011 |
| Tasks | 拆成接线/寄存器/时序/测试 4 类小任务，验收命令 `idf.py set-target esp32s3 && idf.py build` | 记录 D03-new-011 |
| Implement | 仅改允许目录，保留 diff、失败日志与版本说明 | 记录 D03-new-011 |
| Verify | 空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序…；人工复核 反馈电阻或前馈电容选错、电感饱和、输入电容 ESR… | 记录 D03-new-011 |

| 寄存器/引脚/时序项 | 官方手册章节与版本（2026-12-16 核对） |
| --- | --- |
| 引脚与复用 | VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步 MOSFET、SW 测试点短地环（D03-new-011） |
| 寄存器/地址/位域 | STM32G4 PWR_CR1/PWR_SCR 与 RCC_CR/PLLCFGR；ESP-IDF 电源管理配置；RP2040 PLL_SYS/PLL_PERIPH 与 VREG 配置（D03-new-011） |
| 时序约束 | 开关频率约 500 kHz、软启动 5 ms、负载瞬态恢复 <200 µs、输出纹波目标 <50 mVpp（按手册与实测条件）（D03-new-011） |
| 手册依据与版本 | STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040 数据手册电源章节；Linux Regulator 文档（D03-new-011） |
| 上板验证状态 | 主机模型/静态核对不等于上板；波形、寄存器读回与电气参数需在目标板复核并归档（D03-new-011） |

## 验收判定表：Buck/LDO 电源树与纹波…（D03-new-011）

| 检查维度 | 「Buck/LDO 电源树与纹波 接口契约规格：R04…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D03-new-011） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D03-new-011） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D03-new-011） |
| 风险样例 | 是否覆盖 反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高… | 反例、日志或测试用例 | 记录 D03-new-011 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D03-new-011 |

## 误区与纠正（D03-new-011）

1. **误区（D03-new-011）：** 在「Buck/LDO 电源树与纹波 接口契约规格：R04 规格与验收」中把「为 Buck/LDO 电源树与纹波（STM32G4 PWR/RCC /…」当口号，没有写成可执行验收标准（D03-new-011）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET…，留档输出与未覆盖边界。
2. **误区（D03-new-011）：** 处理「Buck/LDO 电源树与纹波 接口契约规格：R04 规格与验收」时忽略 反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高… 的触发条件，只按顺利路径测试（D03-new-011）；**纠正：** 为 D03-new-011 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D03-new-011）：** 撰写「Buck/LDO 电源树与纹波 接口契约规格：R04 规格与验收」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D03-new-011）；**纠正：** 回到 D03-new-011 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D03-new-011）：** 推进「Buck/LDO 电源树与纹波 接口契约规格：R04 规格与验收」时放任范围扩张、密钥进入上下文或无关文件被改写（D03-new-011）；**纠正：** 对 D03-new-011 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D03-new-011）：** 交付「Buck/LDO 电源树与纹波 接口契约规格：R04 规格与验收」时只记录成功结果，不保存失败尝试、耗时与成本口径（D03-new-011）；**纠正：** 为 D03-new-011 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 交付前自查（D03-new-011）

- [ ] 已写明「Buck/LDO 电源树与纹波 接口契约规格：R04 规格与验收」的范围、禁止项与完成定义（D03-new-011）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D03-new-011）（补充：见「Buck/LDO 电源树与纹波 接口契约规格：R04 规格与验收」）
- [ ] 已确认关键参数 VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻… 与 STM32G4 PWR/RCC / ESP32-S3 PMU… 实际版本一致（D03-new-011）（补充：见「Buck/LDO 电源树与纹波 接口契约规格：R04 规格与验收」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D03-new-011）（补充：见「Buck/LDO 电源树与纹波 接口契约规格：R04 规格与验收」）
- [ ] 已为 反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高… 准备失败注入或反例检查（D03-new-011）（补充：见「Buck/LDO 电源树与纹波 接口契约规格：R04 规格与验收」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D03-new-011）（补充：见「Buck/LDO 电源树与纹波 接口契约规格：R04 规格与验收」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D03-new-011）（补充：见「Buck/LDO 电源树与纹波 接口契约规格：R04 规格与验收」）
- [ ] 已将本页与相关 R04 页面互链并在团队模板/记录中归档（D03-new-011）（补充：见「Buck/LDO 电源树与纹波 接口契约规格：R04 规格与验收」）

## 延伸页面（D03-new-011）

- R04 配套深化页：[r04-deepen-011-buck-power-contract-pin-conflict.md](r04-deepen-011-buck-power-contract-pin-conflict.md)
- 同模块关联：[r04-008-pwm-deadtime-adr.md](r04-008-pwm-deadtime-adr.md)（补充：见「Buck/LDO 电源树与纹波 接口契约规格：R04 规格与验收」）
- 跨模块阅读 D06：[r04-001-adc-unit-tests.md](../d06-ai-testing/r04-001-adc-unit-tests.md)（补充：见「Buck/LDO 电源树与纹波 接口契约规格：R04 规格与验收」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「Buck/LDO 电源树与纹波 接口契约规格：R04 规格与验收」）

## 来源与核验日期（D03-new-011）

以下来源用于「Buck/LDO 电源树与纹波 接口契约规格：R04…」口径核对（记录 D03-new-011），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-011）（补充：见「Buck/LDO 电源树与纹波 接口契约规格：R04 规格与验收」）
- ESP-IDF ESP32-S3 Sleep Modes 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-011）（补充：见「Buck/LDO 电源树与纹波 接口契约规格：R04 规格与验收」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-011）（补充：见「Buck/LDO 电源树与纹波 接口契约规格：R04 规格与验收」）
- Linux Kernel Regulator 子系统文档：[https://docs.kernel.org/power/regulator/overview.html](https://docs.kernel.org/power/regulator/overview.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-011）（补充：见「Buck/LDO 电源树与纹波 接口契约规格：R04 规格与验收」）
- ADR 官方索引：[https://adr.github.io/](https://adr.github.io/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-011）（补充：见「Buck/LDO 电源树与纹波 接口契约规格：R04 规格与验收」）
- Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-011）（补充：见「Buck/LDO 电源树与纹波 接口契约规格：R04 规格与验收」）
