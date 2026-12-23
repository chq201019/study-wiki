---
title: "深化：CI 门禁与必过检查——面向Buck 电源树的操作与验收——团队落地与评审清单"
description: "团队落地与评审清单：围绕「CI 门禁与必过检查——面向Buck 电源树的操作与验收」补充 Buck/LDO 电源树与纹波场景的失败证据、对比维度、团队清单与可复现记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d16", "团队流程与治理", "buck-power"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d16-team-governance/r04-003-ci-gates.md"
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 Sleep Modes 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux Kernel Regulator 子系统文档 · https://docs.kernel.org/power/regulator/overview.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "NIST SSDF · https://csrc.nist.gov/projects/ssdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "SLSA 供应链框架 · https://slsa.dev/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# CI 门禁与必过检查——面向Buck 电源树的操作与验收——团队落地与评审清单

「深化：CI 门禁与必过检查——面向Buck 电源树的操作与验收——团队落地与评审清单」不假设读者已记住手册细节，因此把对象 STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040… 的关键寄存器/命令、来源版本与失败样例都写在本页。本页记录 D16-deepen-003：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序…」，核验日期 2026-12-16。

## 对象、参数与验收锚点：深化：CI 门禁与必过检查——面向B…（D16-deepen-003）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040 PLL+稳压（Buck/LDO 电源树与纹波） · 记录 D16-deepen-003 |
| 主题焦点 | 团队落地与评审清单：围绕「CI 门禁与必过检查——面向Buck 电源树的操作与验收」补充 Buck/LDO 电源树与纹波场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D16-deepen-003 |
| 关键参数/锚点 | VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步…；开关频率约 500 kHz、软启动 5 ms、负载瞬态恢复 <200 µs、输出纹波目标…；记录 D16-deepen-003 · 记录 D16-deepen-003 |
| 寄存器/事实/环境 | STM32G4 PWR_CR1/PWR_SCR 与 RCC_CR/PLLCFGR；ESP-IDF 电源管理配置；RP2040 PLL_SYS/PLL_PERIPH 与 VREG 配置；手册依据：STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040… · 记录 D16-deepen-003 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D16-deepen-003 |
| 验收指标 | 空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序，注入输入跌落与输出短路；证据可追溯到需求编号与官方手册章节（D16-deepen-003） · 记录 D16-deepen-003 |
| 适用版本/核验日期 | STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040 数据手册电源章节；Linux…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D16-deepen-003 |

## 数据与来源事实（D16-deepen-003）

- **事实 1：** Buck 占空比近似 D=Vout/(Vin×η)，500 kHz 开关频率对应周期 2 µs（D16-deepen-003）（补充：见「深化：CI 门禁与必过检查——面向Buck 电源树的操作与验收——团队落地与评审清单」）
- **事实 2：** 软启动目标 5 ms，可限制输入浪涌电流与输出过冲（D16-deepen-003）（补充：见「深化：CI 门禁与必过检查——面向Buck 电源树的操作与验收——团队落地与评审清单」）
- **事实 3：** 输出纹波目标 <50 mVpp，需用短地弹簧与 20 MHz 带宽限制测量并记录条件（D16-deepen-003）（补充：见「深化：CI 门禁与必过检查——面向Buck 电源树的操作与验收——团队落地与评审清单」）
- **事实 4：** 反馈分压电阻选 1% 精度并核算静态功耗，前馈电容按环路稳定性验证（D16-deepen-003）（补充：见「深化：CI 门禁与必过检查——面向Buck 电源树的操作与验收——团队落地与评审清单」）
- **事实 5：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、ESP-IDF v5.x、RP2040 数据手册与 Linux 6.x 文档（D16-deepen-003）（补充：见「深化：CI 门禁与必过检查——面向Buck 电源树的操作与验收——团队落地与评审清单」）
- **事实 6：** STM32G4 PWR_CR1 控制调压器输出档位与低功耗模式，PWR_SCR 提供状态标志（D16-deepen-003）（补充：见「深化：CI 门禁与必过检查——面向Buck 电源树的操作与验收——团队落地与评审清单」）
- **事实 7：** STM32G4 RCC_CR/PLLCFGR 配置 HSE/HSI、PLL 倍频与系统时钟源（D16-deepen-003）（补充：见「深化：CI 门禁与必过检查——面向Buck 电源树的操作与验收——团队落地与评审清单」）
- **事实 8：** ESP-IDF Sleep Modes 文档列出 Active/Modem-sleep/Light-sleep/Deep-sleep 模式与唤醒源（D16-deepen-003）（补充：见「深化：CI 门禁与必过检查——面向Buck 电源树的操作与验收——团队落地与评审清单」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 2379/4095、Vref 3300 mV 换算约 1917 mV；PWM 周期 3475 tick、占空比 167‰ 对应比较值 580（D16-deepen-003）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D16-deepen-003）（补充：见「深化：CI 门禁与必过检查——面向Buck 电源树的操作与验收——团队落地与评审清单」）

