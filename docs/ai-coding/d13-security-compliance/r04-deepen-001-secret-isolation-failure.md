---
title: "深化：密钥与敏感代码隔离：电池充电 R04 实战——失败案例与反例复盘"
description: "失败案例与反例复盘：围绕「密钥与敏感代码隔离：电池充电 R04 实战」补充 锂电池充电与保护 场景的失败证据、对比维度、团队清单与可复现记录（第2层 R04，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d13", "round/r04", "安全、隐私与合规许可", "深化", "battery-charge"]
category: AI 辅助开发
round: R04
updated: 2026-12-16
verified_at: 2026-12-16
deepened_in: 第2层R04
base_page: "d13-security-compliance/r04-001-secret-isolation.md"
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 ADC oneshot 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux Kernel IIO 子系统文档 · https://docs.kernel.org/iio/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OWASP LLM Top 10 · https://genai.owasp.org/llm-top-10/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "SPDX 许可证列表 · https://spdx.org/licenses/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 深化：密钥与敏感代码隔离：电池充电 R04 实战——失败案例与反例复盘

「深化：密钥与敏感代码隔离：电池充电 R04 实战——失败案例与反例复盘」的讨论对象是 STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840…，验收锚点为 `idf.py set-target esp32s3 && idf.py build`；本文把操作顺序、事实来源与反例放在同一页便于复核。 本页记录 D13-deepen-001：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作…」，核验日期 2026-12-16。

## 场景事实卡：深化：密钥与敏感代码隔离：电池充电…（D13-deepen-001）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840 SAADC（锂电池充电与保护） · 记录 D13-deepen-001 |
| 主题焦点 | 失败案例与反例复盘：围绕「密钥与敏感代码隔离：电池充电 R04 实战」补充 锂电池充电与保护 场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D13-deepen-001 |
| 关键参数/锚点 | VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…；单节 4.2 V 恒压，充电电流 0.5C，CC→CV 切换，NTC 温度窗口 0–45…；记录 D13-deepen-001 · 记录 D13-deepen-001 |
| 寄存器/事实/环境 | ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840 SAADC 通道与增益配置；手册依据：STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档… · 记录 D13-deepen-001 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D13-deepen-001 |
| 验收指标 | 完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作；证据可追溯到需求编号与官方手册章节（D13-deepen-001） · 记录 D13-deepen-001 |
| 适用版本/核验日期 | STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；Linux IIO…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D13-deepen-001 |

## 10 条具体事实（D13-deepen-001）

- **事实 1：** Linux IIO 子系统通过 sysfs/字符设备暴露 ADC 通道，适合 Linux 板监控电池电压（D13-deepen-001）（补充：见「深化：密钥与敏感代码隔离：电池充电 R04 实战——失败案例与反例复盘」）
- **事实 2：** 单节锂离子电池恒压 4.2 V，充电电流按容量 0.5C 设定并记录容量与温度（D13-deepen-001）（补充：见「深化：密钥与敏感代码隔离：电池充电 R04 实战——失败案例与反例复盘」）
- **事实 3：** NTC 温度窗口 0–45 °C 为常见充电允许范围，需按所选电池数据手册确认（D13-deepen-001）（补充：见「深化：密钥与敏感代码隔离：电池充电 R04 实战——失败案例与反例复盘」）
- **事实 4：** 终止电流 0.05C 与 CC→CV 切换点以充电 IC 数据手册和电池规格书为准（D13-deepen-001）（补充：见「深化：密钥与敏感代码隔离：电池充电 R04 实战——失败案例与反例复盘」）
- **事实 5：** 反接与 NTC 开路注入必须触发 FAULT 并在日志中记录故障码（D13-deepen-001）（补充：见「深化：密钥与敏感代码隔离：电池充电 R04 实战——失败案例与反例复盘」）
- **事实 6：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、nRF52840 PS、ESP-IDF v5.x 与 Linux 6.x IIO 文档（D13-deepen-001）（补充：见「深化：密钥与敏感代码隔离：电池充电 R04 实战——失败案例与反例复盘」）
- **事实 7：** STM32G4 ADC 可按通道序列采样 VBAT 分压与 NTC 电压，必要时配合 DMA 搬运（D13-deepen-001）（补充：见「深化：密钥与敏感代码隔离：电池充电 R04 实战——失败案例与反例复盘」）
- **事实 8：** STM32G4 I2C 外设可读写充电 IC 的配置与状态寄存器，需注明 7 位地址（D13-deepen-001）（补充：见「深化：密钥与敏感代码隔离：电池充电 R04 实战——失败案例与反例复盘」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 3254/4095、Vref 3300 mV 换算约 2622 mV；PWM 周期 4254 tick、占空比 150‰ 对应比较值 638（D13-deepen-001）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D13-deepen-001）（补充：见「深化：密钥与敏感代码隔离：电池充电 R04 实战——失败案例与反例复盘」）

