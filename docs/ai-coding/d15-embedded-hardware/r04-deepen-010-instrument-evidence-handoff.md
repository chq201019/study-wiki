---
title: "深化：Buck 电源树项目示波器/逻辑分析仪协作取证指南——交接与知识库归档"
description: "交接与知识库归档：围绕「Buck 电源树项目示波器/逻辑分析仪协作取证指南」补充 Buck/LDO 电源树与纹波场景的失败证据、对比维度、团队清单与可复现记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d15", "嵌入式与硬件开发场景", "buck-power"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d15-embedded-hardware/r04-010-instrument-evidence.md"
manual_ref: "STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040 数据手册电源章节；Linux Regulator 文档"
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 Sleep Modes 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux Kernel Regulator 子系统文档 · https://docs.kernel.org/power/regulator/overview.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Buck 电源树项目示波器/逻辑分析仪协作取证指南——交接与知识库归档

本页从工程落地角度拆解「深化：Buck 电源树项目示波器/逻辑分析仪协作取证指南——交接与知识库归档」，把「交接与知识库归档：围绕「Buck 电源树项目示波器/逻辑分析仪协作取证指南」补充 Buck/LDO…」转成可执行的输入、动作、产物与证据，覆盖 STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040…。本页记录 D15-deepen-010：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序…」，核验日期 2026-12-16。

## 事实速查表：深化：Buck 电源树项目示波器…（D15-deepen-010）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040 PLL+稳压（Buck/LDO 电源树与纹波） · 记录 D15-deepen-010 |
| 主题焦点 | 交接与知识库归档：围绕「Buck 电源树项目示波器/逻辑分析仪协作取证指南」补充 Buck/LDO 电源树与纹波场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D15-deepen-010 |
| 关键参数/锚点 | VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步…；开关频率约 500 kHz、软启动 5 ms、负载瞬态恢复 <200 µs、输出纹波目标…；记录 D15-deepen-010 · 记录 D15-deepen-010 |
| 寄存器/事实/环境 | STM32G4 PWR_CR1/PWR_SCR 与 RCC_CR/PLLCFGR；ESP-IDF 电源管理配置；RP2040 PLL_SYS/PLL_PERIPH 与 VREG 配置；手册依据：STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040… · 记录 D15-deepen-010 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D15-deepen-010 |
| 验收指标 | 空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序，注入输入跌落与输出短路；证据可追溯到需求编号与官方手册章节（D15-deepen-010） · 记录 D15-deepen-010 |
| 适用版本/核验日期 | STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040 数据手册电源章节；Linux…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D15-deepen-010 |

## 本页事实清单（D15-deepen-010）

- **事实 1：** Buck 占空比近似 D=Vout/(Vin×η)，500 kHz 开关频率对应周期 2 µs（D15-deepen-010）（补充：见「深化：Buck 电源树项目示波器/逻辑分析仪协作取证指南——交接与知识库归档」）
- **事实 2：** 软启动目标 5 ms，可限制输入浪涌电流与输出过冲（D15-deepen-010）（补充：见「深化：Buck 电源树项目示波器/逻辑分析仪协作取证指南——交接与知识库归档」）
- **事实 3：** 输出纹波目标 <50 mVpp，需用短地弹簧与 20 MHz 带宽限制测量并记录条件（D15-deepen-010）（补充：见「深化：Buck 电源树项目示波器/逻辑分析仪协作取证指南——交接与知识库归档」）
- **事实 4：** 反馈分压电阻选 1% 精度并核算静态功耗，前馈电容按环路稳定性验证（D15-deepen-010）（补充：见「深化：Buck 电源树项目示波器/逻辑分析仪协作取证指南——交接与知识库归档」）
- **事实 5：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、ESP-IDF v5.x、RP2040 数据手册与 Linux 6.x 文档（D15-deepen-010）（补充：见「深化：Buck 电源树项目示波器/逻辑分析仪协作取证指南——交接与知识库归档」）
- **事实 6：** STM32G4 PWR_CR1 控制调压器输出档位与低功耗模式，PWR_SCR 提供状态标志（D15-deepen-010）（补充：见「深化：Buck 电源树项目示波器/逻辑分析仪协作取证指南——交接与知识库归档」）
- **事实 7：** STM32G4 RCC_CR/PLLCFGR 配置 HSE/HSI、PLL 倍频与系统时钟源（D15-deepen-010）（补充：见「深化：Buck 电源树项目示波器/逻辑分析仪协作取证指南——交接与知识库归档」）
- **事实 8：** ESP-IDF Sleep Modes 文档列出 Active/Modem-sleep/Light-sleep/Deep-sleep 模式与唤醒源（D15-deepen-010）（补充：见「深化：Buck 电源树项目示波器/逻辑分析仪协作取证指南——交接与知识库归档」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 2049/4095、Vref 3300 mV 换算约 1651 mV；PWM 周期 3145 tick、占空比 638‰ 对应比较值 2007（D15-deepen-010）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D15-deepen-010）（补充：见「深化：Buck 电源树项目示波器/逻辑分析仪协作取证指南——交接与知识库归档」）

