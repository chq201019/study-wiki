---
title: "R04 专题：官方文档交叉核对流程（电池充电）"
description: "记录来源、版本、章节、日期并处理冲突；结合 锂电池充电与保护（STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840 SAADC）给出可执行步骤、模板、反例与验收证据（第2层 R04，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d14", "round/r04", "幻觉与事实核验", "新写", "battery-charge"]
category: AI 辅助开发
round: R04
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 ADC oneshot 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux Kernel IIO 子系统文档 · https://docs.kernel.org/iio/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# R04 专题：官方文档交叉核对流程（电池充电）

这是一页可以照着执行的「R04 专题：官方文档交叉核对流程（电池充电）」记录：先看事实锚点与边界，再运行示例，最后用检查清单逐项签字。 本页记录 D14-new-004：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作…」，核验日期 2026-12-16。

## 场景事实卡：R04 专题：官方文档交叉核对流程…（D14-new-004）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840 SAADC（锂电池充电与保护） · 记录 D14-new-004 |
| 主题焦点 | 记录来源、版本、章节、日期并处理冲突；结合 锂电池充电与保护（STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840 SAADC）给出可执行步骤、模板、反例与验收证据 · 记录 D14-new-004 |
| 关键参数/锚点 | VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…；单节 4.2 V 恒压，充电电流 0.5C，CC→CV 切换，NTC 温度窗口 0–45…；记录 D14-new-004 · 记录 D14-new-004 |
| 寄存器/事实/环境 | ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840 SAADC 通道与增益配置；手册依据：STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档… · 记录 D14-new-004 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D14-new-004 |
| 验收指标 | 完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作；证据可追溯到需求编号与官方手册章节（D14-new-004） · 记录 D14-new-004 |
| 适用版本/核验日期 | STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；Linux IIO…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D14-new-004 |

## 10 条具体事实（D14-new-004）

- **事实 1：** STM32G4 I2C 外设可读写充电 IC 的配置与状态寄存器，需注明 7 位地址（D14-new-004）（补充：见「R04 专题：官方文档交叉核对流程（电池充电）」）
- **事实 2：** nRF52840 SAADC 支持多通道扫描、可编程增益与参考选择，用于电池/温度采样（D14-new-004）（补充：见「R04 专题：官方文档交叉核对流程（电池充电）」）
- **事实 3：** ESP-IDF ESP32-S3 ADC oneshot 文档可用于 VBAT 分压与 NTC 电压的周期采样（D14-new-004）（补充：见「R04 专题：官方文档交叉核对流程（电池充电）」）
- **事实 4：** Linux IIO 子系统通过 sysfs/字符设备暴露 ADC 通道，适合 Linux 板监控电池电压（D14-new-004）（补充：见「R04 专题：官方文档交叉核对流程（电池充电）」）
- **事实 5：** 单节锂离子电池恒压 4.2 V，充电电流按容量 0.5C 设定并记录容量与温度（D14-new-004）（补充：见「R04 专题：官方文档交叉核对流程（电池充电）」）
- **事实 6：** NTC 温度窗口 0–45 °C 为常见充电允许范围，需按所选电池数据手册确认（D14-new-004）（补充：见「R04 专题：官方文档交叉核对流程（电池充电）」）
- **事实 7：** 终止电流 0.05C 与 CC→CV 切换点以充电 IC 数据手册和电池规格书为准（D14-new-004）（补充：见「R04 专题：官方文档交叉核对流程（电池充电）」）
- **事实 8：** 反接与 NTC 开路注入必须触发 FAULT 并在日志中记录故障码（D14-new-004）（补充：见「R04 专题：官方文档交叉核对流程（电池充电）」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 445/4095、Vref 3300 mV 换算约 358 mV；PWM 周期 1541 tick、占空比 636‰ 对应比较值 980（D14-new-004）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D14-new-004）（补充：见「R04 专题：官方文档交叉核对流程（电池充电）」）

## 场景拆解与适用边界：R04 专题：官方文档交叉核对流程…（D14-new-004）

围绕「R04 专题：官方文档交叉核对流程（电池充电）」，下面给出可直接复制的示例、参数表、反例与验收口径，核心焦点是「记录来源、版本、章节、日期并处理冲突；结合 锂电池充电与保护（STM32G4 ADC/I2C…」。

记录 D14-new-004 的成本与权限边界：评审工时、回归测试时间与代理上下文 token 预算（D14-new-004）；只开放完成任务必需的目录与网络端点，敏感日志先脱敏，超出预算先缩小范围而不是无限重试。

若本页 doc-cross-check 的检查结果与预期不一致，按三步处理：保存失败现场 → 对照 STM32G4 参考手册 RM0440 核对版本/章节 → 用 idf.py set-target esp32s3 && idf.py build 构造最小回归断言。修复后在记录 D14-new-004 中写明旧结论、新结论与复查日期。

