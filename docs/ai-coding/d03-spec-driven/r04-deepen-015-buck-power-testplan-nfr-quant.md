---
title: "深化：Buck 电源树项目测试计划与红绿记录字段与判定表——非功能约束量化"
description: "非功能约束量化：围绕「Buck 电源树项目测试计划与红绿记录字段与判定表」补规格变更、证据链、追踪矩阵与反例（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d03", "规格驱动开发", "buck-power"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d03-spec-driven/r04-015-buck-power-testplan.md"
manual_ref: "STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040 数据手册电源章节；Linux Regulator 文档"
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 Sleep Modes 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux Kernel Regulator 子系统文档 · https://docs.kernel.org/power/regulator/overview.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ADR 官方索引 · https://adr.github.io/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Gherkin 参考 · https://cucumber.io/docs/gherkin/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Buck 电源树项目测试计划与红绿记录字段与判定表——非功能约束量化

「深化：Buck 电源树项目测试计划与红绿记录字段与判定表——非功能约束量化」不假设读者已记住手册细节，因此把对象 STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040… 的关键寄存器/命令、来源版本与失败样例都写在本页。本页记录 D03-deepen-015：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序…」，核验日期 2026-12-16。

## 场景事实卡：深化：Buck 电源树项目…（D03-deepen-015）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040 PLL+稳压（Buck/LDO 电源树与纹波） · 记录 D03-deepen-015 |
| 主题焦点 | 非功能约束量化：围绕「Buck 电源树项目测试计划与红绿记录字段与判定表」补规格变更、证据链、追踪矩阵与反例 · 记录 D03-deepen-015 |
| 关键参数/锚点 | VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步…；开关频率约 500 kHz、软启动 5 ms、负载瞬态恢复 <200 µs、输出纹波目标…；记录 D03-deepen-015 · 记录 D03-deepen-015 |
| 寄存器/事实/环境 | STM32G4 PWR_CR1/PWR_SCR 与 RCC_CR/PLLCFGR；ESP-IDF 电源管理配置；RP2040 PLL_SYS/PLL_PERIPH 与 VREG 配置；手册依据：STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040… · 记录 D03-deepen-015 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D03-deepen-015 |
| 验收指标 | 空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序，注入输入跌落与输出短路；证据可追溯到需求编号与官方手册章节（D03-deepen-015） · 记录 D03-deepen-015 |
| 适用版本/核验日期 | STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040 数据手册电源章节；Linux…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D03-deepen-015 |

## 10 条具体事实（D03-deepen-015）

- **事实 1：** Buck 占空比近似 D=Vout/(Vin×η)，500 kHz 开关频率对应周期 2 µs（D03-deepen-015）（补充：见「深化：Buck 电源树项目测试计划与红绿记录字段与判定表——非功能约束量化」）
- **事实 2：** 软启动目标 5 ms，可限制输入浪涌电流与输出过冲（D03-deepen-015）（补充：见「深化：Buck 电源树项目测试计划与红绿记录字段与判定表——非功能约束量化」）
- **事实 3：** 输出纹波目标 <50 mVpp，需用短地弹簧与 20 MHz 带宽限制测量并记录条件（D03-deepen-015）（补充：见「深化：Buck 电源树项目测试计划与红绿记录字段与判定表——非功能约束量化」）
- **事实 4：** 反馈分压电阻选 1% 精度并核算静态功耗，前馈电容按环路稳定性验证（D03-deepen-015）（补充：见「深化：Buck 电源树项目测试计划与红绿记录字段与判定表——非功能约束量化」）
- **事实 5：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、ESP-IDF v5.x、RP2040 数据手册与 Linux 6.x 文档（D03-deepen-015）（补充：见「深化：Buck 电源树项目测试计划与红绿记录字段与判定表——非功能约束量化」）
- **事实 6：** STM32G4 PWR_CR1 控制调压器输出档位与低功耗模式，PWR_SCR 提供状态标志（D03-deepen-015）（补充：见「深化：Buck 电源树项目测试计划与红绿记录字段与判定表——非功能约束量化」）
- **事实 7：** STM32G4 RCC_CR/PLLCFGR 配置 HSE/HSI、PLL 倍频与系统时钟源（D03-deepen-015）（补充：见「深化：Buck 电源树项目测试计划与红绿记录字段与判定表——非功能约束量化」）
- **事实 8：** ESP-IDF Sleep Modes 文档列出 Active/Modem-sleep/Light-sleep/Deep-sleep 模式与唤醒源（D03-deepen-015）（补充：见「深化：Buck 电源树项目测试计划与红绿记录字段与判定表——非功能约束量化」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 399/4095、Vref 3300 mV 换算约 321 mV；PWM 周期 1495 tick、占空比 590‰ 对应比较值 882（D03-deepen-015）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D03-deepen-015）（补充：见「深化：Buck 电源树项目测试计划与红绿记录字段与判定表——非功能约束量化」）