## 场景拆解与适用边界：深化：CI 门禁与必过检查——面向B…（D16-deepen-003）

用「深化：CI 门禁与必过检查——面向Buck 电源树的操作与验收——团队落地与评审清单」完成一次闭环交付，需要同时照顾参数正确、证据可追溯与权限可控；下面按这三点组织内容。

本页 ci-gates-team 强调证据层级：编译通过不等于测试通过，主机模型通过也不等于上板通过；涉及团队落地与评审清单：围绕「CI 门禁与必过检查——面向Buck 电源树的操作与验收」补充… 的寄存器、时序或电气参数必须回到 STM32G4 参考手册 RM0440 核对并标注验证方式（D16-deepen-003）。

记录 D16-deepen-003 的复核提示：把 STM32G4 参考手册 RM0440 的章节号、本地命令输出与失败样本放进同一证据目录；涉及团队落地与评审清单：围绕「CI 门禁与必过检查——面向Buck 电源树的操作与验收」补充… 的判断写清输入、预期、实测和差异，便于另一位工程师复现 ci-gates-team。

## 方法要点（8 条）（D16-deepen-003）

1. **范围与完成定义。** 把「深化：CI 门禁与必过检查——面向Buck 电源树的操作与验收——团队落地与评审清单」当作一次可回滚的小工程：目标、禁止项与回滚点先写入任务卡，再启动任何命令或补丁。记录 D16-deepen-003 的对象为 STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040…，范围为 Buck/LDO 电源树与纹波的规格、实现、测试与验收证据（D16-deepen-003）。
2. **输入证据与上下文。** 为「深化：CI 门禁与必过检查——面向Buck 电源树的操作与验收——团队落地与评审清单」准备证据索引时，先列 STM32G4 参考手册 RM0440 的版本/章节/日期与本地仓库路径，再把 VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步…；开关频率约 500 kHz… 作为必带事实，避免整本手册倾倒进上下文。本页输入标识 ci-gates-team，来源锚点 STM32G4 参考手册 RM0440，禁止噪声未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 把「深化：CI 门禁与必过检查——面向Buck 电源树的操作与验收——团队落地与评审清单」的易变事实（价格、版本、寄存器、API、库行为）全部标注核验日期 2026-12-16 与适用版本，禁止把某一时点信息写成永久结论。核验口径 D16-deepen-003：参数 VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步…；开关频率约 500 kHz…；手册依据 STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040…。
4. **执行步骤与复现。** 用 `git diff --stat && git diff --check && idf.py…` 确认起始状态后，仅修改允许目录内文件；每次修改立即运行 `idf.py set-target esp32s3 && idf.py build` 并记录耗时与失败原因，连续两轮不收敛就回到最小复现（补充：见「深化：CI 门禁与必过检查——面向Buck 电源树的操作与验收——团队落地与评审清单」）。步骤记录 D16-deepen-003：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 「深化：CI 门禁与必过检查——面向Buck 电源树的操作与验收——团队落地与评审清单」的通过标准不是“能跑”，而是空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序，注入输入跌落与输出短路… 可重复复现；涉及硬件时明确区分主机模型验证与上板验证，不得混写。通过标准（D16-deepen-003）：空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序，注入输入跌落与输出短路…；证据形态规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（Buck/LDO…（补充：见「深化：CI 门禁与必过检查——面向Buck 电源树的操作与验收——团队落地与评审清单」）。
6. **失败模式与纠偏。** 最常见失误是把反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高、上电浪涌与地弹当成小问题跳过，结果在 STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040… 上表现为间歇性故障、重复返工或无法复现的回归；把它写成反例与失败注入（补充：见「深化：CI 门禁与必过检查——面向Buck 电源树的操作与验收——团队落地与评审清单」）。反例记录（D16-deepen-003）：反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高、上电浪涌与地弹；次级风险规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「深化：CI 门禁与必过检查——面向Buck 电源树的操作与验收——团队落地与评审清单」）。
7. **权限数据与成本边界。** 权限按最小授权处理：只开放完成「深化：CI 门禁与必过检查——面向Buck 电源树的操作与验收——团队落地与评审清单」所需的目录、工具与网络端点，写操作与命令执行保留审批，敏感路径与密钥不进入上下文。边界记录（D16-deepen-003）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径评审工时、回归测试时间与代理上下文 token 预算（D16-deepen-003）（补充：见「深化：CI 门禁与必过检查——面向Buck 电源树的操作与验收——团队落地与评审清单」）。
8. **归档复查与迁移。** 复盘时保留成功路径、失败尝试与返工轮数，统计人工耗时与证据完整率，用趋势而非单次印象判断改进（补充：见「深化：CI 门禁与必过检查——面向Buck 电源树的操作与验收——团队落地与评审清单」）。复查安排（D16-deepen-003）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040…（补充：见「深化：CI 门禁与必过检查——面向Buck 电源树的操作与验收——团队落地与评审清单」）。