## 场景拆解与适用边界：深化：密钥与敏感代码隔离：电池充电…（D13-deepen-001）

「深化：密钥与敏感代码隔离：电池充电 R04 实战——失败案例与反例复盘」面向需要交付结果的读者：读完应能说清对象 STM32G4 ADC/I2C / ESP32-S3 ADC /…、关键参数 VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…；单节 4.2 V 恒压… 与如何证明结果正确。

从风险控制看，充电截止电压超规格、NTC 未接或阻值范围错、反接无保护、散热不足导致温升超限 必须前置检查；同时要防止 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「深化：密钥与敏感代码隔离：电池充电 R04 实战——失败案例与反例复盘」）。建议把两项写成失败注入或反例，并在 idf.py set-target esp32s3 && idf.py build 的复验记录中附上原始输出与结论（D13-deepen-001）（补充：见「深化：密钥与敏感代码隔离：电池充电 R04 实战——失败案例与反例复盘」）。

记录 D13-deepen-001 的复核提示：把 STM32G4 参考手册 RM0440 的章节号、本地命令输出与失败样本放进同一证据目录；涉及 失败案例与反例复盘：围绕「密钥与敏感代码隔离：电池充电 R04 实战」补充 锂电池充电与保护… 的判断写清输入、预期、实测和差异，便于另一位工程师复现 secret-isolation-failure。

## 落地步骤要点（D13-deepen-001）

1. **范围与完成定义。** 把「深化：密钥与敏感代码隔离：电池充电 R04 实战——失败案例与反例复盘」当作一次可回滚的小工程：目标、禁止项与回滚点先写入任务卡，再启动任何命令或补丁。 记录 D13-deepen-001 的对象为 STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840…，范围为 锂电池充电与保护 的规格、实现、测试与验收证据（D13-deepen-001）。
2. **输入证据与上下文。** 把 STM32G4 参考手册 RM0440 的官方章节与本地命令输出放在同一证据目录，按 STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840… 的版本过滤；与 失败案例与反例复盘：围绕「密钥与敏感代码隔离：电池充电 R04 实战」补充 锂电池充电与保护… 无关的长日志先裁剪成带路径的索引。 本页输入标识 secret-isolation-failure，来源锚点 STM32G4 参考手册 RM0440，禁止噪声 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 事实层先锁定版本前提（STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC…），再引用 ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840 SAADC 通道与增益配置；手册依据… 与 VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…；单节 4.2 V 恒压…；旧文章与当前官方文档冲突时以当前官方文档和可复现实验为准（补充：见「深化：密钥与敏感代码隔离：电池充电 R04 实战——失败案例与反例复盘」）。 核验口径 D13-deepen-001：参数 VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…；单节 4.2 V 恒压…；手册依据 STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC…。
4. **执行步骤与复现。** 把复现命令写成脚本并固定顺序：`git diff --stat && git diff --check && idf.py…` 采集基线，修改后执行 `idf.py set-target esp32s3 && idf.py build` 比较修复前后输出，失败则回退到上一可复现点（补充：见「深化：密钥与敏感代码隔离：电池充电 R04 实战——失败案例与反例复盘」）。 步骤记录 D13-deepen-001：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 对「深化：密钥与敏感代码隔离：电池充电 R04 实战——失败案例与反例复盘」的验收把 完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作 转成可执行断言或观测步骤，预期值、实测值、差异与三态结论（通过/需复核/驳回）写入 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（锂电池充电与保护）。 通过标准（D13-deepen-001）：完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作…；证据形态 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（锂电池充电与保护）（补充：见「深化：密钥与敏感代码隔离：电池充电 R04 实战——失败案例与反例复盘」）。
6. **失败模式与纠偏。** 「深化：密钥与敏感代码隔离：电池充电 R04 实战——失败案例与反例复盘」的风险清单至少包含 充电截止电压超规格、NTC 未接或阻值范围错、反接无保护、散热不足导致温升超限；纠正方式是在最小复现中复现该风险、修复后补回归断言并保留失败日志。 反例记录（D13-deepen-001）：充电截止电压超规格、NTC 未接或阻值范围错、反接无保护、散热不足导致温升超限；次级风险 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「深化：密钥与敏感代码隔离：电池充电 R04 实战——失败案例与反例复盘」）。
7. **权限数据与成本边界。** 成本口径按 评审工时、回归测试时间与代理上下文 token 预算（D13-deepen-001） 记录；调用量或工时超限时先压缩上下文、缩小任务或切换更小模型，而不是无上限重试（补充：见「深化：密钥与敏感代码隔离：电池充电 R04 实战——失败案例与反例复盘」）。 边界记录（D13-deepen-001）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径 评审工时、回归测试时间与代理上下文 token 预算（D13-deepen-001）（补充：见「深化：密钥与敏感代码隔离：电池充电 R04 实战——失败案例与反例复盘」）。
8. **归档复查与迁移。** 交付后写清「深化：密钥与敏感代码隔离：电池充电 R04 实战——失败案例与反例复盘」的适用边界、失败案例与反例复盘：围绕「密钥与敏感代码隔离：电池充电 R04 实战」补充 锂电池充电与保护… 的遗留项与下次复查日期，把有效做法回写团队模板与检查清单。 复查安排（D13-deepen-001）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC…（补充：见「深化：密钥与敏感代码隔离：电池充电 R04 实战——失败案例与反例复盘」）。

