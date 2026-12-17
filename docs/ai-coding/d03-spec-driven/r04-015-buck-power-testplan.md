---
title: "Buck 电源树项目 测试计划与红绿记录 字段与判定表"
description: "为 Buck/LDO 电源树与纹波（STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040 PLL+稳压）编写 测试计划与红绿记录：测试层级、故障注入、夹具与回归门禁；寄存器/引脚/时序逐条附官方手册章节与版本（第2层 R04，核验日期 2026-12-16）。"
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

# Buck 电源树项目 测试计划与红绿记录 字段与判定表

把「Buck 电源树项目 测试计划与红绿记录 字段与判定表」当作一个可复跑的小工程来读：先固定版本和来源，再执行示例并用清单验收。 本页记录 D03-new-015：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序…」，核验日期 2026-12-16。

## 本页事实锚点：Buck 电源树项目 测试计划与红绿…（D03-new-015）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040 PLL+稳压（Buck/LDO 电源树与纹波） · 记录 D03-new-015 |
| 主题焦点 | 为 Buck/LDO 电源树与纹波（STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040 PLL+稳压）编写 测试计划与红绿记录：测试层级、故障注入、夹具与回归门禁；寄存器/引脚… · 记录 D03-new-015 |
| 关键参数/锚点 | VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步…；开关频率约 500 kHz、软启动 5 ms、负载瞬态恢复 <200 µs、输出纹波目标…；记录 D03-new-015 · 记录 D03-new-015 |
| 寄存器/事实/环境 | STM32G4 PWR_CR1/PWR_SCR 与 RCC_CR/PLLCFGR；ESP-IDF 电源管理配置；RP2040 PLL_SYS/PLL_PERIPH 与 VREG 配置；手册依据：STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040… · 记录 D03-new-015 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D03-new-015 |
| 验收指标 | 空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序，注入输入跌落与输出短路；证据可追溯到需求编号与官方手册章节（D03-new-015） · 记录 D03-new-015 |
| 适用版本/核验日期 | STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040 数据手册电源章节；Linux…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D03-new-015 |

## 可核验事实清单（D03-new-015）

- **事实 1：** ESP-IDF Sleep Modes 文档列出 Active/Modem-sleep/Light-sleep/Deep-sleep 模式与唤醒源（D03-new-015）（补充：见「Buck 电源树项目 测试计划与红绿记录 字段与判定表」）
- **事实 2：** RP2040 数据手册电源章节描述片上 1.1 V 稳压器、PLL_SYS 与 PLL_PERIPH 配置（D03-new-015）（补充：见「Buck 电源树项目 测试计划与红绿记录 字段与判定表」）
- **事实 3：** Linux Regulator 子系统文档说明 regulator 设备的电压/电流约束与 consumer 接口（D03-new-015）（补充：见「Buck 电源树项目 测试计划与红绿记录 字段与判定表」）
- **事实 4：** Buck 占空比近似 D=Vout/(Vin×η)，500 kHz 开关频率对应周期 2 µs（D03-new-015）（补充：见「Buck 电源树项目 测试计划与红绿记录 字段与判定表」）
- **事实 5：** 软启动目标 5 ms，可限制输入浪涌电流与输出过冲（D03-new-015）（补充：见「Buck 电源树项目 测试计划与红绿记录 字段与判定表」）
- **事实 6：** 输出纹波目标 <50 mVpp，需用短地弹簧与 20 MHz 带宽限制测量并记录条件（D03-new-015）（补充：见「Buck 电源树项目 测试计划与红绿记录 字段与判定表」）
- **事实 7：** 反馈分压电阻选 1% 精度并核算静态功耗，前馈电容按环路稳定性验证（D03-new-015）（补充：见「Buck 电源树项目 测试计划与红绿记录 字段与判定表」）
- **事实 8：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、ESP-IDF v5.x、RP2040 数据手册与 Linux 6.x 文档（D03-new-015）（补充：见「Buck 电源树项目 测试计划与红绿记录 字段与判定表」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 386/4095、Vref 3300 mV 换算约 311 mV；PWM 周期 1482 tick、占空比 577‰ 对应比较值 855（D03-new-015）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D03-new-015）（补充：见「Buck 电源树项目 测试计划与红绿记录 字段与判定表」）