## 落地步骤要点（D14-new-004）

1. **范围与完成定义。** 在「R04 专题：官方文档交叉核对流程（电池充电）」开始前固定范围：对象是 STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840…，验收以「完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作…」为唯一完成定义，超出部分记录到后续清单。 记录 D14-new-004 的对象为 STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840…，范围为 锂电池充电与保护 的规格、实现、测试与验收证据（D14-new-004）。
2. **输入证据与上下文。** 整理「R04 专题：官方文档交叉核对流程（电池充电）」输入时区分常驻规则、任务输入与按需证据三层：常驻层放 ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840 SAADC 通道与增益配置；手册依据…，按需层只给与 VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…；单节 4.2 V 恒压… 相关的片段，未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据 全部排除。 本页输入标识 doc-cross-check，来源锚点 STM32G4 参考手册 RM0440，禁止噪声 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 事实层先锁定版本前提（STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC…），再引用 ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840 SAADC 通道与增益配置；手册依据… 与 VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…；单节 4.2 V 恒压…；旧文章与当前官方文档冲突时以当前官方文档和可复现实验为准（补充：见「R04 专题：官方文档交叉核对流程（电池充电）」）。 核验口径 D14-new-004：参数 VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…；单节 4.2 V 恒压…；手册依据 STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC…。
4. **执行步骤与复现。** 把复现命令写成脚本并固定顺序：`git diff --stat && git diff --check && idf.py…` 采集基线，修改后执行 `idf.py set-target esp32s3 && idf.py build` 比较修复前后输出，失败则回退到上一可复现点（补充：见「R04 专题：官方文档交叉核对流程（电池充电）」）。 步骤记录 D14-new-004：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 以 `idf.py set-target esp32s3 && idf.py build` 为主验证命令，记录 验收标准逐条可执行，证据映射覆盖 100%，关键寄存器/时序按 STM32G4 ADC/I2C / ESP32-S3 ADC /…，并把未覆盖边界、人工复核项与原始日志一并归档（补充：见「R04 专题：官方文档交叉核对流程（电池充电）」）。 通过标准（D14-new-004）：完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作…；证据形态 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（锂电池充电与保护）（补充：见「R04 专题：官方文档交叉核对流程（电池充电）」）。
6. **失败模式与纠偏。** 最常见失误是把 充电截止电压超规格、NTC 未接或阻值范围错、反接无保护、散热不足导致温升超限 当成小问题跳过，结果在 STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840… 上表现为间歇性故障、重复返工或无法复现的回归；把它写成反例与失败注入（补充：见「R04 专题：官方文档交叉核对流程（电池充电）」）。 反例记录（D14-new-004）：充电截止电压超规格、NTC 未接或阻值范围错、反接无保护、散热不足导致温升超限；次级风险 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「R04 专题：官方文档交叉核对流程（电池充电）」）。
7. **权限数据与成本边界。** 成本口径按 评审工时、回归测试时间与代理上下文 token 预算（D14-new-004） 记录；调用量或工时超限时先压缩上下文、缩小任务或切换更小模型，而不是无上限重试（补充：见「R04 专题：官方文档交叉核对流程（电池充电）」）。 边界记录（D14-new-004）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径 评审工时、回归测试时间与代理上下文 token 预算（D14-new-004）（补充：见「R04 专题：官方文档交叉核对流程（电池充电）」）。
8. **归档复查与迁移。** 复盘时保留成功路径、失败尝试与返工轮数，统计人工耗时与证据完整率，用趋势而非单次印象判断改进（补充：见「R04 专题：官方文档交叉核对流程（电池充电）」）。 复查安排（D14-new-004）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC…（补充：见「R04 专题：官方文档交叉核对流程（电池充电）」）。

### 事实核验记录与验证阶梯（D14-new-004）

```yaml
# R04 事实核验记录（D14-new-004）
claim: "记录来源、版本、章节、日期并处理冲突；结合 锂电池充电与保护（STM32G4 ADC/I2C /…"
sources:
  - name: "STM32G4 参考手册 RM0440"
    verified_at: "2026-12-16"
    version_section: "STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC…"
checks:
  - level: L1_compile
    action: "本地编译/静态检查"
    evidence: "退出码与告警摘要"
  - level: L2_test
    command: "idf.py set-target esp32s3 && idf.py build"
    expected: "完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压…"
  - level: L3_host_model
    action: "主机模型/协议模拟验证"
    note: "未上板不得写成上板通过"
  - level: L4_board
    action: "目标板波形/寄存器读回"
    note: "高风险寄存器与电气项必须人工签字"
human_review: "待上板/待手册核对项单独列出"
```