## 场景拆解与适用边界：深化：Buck 电源树项目示波器…（D15-deepen-010）

把「深化：Buck 电源树项目示波器/逻辑分析仪协作取证指南——交接与知识库归档」当作一个可复跑的小工程来读：先固定版本和来源，再执行示例并用清单验收。

团队复用时，把 instrument-evidence-handoff 对应的任务书、反例与检查清单放入模板库，并在设计评审或合并前核对反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高、上电浪涌与地弹、规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件与成本口径评审工时、回归测试时间与代理上下文 token 预算（D15-deepen-010），避免同类问题在 STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040… 上重复出现。

页面 D15-deepen-010 的算例只用于说明口径：本页算例（示例条件，非实测）：12 位原始码 2049/4095、Vref 3300 mV → 1651 mV；周期 3145 tick、占空比 638‰ → 比较值 2007；1545 mA 经 55 mΩ 检流 → 849 mV；输入 1845 token、输出 945 token 按 0.30/1.20 美元每百万 token 估算 \$0.001687。；涉及硬件实测值时需补充仪器型号、量程、环境与原始波形，不得把示例计算冒充台架实测（补充：见「深化：Buck 电源树项目示波器/逻辑分析仪协作取证指南——交接与知识库归档」）。

## 实践要点速览（D15-deepen-010）

1. **范围与完成定义。** 在「深化：Buck 电源树项目示波器/逻辑分析仪协作取证指南——交接与知识库归档」开始前固定范围：对象是 STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040…，验收以「空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序，注入输入跌落与输出短路…」为唯一完成定义，超出部分记录到后续清单。记录 D15-deepen-010 的对象为 STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040…，范围为 Buck/LDO 电源树与纹波的规格、实现、测试与验收证据（D15-deepen-010）。
2. **输入证据与上下文。** 为「深化：Buck 电源树项目示波器/逻辑分析仪协作取证指南——交接与知识库归档」准备证据索引时，先列 STM32G4 参考手册 RM0440 的版本/章节/日期与本地仓库路径，再把 VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步…；开关频率约 500 kHz… 作为必带事实，避免整本手册倾倒进上下文。本页输入标识 instrument-evidence-handoff，来源锚点 STM32G4 参考手册 RM0440，禁止噪声未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 参数与事实以 VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步…；开关频率约 500 kHz… 为准，写明单位、位宽与量纲（ms/µs、kHz/MHz、‰/%、十六进制位域）；涉及寄存器时按 STM32G4 PWR_CR1/PWR_SCR 与 RCC_CR/PLLCFGR；ESP-IDF 电源管理配置；RP2040 PLL_SYS/PLL_PERIPH… 核对复位值与写后读回（补充：见「深化：Buck 电源树项目示波器/逻辑分析仪协作取证指南——交接与知识库归档」）。核验口径 D15-deepen-010：参数 VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步…；开关频率约 500 kHz…；手册依据 STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040…。
4. **执行步骤与复现。** 把复现命令写成脚本并固定顺序：`git diff --stat && git diff --check && idf.py…` 采集基线，修改后执行 `idf.py set-target esp32s3 && idf.py build` 比较修复前后输出，失败则回退到上一可复现点（补充：见「深化：Buck 电源树项目示波器/逻辑分析仪协作取证指南——交接与知识库归档」）。步骤记录 D15-deepen-010：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 验收时先核对版本与基线，再复跑 `idf.py set-target esp32s3 && idf.py build`：证据需包含验收标准逐条可执行，证据映射覆盖 100%，关键寄存器/时序按 STM32G4 PWR/RCC / ESP32-S3 PMU /…、失败日志原文与结论；无法自动验证的部分写明人工步骤、检查人与日期（补充：见「深化：Buck 电源树项目示波器/逻辑分析仪协作取证指南——交接与知识库归档」）。通过标准（D15-deepen-010）：空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序，注入输入跌落与输出短路…；证据形态规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（Buck/LDO…（补充：见「深化：Buck 电源树项目示波器/逻辑分析仪协作取证指南——交接与知识库归档」）。
6. **失败模式与纠偏。** 最常见失误是把反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高、上电浪涌与地弹当成小问题跳过，结果在 STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040… 上表现为间歇性故障、重复返工或无法复现的回归；把它写成反例与失败注入（补充：见「深化：Buck 电源树项目示波器/逻辑分析仪协作取证指南——交接与知识库归档」）。反例记录（D15-deepen-010）：反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高、上电浪涌与地弹；次级风险规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「深化：Buck 电源树项目示波器/逻辑分析仪协作取证指南——交接与知识库归档」）。
7. **权限数据与成本边界。** 成本口径按评审工时、回归测试时间与代理上下文 token 预算（D15-deepen-010） 记录；调用量或工时超限时先压缩上下文、缩小任务或切换更小模型，而不是无上限重试（补充：见「深化：Buck 电源树项目示波器/逻辑分析仪协作取证指南——交接与知识库归档」）。边界记录（D15-deepen-010）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径评审工时、回归测试时间与代理上下文 token 预算（D15-deepen-010）（补充：见「深化：Buck 电源树项目示波器/逻辑分析仪协作取证指南——交接与知识库归档」）。
8. **归档复查与迁移。** 把规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（Buck/LDO… 归档到约定目录，字段含命令、版本、日期、结论与遗留项；下次任务开始前先读上次记录避免重复踩坑（补充：见「深化：Buck 电源树项目示波器/逻辑分析仪协作取证指南——交接与知识库归档」）。复查安排（D15-deepen-010）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040…（补充：见「深化：Buck 电源树项目示波器/逻辑分析仪协作取证指南——交接与知识库归档」）。