### 安全检查与数据分级（D13-deepen-001）

```bash
# R04 安全与许可核对（D13-deepen-001）
# 1) 扫描密钥与敏感文件，输出只保留命中位置不打印真值
git grep -n -I -E '(sk-|ghp_|AKIA|BEGIN .*PRIVATE KEY)' || true
git status --short && git diff --check
# 2) 依赖许可证与 SBOM 线索（按项目选择）
# cargo audit / pip-audit / npm audit --omit=dev
# 3) 最小授权与脱敏复核：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认
# 4) 验收：idf.py set-target esp32s3 && idf.py build
```

| 数据级别 | 可进入上下文的形态 | 可用模型/工具 | 留痕要求（D13-deepen-001） |
| --- | --- | --- | --- |
| 公开 | 原始文档/公开代码 | 本地或云端 | 记录来源与日期 |
| 内部 | 脱敏后片段/摘要 | 经批准工具 | 记录 D13-deepen-001 |
| 机密 | 不进入云端上下文 | 仅本地受控环境 | 审批与审计日志 |
| 个人数据 | 去标识化或禁止 | 按合规评估 | DPA 与访问记录 |

## 验收判定表：深化：密钥与敏感代码隔离：电池充电…（D13-deepen-001）

| 检查维度 | 「深化：密钥与敏感代码隔离：电池充电 R04…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D13-deepen-001） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D13-deepen-001） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D13-deepen-001） |
| 风险样例 | 是否覆盖 充电截止电压超规格、NTC 未接或阻值范围错、反接无保护… | 反例、日志或测试用例 | 记录 D13-deepen-001 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D13-deepen-001 |

## 误区与纠正（D13-deepen-001）

