---
title: "深化：双模型复核与差异分析：上电时序 R04 实战——检查清单与验收门禁"
description: "检查清单与验收门禁：围绕「双模型复核与差异分析：上电时序 R04 实战」补充 上电时序与低功耗唤醒 场景的失败证据、对比维度、团队清单与可复现记录（第2层 R04，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d14", "round/r04", "幻觉与事实核验", "深化", "power-bringup"]
category: AI 辅助开发
round: R04
updated: 2026-12-16
verified_at: 2026-12-16
deepened_in: 第2层R04
base_page: "d14-hallucination-verification/r04-006-dual-model-review.md"
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 Sleep Modes 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 深化：双模型复核与差异分析：上电时序 R04 实战——检查清单与验收门禁

「深化：双模型复核与差异分析：上电时序 R04 实战——检查清单与验收门禁」的讨论对象是 STM32G4 PWR/RTC / ESP32-S3 PMU/RTC /…，验收锚点为 `idf.py set-target esp32s3 && idf.py build`；本文把操作顺序、事实来源与反例放在同一页便于复核。 本页记录 D14-deepen-006：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「逻辑分析仪抓上电时序与复位释放，测各睡眠模式电流与唤醒恢复时间，注入电源跌落与 WAKE 抖动…」，核验日期 2026-12-16。

## 本页事实锚点：深化：双模型复核与差异分析：上电时序…（D14-deepen-006）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 PWR/RTC / ESP32-S3 PMU/RTC / nRF52840 POWER/RTC（上电时序与低功耗唤醒） · 记录 D14-deepen-006 |
| 主题焦点 | 检查清单与验收门禁：围绕「双模型复核与差异分析：上电时序 R04 实战」补充 上电时序与低功耗唤醒 场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D14-deepen-006 |
| 关键参数/锚点 | 多路电源 EN 引脚、RESET、WAKE 按键、32.768 kHz 晶振…；VIN→3V3→1V2→RESET 释放间隔 ≤5 ms，复位保持 ≥10 ms，深睡唤醒…；记录 D14-deepen-006 · 记录 D14-deepen-006 |
| 寄存器/事实/环境 | PWR_CR1/SCR 与 RTC 闹钟；ESP-IDF 电源管理与 RTC 定时器；nRF52840 POWER 与 RTC 计数比较；手册依据：STM32G4 RM0440 PWR/RTC 章节；ESP-IDF ESP32-S3 Sleep Modes 文档；nRF52840 产品规格书 POWER/RTC 章节 · 记录 D14-deepen-006 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D14-deepen-006 |
| 验收指标 | 逻辑分析仪抓上电时序与复位释放，测各睡眠模式电流与唤醒恢复时间，注入电源跌落与 WAKE 抖动；证据可追溯到需求编号与官方手册章节（D14-deepen-006） · 记录 D14-deepen-006 |
| 适用版本/核验日期 | STM32G4 RM0440 PWR/RTC 章节；ESP-IDF ESP32-S3 Sleep Modes 文档；nRF52840 产品规格书 POWER/RTC 章节；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D14-deepen-006 |

## 可核验事实清单（D14-deepen-006）

- **事实 1：** 进入睡眠前保存外设状态、关闭无用时钟与上拉，唤醒后按序恢复并清中断标志（D14-deepen-006）（补充：见「深化：双模型复核与差异分析：上电时序 R04 实战——检查清单与验收门禁」）
- **事实 2：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、ESP-IDF v5.x 与 nRF52840 PS（D14-deepen-006）（补充：见「深化：双模型复核与差异分析：上电时序 R04 实战——检查清单与验收门禁」）
- **事实 3：** STM32G4 PWR_CR1 控制低功耗模式与调压器，PWR_SCR 指示 WUF 等唤醒标志（D14-deepen-006）（补充：见「深化：双模型复核与差异分析：上电时序 R04 实战——检查清单与验收门禁」）
- **事实 4：** STM32G4 RTC 由 LSE/LSI 驱动，支持闹钟与周期唤醒，备份域需解锁访问（D14-deepen-006）（补充：见「深化：双模型复核与差异分析：上电时序 R04 实战——检查清单与验收门禁」）
- **事实 5：** ESP-IDF Sleep Modes 文档列出各睡眠模式的唤醒源、电流特点与进入前约束（D14-deepen-006）（补充：见「深化：双模型复核与差异分析：上电时序 R04 实战——检查清单与验收门禁」）
- **事实 6：** nRF52840 产品规格书给出 System ON/System OFF 模式与 RAM 保持、唤醒源说明（D14-deepen-006）（补充：见「深化：双模型复核与差异分析：上电时序 R04 实战——检查清单与验收门禁」）
- **事实 7：** 上电时序示例：VIN→3V3→1V2 间隔 ≤5 ms，RESET 释放前保持 ≥10 ms（D14-deepen-006）（补充：见「深化：双模型复核与差异分析：上电时序 R04 实战——检查清单与验收门禁」）
- **事实 8：** 32.768 kHz 晶振 ±20 ppm 对应每天约 ±1.7 s 计时误差（按 86400 s 计算）（D14-deepen-006）（补充：见「深化：双模型复核与差异分析：上电时序 R04 实战——检查清单与验收门禁」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 652/4095、Vref 3300 mV 换算约 525 mV；PWM 周期 1748 tick、占空比 843‰ 对应比较值 1474（D14-deepen-006）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D14-deepen-006）（补充：见「深化：双模型复核与差异分析：上电时序 R04 实战——检查清单与验收门禁」）