### 数据手册协作任务书与硬件核对（D15-deepen-010）

```markdown
#  嵌入式任务书（D15-deepen-010）
- 芯片/封装/版本：STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040 PLL+稳压（实际型号、封装与板卡 revision 在任务卡中填写具体值）
- 一手来源：STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040 数据手册电源章节；Linux Regulator 文档
- 引脚与复用：VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步 MOSFET、SW 测试点短地环
- 寄存器/地址/位域：STM32G4 PWR_CR1/PWR_SCR 与 RCC_CR/PLLCFGR；ESP-IDF 电源管理配置；RP2040 PLL_SYS/PLL_PERIPH…
- 时序/电气约束：开关频率约 500 kHz、软启动 5 ms、负载瞬态恢复 <200 µs、输出纹波目标 <50 mVpp（按手册与实测条件）
- 任务：交接与知识库归档：围绕「Buck 电源树项目示波器/逻辑分析仪协作取证指南」补充 Buck/LDO 电源树与纹波…
- 验收证据：空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序，注入输入跌落与输出短路
- 禁止：未标注手册版本的寄存器地址、凭记忆编造 API、跳过上板证据
- 核验命令：idf.py set-target esp32s3 && idf.py build
```

| 核对项 | 官方依据（章节/版本/日期） | 证据形式 | 状态（D15-deepen-010） |
| --- | --- | --- | --- |
| 引脚/复用 | STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档… | 原理图+寄存器读回 | 记录 D15-deepen-010 |
| 寄存器/位域 | STM32G4 PWR_CR1/PWR_SCR 与 RCC_CR/PLLCFGR；ESP-IDF 电源管理配置… | 手册章节+头文件对照 | 待上板核对 |
| 时序/电气 | 开关频率约 500 kHz、软启动 5 ms、负载瞬态恢复 <200 µs、输出纹波目标 <50… | 示波器/逻辑分析仪 | 主机模型与上板分开标注 |
| 风险与边界 | 反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高、上电浪涌与地弹 | 反例与故障注入 | 记录 D15-deepen-010 |

## 证据与判定表：深化：Buck 电源树项目示波器…（D15-deepen-010）

| 检查维度 | 「深化：Buck 电源树项目示波器/逻辑分析仪协作取证指南…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D15-deepen-010） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D15-deepen-010） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D15-deepen-010） |
| 风险样例 | 是否覆盖反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高… | 反例、日志或测试用例 | 记录 D15-deepen-010 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D15-deepen-010 |

## 反模式提醒（D15-deepen-010）

