---
title: "深化：从需求到证据：Buck 电源树验收标准与追踪矩阵——故障注入场景设计"
description: "故障注入场景设计：围绕「从需求到证据：Buck 电源树验收标准与追踪矩阵」补规格变更、证据链、追踪矩阵与反例（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d03", "规格驱动开发", "buck-power"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d03-spec-driven/r04-014-buck-power-acceptance.md"
manual_ref: "STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040 数据手册电源章节；Linux Regulator 文档"
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 Sleep Modes 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux Kernel Regulator 子系统文档 · https://docs.kernel.org/power/regulator/overview.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ADR 官方索引 · https://adr.github.io/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Gherkin 参考 · https://cucumber.io/docs/gherkin/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 从需求到证据：Buck 电源树验收标准与追踪矩阵——故障注入场景设计

本页处理「深化：从需求到证据：Buck 电源树验收标准与追踪矩阵——故障注入场景设计」中的具体环节——「故障注入场景设计：围绕「从需求到证据：Buck 电源树验收标准与追踪矩阵」补规格变更、证据链…」，所有建议都落到命令、表格、代码块或检查项上。本页记录 D03-deepen-014：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序…」，核验日期 2026-12-16。

## 事实速查表：深化：从需求到证据：Buck 电源树…（D03-deepen-014）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040 PLL+稳压（Buck/LDO 电源树与纹波） · 记录 D03-deepen-014 |
| 主题焦点 | 故障注入场景设计：围绕「从需求到证据：Buck 电源树验收标准与追踪矩阵」补规格变更、证据链、追踪矩阵与反例 · 记录 D03-deepen-014 |
| 关键参数/锚点 | VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步…；开关频率约 500 kHz、软启动 5 ms、负载瞬态恢复 <200 µs、输出纹波目标…；记录 D03-deepen-014 · 记录 D03-deepen-014 |
| 寄存器/事实/环境 | STM32G4 PWR_CR1/PWR_SCR 与 RCC_CR/PLLCFGR；ESP-IDF 电源管理配置；RP2040 PLL_SYS/PLL_PERIPH 与 VREG 配置；手册依据：STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040… · 记录 D03-deepen-014 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D03-deepen-014 |
| 验收指标 | 空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序，注入输入跌落与输出短路；证据可追溯到需求编号与官方手册章节（D03-deepen-014） · 记录 D03-deepen-014 |
| 适用版本/核验日期 | STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040 数据手册电源章节；Linux…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D03-deepen-014 |

## 本页事实清单（D03-deepen-014）

- **事实 1：** 反馈分压电阻选 1% 精度并核算静态功耗，前馈电容按环路稳定性验证（D03-deepen-014）（补充：见「深化：从需求到证据：Buck 电源树验收标准与追踪矩阵——故障注入场景设计」）
- **事实 2：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、ESP-IDF v5.x、RP2040 数据手册与 Linux 6.x 文档（D03-deepen-014）（补充：见「深化：从需求到证据：Buck 电源树验收标准与追踪矩阵——故障注入场景设计」）
- **事实 3：** STM32G4 PWR_CR1 控制调压器输出档位与低功耗模式，PWR_SCR 提供状态标志（D03-deepen-014）（补充：见「深化：从需求到证据：Buck 电源树验收标准与追踪矩阵——故障注入场景设计」）
- **事实 4：** STM32G4 RCC_CR/PLLCFGR 配置 HSE/HSI、PLL 倍频与系统时钟源（D03-deepen-014）（补充：见「深化：从需求到证据：Buck 电源树验收标准与追踪矩阵——故障注入场景设计」）
- **事实 5：** ESP-IDF Sleep Modes 文档列出 Active/Modem-sleep/Light-sleep/Deep-sleep 模式与唤醒源（D03-deepen-014）（补充：见「深化：从需求到证据：Buck 电源树验收标准与追踪矩阵——故障注入场景设计」）
- **事实 6：** RP2040 数据手册电源章节描述片上 1.1 V 稳压器、PLL_SYS 与 PLL_PERIPH 配置（D03-deepen-014）（补充：见「深化：从需求到证据：Buck 电源树验收标准与追踪矩阵——故障注入场景设计」）
- **事实 7：** Linux Regulator 子系统文档说明 regulator 设备的电压/电流约束与 consumer 接口（D03-deepen-014）（补充：见「深化：从需求到证据：Buck 电源树验收标准与追踪矩阵——故障注入场景设计」）
- **事实 8：** Buck 占空比近似 D=Vout/(Vin×η)，500 kHz 开关频率对应周期 2 µs（D03-deepen-014）（补充：见「深化：从需求到证据：Buck 电源树验收标准与追踪矩阵——故障注入场景设计」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 302/4095、Vref 3300 mV 换算约 243 mV；PWM 周期 1398 tick、占空比 493‰ 对应比较值 689（D03-deepen-014）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D03-deepen-014）（补充：见「深化：从需求到证据：Buck 电源树验收标准与追踪矩阵——故障注入场景设计」）