## 场景拆解与适用边界：Buck 电源树项目 测试计划与红绿…（D03-new-015）

用「Buck 电源树项目 测试计划与红绿记录 字段与判定表」完成一次闭环交付，需要同时照顾参数正确、证据可追溯与权限可控；下面按这三点组织内容。

从风险控制看，反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高、上电浪涌与地弹 必须前置检查；同时要防止 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「Buck 电源树项目 测试计划与红绿记录 字段与判定表」）。建议把两项写成失败注入或反例，并在 idf.py set-target esp32s3 && idf.py build 的复验记录中附上原始输出与结论（D03-new-015）（补充：见「Buck 电源树项目 测试计划与红绿记录 字段与判定表」）。

若本页 buck-power-testplan 的检查结果与预期不一致，按三步处理：保存失败现场 → 对照 STM32G4 参考手册 RM0440 核对版本/章节 → 用 idf.py set-target esp32s3 && idf.py build 构造最小回归断言。修复后在记录 D03-new-015 中写明旧结论、新结论与复查日期。

## 核心操作要点（D03-new-015）

1. **范围与完成定义。** 处理「Buck 电源树项目 测试计划与红绿记录 字段与判定表」时先把完成定义落成可执行条件：空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序，注入输入跌落与输出短路…；改动范围限定在 Buck/LDO 电源树与纹波 的规格、实现、测试与验收证据（D03-new-015），不顺手重构无关模块。 记录 D03-new-015 的对象为 STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040…，范围为 Buck/LDO 电源树与纹波 的规格、实现、测试与验收证据（D03-new-015）。
2. **输入证据与上下文。** 为「Buck 电源树项目 测试计划与红绿记录 字段与判定表」准备证据索引时，先列 STM32G4 参考手册 RM0440 的版本/章节/日期与本地仓库路径，再把 VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步…；开关频率约 500 kHz… 作为必带事实，避免整本手册倾倒进上下文。 本页输入标识 buck-power-testplan，来源锚点 STM32G4 参考手册 RM0440，禁止噪声 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 核对参数时同时记录数值、单位与测试条件：VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步…；开关频率约 500 kHz…；寄存器/配置项按 STM32G4 PWR_CR1/PWR_SCR 与 RCC_CR/PLLCFGR；ESP-IDF 电源管理配置；RP2040 PLL_SYS/PLL_PERIPH… 逐位确认复位值、只读属性与写 1 清除语义（补充：见「Buck 电源树项目 测试计划与红绿记录 字段与判定表」）。 核验口径 D03-new-015：参数 VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步…；开关频率约 500 kHz…；手册依据 STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040…。
4. **执行步骤与复现。** 用 `git diff --stat && git diff --check && idf.py…` 确认起始状态后，仅修改允许目录内文件；每次修改立即运行 `idf.py set-target esp32s3 && idf.py build` 并记录耗时与失败原因，连续两轮不收敛就回到最小复现（补充：见「Buck 电源树项目 测试计划与红绿记录 字段与判定表」）。 步骤记录 D03-new-015：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 「Buck 电源树项目 测试计划与红绿记录 字段与判定表」的通过标准不是“能跑”，而是 空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序，注入输入跌落与输出短路… 可重复复现；涉及硬件时明确区分主机模型验证与上板验证，不得混写。 通过标准（D03-new-015）：空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序，注入输入跌落与输出短路…；证据形态 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（Buck/LDO…（补充：见「Buck 电源树项目 测试计划与红绿记录 字段与判定表」）。
6. **失败模式与纠偏。** 重点检查 反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高、上电浪涌与地弹 与 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件：前者影响功能正确性，后者影响可追溯性与验收有效性，两者都应有对应检查项或测试用例（补充：见「Buck 电源树项目 测试计划与红绿记录 字段与判定表」）。 反例记录（D03-new-015）：反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高、上电浪涌与地弹；次级风险 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「Buck 电源树项目 测试计划与红绿记录 字段与判定表」）。
7. **权限数据与成本边界。** 权限按最小授权处理：只开放完成「Buck 电源树项目 测试计划与红绿记录 字段与判定表」所需的目录、工具与网络端点，写操作与命令执行保留审批，敏感路径与密钥不进入上下文。 边界记录（D03-new-015）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径 评审工时、回归测试时间与代理上下文 token 预算（D03-new-015）（补充：见「Buck 电源树项目 测试计划与红绿记录 字段与判定表」）。
8. **归档复查与迁移。** 跨芯片、SDK、模型或工具版本迁移前，重跑 `idf.py set-target esp32s3 && idf.py build` 与关键边界样例，确认 验收标准逐条可执行，证据映射覆盖 100%，关键寄存器/时序按 STM32G4 PWR/RCC / ESP32-S3 PMU /… 未退化后再切换并保留回滚路径（补充：见「Buck 电源树项目 测试计划与红绿记录 字段与判定表」）。 复查安排（D03-new-015）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040…（补充：见「Buck 电源树项目 测试计划与红绿记录 字段与判定表」）。