1. **误区（D15-deepen-010）：** 在「深化：Buck 电源树项目示波器/逻辑分析仪协作取证指南——交接…」中把「交接与知识库归档：围绕「Buck 电源树项目示波器…」当口号，没有写成可执行验收标准（D15-deepen-010）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET…，留档输出与未覆盖边界。
2. **误区（D15-deepen-010）：** 处理「深化：Buck 电源树项目示波器/逻辑分析仪协作取证指南——交接…」时忽略反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高… 的触发条件，只按顺利路径测试（D15-deepen-010）；**纠正：** 为 D15-deepen-010 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D15-deepen-010）：** 撰写「深化：Buck 电源树项目示波器/逻辑分析仪协作取证指南——交接…」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D15-deepen-010）；**纠正：** 回到 D15-deepen-010 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D15-deepen-010）：** 推进「深化：Buck 电源树项目示波器/逻辑分析仪协作取证指南——交接…」时放任范围扩张、密钥进入上下文或无关文件被改写（D15-deepen-010）；**纠正：** 对 D15-deepen-010 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D15-deepen-010）：** 交付「深化：Buck 电源树项目示波器/逻辑分析仪协作取证指南——交接…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D15-deepen-010）；**纠正：** 为 D15-deepen-010 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 自查清单（D15-deepen-010）

- [ ] 已写明「深化：Buck 电源树项目示波器/逻辑分析仪协作取证指南——交接与知识库归档」的范围、禁止项与完成定义（D15-deepen-010）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D15-deepen-010）（补充：见「深化：Buck 电源树项目示波器/逻辑分析仪协作取证指南——交接与知识库归档」）
- [ ] 已确认关键参数 VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻… 与 STM32G4 PWR/RCC / ESP32-S3 PMU… 实际版本一致（D15-deepen-010）（补充：见「深化：Buck 电源树项目示波器/逻辑分析仪协作取证指南——交接与知识库归档」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D15-deepen-010）（补充：见「深化：Buck 电源树项目示波器/逻辑分析仪协作取证指南——交接与知识库归档」）
- [ ] 已为反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高… 准备失败注入或反例检查（D15-deepen-010）（补充：见「深化：Buck 电源树项目示波器/逻辑分析仪协作取证指南——交接与知识库归档」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D15-deepen-010）（补充：见「深化：Buck 电源树项目示波器/逻辑分析仪协作取证指南——交接与知识库归档」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D15-deepen-010）（补充：见「深化：Buck 电源树项目示波器/逻辑分析仪协作取证指南——交接与知识库归档」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D15-deepen-010）（补充：见「深化：Buck 电源树项目示波器/逻辑分析仪协作取证指南——交接与知识库归档」）

## 相关页面（D15-deepen-010）

- 基础页：[r04-010-instrument-evidence.md](r04-010-instrument-evidence.md)
- 同模块关联：[r04-deepen-009-rtos-interrupt-version.md](r04-deepen-009-rtos-interrupt-version.md)（补充：见「深化：Buck 电源树项目示波器/逻辑分析仪协作取证指南——交接与知识库归档」）
- 跨模块阅读 D18：[r04-001-task-brief-tpl.md](../d18-checklists-templates/r04-001-task-brief-tpl.md)（补充：见「深化：Buck 电源树项目示波器/逻辑分析仪协作取证指南——交接与知识库归档」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：Buck 电源树项目示波器/逻辑分析仪协作取证指南——交接与知识库归档」）

## 来源与核验日期（D15-deepen-010）

以下来源用于「深化：Buck 电源树项目示波器/逻辑分析仪协作取证指南——…」口径核对（记录 D15-deepen-010），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-deepen-010）（补充：见「深化：Buck 电源树项目示波器/逻辑分析仪协作取证指南——交接与知识库归档」）
- ESP-IDF ESP32-S3 Sleep Modes 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-deepen-010）（补充：见「深化：Buck 电源树项目示波器/逻辑分析仪协作取证指南——交接与知识库归档」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-deepen-010）（补充：见「深化：Buck 电源树项目示波器/逻辑分析仪协作取证指南——交接与知识库归档」）
- Linux Kernel Regulator 子系统文档：[https://docs.kernel.org/power/regulator/overview.html](https://docs.kernel.org/power/regulator/overview.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-deepen-010）（补充：见「深化：Buck 电源树项目示波器/逻辑分析仪协作取证指南——交接与知识库归档」）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-deepen-010）

---

**上一篇**：[专题：RTOS 任务、中断与优先级（上电时序）——版本升级与兼容性](./r04-deepen-009-rtos-interrupt-version.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[原理图、电源与 EMC 检查：电机编码器实战——边界条件与故障注入](./r04-deepen-011-schematic-emc-boundary.md)