## 场景拆解与适用边界：深化：Buck 电源树项目…（D03-deepen-015）

用「深化：Buck 电源树项目测试计划与红绿记录字段与判定表——非功能约束量化」完成一次闭环交付，需要同时照顾参数正确、证据可追溯与权限可控；下面按这三点组织内容。

若要把本页 buck-power-testplan-nfr-quant 迁移到新芯片、新 SDK 或新工具版本，先重跑 idf.py set-target esp32s3 && idf.py build 与关键边界样例，确认反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高、上电浪涌与地弹与规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件的检查仍然有效，再更新来源日期与适用版本（D03-deepen-015）。

记录 D03-deepen-015 的复核提示：把 STM32G4 参考手册 RM0440 的章节号、本地命令输出与失败样本放进同一证据目录；涉及非功能约束量化：围绕「Buck 电源树项目测试计划与红绿记录字段与判定表」补规格变更… 的判断写清输入、预期、实测和差异，便于另一位工程师复现 buck-power-testplan-nfr-quant。

## 落地步骤要点（D03-deepen-015）

1. **范围与完成定义。** 「深化：Buck 电源树项目测试计划与红绿记录字段与判定表——非功能约束量化」的第一项约束是写清目标与禁止项：只围绕非功能约束量化：围绕「Buck 电源树项目测试计划与红绿记录字段与判定表」补规格变更… 交付可复查改动，任何范围外优化另开任务并留存基线。记录 D03-deepen-015 的对象为 STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040…，范围为 Buck/LDO 电源树与纹波的规格、实现、测试与验收证据（D03-deepen-015）。
2. **输入证据与上下文。** 上下文从 STM32G4 参考手册 RM0440 和当前工作区状态构建：先贴版本输出与文件清单，再按需引用与非功能约束量化：围绕「Buck 电源树项目测试计划与红绿记录字段与判定表」补规格变更… 直接相关的行号窗口。本页输入标识 buck-power-testplan-nfr-quant，来源锚点 STM32G4 参考手册 RM0440，禁止噪声未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 核对参数时同时记录数值、单位与测试条件：VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步…；开关频率约 500 kHz…；寄存器/配置项按 STM32G4 PWR_CR1/PWR_SCR 与 RCC_CR/PLLCFGR；ESP-IDF 电源管理配置；RP2040 PLL_SYS/PLL_PERIPH… 逐位确认复位值、只读属性与写 1 清除语义（补充：见「深化：Buck 电源树项目测试计划与红绿记录字段与判定表——非功能约束量化」）。核验口径 D03-deepen-015：参数 VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步…；开关频率约 500 kHz…；手册依据 STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040…。
4. **执行步骤与复现。** 用 `git diff --stat && git diff --check && idf.py…` 确认起始状态后，仅修改允许目录内文件；每次修改立即运行 `idf.py set-target esp32s3 && idf.py build` 并记录耗时与失败原因，连续两轮不收敛就回到最小复现（补充：见「深化：Buck 电源树项目测试计划与红绿记录字段与判定表——非功能约束量化」）。步骤记录 D03-deepen-015：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 验收时先核对版本与基线，再复跑 `idf.py set-target esp32s3 && idf.py build`：证据需包含验收标准逐条可执行，证据映射覆盖 100%，关键寄存器/时序按 STM32G4 PWR/RCC / ESP32-S3 PMU /…、失败日志原文与结论；无法自动验证的部分写明人工步骤、检查人与日期（补充：见「深化：Buck 电源树项目测试计划与红绿记录字段与判定表——非功能约束量化」）。通过标准（D03-deepen-015）：空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序，注入输入跌落与输出短路…；证据形态规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（Buck/LDO…（补充：见「深化：Buck 电源树项目测试计划与红绿记录字段与判定表——非功能约束量化」）。
6. **失败模式与纠偏。** 最常见失误是把反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高、上电浪涌与地弹当成小问题跳过，结果在 STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040… 上表现为间歇性故障、重复返工或无法复现的回归；把它写成反例与失败注入（补充：见「深化：Buck 电源树项目测试计划与红绿记录字段与判定表——非功能约束量化」）。反例记录（D03-deepen-015）：反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高、上电浪涌与地弹；次级风险规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「深化：Buck 电源树项目测试计划与红绿记录字段与判定表——非功能约束量化」）。
7. **权限数据与成本边界。** 权限按最小授权处理：只开放完成「深化：Buck 电源树项目测试计划与红绿记录字段与判定表——非功能约束量化」所需的目录、工具与网络端点，写操作与命令执行保留审批，敏感路径与密钥不进入上下文。边界记录（D03-deepen-015）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径评审工时、回归测试时间与代理上下文 token 预算（D03-deepen-015）（补充：见「深化：Buck 电源树项目测试计划与红绿记录字段与判定表——非功能约束量化」）。
8. **归档复查与迁移。** 复盘时保留成功路径、失败尝试与返工轮数，统计人工耗时与证据完整率，用趋势而非单次印象判断改进（补充：见「深化：Buck 电源树项目测试计划与红绿记录字段与判定表——非功能约束量化」）。复查安排（D03-deepen-015）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040…（补充：见「深化：Buck 电源树项目测试计划与红绿记录字段与判定表——非功能约束量化」）。