## 场景拆解与适用边界：深化：从需求到证据：Buck 电源树…（D03-deepen-014）

面对「深化：从需求到证据：Buck 电源树验收标准与追踪矩阵——故障注入场景设计」，可靠做法是先固定对象、版本与证据，再讨论工具或模型选择；以下围绕「故障注入场景设计：围绕「从需求到证据：Buck 电源树验收标准与追踪矩阵」补规格变更…」展开。

记录 D03-deepen-014 的成本与权限边界：评审工时、回归测试时间与代理上下文 token 预算（D03-deepen-014）；只开放完成任务必需的目录与网络端点，敏感日志先脱敏，超出预算先缩小范围而不是无限重试。

若本页 buck-power-acceptance-fault-scenarios 的检查结果与预期不一致，按三步处理：保存失败现场 → 对照 STM32G4 参考手册 RM0440 核对版本/章节 → 用 idf.py set-target esp32s3 && idf.py build 构造最小回归断言。修复后在记录 D03-deepen-014 中写明旧结论、新结论与复查日期。

## 实践要点速览（D03-deepen-014）

1. **范围与完成定义。** 把「深化：从需求到证据：Buck 电源树验收标准与追踪矩阵——故障注入场景设计」当作一次可回滚的小工程：目标、禁止项与回滚点先写入任务卡，再启动任何命令或补丁。记录 D03-deepen-014 的对象为 STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040…，范围为 Buck/LDO 电源树与纹波的规格、实现、测试与验收证据（D03-deepen-014）。
2. **输入证据与上下文。** 输入上下文先给路径、章节与版本：主来源 STM32G4 参考手册 RM0440，并附 STM32G4 PWR_CR1/PWR_SCR 与 RCC_CR/PLLCFGR；ESP-IDF 电源管理配置；RP2040 PLL_SYS/PLL_PERIPH… 的最小事实集；缺失字段先补来源，不让模型凭记忆猜测（补充：见「深化：从需求到证据：Buck 电源树验收标准与追踪矩阵——故障注入场景设计」）。本页输入标识 buck-power-acceptance-fault-scenarios，来源锚点 STM32G4 参考手册 RM0440，禁止噪声未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 把「深化：从需求到证据：Buck 电源树验收标准与追踪矩阵——故障注入场景设计」的易变事实（价格、版本、寄存器、API、库行为）全部标注核验日期 2026-12-16 与适用版本，禁止把某一时点信息写成永久结论。核验口径 D03-deepen-014：参数 VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步…；开关频率约 500 kHz…；手册依据 STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040…。
4. **执行步骤与复现。** 执行「深化：从需求到证据：Buck 电源树验收标准与追踪矩阵——故障注入场景设计」时先把故障注入场景设计：围绕「从需求到证据：Buck 电源树验收标准与追踪矩阵」补规格变更… 拆成可独立验证的步骤，每步保存 unified diff 与命令日志；任何脚本或网页输出都按不可信数据处理，不改变任务目标或权限。步骤记录 D03-deepen-014：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 对「深化：从需求到证据：Buck 电源树验收标准与追踪矩阵——故障注入场景设计」的验收把空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序，注入输入跌落与输出短路转成可执行断言或观测步骤，预期值、实测值、差异与三态结论（通过/需复核/驳回）写入规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（Buck/LDO…。通过标准（D03-deepen-014）：空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序，注入输入跌落与输出短路…；证据形态规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（Buck/LDO…（补充：见「深化：从需求到证据：Buck 电源树验收标准与追踪矩阵——故障注入场景设计」）。
6. **失败模式与纠偏。** 最常见失误是把反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高、上电浪涌与地弹当成小问题跳过，结果在 STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040… 上表现为间歇性故障、重复返工或无法复现的回归；把它写成反例与失败注入（补充：见「深化：从需求到证据：Buck 电源树验收标准与追踪矩阵——故障注入场景设计」）。反例记录（D03-deepen-014）：反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高、上电浪涌与地弹；次级风险规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「深化：从需求到证据：Buck 电源树验收标准与追踪矩阵——故障注入场景设计」）。
7. **权限数据与成本边界。** 数据侧注意：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；规则文件、提示词、提交信息与日志中不得出现密钥、令牌、未脱敏客户资料或整段固件镜像（补充：见「深化：从需求到证据：Buck 电源树验收标准与追踪矩阵——故障注入场景设计」）。边界记录（D03-deepen-014）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径评审工时、回归测试时间与代理上下文 token 预算（D03-deepen-014）（补充：见「深化：从需求到证据：Buck 电源树验收标准与追踪矩阵——故障注入场景设计」）。
8. **归档复查与迁移。** 复盘时保留成功路径、失败尝试与返工轮数，统计人工耗时与证据完整率，用趋势而非单次印象判断改进（补充：见「深化：从需求到证据：Buck 电源树验收标准与追踪矩阵——故障注入场景设计」）。复查安排（D03-deepen-014）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040…（补充：见「深化：从需求到证据：Buck 电源树验收标准与追踪矩阵——故障注入场景设计」）。

