---
title: "深化：任务书五件套模板：Buck/LDO 电源树与纹波任务单——规则迁移映射"
description: "规则迁移映射：围绕「任务书五件套模板：Buck/LDO 电源树与纹波任务单」给出 Buck/LDO 电源树与纹波场景的对比表、模板、反例与验收证据（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d02", "上下文与提示工程", "buck-power"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d02-context-prompting/r04-003-task-brief-buck-power.md"
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 Sleep Modes 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux Kernel Regulator 子系统文档 · https://docs.kernel.org/power/regulator/overview.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 提示工程指南 · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Anthropic 上下文工程 · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 任务书五件套模板：Buck/LDO 电源树与纹波任务单——规则迁移映射

本页从工程落地角度拆解「深化：任务书五件套模板：Buck/LDO 电源树与纹波任务单——规则迁移映射」，把「规则迁移映射：围绕「任务书五件套模板：Buck/LDO 电源树与纹波任务单」给出 Buck/LDO…」转成可执行的输入、动作、产物与证据，覆盖 STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040…。本页记录 D02-deepen-003：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序…」，核验日期 2026-12-16。

## 本页事实锚点：深化：任务书五件套模板：Buck…（D02-deepen-003）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040 PLL+稳压（Buck/LDO 电源树与纹波） · 记录 D02-deepen-003 |
| 主题焦点 | 规则迁移映射：围绕「任务书五件套模板：Buck/LDO 电源树与纹波任务单」给出 Buck/LDO 电源树与纹波场景的对比表、模板、反例与验收证据 · 记录 D02-deepen-003 |
| 关键参数/锚点 | VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步…；开关频率约 500 kHz、软启动 5 ms、负载瞬态恢复 <200 µs、输出纹波目标…；记录 D02-deepen-003 · 记录 D02-deepen-003 |
| 寄存器/事实/环境 | STM32G4 PWR_CR1/PWR_SCR 与 RCC_CR/PLLCFGR；ESP-IDF 电源管理配置；RP2040 PLL_SYS/PLL_PERIPH 与 VREG 配置；手册依据：STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040… · 记录 D02-deepen-003 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D02-deepen-003 |
| 验收指标 | 空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序，注入输入跌落与输出短路；证据可追溯到需求编号与官方手册章节（D02-deepen-003） · 记录 D02-deepen-003 |
| 适用版本/核验日期 | STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040 数据手册电源章节；Linux…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D02-deepen-003 |

## 可核验事实清单（D02-deepen-003）

- **事实 1：** ESP-IDF Sleep Modes 文档列出 Active/Modem-sleep/Light-sleep/Deep-sleep 模式与唤醒源（D02-deepen-003）（补充：见「深化：任务书五件套模板：Buck/LDO 电源树与纹波任务单——规则迁移映射」）
- **事实 2：** RP2040 数据手册电源章节描述片上 1.1 V 稳压器、PLL_SYS 与 PLL_PERIPH 配置（D02-deepen-003）（补充：见「深化：任务书五件套模板：Buck/LDO 电源树与纹波任务单——规则迁移映射」）
- **事实 3：** Linux Regulator 子系统文档说明 regulator 设备的电压/电流约束与 consumer 接口（D02-deepen-003）（补充：见「深化：任务书五件套模板：Buck/LDO 电源树与纹波任务单——规则迁移映射」）
- **事实 4：** Buck 占空比近似 D=Vout/(Vin×η)，500 kHz 开关频率对应周期 2 µs（D02-deepen-003）（补充：见「深化：任务书五件套模板：Buck/LDO 电源树与纹波任务单——规则迁移映射」）
- **事实 5：** 软启动目标 5 ms，可限制输入浪涌电流与输出过冲（D02-deepen-003）（补充：见「深化：任务书五件套模板：Buck/LDO 电源树与纹波任务单——规则迁移映射」）
- **事实 6：** 输出纹波目标 <50 mVpp，需用短地弹簧与 20 MHz 带宽限制测量并记录条件（D02-deepen-003）（补充：见「深化：任务书五件套模板：Buck/LDO 电源树与纹波任务单——规则迁移映射」）
- **事实 7：** 反馈分压电阻选 1% 精度并核算静态功耗，前馈电容按环路稳定性验证（D02-deepen-003）（补充：见「深化：任务书五件套模板：Buck/LDO 电源树与纹波任务单——规则迁移映射」）
- **事实 8：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、ESP-IDF v5.x、RP2040 数据手册与 Linux 6.x 文档（D02-deepen-003）（补充：见「深化：任务书五件套模板：Buck/LDO 电源树与纹波任务单——规则迁移映射」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 2322/4095、Vref 3300 mV 换算约 1871 mV；PWM 周期 3322 tick、占空比 820‰ 对应比较值 2724（D02-deepen-003）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D02-deepen-003）（补充：见「深化：任务书五件套模板：Buck/LDO 电源树与纹波任务单——规则迁移映射」）