### 规格模板：测试计划与红绿记录（D03-deepen-015）

```yaml
#  测试计划与红绿记录（D03-deepen-015）
test_plan_id: 
target: "Buck/LDO 电源树与纹波 / STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040 PLL+稳压"
levels:
  - name: unit_host_model
    cmd: "python3 -m pytest -q"
    red: "首版断言失败，保存 rc=1 与失败尾行"
    green: "最小修复后全部通过，保存 rc=0"
  - name: integration
    cmd: "idf.py set-target esp32s3 && idf.py build"
    evidence: "空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序…"
fault_injection:
  - scenario: "反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高、上电浪涌与地弹"
    expected: "返回约定错误码，不静默继续运行"
regression_gate:
  required: [exit_code_0, evidence_archived, no_secret_in_log]
  source_check: "STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040…（2026-12-16）"
```

### Spec→Plan→Tasks→Implement→Verify 与手册核对（D03-deepen-015）

| 阶段 | 「深化：Buck 电源树项目测试计划与红绿记录…」产物 | 记录 |
| --- | --- | --- |
| Spec | 规格对象：Buck/LDO 电源树与纹波（STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040 PLL+稳压），手册：STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档… | 记录 D03-deepen-015 |
| Plan | 先核对 STM32G4 PWR_CR1/PWR_SCR 与 RCC_CR/PLLCFGR；ESP-IDF 电源管理配置；RP2040… 与官方章节/版本，无法核验标待上板/待手册核对 | 记录 D03-deepen-015 |
| Tasks | 拆成接线/寄存器/时序/测试 4 类小任务，验收命令 `idf.py set-target esp32s3 && idf.py build` | 记录 D03-deepen-015 |
| Implement | 仅改允许目录，保留 diff、失败日志与版本说明 | 记录 D03-deepen-015 |
| Verify | 空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序…；人工复核反馈电阻或前馈电容选错、电感饱和、输入电容 ESR… | 记录 D03-deepen-015 |

| 寄存器/引脚/时序项 | 官方手册章节与版本（2026-12-16 核对） |
| --- | --- |
| 引脚与复用 | VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步 MOSFET、SW 测试点短地环（D03-deepen-015） |
| 寄存器/地址/位域 | STM32G4 PWR_CR1/PWR_SCR 与 RCC_CR/PLLCFGR；ESP-IDF 电源管理配置；RP2040 PLL_SYS/PLL_PERIPH 与 VREG 配置（D03-deepen-015） |
| 时序约束 | 开关频率约 500 kHz、软启动 5 ms、负载瞬态恢复 <200 µs、输出纹波目标 <50 mVpp（按手册与实测条件）（D03-deepen-015） |
| 手册依据与版本 | STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040 数据手册电源章节；Linux Regulator 文档（D03-deepen-015） |
| 上板验证状态 | 主机模型/静态核对不等于上板；波形、寄存器读回与电气参数需在目标板复核并归档（D03-deepen-015） |

## 验收判定表：深化：Buck 电源树项目…（D03-deepen-015）

| 检查维度 | 「深化：Buck 电源树项目测试计划与红绿记录…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D03-deepen-015） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D03-deepen-015） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D03-deepen-015） |
| 风险样例 | 是否覆盖反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高… | 反例、日志或测试用例 | 记录 D03-deepen-015 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D03-deepen-015 |

## 反例与修正（D03-deepen-015）