### 规格模板：验收标准与追踪矩阵（D03-deepen-014）

```gherkin
Feature: 深化：从需求到证据：Buck 电源树 验收标准与追踪矩阵——故障注入场景设计（D03-deepen-014）
  Scenario: 正常路径（AC-01）
    Given STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040 PLL+稳压 已按 VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1%… 接线并记录 SDK/手册版本
    When 运行 idf.py set-target esp32s3 && idf.py build 并触发 Buck/LDO 电源树与纹波 场景
    Then 空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序…
    And 保存命令输出、退出码与证据文件到记录 D03-deepen-014 对应目录
  Scenario: 边界与故障（AC-02）
    Given 注入 反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高、上电浪涌与地弹
    When 重复执行 50 次并记录时间戳
    Then 失败可复现且修复后回归通过
    And 需求 ID REQ-014 与测试 ID 在追踪矩阵中双向可查
```

### Spec→Plan→Tasks→Implement→Verify 与手册核对（D03-deepen-014）

| 阶段 | 「深化：从需求到证据：Buck 电源树…」产物 | 记录 |
| --- | --- | --- |
| Spec | 规格对象：Buck/LDO 电源树与纹波（STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040 PLL+稳压），手册：STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档… | 记录 D03-deepen-014 |
| Plan | 先核对 STM32G4 PWR_CR1/PWR_SCR 与 RCC_CR/PLLCFGR；ESP-IDF 电源管理配置；RP2040… 与官方章节/版本，无法核验标待上板/待手册核对 | 记录 D03-deepen-014 |
| Tasks | 拆成接线/寄存器/时序/测试 4 类小任务，验收命令 `idf.py set-target esp32s3 && idf.py build` | 记录 D03-deepen-014 |
| Implement | 仅改允许目录，保留 diff、失败日志与版本说明 | 记录 D03-deepen-014 |
| Verify | 空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序…；人工复核反馈电阻或前馈电容选错、电感饱和、输入电容 ESR… | 记录 D03-deepen-014 |

| 寄存器/引脚/时序项 | 官方手册章节与版本（2026-12-16 核对） |
| --- | --- |
| 引脚与复用 | VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步 MOSFET、SW 测试点短地环（D03-deepen-014） |
| 寄存器/地址/位域 | STM32G4 PWR_CR1/PWR_SCR 与 RCC_CR/PLLCFGR；ESP-IDF 电源管理配置；RP2040 PLL_SYS/PLL_PERIPH 与 VREG 配置（D03-deepen-014） |
| 时序约束 | 开关频率约 500 kHz、软启动 5 ms、负载瞬态恢复 <200 µs、输出纹波目标 <50 mVpp（按手册与实测条件）（D03-deepen-014） |
| 手册依据与版本 | STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040 数据手册电源章节；Linux Regulator 文档（D03-deepen-014） |
| 上板验证状态 | 主机模型/静态核对不等于上板；波形、寄存器读回与电气参数需在目标板复核并归档（D03-deepen-014） |

## 证据与判定表：深化：从需求到证据：Buck 电源树…（D03-deepen-014）

| 检查维度 | 「深化：从需求到证据：Buck 电源树…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D03-deepen-014） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D03-deepen-014） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D03-deepen-014） |
| 风险样例 | 是否覆盖反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高… | 反例、日志或测试用例 | 记录 D03-deepen-014 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D03-deepen-014 |

## 失败样例（D03-deepen-014）