## 场景拆解与适用边界：深化：任务书五件套模板：Buck…（D02-deepen-003）

「深化：任务书五件套模板：Buck/LDO 电源树与纹波任务单——规则迁移映射」的讨论对象是 STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040…，验收锚点为 `idf.py set-target esp32s3 && idf.py build`；本文把操作顺序、事实来源与反例放在同一页便于复核。

若要把本页 task-brief-buck-power-rules-map 迁移到新芯片、新 SDK 或新工具版本，先重跑 idf.py set-target esp32s3 && idf.py build 与关键边界样例，确认反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高、上电浪涌与地弹与规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件的检查仍然有效，再更新来源日期与适用版本（D02-deepen-003）。

页面 D02-deepen-003 的算例只用于说明口径：本页算例（示例条件，非实测）：12 位原始码 2322/4095、Vref 3300 mV → 1871 mV；周期 3322 tick、占空比 820‰ → 比较值 2724；2522 mA 经 32 mΩ 检流 → 807 mV；输入 3222 token、输出 722 token 按 0.30/1.20 美元每百万 token 估算 \$0.001833。；涉及硬件实测值时需补充仪器型号、量程、环境与原始波形，不得把示例计算冒充台架实测（补充：见「深化：任务书五件套模板：Buck/LDO 电源树与纹波任务单——规则迁移映射」）。

## 核心操作要点（D02-deepen-003）

1. **范围与完成定义。** 面向「深化：任务书五件套模板：Buck/LDO 电源树与纹波任务单——规则迁移映射」，先签任务卡再动手：完成条件为空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序，注入输入跌落与输出短路…，禁止修改与 Buck/LDO 电源树与纹波的规格、实现、测试与验收证据（D02-deepen-003） 无关的文件、配置与依赖。记录 D02-deepen-003 的对象为 STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040…，范围为 Buck/LDO 电源树与纹波的规格、实现、测试与验收证据（D02-deepen-003）。
2. **输入证据与上下文。** 上下文从 STM32G4 参考手册 RM0440 和当前工作区状态构建：先贴版本输出与文件清单，再按需引用与规则迁移映射：围绕「任务书五件套模板：Buck/LDO 电源树与纹波任务单」给出 Buck… 直接相关的行号窗口。本页输入标识 task-brief-buck-power-rules-map，来源锚点 STM32G4 参考手册 RM0440，禁止噪声未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 把「深化：任务书五件套模板：Buck/LDO 电源树与纹波任务单——规则迁移映射」的易变事实（价格、版本、寄存器、API、库行为）全部标注核验日期 2026-12-16 与适用版本，禁止把某一时点信息写成永久结论。核验口径 D02-deepen-003：参数 VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步…；开关频率约 500 kHz…；手册依据 STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040…。
4. **执行步骤与复现。** 落地「深化：任务书五件套模板：Buck/LDO 电源树与纹波任务单——规则迁移映射」的步骤是预检 → 最小改动 → `idf.py set-target esp32s3 && idf.py build` 验证 → 归档证据；`git diff --stat && git diff --check && idf.py…` 用来确认工作区干净与基线可复现，单步只改一个变量。步骤记录 D02-deepen-003：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 验收时先核对版本与基线，再复跑 `idf.py set-target esp32s3 && idf.py build`：证据需包含验收标准逐条可执行，证据映射覆盖 100%，关键寄存器/时序按 STM32G4 PWR/RCC / ESP32-S3 PMU /…、失败日志原文与结论；无法自动验证的部分写明人工步骤、检查人与日期（补充：见「深化：任务书五件套模板：Buck/LDO 电源树与纹波任务单——规则迁移映射」）。通过标准（D02-deepen-003）：空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序，注入输入跌落与输出短路…；证据形态规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（Buck/LDO…（补充：见「深化：任务书五件套模板：Buck/LDO 电源树与纹波任务单——规则迁移映射」）。
6. **失败模式与纠偏。** 「深化：任务书五件套模板：Buck/LDO 电源树与纹波任务单——规则迁移映射」的风险清单至少包含反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高、上电浪涌与地弹；纠正方式是在最小复现中复现该风险、修复后补回归断言并保留失败日志。反例记录（D02-deepen-003）：反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高、上电浪涌与地弹；次级风险规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「深化：任务书五件套模板：Buck/LDO 电源树与纹波任务单——规则迁移映射」）。
7. **权限数据与成本边界。** 把权限、脱敏与预算检查写入任务书与 hooks 门禁；不可逆操作（eFuse、量产烧录、写保护、签名密钥使用）必须人工确认并留痕（补充：见「深化：任务书五件套模板：Buck/LDO 电源树与纹波任务单——规则迁移映射」）。边界记录（D02-deepen-003）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径评审工时、回归测试时间与代理上下文 token 预算（D02-deepen-003）（补充：见「深化：任务书五件套模板：Buck/LDO 电源树与纹波任务单——规则迁移映射」）。
8. **归档复查与迁移。** 把规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（Buck/LDO… 归档到约定目录，字段含命令、版本、日期、结论与遗留项；下次任务开始前先读上次记录避免重复踩坑（补充：见「深化：任务书五件套模板：Buck/LDO 电源树与纹波任务单——规则迁移映射」）。复查安排（D02-deepen-003）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040…（补充：见「深化：任务书五件套模板：Buck/LDO 电源树与纹波任务单——规则迁移映射」）。