## 场景拆解与适用边界：深化：双模型复核与差异分析：上电时序…（D14-deepen-006）

本页从工程落地角度拆解「深化：双模型复核与差异分析：上电时序 R04 实战——检查清单与验收门禁」，把「检查清单与验收门禁：围绕「双模型复核与差异分析：上电时序 R04 实战」补充…」转成可执行的输入、动作、产物与证据，覆盖 STM32G4 PWR/RTC / ESP32-S3 PMU/RTC /…。

本页 dual-model-review-checklist 强调证据层级：编译通过不等于测试通过，主机模型通过也不等于上板通过；涉及 检查清单与验收门禁：围绕「双模型复核与差异分析：上电时序 R04 实战」补充… 的寄存器、时序或电气参数必须回到 STM32G4 参考手册 RM0440 核对并标注验证方式（D14-deepen-006）。

页面 D14-deepen-006 的算例只用于说明口径：本页算例（示例条件，非实测）：12 位原始码 652/4095、Vref 3300 mV → 525 mV；周期 1748 tick、占空比 843‰ → 比较值 1474；4948 mA 经 58 mΩ 检流 → 2869 mV；输入 3048 token、输出 448 token 按 0.30/1.20 美元每百万 token 估算 $0.001452。；涉及硬件实测值时需补充仪器型号、量程、环境与原始波形，不得把示例计算冒充台架实测（补充：见「深化：双模型复核与差异分析：上电时序 R04 实战——检查清单与验收门禁」）。

## 核心操作要点（D14-deepen-006）

