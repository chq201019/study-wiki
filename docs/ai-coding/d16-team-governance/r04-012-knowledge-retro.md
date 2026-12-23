---
title: "上电时序与低功耗唤醒场景下的知识库沉淀与迭代复盘"
description: "把模板、反例与实测记录归档并安排定期回看；结合上电时序与低功耗唤醒（STM32G4 PWR/RTC / ESP32-S3 PMU/RTC / nRF52840 POWER/RTC）给出可执行步骤、模板、反例与验收证据（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d16", "团队流程与治理", "power-bringup"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 Sleep Modes 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "NIST SSDF · https://csrc.nist.gov/projects/ssdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "SLSA 供应链框架 · https://slsa.dev/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 上电时序与低功耗唤醒场景下的知识库沉淀与迭代复盘

围绕「上电时序与低功耗唤醒场景下的知识库沉淀与迭代复盘」，下面给出可直接复制的示例、参数表、反例与验收口径，核心焦点是「把模板、反例与实测记录归档并安排定期回看；结合上电时序与低功耗唤醒（STM32G4 PWR/RTC /…」。本页记录 D16-new-012：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「逻辑分析仪抓上电时序与复位释放，测各睡眠模式电流与唤醒恢复时间，注入电源跌落与 WAKE 抖动…」，核验日期 2026-12-16。

## 对象、参数与验收锚点：上电时序与低功耗唤醒场景下的知识库沉…（D16-new-012）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 PWR/RTC / ESP32-S3 PMU/RTC / nRF52840 POWER/RTC（上电时序与低功耗唤醒） · 记录 D16-new-012 |
| 主题焦点 | 把模板、反例与实测记录归档并安排定期回看；结合上电时序与低功耗唤醒（STM32G4 PWR/RTC / ESP32-S3 PMU/RTC / nRF52840 POWER/RTC）给出可执行步骤、模板… · 记录 D16-new-012 |
| 关键参数/锚点 | 多路电源 EN 引脚、RESET、WAKE 按键、32.768 kHz 晶振…；VIN→3V3→1V2→RESET 释放间隔 ≤5 ms，复位保持 ≥10 ms，深睡唤醒…；记录 D16-new-012 · 记录 D16-new-012 |
| 寄存器/事实/环境 | PWR_CR1/SCR 与 RTC 闹钟；ESP-IDF 电源管理与 RTC 定时器；nRF52840 POWER 与 RTC 计数比较；手册依据：STM32G4 RM0440 PWR/RTC 章节；ESP-IDF ESP32-S3 Sleep Modes 文档；nRF52840 产品规格书 POWER/RTC 章节 · 记录 D16-new-012 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D16-new-012 |
| 验收指标 | 逻辑分析仪抓上电时序与复位释放，测各睡眠模式电流与唤醒恢复时间，注入电源跌落与 WAKE 抖动；证据可追溯到需求编号与官方手册章节（D16-new-012） · 记录 D16-new-012 |
| 适用版本/核验日期 | STM32G4 RM0440 PWR/RTC 章节；ESP-IDF ESP32-S3 Sleep Modes 文档；nRF52840 产品规格书 POWER/RTC 章节；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D16-new-012 |

## 数据与来源事实（D16-new-012）

- **事实 1：** 32.768 kHz 晶振 ±20 ppm 对应每天约 ±1.7 s 计时误差（按 86400 s 计算）（D16-new-012）（补充：见「上电时序与低功耗唤醒场景下的知识库沉淀与迭代复盘」）
- **事实 2：** WAKE 按键需做硬件消抖或软件时间窗过滤，避免电平抖动重复唤醒（D16-new-012）（补充：见「上电时序与低功耗唤醒场景下的知识库沉淀与迭代复盘」）
- **事实 3：** 低功耗测量需断开调试器供电/IO 漏电，使用电流探头或高侧检流并记录量程（D16-new-012）（补充：见「上电时序与低功耗唤醒场景下的知识库沉淀与迭代复盘」）
- **事实 4：** 进入睡眠前保存外设状态、关闭无用时钟与上拉，唤醒后按序恢复并清中断标志（D16-new-012）（补充：见「上电时序与低功耗唤醒场景下的知识库沉淀与迭代复盘」）
- **事实 5：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、ESP-IDF v5.x 与 nRF52840 PS（D16-new-012）（补充：见「上电时序与低功耗唤醒场景下的知识库沉淀与迭代复盘」）
- **事实 6：** STM32G4 PWR_CR1 控制低功耗模式与调压器，PWR_SCR 指示 WUF 等唤醒标志（D16-new-012）（补充：见「上电时序与低功耗唤醒场景下的知识库沉淀与迭代复盘」）
- **事实 7：** STM32G4 RTC 由 LSE/LSI 驱动，支持闹钟与周期唤醒，备份域需解锁访问（D16-new-012）（补充：见「上电时序与低功耗唤醒场景下的知识库沉淀与迭代复盘」）
- **事实 8：** ESP-IDF Sleep Modes 文档列出各睡眠模式的唤醒源、电流特点与进入前约束（D16-new-012）（补充：见「上电时序与低功耗唤醒场景下的知识库沉淀与迭代复盘」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 3239/4095、Vref 3300 mV 换算约 2610 mV；PWM 周期 4335 tick、占空比 226‰ 对应比较值 980（D16-new-012）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D16-new-012）（补充：见「上电时序与低功耗唤醒场景下的知识库沉淀与迭代复盘」）

