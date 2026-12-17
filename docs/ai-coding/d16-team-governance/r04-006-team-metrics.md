---
title: "团队度量与看板：PWM 死区 R04 实战"
description: "统计返工率、缺陷类型、耗时、token 与证据完整率；结合 PWM 死区与互补输出（STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040 PWM）给出可执行步骤、模板、反例与验收证据（第2层 R04，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d16", "round/r04", "团队流程与治理", "新写", "pwm-deadtime"]
category: AI 辅助开发
round: R04
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 MCPWM 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "NIST SSDF · https://csrc.nist.gov/projects/ssdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "SLSA 供应链框架 · https://slsa.dev/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 团队度量与看板：PWM 死区 R04 实战

「团队度量与看板：PWM 死区 R04 实战」不假设读者已记住手册细节，因此把对象 STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040… 的关键寄存器/命令、来源版本与失败样例都写在本页。 本页记录 D16-new-006：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界…」，核验日期 2026-12-16。

## 对象、参数与验收锚点：团队度量与看板：PWM 死区 R04…（D16-new-006）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040 PWM（PWM 死区与互补输出） · 记录 D16-new-006 |
| 主题焦点 | 统计返工率、缺陷类型、耗时、token 与证据完整率；结合 PWM 死区与互补输出（STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040 PWM）给出可执行步骤、模板、反例与验收证据 · 记录 D16-new-006 |
| 关键参数/锚点 | PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100…；PWM 20 kHz（周期 50 µs），互补死区 200–500 ns…；记录 D16-new-006 · 记录 D16-new-006 |
| 寄存器/事实/环境 | STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM 死区与故障配置；RP2040 PWM_CC/PWM_CSR；手册依据：STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册… · 记录 D16-new-006 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D16-new-006 |
| 验收指标 | 双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界；证据可追溯到需求编号与官方手册章节（D16-new-006） · 记录 D16-new-006 |
| 适用版本/核验日期 | STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册 PWM 章节；核验日期 2026-12-16（D16-new-006）；核验日期：2026-12-16 · 记录 D16-new-006 |

## 数据与来源事实（D16-new-006）

- **事实 1：** RP2040 PWM 有 16 个通道、8 个 PWM 切片，PWM_CC 寄存占空比比较值（D16-new-006）（补充：见「团队度量与看板：PWM 死区 R04 实战」）
- **事实 2：** PWM 频率 20 kHz 对应周期 50 µs，占空比千分比 0–1000 映射比较值 0–周期（D16-new-006）（补充：见「团队度量与看板：PWM 死区 R04 实战」）
- **事实 3：** 死区典型 200–500 ns，必须保证 2×deadtime 小于最小周期（D16-new-006）（补充：见「团队度量与看板：PWM 死区 R04 实战」）
- **事实 4：** 故障输入 FAULT/BKIN 拉低后应在硬件路径封波并锁存，不依赖软件轮询（D16-new-006）（补充：见「团队度量与看板：PWM 死区 R04 实战」）
- **事实 5：** 示波器双通道测量上下管边沿间隔，探头地线接功率地、使用短接地弹簧（D16-new-006）（补充：见「团队度量与看板：PWM 死区 R04 实战」）
- **事实 6：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、ESP-IDF v5.x 与 RP2040 数据手册（D16-new-006）（补充：见「团队度量与看板：PWM 死区 R04 实战」）
- **事实 7：** 验收证据包含互补波形截图、故障封波时间与 0%/100% 占空比边界输出（D16-new-006）（补充：见「团队度量与看板：PWM 死区 R04 实战」）
- **事实 8：** STM32G4 TIM1 为高级定时器，BDTR 寄存器配置死区与刹车输入 BKIN（D16-new-006）（补充：见「团队度量与看板：PWM 死区 R04 实战」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 2657/4095、Vref 3300 mV 换算约 2141 mV；PWM 周期 3753 tick、占空比 445‰ 对应比较值 1670（D16-new-006）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D16-new-006）（补充：见「团队度量与看板：PWM 死区 R04 实战」）

## 场景拆解与适用边界：团队度量与看板：PWM 死区 R04…（D16-new-006）

这是一页可以照着执行的「团队度量与看板：PWM 死区 R04 实战」记录：先看事实锚点与边界，再运行示例，最后用检查清单逐项签字。