| 核验阶梯 | 适用事实 | 证据 | 结论（D14-new-004） |
| --- | --- | --- | --- |
| L1 编译 | API/类型/签名 | 编译器退出码 | 记录 D14-new-004 |
| L2 测试 | 行为与边界 | 测试计数与日志 | 通过/驳回 |
| L3 主机模型 | 协议/状态机 | 可复现实验记录 | 不等于上板 |
| L4 上板 | 时序/电气/寄存器 | 波形与读回 | 需人工签字 |

## 验收判定表：R04 专题：官方文档交叉核对流程…（D14-new-004）

| 检查维度 | 「R04 专题：官方文档交叉核对流程（电池充电）」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D14-new-004） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D14-new-004） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D14-new-004） |
| 风险样例 | 是否覆盖 充电截止电压超规格、NTC 未接或阻值范围错、反接无保护… | 反例、日志或测试用例 | 记录 D14-new-004 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D14-new-004 |

## 误区与纠正（D14-new-004）

1. **误区（D14-new-004）：** 在「R04 专题：官方文档交叉核对流程（电池充电）」中把「记录来源、版本、章节、日期并处理冲突；结合 锂电池充电与保护（STM32G4…」当口号，没有写成可执行验收标准（D14-new-004）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压…，留档输出与未覆盖边界。
2. **误区（D14-new-004）：** 处理「R04 专题：官方文档交叉核对流程（电池充电）」时忽略 充电截止电压超规格、NTC 未接或阻值范围错、反接无保护… 的触发条件，只按顺利路径测试（D14-new-004）；**纠正：** 为 D14-new-004 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D14-new-004）：** 撰写「R04 专题：官方文档交叉核对流程（电池充电）」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D14-new-004）；**纠正：** 回到 D14-new-004 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D14-new-004）：** 推进「R04 专题：官方文档交叉核对流程（电池充电）」时放任范围扩张、密钥进入上下文或无关文件被改写（D14-new-004）；**纠正：** 对 D14-new-004 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D14-new-004）：** 交付「R04 专题：官方文档交叉核对流程（电池充电）」时只记录成功结果，不保存失败尝试、耗时与成本口径（D14-new-004）；**纠正：** 为 D14-new-004 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 交付前自查（D14-new-004）

- [ ] 已写明「R04 专题：官方文档交叉核对流程（电池充电）」的范围、禁止项与完成定义（D14-new-004）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D14-new-004）（补充：见「R04 专题：官方文档交叉核对流程（电池充电）」）
- [ ] 已确认关键参数 VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT… 与 STM32G4 ADC/I2C / ESP32-S3 ADC… 实际版本一致（D14-new-004）（补充：见「R04 专题：官方文档交叉核对流程（电池充电）」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D14-new-004）（补充：见「R04 专题：官方文档交叉核对流程（电池充电）」）
- [ ] 已为 充电截止电压超规格、NTC 未接或阻值范围错、反接无保护… 准备失败注入或反例检查（D14-new-004）（补充：见「R04 专题：官方文档交叉核对流程（电池充电）」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D14-new-004）（补充：见「R04 专题：官方文档交叉核对流程（电池充电）」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D14-new-004）（补充：见「R04 专题：官方文档交叉核对流程（电池充电）」）
- [ ] 已将本页与相关 R04 页面互链并在团队模板/记录中归档（D14-new-004）（补充：见「R04 专题：官方文档交叉核对流程（电池充电）」）

## 延伸页面（D14-new-004）

- R04 配套深化页：[r04-deepen-004-doc-cross-check-measured-note.md](r04-deepen-004-doc-cross-check-measured-note.md)
- 同模块关联：[r04-010-unit-dimension.md](r04-010-unit-dimension.md)
- 跨模块阅读 D17：[r04-001-adc-scale.md](../d17-case-studies/r04-001-adc-scale.md)（补充：见「R04 专题：官方文档交叉核对流程（电池充电）」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「R04 专题：官方文档交叉核对流程（电池充电）」）

## 来源与核验日期（D14-new-004）

以下来源用于「R04 专题：官方文档交叉核对流程（电池充电）」口径核对（记录 D14-new-004），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-new-004）（补充：见「R04 专题：官方文档交叉核对流程（电池充电）」）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-new-004）（补充：见「R04 专题：官方文档交叉核对流程（电池充电）」）
- ESP-IDF ESP32-S3 ADC oneshot 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-new-004）（补充：见「R04 专题：官方文档交叉核对流程（电池充电）」）
- Linux Kernel IIO 子系统文档：[https://docs.kernel.org/iio/index.html](https://docs.kernel.org/iio/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-new-004）（补充：见「R04 专题：官方文档交叉核对流程（电池充电）」）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-new-004）