1. **范围与完成定义。** 在「深化：双模型复核与差异分析：上电时序 R04 实战——检查清单与验收门禁」开始前固定范围：对象是 STM32G4 PWR/RTC / ESP32-S3 PMU/RTC /…，验收以「逻辑分析仪抓上电时序与复位释放，测各睡眠模式电流与唤醒恢复时间，注入电源跌落与 WAKE 抖动…」为唯一完成定义，超出部分记录到后续清单。 记录 D14-deepen-006 的对象为 STM32G4 PWR/RTC / ESP32-S3 PMU/RTC /…，范围为 上电时序与低功耗唤醒 的规格、实现、测试与验收证据（D14-deepen-006）。
2. **输入证据与上下文。** 上下文从 STM32G4 参考手册 RM0440 和当前工作区状态构建：先贴版本输出与文件清单，再按需引用与 检查清单与验收门禁：围绕「双模型复核与差异分析：上电时序 R04 实战」补充… 直接相关的行号窗口。 本页输入标识 dual-model-review-checklist，来源锚点 STM32G4 参考手册 RM0440，禁止噪声 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 「深化：双模型复核与差异分析：上电时序 R04 实战——检查清单与验收门禁」涉及的核心事实包括 多路电源 EN 引脚、RESET、WAKE 按键、32.768 kHz 晶振…；VIN→3V3→1V2→RESET 释放间隔… 与 PWR_CR1/SCR 与 RTC 闹钟；ESP-IDF 电源管理与 RTC 定时器；nRF52840 POWER 与 RTC 计数比较；手册依据：STM32G4…；引用官方手册时保留版本、章节、URL 与核验日期 2026-12-16，无法核验的标为待上板/待手册核对。 核验口径 D14-deepen-006：参数 多路电源 EN 引脚、RESET、WAKE 按键、32.768 kHz 晶振…；VIN→3V3→1V2→RESET 释放间隔…；手册依据 STM32G4 RM0440 PWR/RTC 章节；ESP-IDF ESP32-S3 Sleep Modes 文档；nRF52840 产品规格书…。
4. **执行步骤与复现。** 落地「深化：双模型复核与差异分析：上电时序 R04 实战——检查清单与验收门禁」的步骤是预检 → 最小改动 → `idf.py set-target esp32s3 && idf.py build` 验证 → 归档证据；`git diff --stat && git diff --check && idf.py…` 用来确认工作区干净与基线可复现，单步只改一个变量。 步骤记录 D14-deepen-006：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 验证证据必须覆盖 逻辑分析仪抓上电时序与复位释放，测各睡眠模式电流与唤醒恢复时间，注入电源跌落与 WAKE 抖动…：保留 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（上电时序与低功耗唤醒），口头“应该可以”不算通过；命令输出、测试计数、寄存器读回或波形才是验收依据（补充：见「深化：双模型复核与差异分析：上电时序 R04 实战——检查清单与验收门禁」）。 通过标准（D14-deepen-006）：逻辑分析仪抓上电时序与复位释放，测各睡眠模式电流与唤醒恢复时间，注入电源跌落与 WAKE 抖动…；证据形态 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（上电时序与低功耗唤醒）（补充：见「深化：双模型复核与差异分析：上电时序 R04 实战——检查清单与验收门禁」）。
6. **失败模式与纠偏。** 「深化：双模型复核与差异分析：上电时序 R04 实战——检查清单与验收门禁」的风险清单至少包含 电源反灌、复位释放早于时钟稳定、GPIO 漏电、WAKE 未清标志立即再唤醒；纠正方式是在最小复现中复现该风险、修复后补回归断言并保留失败日志。 反例记录（D14-deepen-006）：电源反灌、复位释放早于时钟稳定、GPIO 漏电、WAKE 未清标志立即再唤醒；次级风险 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「深化：双模型复核与差异分析：上电时序 R04 实战——检查清单与验收门禁」）。
7. **权限数据与成本边界。** 成本口径按 评审工时、回归测试时间与代理上下文 token 预算（D14-deepen-006） 记录；调用量或工时超限时先压缩上下文、缩小任务或切换更小模型，而不是无上限重试（补充：见「深化：双模型复核与差异分析：上电时序 R04 实战——检查清单与验收门禁」）。 边界记录（D14-deepen-006）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径 评审工时、回归测试时间与代理上下文 token 预算（D14-deepen-006）（补充：见「深化：双模型复核与差异分析：上电时序 R04 实战——检查清单与验收门禁」）。
8. **归档复查与迁移。** 交付后写清「深化：双模型复核与差异分析：上电时序 R04 实战——检查清单与验收门禁」的适用边界、检查清单与验收门禁：围绕「双模型复核与差异分析：上电时序 R04 实战」补充… 的遗留项与下次复查日期，把有效做法回写团队模板与检查清单。 复查安排（D14-deepen-006）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 PWR/RTC 章节；ESP-IDF ESP32-S3 Sleep Modes 文档；nRF52840 产品规格书…（补充：见「深化：双模型复核与差异分析：上电时序 R04 实战——检查清单与验收门禁」）。

### 事实核验记录与验证阶梯（D14-deepen-006）

```yaml
# R04 事实核验记录（D14-deepen-006）
claim: "检查清单与验收门禁：围绕「双模型复核与差异分析：上电时序 R04 实战」补充 上电时序与低功耗唤醒…"
sources:
  - name: "STM32G4 参考手册 RM0440"
    verified_at: "2026-12-16"
    version_section: "STM32G4 RM0440 PWR/RTC 章节；ESP-IDF ESP32-S3 Sleep Modes 文档；nRF52840…"
checks:
  - level: L1_compile
    action: "本地编译/静态检查"
    evidence: "退出码与告警摘要"
  - level: L2_test
    command: "idf.py set-target esp32s3 && idf.py build"
    expected: "逻辑分析仪抓上电时序与复位释放，测各睡眠模式电流与唤醒恢复时间，注入电源跌落与 WAKE…"
  - level: L3_host_model
    action: "主机模型/协议模拟验证"
    note: "未上板不得写成上板通过"
  - level: L4_board
    action: "目标板波形/寄存器读回"
    note: "高风险寄存器与电气项必须人工签字"
human_review: "待上板/待手册核对项单独列出"
```

| 核验阶梯 | 适用事实 | 证据 | 结论（D14-deepen-006） |
| --- | --- | --- | --- |
| L1 编译 | API/类型/签名 | 编译器退出码 | 记录 D14-deepen-006 |
| L2 测试 | 行为与边界 | 测试计数与日志 | 通过/驳回 |
| L3 主机模型 | 协议/状态机 | 可复现实验记录 | 不等于上板 |
| L4 上板 | 时序/电气/寄存器 | 波形与读回 | 需人工签字 |

## 判定矩阵与证据：深化：双模型复核与差异分析：上电时序…（D14-deepen-006）