若要把本页 team-metrics 迁移到新芯片、新 SDK 或新工具版本，先重跑 idf.py set-target esp32s3 && idf.py build 与关键边界样例，确认 死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足 与 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件 的检查仍然有效，再更新来源日期与适用版本（D16-new-006）。

若本页 team-metrics 的检查结果与预期不一致，按三步处理：保存失败现场 → 对照 STM32G4 参考手册 RM0440 核对版本/章节 → 用 idf.py set-target esp32s3 && idf.py build 构造最小回归断言。修复后在记录 D16-new-006 中写明旧结论、新结论与复查日期。

## 方法要点（8 条）（D16-new-006）

1. **范围与完成定义。** 面向「团队度量与看板：PWM 死区 R04 实战」，先签任务卡再动手：完成条件为 双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界…，禁止修改与 PWM 死区与互补输出 的规格、实现、测试与验收证据（D16-new-006） 无关的文件、配置与依赖。 记录 D16-new-006 的对象为 STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040…，范围为 PWM 死区与互补输出 的规格、实现、测试与验收证据（D16-new-006）。
2. **输入证据与上下文。** 整理「团队度量与看板：PWM 死区 R04 实战」输入时区分常驻规则、任务输入与按需证据三层：常驻层放 STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM 死区与故障配置；RP2040 PWM_CC…，按需层只给与 PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100…；PWM 20 kHz（周期 50… 相关的片段，未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据 全部排除。 本页输入标识 team-metrics，来源锚点 STM32G4 参考手册 RM0440，禁止噪声 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 参数与事实以 PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100…；PWM 20 kHz（周期 50… 为准，写明单位、位宽与量纲（ms/µs、kHz/MHz、‰/%、十六进制位域）；涉及寄存器时按 STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM 死区与故障配置；RP2040 PWM_CC… 核对复位值与写后读回（补充：见「团队度量与看板：PWM 死区 R04 实战」）。 核验口径 D16-new-006：参数 PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100…；PWM 20 kHz（周期 50…；手册依据 STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册…。
4. **执行步骤与复现。** 执行按小步推进：先运行 `git diff --stat && git diff --check && idf.py…` 记录基线，再实施与 统计返工率、缺陷类型、耗时、token 与证据完整率；结合 PWM 死区与互补输出… 相关的最小改动，每步运行 `idf.py set-target esp32s3 && idf.py build` 并保存退出码、输出摘要与耗时。 步骤记录 D16-new-006：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 「团队度量与看板：PWM 死区 R04 实战」的通过标准不是“能跑”，而是 双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界… 可重复复现；涉及硬件时明确区分主机模型验证与上板验证，不得混写。 通过标准（D16-new-006）：双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界…；证据形态 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（PWM 死区与互补输出…（补充：见「团队度量与看板：PWM 死区 R04 实战」）。
6. **失败模式与纠偏。** 「团队度量与看板：PWM 死区 R04 实战」的风险清单至少包含 死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足；纠正方式是在最小复现中复现该风险、修复后补回归断言并保留失败日志。 反例记录（D16-new-006）：死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足；次级风险 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「团队度量与看板：PWM 死区 R04 实战」）。
7. **权限数据与成本边界。** 权限按最小授权处理：只开放完成「团队度量与看板：PWM 死区 R04 实战」所需的目录、工具与网络端点，写操作与命令执行保留审批，敏感路径与密钥不进入上下文。 边界记录（D16-new-006）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径 评审工时、回归测试时间与代理上下文 token 预算（D16-new-006）（补充：见「团队度量与看板：PWM 死区 R04 实战」）。
8. **归档复查与迁移。** 复盘时保留成功路径、失败尝试与返工轮数，统计人工耗时与证据完整率，用趋势而非单次印象判断改进（补充：见「团队度量与看板：PWM 死区 R04 实战」）。 复查安排（D16-new-006）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册…（补充：见「团队度量与看板：PWM 死区 R04 实战」）。

### 团队规则、所有权与门禁（D16-new-006）

```yaml
# R04 团队规则示例（D16-new-006）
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
  review_sla_hours: 30
```