### 任务书五件套与预算测算：Buck 电源树（D02-deepen-003）

```markdown
#  任务书模板（D02-deepen-003）：深化：任务书五件套模板：Buck/LDO 电源树与纹波任务单——规则迁移映射
## 1. 目标（单句可验收）
- 场景：规则迁移映射：围绕「任务书五件套模板：Buck/LDO 电源树与纹波任务单」给出 Buck/LDO 电源树与纹波 场景的对比表、模板…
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

### 上下文预算与反例对照（D02-deepen-003）

| 预算项 | 估算方式 | D02-deepen-003 参考值 |
| --- | --- | --- |
| 常驻规则 | 项目规范与禁止项按需加载 | 302 token |
| 任务书 | 五件套 + 验收命令 | 372 token |
| 证据片段 | 只放 20–40 行错误窗口或手册章节 | 1114 token |
| 输出预算 | diff + 测试摘要 | 450 token |
| 重试余量 | 预留 20% 防返工 | 20% |

| 维度 | 坏提示/反例 | 修复后的好提示 | 本页落点 |
| --- | --- | --- | --- |
| 目标 | “把深化：任务书五件套模板：Buck/LDO… 改好” | 单一目标 + 允许目录 + 禁止项 + 验收命令 | D02-deepen-003 |
| 事实 | 粘贴整份旧手册或聊天截图 | 给 STM32G4 参考手册 RM0440 章节/版本：STM32G4 PWR_CR1/PWR_SCR 与… | D02-deepen-003 |
| 输出 | 只给自然语言描述 | 要求 unified diff 与可执行验收输出 | `idf.py set-target esp32s3 &&…` |
| 验证 | “应该没问题” | 断言：空载/半载/满载测效率与输出纹波，逻辑分析仪抓… | 失败日志原样保留 |

## 判定矩阵与证据：深化：任务书五件套模板：Buck…（D02-deepen-003）

| 检查维度 | 「深化：任务书五件套模板：Buck/LDO…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D02-deepen-003） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D02-deepen-003） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D02-deepen-003） |
| 风险样例 | 是否覆盖反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高… | 反例、日志或测试用例 | 记录 D02-deepen-003 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D02-deepen-003 |

## 反例与修正（D02-deepen-003）

1. **误区（D02-deepen-003）：** 在「深化：任务书五件套模板：Buck/LDO…」中把「规则迁移映射：围绕「任务书五件套模板：Buck/LDO…」当口号，没有写成可执行验收标准（D02-deepen-003）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET…，留档输出与未覆盖边界。
2. **误区（D02-deepen-003）：** 处理「深化：任务书五件套模板：Buck/LDO…」时忽略反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高… 的触发条件，只按顺利路径测试（D02-deepen-003）；**纠正：** 为 D02-deepen-003 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D02-deepen-003）：** 撰写「深化：任务书五件套模板：Buck/LDO…」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D02-deepen-003）；**纠正：** 回到 D02-deepen-003 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D02-deepen-003）：** 推进「深化：任务书五件套模板：Buck/LDO…」时放任范围扩张、密钥进入上下文或无关文件被改写（D02-deepen-003）；**纠正：** 对 D02-deepen-003 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D02-deepen-003）：** 交付「深化：任务书五件套模板：Buck/LDO…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D02-deepen-003）；**纠正：** 为 D02-deepen-003 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 交付前自查（D02-deepen-003）

- [ ] 已写明「深化：任务书五件套模板：Buck/LDO 电源树与纹波任务单——规则迁移映射」的范围、禁止项与完成定义（D02-deepen-003）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D02-deepen-003）（补充：见「深化：任务书五件套模板：Buck/LDO 电源树与纹波任务单——规则迁移映射」）
- [ ] 已确认关键参数 VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻… 与 STM32G4 PWR/RCC / ESP32-S3 PMU… 实际版本一致（D02-deepen-003）（补充：见「深化：任务书五件套模板：Buck/LDO 电源树与纹波任务单——规则迁移映射」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D02-deepen-003）（补充：见「深化：任务书五件套模板：Buck/LDO 电源树与纹波任务单——规则迁移映射」）
- [ ] 已为反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高… 准备失败注入或反例检查（D02-deepen-003）（补充：见「深化：任务书五件套模板：Buck/LDO 电源树与纹波任务单——规则迁移映射」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D02-deepen-003）（补充：见「深化：任务书五件套模板：Buck/LDO 电源树与纹波任务单——规则迁移映射」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D02-deepen-003）（补充：见「深化：任务书五件套模板：Buck/LDO 电源树与纹波任务单——规则迁移映射」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D02-deepen-003）（补充：见「深化：任务书五件套模板：Buck/LDO 电源树与纹波任务单——规则迁移映射」）

## 关联页面（D02-deepen-003）

- 基础页：[r04-003-task-brief-buck-power.md](r04-003-task-brief-buck-power.md)
- 同模块关联：[r04-deepen-014-token-budget-battery-charge-multifile-constraint.md](r04-deepen-014-token-budget-battery-charge-multifile-constraint.md)（补充：见「深化：任务书五件套模板：Buck/LDO 电源树与纹波任务单——规则迁移映射」）
- 跨模块阅读 D05：[r04-001-adc-noise-repro.md](../d05-ai-debugging/r04-001-adc-noise-repro.md)（补充：见「深化：任务书五件套模板：Buck/LDO 电源树与纹波任务单——规则迁移映射」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：任务书五件套模板：Buck/LDO 电源树与纹波任务单——规则迁移映射」）

## 来源与核验日期（D02-deepen-003）

以下来源用于「深化：任务书五件套模板：Buck/LDO…」口径核对（记录 D02-deepen-003），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-003）（补充：见「深化：任务书五件套模板：Buck/LDO 电源树与纹波任务单——规则迁移映射」）
- ESP-IDF ESP32-S3 Sleep Modes 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-003）（补充：见「深化：任务书五件套模板：Buck/LDO 电源树与纹波任务单——规则迁移映射」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-003）（补充：见「深化：任务书五件套模板：Buck/LDO 电源树与纹波任务单——规则迁移映射」）
- Linux Kernel Regulator 子系统文档：[https://docs.kernel.org/power/regulator/overview.html](https://docs.kernel.org/power/regulator/overview.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-003）（补充：见「深化：任务书五件套模板：Buck/LDO 电源树与纹波任务单——规则迁移映射」）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-003）（补充：见「深化：任务书五件套模板：Buck/LDO 电源树与纹波任务单——规则迁移映射」）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-003）（补充：见「深化：任务书五件套模板：Buck/LDO 电源树与纹波任务单——规则迁移映射」）

---

**上一篇**：[围绕PWM 死区与互补输出的任务书五件套写法——模板 A/B 实测](./r04-deepen-002-task-brief-pwm-deadtime-ab-test.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[锂电池充电与保护项目如何做任务书五件套——长会话压缩演练](./r04-deepen-004-task-brief-battery-charge-compact-drill.md)