## 场景拆解与适用边界：上电时序与低功耗唤醒场景下的知识库沉…（D16-new-012）

本页处理「上电时序与低功耗唤醒场景下的知识库沉淀与迭代复盘」中的具体环节——「把模板、反例与实测记录归档并安排定期回看；结合上电时序与低功耗唤醒（STM32G4 PWR…」，所有建议都落到命令、表格、代码块或检查项上。

记录 D16-new-012 的成本与权限边界：评审工时、回归测试时间与代理上下文 token 预算（D16-new-012）；只开放完成任务必需的目录与网络端点，敏感日志先脱敏，超出预算先缩小范围而不是无限重试。

场景补充（knowledge-retro）：对象为 STM32G4 PWR/RTC / ESP32-S3 PMU/RTC /…，当前核验版本与日期是 STM32G4 RM0440 PWR/RTC 章节；ESP-IDF ESP32-S3 Sleep Modes 文档；nRF52840 产品规格书…。执行时只开放必要目录与工具，敏感数据先脱敏，预算按评审工时、回归测试时间与代理上下文 token 预算（D16-new-012） 记录（D16-new-012）（补充：见「上电时序与低功耗唤醒场景下的知识库沉淀与迭代复盘」）。

## 方法要点（8 条）（D16-new-012）