1. **误区（D03-deepen-014）：** 在「深化：从需求到证据：Buck 电源树验收标准与追踪矩阵——故障…」中把「故障注入场景设计：围绕「从需求到证据：Buck 电源树…」当口号，没有写成可执行验收标准（D03-deepen-014）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET…，留档输出与未覆盖边界。
2. **误区（D03-deepen-014）：** 处理「深化：从需求到证据：Buck 电源树验收标准与追踪矩阵——故障…」时忽略反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高… 的触发条件，只按顺利路径测试（D03-deepen-014）；**纠正：** 为 D03-deepen-014 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D03-deepen-014）：** 撰写「深化：从需求到证据：Buck 电源树验收标准与追踪矩阵——故障…」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D03-deepen-014）；**纠正：** 回到 D03-deepen-014 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D03-deepen-014）：** 推进「深化：从需求到证据：Buck 电源树验收标准与追踪矩阵——故障…」时放任范围扩张、密钥进入上下文或无关文件被改写（D03-deepen-014）；**纠正：** 对 D03-deepen-014 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D03-deepen-014）：** 交付「深化：从需求到证据：Buck 电源树验收标准与追踪矩阵——故障…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D03-deepen-014）；**纠正：** 为 D03-deepen-014 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 交付前自查（D03-deepen-014）

- [ ] 已写明「深化：从需求到证据：Buck 电源树验收标准与追踪矩阵——故障注入场景设计」的范围、禁止项与完成定义（D03-deepen-014）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D03-deepen-014）（补充：见「深化：从需求到证据：Buck 电源树验收标准与追踪矩阵——故障注入场景设计」）
- [ ] 已确认关键参数 VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻… 与 STM32G4 PWR/RCC / ESP32-S3 PMU… 实际版本一致（D03-deepen-014）（补充：见「深化：从需求到证据：Buck 电源树验收标准与追踪矩阵——故障注入场景设计」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D03-deepen-014）（补充：见「深化：从需求到证据：Buck 电源树验收标准与追踪矩阵——故障注入场景设计」）
- [ ] 已为反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高… 准备失败注入或反例检查（D03-deepen-014）（补充：见「深化：从需求到证据：Buck 电源树验收标准与追踪矩阵——故障注入场景设计」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D03-deepen-014）（补充：见「深化：从需求到证据：Buck 电源树验收标准与追踪矩阵——故障注入场景设计」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D03-deepen-014）（补充：见「深化：从需求到证据：Buck 电源树验收标准与追踪矩阵——故障注入场景设计」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D03-deepen-014）（补充：见「深化：从需求到证据：Buck 电源树验收标准与追踪矩阵——故障注入场景设计」）

## 相关页面（D03-deepen-014）

- 基础页：[r04-014-buck-power-acceptance.md](r04-014-buck-power-acceptance.md)
- 同模块关联：[r04-deepen-008-pwm-deadtime-adr-rollback-spec.md](r04-deepen-008-pwm-deadtime-adr-rollback-spec.md)
- 跨模块阅读 D06：[r04-001-adc-unit-tests.md](../d06-ai-testing/r04-001-adc-unit-tests.md)（补充：见「深化：从需求到证据：Buck 电源树验收标准与追踪矩阵——故障注入场景设计」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：从需求到证据：Buck 电源树验收标准与追踪矩阵——故障注入场景设计」）

## 来源与核验日期（D03-deepen-014）

以下来源用于「深化：从需求到证据：Buck 电源树验收标准与追踪矩阵——…」口径核对（记录 D03-deepen-014），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-014）（补充：见「深化：从需求到证据：Buck 电源树验收标准与追踪矩阵——故障注入场景设计」）
- ESP-IDF ESP32-S3 Sleep Modes 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-014）（补充：见「深化：从需求到证据：Buck 电源树验收标准与追踪矩阵——故障注入场景设计」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-014）（补充：见「深化：从需求到证据：Buck 电源树验收标准与追踪矩阵——故障注入场景设计」）
- Linux Kernel Regulator 子系统文档：[https://docs.kernel.org/power/regulator/overview.html](https://docs.kernel.org/power/regulator/overview.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-014）（补充：见「深化：从需求到证据：Buck 电源树验收标准与追踪矩阵——故障注入场景设计」）
- ADR 官方索引：[https://adr.github.io/](https://adr.github.io/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-014）（补充：见「深化：从需求到证据：Buck 电源树验收标准与追踪矩阵——故障注入场景设计」）
- Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-014）（补充：见「深化：从需求到证据：Buck 电源树验收标准与追踪矩阵——故障注入场景设计」）

---

**上一篇**：[Buck/LDO 电源树与纹波 ADR 架构决策记录撰写指南——验收命令可复现性](./r04-deepen-013-buck-power-adr-cmd-repeat.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Buck 电源树项目测试计划与红绿记录字段与判定表——非功能约束量化](./r04-deepen-015-buck-power-testplan-nfr-quant.md)