### 规格模板：测试计划与红绿记录（D03-new-015）

```yaml
# R04 测试计划与红绿记录（D03-new-015）
test_plan_id: R04-TP-015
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

### Spec→Plan→Tasks→Implement→Verify 与手册核对（D03-new-015）

| 阶段 | 「Buck 电源树项目 测试计划与红绿记录…」产物 | 记录 |
| --- | --- | --- |
| Spec | 规格对象：Buck/LDO 电源树与纹波（STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040 PLL+稳压），手册：STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档… | 记录 D03-new-015 |
| Plan | 先核对 STM32G4 PWR_CR1/PWR_SCR 与 RCC_CR/PLLCFGR；ESP-IDF 电源管理配置；RP2040… 与官方章节/版本，无法核验标待上板/待手册核对 | 记录 D03-new-015 |
| Tasks | 拆成接线/寄存器/时序/测试 4 类小任务，验收命令 `idf.py set-target esp32s3 && idf.py build` | 记录 D03-new-015 |
| Implement | 仅改允许目录，保留 diff、失败日志与版本说明 | 记录 D03-new-015 |
| Verify | 空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序…；人工复核 反馈电阻或前馈电容选错、电感饱和、输入电容 ESR… | 记录 D03-new-015 |

| 寄存器/引脚/时序项 | 官方手册章节与版本（2026-12-16 核对） |
| --- | --- |
| 引脚与复用 | VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步 MOSFET、SW 测试点短地环（D03-new-015） |
| 寄存器/地址/位域 | STM32G4 PWR_CR1/PWR_SCR 与 RCC_CR/PLLCFGR；ESP-IDF 电源管理配置；RP2040 PLL_SYS/PLL_PERIPH 与 VREG 配置（D03-new-015） |
| 时序约束 | 开关频率约 500 kHz、软启动 5 ms、负载瞬态恢复 <200 µs、输出纹波目标 <50 mVpp（按手册与实测条件）（D03-new-015） |
| 手册依据与版本 | STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040 数据手册电源章节；Linux Regulator 文档（D03-new-015） |
| 上板验证状态 | 主机模型/静态核对不等于上板；波形、寄存器读回与电气参数需在目标板复核并归档（D03-new-015） |

## 判定矩阵与证据：Buck 电源树项目 测试计划与红绿…（D03-new-015）

| 检查维度 | 「Buck 电源树项目 测试计划与红绿记录 字段与判定表」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D03-new-015） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D03-new-015） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D03-new-015） |
| 风险样例 | 是否覆盖 反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高… | 反例、日志或测试用例 | 记录 D03-new-015 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D03-new-015 |

## 反例与修正（D03-new-015）

1. **误区（D03-new-015）：** 在「Buck 电源树项目 测试计划与红绿记录 字段与判定表」中把「为 Buck/LDO 电源树与纹波（STM32G4 PWR/RCC /…」当口号，没有写成可执行验收标准（D03-new-015）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET…，留档输出与未覆盖边界。
2. **误区（D03-new-015）：** 处理「Buck 电源树项目 测试计划与红绿记录 字段与判定表」时忽略 反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高… 的触发条件，只按顺利路径测试（D03-new-015）；**纠正：** 为 D03-new-015 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D03-new-015）：** 撰写「Buck 电源树项目 测试计划与红绿记录 字段与判定表」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D03-new-015）；**纠正：** 回到 D03-new-015 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D03-new-015）：** 推进「Buck 电源树项目 测试计划与红绿记录 字段与判定表」时放任范围扩张、密钥进入上下文或无关文件被改写（D03-new-015）；**纠正：** 对 D03-new-015 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D03-new-015）：** 交付「Buck 电源树项目 测试计划与红绿记录 字段与判定表」时只记录成功结果，不保存失败尝试、耗时与成本口径（D03-new-015）；**纠正：** 为 D03-new-015 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收检查清单（D03-new-015）

- [ ] 已写明「Buck 电源树项目 测试计划与红绿记录 字段与判定表」的范围、禁止项与完成定义（D03-new-015）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D03-new-015）（补充：见「Buck 电源树项目 测试计划与红绿记录 字段与判定表」）
- [ ] 已确认关键参数 VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻… 与 STM32G4 PWR/RCC / ESP32-S3 PMU… 实际版本一致（D03-new-015）（补充：见「Buck 电源树项目 测试计划与红绿记录 字段与判定表」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D03-new-015）（补充：见「Buck 电源树项目 测试计划与红绿记录 字段与判定表」）
- [ ] 已为 反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高… 准备失败注入或反例检查（D03-new-015）（补充：见「Buck 电源树项目 测试计划与红绿记录 字段与判定表」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D03-new-015）（补充：见「Buck 电源树项目 测试计划与红绿记录 字段与判定表」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D03-new-015）（补充：见「Buck 电源树项目 测试计划与红绿记录 字段与判定表」）
- [ ] 已将本页与相关 R04 页面互链并在团队模板/记录中归档（D03-new-015）（补充：见「Buck 电源树项目 测试计划与红绿记录 字段与判定表」）

## 关联页面（D03-new-015）

- R04 配套深化页：[r04-deepen-015-buck-power-testplan-nfr-quant.md](r04-deepen-015-buck-power-testplan-nfr-quant.md)
- 同模块关联：[r04-021-motor-encoder-contract.md](r04-021-motor-encoder-contract.md)（补充：见「Buck 电源树项目 测试计划与红绿记录 字段与判定表」）
- 跨模块阅读 D06：[r04-001-adc-unit-tests.md](../d06-ai-testing/r04-001-adc-unit-tests.md)（补充：见「Buck 电源树项目 测试计划与红绿记录 字段与判定表」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「Buck 电源树项目 测试计划与红绿记录 字段与判定表」）

## 来源与核验日期（D03-new-015）

以下来源用于「Buck 电源树项目 测试计划与红绿记录 字段与判定表」口径核对（记录 D03-new-015），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-015）（补充：见「Buck 电源树项目 测试计划与红绿记录 字段与判定表」）
- ESP-IDF ESP32-S3 Sleep Modes 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-015）（补充：见「Buck 电源树项目 测试计划与红绿记录 字段与判定表」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-015）（补充：见「Buck 电源树项目 测试计划与红绿记录 字段与判定表」）
- Linux Kernel Regulator 子系统文档：[https://docs.kernel.org/power/regulator/overview.html](https://docs.kernel.org/power/regulator/overview.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-015）（补充：见「Buck 电源树项目 测试计划与红绿记录 字段与判定表」）
- ADR 官方索引：[https://adr.github.io/](https://adr.github.io/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-015）（补充：见「Buck 电源树项目 测试计划与红绿记录 字段与判定表」）
- Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-015）（补充：见「Buck 电源树项目 测试计划与红绿记录 字段与判定表」）