### 团队规则、所有权与门禁（D16-deepen-003）

```yaml
#  团队规则示例（D16-deepen-003）
project_rules:
  agents_md:
    - "先读规格与官方来源，再改代码；一次只改一个目标"
    - "禁止提交密钥、生成二进制与越界重构"
  ownership:
    hardware_drivers: ["@firmware-owner", "@reviewer-2"]
    ci_config: ["@infra-owner"]
  gates:
    - name: build_and_test
      command: "idf.py set-target esp32s3 && idf.py build"
      on_failure: block_merge
    - name: secret_scan
      fail_on_findings: true
    - name: evidence_check
      require: [command_output, diff_summary, risk_review]
  review_sla_hours: 27
```

| 治理对象 | 负责人角色 | 门禁/检查 | 证据（D16-deepen-003） |
| --- | --- | --- | --- |
| 提示/规则文件 | @team-lead | 变更评审+版本号 | 记录 D16-deepen-003 |
| 硬件驱动 | @firmware-owner | 实测+上板证据 | 评审记录 |
| CI 门禁 | @infra-owner | 构建/测试/密钥扫描 | 流水线日志 |
| 成本与配额 | @budget-owner | 月度对账 | 记录 D16-deepen-003 |

## 风险与证据矩阵：深化：CI 门禁与必过检查——面向B…（D16-deepen-003）

| 检查维度 | 「深化：CI 门禁与必过检查——面向Buck…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D16-deepen-003） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D16-deepen-003） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D16-deepen-003） |
| 风险样例 | 是否覆盖反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高… | 反例、日志或测试用例 | 记录 D16-deepen-003 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D16-deepen-003 |

## 反例与修正（D16-deepen-003）

1. **误区（D16-deepen-003）：** 在「深化：CI 门禁与必过检查——面向Buck…」中把「团队落地与评审清单：围绕「CI 门禁与必过检查——面向Buck…」当口号，没有写成可执行验收标准（D16-deepen-003）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET…，留档输出与未覆盖边界。
2. **误区（D16-deepen-003）：** 处理「深化：CI 门禁与必过检查——面向Buck…」时忽略反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高… 的触发条件，只按顺利路径测试（D16-deepen-003）；**纠正：** 为 D16-deepen-003 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D16-deepen-003）：** 撰写「深化：CI 门禁与必过检查——面向Buck…」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D16-deepen-003）；**纠正：** 回到 D16-deepen-003 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D16-deepen-003）：** 推进「深化：CI 门禁与必过检查——面向Buck…」时放任范围扩张、密钥进入上下文或无关文件被改写（D16-deepen-003）；**纠正：** 对 D16-deepen-003 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D16-deepen-003）：** 交付「深化：CI 门禁与必过检查——面向Buck…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D16-deepen-003）；**纠正：** 为 D16-deepen-003 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 放行检查（D16-deepen-003）