1. **误区（D03-deepen-015）：** 在「深化：Buck 电源树项目测试计划与红绿记录…」中把「非功能约束量化：围绕「Buck 电源树项目测试计划与红绿记录…」当口号，没有写成可执行验收标准（D03-deepen-015）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET…，留档输出与未覆盖边界。
2. **误区（D03-deepen-015）：** 处理「深化：Buck 电源树项目测试计划与红绿记录…」时忽略反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高… 的触发条件，只按顺利路径测试（D03-deepen-015）；**纠正：** 为 D03-deepen-015 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D03-deepen-015）：** 撰写「深化：Buck 电源树项目测试计划与红绿记录…」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D03-deepen-015）；**纠正：** 回到 D03-deepen-015 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D03-deepen-015）：** 推进「深化：Buck 电源树项目测试计划与红绿记录…」时放任范围扩张、密钥进入上下文或无关文件被改写（D03-deepen-015）；**纠正：** 对 D03-deepen-015 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D03-deepen-015）：** 交付「深化：Buck 电源树项目测试计划与红绿记录…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D03-deepen-015）；**纠正：** 为 D03-deepen-015 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 签字清单（D03-deepen-015）

- [ ] 已写明「深化：Buck 电源树项目测试计划与红绿记录字段与判定表——非功能约束量…」的范围、禁止项与完成定义（D03-deepen-015）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D03-deepen-015）（补充：见「深化：Buck 电源树项目测试计划与红绿记录字段与判定表——非功能约束量化」）
- [ ] 已确认关键参数 VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻… 与 STM32G4 PWR/RCC / ESP32-S3 PMU… 实际版本一致（D03-deepen-015）（补充：见「深化：Buck 电源树项目测试计划与红绿记录字段与判定表——非功能约束量化」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D03-deepen-015）（补充：见「深化：Buck 电源树项目测试计划与红绿记录字段与判定表——非功能约束量化」）
- [ ] 已为反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高… 准备失败注入或反例检查（D03-deepen-015）（补充：见「深化：Buck 电源树项目测试计划与红绿记录字段与判定表——非功能约束量化」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D03-deepen-015）（补充：见「深化：Buck 电源树项目测试计划与红绿记录字段与判定表——非功能约束量化」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D03-deepen-015）（补充：见「深化：Buck 电源树项目测试计划与红绿记录字段与判定表——非功能约束量化」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D03-deepen-015）（补充：见「深化：Buck 电源树项目测试计划与红绿记录字段与判定表——非功能约束量化」）

## 延伸页面（D03-deepen-015）

- 基础页：[r04-015-buck-power-testplan.md](r04-015-buck-power-testplan.md)
- 同模块关联：[r04-deepen-011-buck-power-contract-pin-conflict.md](r04-deepen-011-buck-power-contract-pin-conflict.md)
- 跨模块阅读 D06：[r04-001-adc-unit-tests.md](../d06-ai-testing/r04-001-adc-unit-tests.md)（补充：见「深化：Buck 电源树项目测试计划与红绿记录字段与判定表——非功能约束量化」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：Buck 电源树项目测试计划与红绿记录字段与判定表——非功能约束量化」）

## 来源与核验日期（D03-deepen-015）

以下来源用于「深化：Buck 电源树项目测试计划与红绿记录…」口径核对（记录 D03-deepen-015），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-015）（补充：见「深化：Buck 电源树项目测试计划与红绿记录字段与判定表——非功能约束量化」）
- ESP-IDF ESP32-S3 Sleep Modes 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-015）（补充：见「深化：Buck 电源树项目测试计划与红绿记录字段与判定表——非功能约束量化」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-015）（补充：见「深化：Buck 电源树项目测试计划与红绿记录字段与判定表——非功能约束量化」）
- Linux Kernel Regulator 子系统文档：[https://docs.kernel.org/power/regulator/overview.html](https://docs.kernel.org/power/regulator/overview.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-015）（补充：见「深化：Buck 电源树项目测试计划与红绿记录字段与判定表——非功能约束量化」）
- ADR 官方索引：[https://adr.github.io/](https://adr.github.io/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-015）（补充：见「深化：Buck 电源树项目测试计划与红绿记录字段与判定表——非功能约束量化」）
- Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-015）（补充：见「深化：Buck 电源树项目测试计划与红绿记录字段与判定表——非功能约束量化」）

---

**上一篇**：[从需求到证据：Buck 电源树验收标准与追踪矩阵——故障注入场景设计](./r04-deepen-014-buck-power-acceptance-fault-scenarios.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[锂电池充电与保护接口契约规格：规格与验收——跨团队规格交接](./r04-deepen-016-battery-charge-contract-handoff-spec.md)