1. **误区（D13-deepen-001）：** 在「深化：密钥与敏感代码隔离：电池充电 R04…」中把「失败案例与反例复盘：围绕「密钥与敏感代码隔离：电池充电 R04 实战」补充…」当口号，没有写成可执行验收标准（D13-deepen-001）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压…，留档输出与未覆盖边界。
2. **误区（D13-deepen-001）：** 处理「深化：密钥与敏感代码隔离：电池充电 R04…」时忽略 充电截止电压超规格、NTC 未接或阻值范围错、反接无保护… 的触发条件，只按顺利路径测试（D13-deepen-001）；**纠正：** 为 D13-deepen-001 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D13-deepen-001）：** 撰写「深化：密钥与敏感代码隔离：电池充电 R04…」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D13-deepen-001）；**纠正：** 回到 D13-deepen-001 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D13-deepen-001）：** 推进「深化：密钥与敏感代码隔离：电池充电 R04…」时放任范围扩张、密钥进入上下文或无关文件被改写（D13-deepen-001）；**纠正：** 对 D13-deepen-001 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D13-deepen-001）：** 交付「深化：密钥与敏感代码隔离：电池充电 R04…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D13-deepen-001）；**纠正：** 为 D13-deepen-001 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 放行检查（D13-deepen-001）

- [ ] 已写明「深化：密钥与敏感代码隔离：电池充电 R04 实战——失败案例与反例复盘」的范围、禁止项与完成定义（D13-deepen-001）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D13-deepen-001）（补充：见「深化：密钥与敏感代码隔离：电池充电 R04 实战——失败案例与反例复盘」）
- [ ] 已确认关键参数 VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT… 与 STM32G4 ADC/I2C / ESP32-S3 ADC… 实际版本一致（D13-deepen-001）（补充：见「深化：密钥与敏感代码隔离：电池充电 R04 实战——失败案例与反例复盘」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D13-deepen-001）（补充：见「深化：密钥与敏感代码隔离：电池充电 R04 实战——失败案例与反例复盘」）
- [ ] 已为 充电截止电压超规格、NTC 未接或阻值范围错、反接无保护… 准备失败注入或反例检查（D13-deepen-001）（补充：见「深化：密钥与敏感代码隔离：电池充电 R04 实战——失败案例与反例复盘」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D13-deepen-001）（补充：见「深化：密钥与敏感代码隔离：电池充电 R04 实战——失败案例与反例复盘」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D13-deepen-001）（补充：见「深化：密钥与敏感代码隔离：电池充电 R04 实战——失败案例与反例复盘」）
- [ ] 已将本页与相关 R04 页面互链并在团队模板/记录中归档（D13-deepen-001）（补充：见「深化：密钥与敏感代码隔离：电池充电 R04 实战——失败案例与反例复盘」）

## 延伸页面（D13-deepen-001）

- R04 基础页：[r04-001-secret-isolation.md](r04-001-secret-isolation.md)
- 同模块关联：[r04-deepen-011-firmware-key-handling-boundary.md](r04-deepen-011-firmware-key-handling-boundary.md)
- 跨模块阅读 D16：[r04-001-agents-md-rules.md](../d16-team-governance/r04-001-agents-md-rules.md)（补充：见「深化：密钥与敏感代码隔离：电池充电 R04 实战——失败案例与反例复盘」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：密钥与敏感代码隔离：电池充电 R04 实战——失败案例与反例复盘」）

## 来源与核验日期（D13-deepen-001）

以下来源用于「深化：密钥与敏感代码隔离：电池充电 R04…」口径核对（记录 D13-deepen-001），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-deepen-001）（补充：见「深化：密钥与敏感代码隔离：电池充电 R04 实战——失败案例与反例复盘」）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-deepen-001）（补充：见「深化：密钥与敏感代码隔离：电池充电 R04 实战——失败案例与反例复盘」）
- ESP-IDF ESP32-S3 ADC oneshot 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-deepen-001）（补充：见「深化：密钥与敏感代码隔离：电池充电 R04 实战——失败案例与反例复盘」）
- Linux Kernel IIO 子系统文档：[https://docs.kernel.org/iio/index.html](https://docs.kernel.org/iio/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-deepen-001）（补充：见「深化：密钥与敏感代码隔离：电池充电 R04 实战——失败案例与反例复盘」）
- OWASP LLM Top 10：[https://genai.owasp.org/llm-top-10/](https://genai.owasp.org/llm-top-10/)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-deepen-001）
- SPDX 许可证列表：[https://spdx.org/licenses/](https://spdx.org/licenses/)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-deepen-001）（补充：见「深化：密钥与敏感代码隔离：电池充电 R04 实战——失败案例与反例复盘」）