- [ ] 已写明「深化：CI 门禁与必过检查——面向Buck 电源树的操作与验收——团队落地与…」的范围、禁止项与完成定义（D16-deepen-003）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D16-deepen-003）（补充：见「深化：CI 门禁与必过检查——面向Buck 电源树的操作与验收——团队落地与评审清单」）
- [ ] 已确认关键参数 VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻… 与 STM32G4 PWR/RCC / ESP32-S3 PMU… 实际版本一致（D16-deepen-003）（补充：见「深化：CI 门禁与必过检查——面向Buck 电源树的操作与验收——团队落地与评审清单」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D16-deepen-003）（补充：见「深化：CI 门禁与必过检查——面向Buck 电源树的操作与验收——团队落地与评审清单」）
- [ ] 已为反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高… 准备失败注入或反例检查（D16-deepen-003）（补充：见「深化：CI 门禁与必过检查——面向Buck 电源树的操作与验收——团队落地与评审清单」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D16-deepen-003）（补充：见「深化：CI 门禁与必过检查——面向Buck 电源树的操作与验收——团队落地与评审清单」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D16-deepen-003）（补充：见「深化：CI 门禁与必过检查——面向Buck 电源树的操作与验收——团队落地与评审清单」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D16-deepen-003）（补充：见「深化：CI 门禁与必过检查——面向Buck 电源树的操作与验收——团队落地与评审清单」）

## 关联阅读（D16-deepen-003）

- 基础页：[r04-003-ci-gates.md](r04-003-ci-gates.md)
- 同模块关联：[r04-deepen-006-team-metrics-checklist.md](r04-deepen-006-team-metrics-checklist.md)
- 跨模块阅读 D19：[r04-001-benchmark-taskset.md](../d19-evaluation-improvement/r04-001-benchmark-taskset.md)（补充：见「深化：CI 门禁与必过检查——面向Buck 电源树的操作与验收——团队落地与评审清单」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：CI 门禁与必过检查——面向Buck 电源树的操作与验收——团队落地与评审清单」）

## 来源与核验日期（D16-deepen-003）

以下来源用于「深化：CI 门禁与必过检查——面向Buck…」口径核对（记录 D16-deepen-003），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-deepen-003）（补充：见「深化：CI 门禁与必过检查——面向Buck 电源树的操作与验收——团队落地与评审清单」）
- ESP-IDF ESP32-S3 Sleep Modes 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-deepen-003）（补充：见「深化：CI 门禁与必过检查——面向Buck 电源树的操作与验收——团队落地与评审清单」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-deepen-003）（补充：见「深化：CI 门禁与必过检查——面向Buck 电源树的操作与验收——团队落地与评审清单」）
- Linux Kernel Regulator 子系统文档：[https://docs.kernel.org/power/regulator/overview.html](https://docs.kernel.org/power/regulator/overview.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-deepen-003）（补充：见「深化：CI 门禁与必过检查——面向Buck 电源树的操作与验收——团队落地与评审清单」）
- NIST SSDF：[https://csrc.nist.gov/projects/ssdf](https://csrc.nist.gov/projects/ssdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-deepen-003）
- SLSA 供应链框架：[https://slsa.dev/](https://slsa.dev/)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-deepen-003）（补充：见「深化：CI 门禁与必过检查——面向Buck 电源树的操作与验收——团队落地与评审清单」）

---

**上一篇**：[上电时序与低功耗唤醒场景下的任务拆分与交接格式——跨工具对比](./r04-deepen-002-task-handoff-cross-tool.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[专题：权限分级与审批（电机编码器）——实测数据与验证记录](./r04-deepen-004-permission-tiers-measured-note.md)