| 治理对象 | 负责人角色 | 门禁/检查 | 证据（D16-new-006） |
| --- | --- | --- | --- |
| 提示/规则文件 | @team-lead | 变更评审+版本号 | 记录 D16-new-006 |
| 硬件驱动 | @firmware-owner | 实测+上板证据 | 评审记录 |
| CI 门禁 | @infra-owner | 构建/测试/密钥扫描 | 流水线日志 |
| 成本与配额 | @budget-owner | 月度对账 | 记录 D16-new-006 |

## 风险与证据矩阵：团队度量与看板：PWM 死区 R04…（D16-new-006）

| 检查维度 | 「团队度量与看板：PWM 死区 R04 实战」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D16-new-006） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D16-new-006） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D16-new-006） |
| 风险样例 | 是否覆盖 死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足 | 反例、日志或测试用例 | 记录 D16-new-006 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D16-new-006 |

## 误区与纠正（D16-new-006）

1. **误区（D16-new-006）：** 在「团队度量与看板：PWM 死区 R04 实战」中把「统计返工率、缺陷类型、耗时、token 与证据完整率；结合 PWM…」当口号，没有写成可执行验收标准（D16-new-006）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比…，留档输出与未覆盖边界。
2. **误区（D16-new-006）：** 处理「团队度量与看板：PWM 死区 R04 实战」时忽略 死区过小造成直通、互补通道同时有效、故障未锁存反复重启… 的触发条件，只按顺利路径测试（D16-new-006）；**纠正：** 为 D16-new-006 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D16-new-006）：** 撰写「团队度量与看板：PWM 死区 R04 实战」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D16-new-006）；**纠正：** 回到 D16-new-006 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D16-new-006）：** 推进「团队度量与看板：PWM 死区 R04 实战」时放任范围扩张、密钥进入上下文或无关文件被改写（D16-new-006）；**纠正：** 对 D16-new-006 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D16-new-006）：** 交付「团队度量与看板：PWM 死区 R04 实战」时只记录成功结果，不保存失败尝试、耗时与成本口径（D16-new-006）；**纠正：** 为 D16-new-006 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 签字清单（D16-new-006）

- [ ] 已写明「团队度量与看板：PWM 死区 R04 实战」的范围、禁止项与完成定义（D16-new-006）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D16-new-006）（补充：见「团队度量与看板：PWM 死区 R04 实战」）
- [ ] 已确认关键参数 PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容… 与 STM32G4 TIM1 互补 / ESP32-S3… 实际版本一致（D16-new-006）（补充：见「团队度量与看板：PWM 死区 R04 实战」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D16-new-006）（补充：见「团队度量与看板：PWM 死区 R04 实战」）
- [ ] 已为 死区过小造成直通、互补通道同时有效、故障未锁存反复重启… 准备失败注入或反例检查（D16-new-006）（补充：见「团队度量与看板：PWM 死区 R04 实战」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D16-new-006）（补充：见「团队度量与看板：PWM 死区 R04 实战」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D16-new-006）（补充：见「团队度量与看板：PWM 死区 R04 实战」）
- [ ] 已将本页与相关 R04 页面互链并在团队模板/记录中归档（D16-new-006）（补充：见「团队度量与看板：PWM 死区 R04 实战」）

## 关联阅读（D16-new-006）

- R04 配套深化页：[r04-deepen-006-team-metrics-checklist.md](r04-deepen-006-team-metrics-checklist.md)
- 同模块关联：[r04-012-knowledge-retro.md](r04-012-knowledge-retro.md)
- 跨模块阅读 D19：[r04-001-benchmark-taskset.md](../d19-evaluation-improvement/r04-001-benchmark-taskset.md)（补充：见「团队度量与看板：PWM 死区 R04 实战」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「团队度量与看板：PWM 死区 R04 实战」）

## 来源与核验日期（D16-new-006）

以下来源用于「团队度量与看板：PWM 死区 R04 实战」口径核对（记录 D16-new-006），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-new-006）（补充：见「团队度量与看板：PWM 死区 R04 实战」）
- ESP-IDF ESP32-S3 MCPWM 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-new-006）（补充：见「团队度量与看板：PWM 死区 R04 实战」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-new-006）（补充：见「团队度量与看板：PWM 死区 R04 实战」）
- NIST SSDF：[https://csrc.nist.gov/projects/ssdf](https://csrc.nist.gov/projects/ssdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-new-006）
- SLSA 供应链框架：[https://slsa.dev/](https://slsa.dev/)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-new-006）（补充：见「团队度量与看板：PWM 死区 R04 实战」）