1. **范围与完成定义。** 在「上电时序与低功耗唤醒场景下的知识库沉淀与迭代复盘」开始前固定范围：对象是 STM32G4 PWR/RTC / ESP32-S3 PMU/RTC /…，验收以「逻辑分析仪抓上电时序与复位释放，测各睡眠模式电流与唤醒恢复时间，注入电源跌落与 WAKE 抖动…」为唯一完成定义，超出部分记录到后续清单。记录 D16-new-012 的对象为 STM32G4 PWR/RTC / ESP32-S3 PMU/RTC /…，范围为上电时序与低功耗唤醒的规格、实现、测试与验收证据（D16-new-012）。
2. **输入证据与上下文。** 上下文从 STM32G4 参考手册 RM0440 和当前工作区状态构建：先贴版本输出与文件清单，再按需引用与把模板、反例与实测记录归档并安排定期回看；结合上电时序与低功耗唤醒（STM32G4 PWR… 直接相关的行号窗口。本页输入标识 knowledge-retro，来源锚点 STM32G4 参考手册 RM0440，禁止噪声未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 事实层先锁定版本前提（STM32G4 RM0440 PWR/RTC 章节；ESP-IDF ESP32-S3 Sleep Modes 文档；nRF52840 产品规格书…），再引用 PWR_CR1/SCR 与 RTC 闹钟；ESP-IDF 电源管理与 RTC 定时器；nRF52840 POWER 与 RTC 计数比较；手册依据：STM32G4… 与多路电源 EN 引脚、RESET、WAKE 按键、32.768 kHz 晶振…；VIN→3V3→1V2→RESET 释放间隔…；旧文章与当前官方文档冲突时以当前官方文档和可复现实验为准（补充：见「上电时序与低功耗唤醒场景下的知识库沉淀与迭代复盘」）。核验口径 D16-new-012：参数多路电源 EN 引脚、RESET、WAKE 按键、32.768 kHz 晶振…；VIN→3V3→1V2→RESET 释放间隔…；手册依据 STM32G4 RM0440 PWR/RTC 章节；ESP-IDF ESP32-S3 Sleep Modes 文档；nRF52840 产品规格书…。
4. **执行步骤与复现。** 落地「上电时序与低功耗唤醒场景下的知识库沉淀与迭代复盘」的步骤是预检 → 最小改动 → `idf.py set-target esp32s3 && idf.py build` 验证 → 归档证据；`git diff --stat && git diff --check && idf.py…` 用来确认工作区干净与基线可复现，单步只改一个变量。步骤记录 D16-new-012：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 以 `idf.py set-target esp32s3 && idf.py build` 为主验证命令，记录验收标准逐条可执行，证据映射覆盖 100%，关键寄存器/时序按 STM32G4 PWR/RTC / ESP32-S3 PMU…，并把未覆盖边界、人工复核项与原始日志一并归档（补充：见「上电时序与低功耗唤醒场景下的知识库沉淀与迭代复盘」）。通过标准（D16-new-012）：逻辑分析仪抓上电时序与复位释放，测各睡眠模式电流与唤醒恢复时间，注入电源跌落与 WAKE 抖动…；证据形态规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（上电时序与低功耗唤醒）（补充：见「上电时序与低功耗唤醒场景下的知识库沉淀与迭代复盘」）。
6. **失败模式与纠偏。** 重点检查电源反灌、复位释放早于时钟稳定、GPIO 漏电、WAKE 未清标志立即再唤醒与规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件：前者影响功能正确性，后者影响可追溯性与验收有效性，两者都应有对应检查项或测试用例（补充：见「上电时序与低功耗唤醒场景下的知识库沉淀与迭代复盘」）。反例记录（D16-new-012）：电源反灌、复位释放早于时钟稳定、GPIO 漏电、WAKE 未清标志立即再唤醒；次级风险规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「上电时序与低功耗唤醒场景下的知识库沉淀与迭代复盘」）。
7. **权限数据与成本边界。** 把权限、脱敏与预算检查写入任务书与 hooks 门禁；不可逆操作（eFuse、量产烧录、写保护、签名密钥使用）必须人工确认并留痕（补充：见「上电时序与低功耗唤醒场景下的知识库沉淀与迭代复盘」）。边界记录（D16-new-012）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径评审工时、回归测试时间与代理上下文 token 预算（D16-new-012）（补充：见「上电时序与低功耗唤醒场景下的知识库沉淀与迭代复盘」）。
8. **归档复查与迁移。** 把规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（上电时序与低功耗唤醒） 归档到约定目录，字段含命令、版本、日期、结论与遗留项；下次任务开始前先读上次记录避免重复踩坑（补充：见「上电时序与低功耗唤醒场景下的知识库沉淀与迭代复盘」）。复查安排（D16-new-012）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 PWR/RTC 章节；ESP-IDF ESP32-S3 Sleep Modes 文档；nRF52840 产品规格书…（补充：见「上电时序与低功耗唤醒场景下的知识库沉淀与迭代复盘」）。

### 团队规则、所有权与门禁（D16-new-012）

```yaml
#  团队规则示例（D16-new-012）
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
  review_sla_hours: 36
```

| 治理对象 | 负责人角色 | 门禁/检查 | 证据（D16-new-012） |
| --- | --- | --- | --- |
| 提示/规则文件 | @team-lead | 变更评审+版本号 | 记录 D16-new-012 |
| 硬件驱动 | @firmware-owner | 实测+上板证据 | 评审记录 |
| CI 门禁 | @infra-owner | 构建/测试/密钥扫描 | 流水线日志 |
| 成本与配额 | @budget-owner | 月度对账 | 记录 D16-new-012 |

## 风险与证据矩阵：上电时序与低功耗唤醒场景下的知识库沉…（D16-new-012）

| 检查维度 | 「上电时序与低功耗唤醒场景下的知识库沉淀与迭代复盘」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D16-new-012） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D16-new-012） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D16-new-012） |
| 风险样例 | 是否覆盖电源反灌、复位释放早于时钟稳定、GPIO 漏电、WAKE… | 反例、日志或测试用例 | 记录 D16-new-012 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D16-new-012 |

## 失败样例（D16-new-012）