| 检查维度 | 「深化：双模型复核与差异分析：上电时序 R04…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D14-deepen-006） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D14-deepen-006） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D14-deepen-006） |
| 风险样例 | 是否覆盖 电源反灌、复位释放早于时钟稳定、GPIO 漏电、WAKE… | 反例、日志或测试用例 | 记录 D14-deepen-006 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D14-deepen-006 |

## 反模式提醒（D14-deepen-006）

1. **误区（D14-deepen-006）：** 在「深化：双模型复核与差异分析：上电时序 R04…」中把「检查清单与验收门禁：围绕「双模型复核与差异分析：上电时序 R04 实战」补充…」当口号，没有写成可执行验收标准（D14-deepen-006）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 逻辑分析仪抓上电时序与复位释放，测各睡眠模式电流与唤醒恢复时间，注入电源跌落与…，留档输出与未覆盖边界。
2. **误区（D14-deepen-006）：** 处理「深化：双模型复核与差异分析：上电时序 R04…」时忽略 电源反灌、复位释放早于时钟稳定、GPIO 漏电、WAKE… 的触发条件，只按顺利路径测试（D14-deepen-006）；**纠正：** 为 D14-deepen-006 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D14-deepen-006）：** 撰写「深化：双模型复核与差异分析：上电时序 R04…」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D14-deepen-006）；**纠正：** 回到 D14-deepen-006 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D14-deepen-006）：** 推进「深化：双模型复核与差异分析：上电时序 R04…」时放任范围扩张、密钥进入上下文或无关文件被改写（D14-deepen-006）；**纠正：** 对 D14-deepen-006 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D14-deepen-006）：** 交付「深化：双模型复核与差异分析：上电时序 R04…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D14-deepen-006）；**纠正：** 为 D14-deepen-006 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收核对表（D14-deepen-006）

- [ ] 已写明「深化：双模型复核与差异分析：上电时序 R04 实战——检查清单与验收门禁」的范围、禁止项与完成定义（D14-deepen-006）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D14-deepen-006）（补充：见「深化：双模型复核与差异分析：上电时序 R04 实战——检查清单与验收门禁」）
- [ ] 已确认关键参数 多路电源 EN 引脚、RESET、WAKE 按键、32.768 kHz 晶振…… 与 STM32G4 PWR/RTC / ESP32-S3 PMU… 实际版本一致（D14-deepen-006）（补充：见「深化：双模型复核与差异分析：上电时序 R04 实战——检查清单与验收门禁」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D14-deepen-006）（补充：见「深化：双模型复核与差异分析：上电时序 R04 实战——检查清单与验收门禁」）
- [ ] 已为 电源反灌、复位释放早于时钟稳定、GPIO 漏电、WAKE… 准备失败注入或反例检查（D14-deepen-006）（补充：见「深化：双模型复核与差异分析：上电时序 R04 实战——检查清单与验收门禁」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D14-deepen-006）（补充：见「深化：双模型复核与差异分析：上电时序 R04 实战——检查清单与验收门禁」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D14-deepen-006）（补充：见「深化：双模型复核与差异分析：上电时序 R04 实战——检查清单与验收门禁」）
- [ ] 已将本页与相关 R04 页面互链并在团队模板/记录中归档（D14-deepen-006）（补充：见「深化：双模型复核与差异分析：上电时序 R04 实战——检查清单与验收门禁」）

## 关联页面（D14-deepen-006）

- R04 基础页：[r04-006-dual-model-review.md](r04-006-dual-model-review.md)
- 同模块关联：[r04-deepen-009-version-drift-version.md](r04-deepen-009-version-drift-version.md)（补充：见「深化：双模型复核与差异分析：上电时序 R04 实战——检查清单与验收门禁」）
- 跨模块阅读 D17：[r04-001-adc-scale.md](../d17-case-studies/r04-001-adc-scale.md)（补充：见「深化：双模型复核与差异分析：上电时序 R04 实战——检查清单与验收门禁」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：双模型复核与差异分析：上电时序 R04 实战——检查清单与验收门禁」）

## 来源与核验日期（D14-deepen-006）

以下来源用于「深化：双模型复核与差异分析：上电时序 R04…」口径核对（记录 D14-deepen-006），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-deepen-006）（补充：见「深化：双模型复核与差异分析：上电时序 R04 实战——检查清单与验收门禁」）
- ESP-IDF ESP32-S3 Sleep Modes 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-deepen-006）（补充：见「深化：双模型复核与差异分析：上电时序 R04 实战——检查清单与验收门禁」）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-deepen-006）（补充：见「深化：双模型复核与差异分析：上电时序 R04 实战——检查清单与验收门禁」）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-deepen-006）