1. **误区（D16-new-012）：** 在「上电时序与低功耗唤醒场景下的知识库沉淀与迭代复盘」中把「把模板、反例与实测记录归档并安排定期回看；结合上电时序与低功耗唤醒…」当口号，没有写成可执行验收标准（D16-new-012）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过逻辑分析仪抓上电时序与复位释放，测各睡眠模式电流与唤醒恢复时间，注入电源跌落与…，留档输出与未覆盖边界。
2. **误区（D16-new-012）：** 处理「上电时序与低功耗唤醒场景下的知识库沉淀与迭代复盘」时忽略电源反灌、复位释放早于时钟稳定、GPIO 漏电、WAKE… 的触发条件，只按顺利路径测试（D16-new-012）；**纠正：** 为 D16-new-012 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D16-new-012）：** 撰写「上电时序与低功耗唤醒场景下的知识库沉淀与迭代复盘」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D16-new-012）；**纠正：** 回到 D16-new-012 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D16-new-012）：** 推进「上电时序与低功耗唤醒场景下的知识库沉淀与迭代复盘」时放任范围扩张、密钥进入上下文或无关文件被改写（D16-new-012）；**纠正：** 对 D16-new-012 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D16-new-012）：** 交付「上电时序与低功耗唤醒场景下的知识库沉淀与迭代复盘」时只记录成功结果，不保存失败尝试、耗时与成本口径（D16-new-012）；**纠正：** 为 D16-new-012 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 交付前自查（D16-new-012）

- [ ] 已写明「上电时序与低功耗唤醒场景下的知识库沉淀与迭代复盘」的范围、禁止项与完成定义（D16-new-012）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D16-new-012）（补充：见「上电时序与低功耗唤醒场景下的知识库沉淀与迭代复盘」）
- [ ] 已确认关键参数多路电源 EN 引脚、RESET、WAKE 按键、32.768 kHz 晶振…… 与 STM32G4 PWR/RTC / ESP32-S3 PMU… 实际版本一致（D16-new-012）（补充：见「上电时序与低功耗唤醒场景下的知识库沉淀与迭代复盘」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D16-new-012）（补充：见「上电时序与低功耗唤醒场景下的知识库沉淀与迭代复盘」）
- [ ] 已为电源反灌、复位释放早于时钟稳定、GPIO 漏电、WAKE… 准备失败注入或反例检查（D16-new-012）（补充：见「上电时序与低功耗唤醒场景下的知识库沉淀与迭代复盘」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D16-new-012）（补充：见「上电时序与低功耗唤醒场景下的知识库沉淀与迭代复盘」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D16-new-012）（补充：见「上电时序与低功耗唤醒场景下的知识库沉淀与迭代复盘」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D16-new-012）（补充：见「上电时序与低功耗唤醒场景下的知识库沉淀与迭代复盘」）

## 关联阅读（D16-new-012）

- 配套深化页：[r04-deepen-012-knowledge-retro-evidence.md](r04-deepen-012-knowledge-retro-evidence.md)
- 同模块关联：[r04-007-training-path.md](r04-007-training-path.md)
- 跨模块阅读 D19：[r04-001-benchmark-taskset.md](../d19-evaluation-improvement/r04-001-benchmark-taskset.md)（补充：见「上电时序与低功耗唤醒场景下的知识库沉淀与迭代复盘」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「上电时序与低功耗唤醒场景下的知识库沉淀与迭代复盘」）

## 来源与核验日期（D16-new-012）

以下来源用于「上电时序与低功耗唤醒场景下的知识库沉淀与迭代复盘」口径核对（记录 D16-new-012），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-new-012）（补充：见「上电时序与低功耗唤醒场景下的知识库沉淀与迭代复盘」）
- ESP-IDF ESP32-S3 Sleep Modes 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-new-012）（补充：见「上电时序与低功耗唤醒场景下的知识库沉淀与迭代复盘」）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-new-012）（补充：见「上电时序与低功耗唤醒场景下的知识库沉淀与迭代复盘」）
- NIST SSDF：[https://csrc.nist.gov/projects/ssdf](https://csrc.nist.gov/projects/ssdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-new-012）
- SLSA 供应链框架：[https://slsa.dev/](https://slsa.dev/)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-new-012）（补充：见「上电时序与低功耗唤醒场景下的知识库沉淀与迭代复盘」）

---

**上一篇**：[硬件变更签字与上板门禁：模拟前端实战](./r04-011-hw-signoff.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[AGENTS.md 与项目规则：模拟前端实战——失败案例与反例复盘](./r04-deepen-001-agents-md-rules-failure.md)
