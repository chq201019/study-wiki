---
title: "从需求到证据：ADC 采样校准 验收标准与追踪矩阵"
description: "为 ADC 采样与校准（ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040 ADC）编写 验收标准与追踪矩阵：Given-When-Then、需求编号与证据映射；寄存器/引脚/时序逐条附官方手册章节与版本（第2层 R04，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d03", "round/r04", "规格驱动开发", "新写", "adc-sample"]
category: AI 辅助开发
round: R04
updated: 2026-12-16
verified_at: 2026-12-16
manual_ref: "ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节；RP2040 数据手册 ADC 章节"
sources:
  - "ESP-IDF ESP32-S3 ADC oneshot 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ADR 官方索引 · https://adr.github.io/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Gherkin 参考 · https://cucumber.io/docs/gherkin/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 从需求到证据：ADC 采样校准 验收标准与追踪矩阵

用「从需求到证据：ADC 采样校准 验收标准与追踪矩阵」完成一次闭环交付，需要同时照顾参数正确、证据可追溯与权限可控；下面按这三点组织内容。 本页记录 D03-new-004：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码…」，核验日期 2026-12-16。

## 场景事实卡：从需求到证据：ADC 采样校准…（D03-new-004）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040 ADC（ADC 采样与校准） · 记录 D03-new-004 |
| 主题焦点 | 为 ADC 采样与校准（ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040 ADC）编写 验收标准与追踪矩阵：Given-When-Then、需求编号与证据映射；寄存器/引脚… · 记录 D03-new-004 |
| 关键参数/锚点 | 模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10 kSPS、采样保持 ≥2 µs、DMA 半缓冲 128 点；输入…；记录 D03-new-004 · 记录 D03-new-004 |
| 寄存器/事实/环境 | STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot 衰减与校准配置；RP2040 ADC_CS/ADC_FIFO（12 位）；手册依据：ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4… · 记录 D03-new-004 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D03-new-004 |
| 验收指标 | 输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码；证据可追溯到需求编号与官方手册章节（D03-new-004） · 记录 D03-new-004 |
| 适用版本/核验日期 | ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节；RP2040 数据手册 ADC 章节；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D03-new-004 |

## 10 条具体事实（D03-new-004）

- **事实 1：** 示例采样率 10 kSPS 对应周期 100 µs，采样保持时间设置 ≥2 µs（D03-new-004）（补充：见「从需求到证据：ADC 采样校准 验收标准与追踪矩阵」）
- **事实 2：** DMA 半缓冲 128 点，12 位单通道双缓冲约 256 B 数据（D03-new-004）（补充：见「从需求到证据：ADC 采样校准 验收标准与追踪矩阵」）
- **事实 3：** 超量程注入用例：raw=4096（12 位）必须返回参数错误而不是回绕（D03-new-004）（补充：见「从需求到证据：ADC 采样校准 验收标准与追踪矩阵」）
- **事实 4：** 文档核验日期 2026-12-16，适用 ESP-IDF v5.x、STM32G4 RM0440 与 RP2040 数据手册（D03-new-004）（补充：见「从需求到证据：ADC 采样校准 验收标准与追踪矩阵」）
- **事实 5：** 验收命令输出必须包含转换次数、丢点计数与测试退出码（D03-new-004）（补充：见「从需求到证据：ADC 采样校准 验收标准与追踪矩阵」）
- **事实 6：** ESP32-S3 ADC1 通道 CH0–CH9 对应 GPIO1–GPIO10（ESP-IDF esp-adc 文档）（D03-new-004）（补充：见「从需求到证据：ADC 采样校准 验收标准与追踪矩阵」）
- **事实 7：** ESP32-S3 ADC oneshot 文档给出衰减、位宽与校准接口，默认 12 位结果 0–4095（D03-new-004）（补充：见「从需求到证据：ADC 采样校准 验收标准与追踪矩阵」）
- **事实 8：** STM32G4 ADC 转换结果位于 ADC_DR，序列由 SQR1/SQR2 配置，可选 DMA 循环搬运（D03-new-004）（补充：见「从需求到证据：ADC 采样校准 验收标准与追踪矩阵」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 3415/4095、Vref 3300 mV 换算约 2752 mV；PWM 周期 4415 tick、占空比 311‰ 对应比较值 1373（D03-new-004）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 ESP-IDF ESP32-S3 ADC oneshot 文档（https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html），核验日期 2026-12-16（D03-new-004）（补充：见「从需求到证据：ADC 采样校准 验收标准与追踪矩阵」）

## 场景拆解与适用边界：从需求到证据：ADC 采样校准…（D03-new-004）

本页从工程落地角度拆解「从需求到证据：ADC 采样校准 验收标准与追踪矩阵」，把「为 ADC 采样与校准（ESP32-S3 ADC1 / STM32G4 ADC1+DMA /…」转成可执行的输入、动作、产物与证据，覆盖 ESP32-S3 ADC1 / STM32G4 ADC1+DMA /…。

团队复用时，把 adc-sample-acceptance 对应的任务书、反例与检查清单放入模板库，并在设计评审或合并前核对 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐、规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件 与成本口径 评审工时、回归测试时间与代理上下文 token 预算（D03-new-004），避免同类问题在 ESP32-S3 ADC1 / STM32G4 ADC1+DMA /… 上重复出现。

若本页 adc-sample-acceptance 的检查结果与预期不一致，按三步处理：保存失败现场 → 对照 ESP-IDF ESP32-S3 ADC oneshot 文档 核对版本/章节 → 用 idf.py set-target esp32s3 && idf.py build 构造最小回归断言。修复后在记录 D03-new-004 中写明旧结论、新结论与复查日期。

## 落地步骤要点（D03-new-004）

1. **范围与完成定义。** 把「从需求到证据：ADC 采样校准 验收标准与追踪矩阵」当作一次可回滚的小工程：目标、禁止项与回滚点先写入任务卡，再启动任何命令或补丁。 记录 D03-new-004 的对象为 ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040…，范围为 ADC 采样与校准 的规格、实现、测试与验收证据（D03-new-004）。
2. **输入证据与上下文。** 把 ESP-IDF ESP32-S3 ADC oneshot 文档 的官方章节与本地命令输出放在同一证据目录，按 ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040… 的版本过滤；与 为 ADC 采样与校准（ESP32-S3 ADC1 / STM32G4 ADC1+DMA /… 无关的长日志先裁剪成带路径的索引。 本页输入标识 adc-sample-acceptance，来源锚点 ESP-IDF ESP32-S3 ADC oneshot 文档，禁止噪声 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 事实层先锁定版本前提（ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节…），再引用 STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot 衰减与校准配置；RP2040… 与 模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10…；旧文章与当前官方文档冲突时以当前官方文档和可复现实验为准（补充：见「从需求到证据：ADC 采样校准 验收标准与追踪矩阵」）。 核验口径 D03-new-004：参数 模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10…；手册依据 ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节…。
4. **执行步骤与复现。** 执行按小步推进：先运行 `git diff --stat && git diff --check && idf.py…` 记录基线，再实施与 为 ADC 采样与校准（ESP32-S3 ADC1 / STM32G4 ADC1+DMA /… 相关的最小改动，每步运行 `idf.py set-target esp32s3 && idf.py build` 并保存退出码、输出摘要与耗时（补充：见「从需求到证据：ADC 采样校准 验收标准与追踪矩阵」）。 步骤记录 D03-new-004：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 以 `idf.py set-target esp32s3 && idf.py build` 为主验证命令，记录 验收标准逐条可执行，证据映射覆盖 100%，关键寄存器/时序按 ESP32-S3 ADC1 / STM32G4 ADC1+DMA…，并把未覆盖边界、人工复核项与原始日志一并归档（补充：见「从需求到证据：ADC 采样校准 验收标准与追踪矩阵」）。 通过标准（D03-new-004）：输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码…；证据形态 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（ADC 采样与校准）（补充：见「从需求到证据：ADC 采样校准 验收标准与追踪矩阵」）。
6. **失败模式与纠偏。** 「从需求到证据：ADC 采样校准 验收标准与追踪矩阵」的风险清单至少包含 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐；纠正方式是在最小复现中复现该风险、修复后补回归断言并保留失败日志。 反例记录（D03-new-004）：VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐；次级风险 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「从需求到证据：ADC 采样校准 验收标准与追踪矩阵」）。
7. **权限数据与成本边界。** 权限按最小授权处理：只开放完成「从需求到证据：ADC 采样校准 验收标准与追踪矩阵」所需的目录、工具与网络端点，写操作与命令执行保留审批，敏感路径与密钥不进入上下文。 边界记录（D03-new-004）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径 评审工时、回归测试时间与代理上下文 token 预算（D03-new-004）（补充：见「从需求到证据：ADC 采样校准 验收标准与追踪矩阵」）。
8. **归档复查与迁移。** 交付后写清「从需求到证据：ADC 采样校准 验收标准与追踪矩阵」的适用边界、为 ADC 采样与校准（ESP32-S3 ADC1 / STM32G4 ADC1+DMA /… 的遗留项与下次复查日期，把有效做法回写团队模板与检查清单。 复查安排（D03-new-004）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节…（补充：见「从需求到证据：ADC 采样校准 验收标准与追踪矩阵」）。

### 规格模板：验收标准与追踪矩阵（D03-new-004）

```gherkin
Feature: 从需求到证据：ADC 采样校准 验收标准与追踪矩阵（D03-new-004）
  Scenario: 正常路径（AC-01）
    Given ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040 ADC 已按 模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应… 接线并记录 SDK/手册版本
    When 运行 idf.py set-target esp32s3 && idf.py build 并触发 ADC 采样与校准 场景
    Then 输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码
    And 保存命令输出、退出码与证据文件到记录 D03-new-004 对应目录
  Scenario: 边界与故障（AC-02）
    Given 注入 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐
    When 重复执行 50 次并记录时间戳
    Then 失败可复现且修复后回归通过
    And 需求 ID REQ-004 与测试 ID 在追踪矩阵中双向可查
```

### Spec→Plan→Tasks→Implement→Verify 与手册核对（D03-new-004）

| 阶段 | 「从需求到证据：ADC 采样校准 验收标准与追踪矩阵」产物 | 记录 |
| --- | --- | --- |
| Spec | 规格对象：ADC 采样与校准（ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040 ADC），手册：ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4… | 记录 D03-new-004 |
| Plan | 先核对 STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC… 与官方章节/版本，无法核验标待上板/待手册核对 | 记录 D03-new-004 |
| Tasks | 拆成接线/寄存器/时序/测试 4 类小任务，验收命令 `idf.py set-target esp32s3 && idf.py build` | 记录 D03-new-004 |
| Implement | 仅改允许目录，保留 diff、失败日志与版本说明 | 记录 D03-new-004 |
| Verify | 输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码；人工复核 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… | 记录 D03-new-004 |

| 寄存器/引脚/时序项 | 官方手册章节与版本（2026-12-16 核对） |
| --- | --- |
| 引脚与复用 | 模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10、RP2040 GPIO26–GPIO29），VDDA/VREF+ 就近 100 nF 去耦…（D03-new-004） |
| 寄存器/地址/位域 | STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot 衰减与校准配置；RP2040 ADC_CS/ADC_FIFO（12 位）（D03-new-004） |
| 时序约束 | 12 位转换、目标 10 kSPS、采样保持 ≥2 µs、DMA 半缓冲 128 点；输入 0–VREF 不得超量程（D03-new-004） |
| 手册依据与版本 | ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节；RP2040 数据手册 ADC 章节（D03-new-004） |
| 上板验证状态 | 主机模型/静态核对不等于上板；波形、寄存器读回与电气参数需在目标板复核并归档（D03-new-004） |

## 验收判定表：从需求到证据：ADC 采样校准…（D03-new-004）

| 检查维度 | 「从需求到证据：ADC 采样校准 验收标准与追踪矩阵」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D03-new-004） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 ADC oneshot 文档 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D03-new-004） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D03-new-004） |
| 风险样例 | 是否覆盖 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… | 反例、日志或测试用例 | 记录 D03-new-004 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D03-new-004 |

## 易错点对照（D03-new-004）

1. **误区（D03-new-004）：** 在「从需求到证据：ADC 采样校准 验收标准与追踪矩阵」中把「为 ADC 采样与校准（ESP32-S3 ADC1 / STM32G4…」当口号，没有写成可执行验收标准（D03-new-004）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA…，留档输出与未覆盖边界。
2. **误区（D03-new-004）：** 处理「从需求到证据：ADC 采样校准 验收标准与追踪矩阵」时忽略 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… 的触发条件，只按顺利路径测试（D03-new-004）；**纠正：** 为 D03-new-004 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D03-new-004）：** 撰写「从需求到证据：ADC 采样校准 验收标准与追踪矩阵」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 ADC oneshot 文档（D03-new-004）；**纠正：** 回到 D03-new-004 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D03-new-004）：** 推进「从需求到证据：ADC 采样校准 验收标准与追踪矩阵」时放任范围扩张、密钥进入上下文或无关文件被改写（D03-new-004）；**纠正：** 对 D03-new-004 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D03-new-004）：** 交付「从需求到证据：ADC 采样校准 验收标准与追踪矩阵」时只记录成功结果，不保存失败尝试、耗时与成本口径（D03-new-004）；**纠正：** 为 D03-new-004 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 自查清单（D03-new-004）

- [ ] 已写明「从需求到证据：ADC 采样校准 验收标准与追踪矩阵」的范围、禁止项与完成定义（D03-new-004）
- [ ] 已核对 ESP-IDF ESP32-S3 ADC oneshot 文档 的版本/章节并记录核验日期 2026-12-16（D03-new-004）（补充：见「从需求到证据：ADC 采样校准 验收标准与追踪矩阵」）
- [ ] 已确认关键参数 模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应… 与 ESP32-S3 ADC1 / STM32G4… 实际版本一致（D03-new-004）（补充：见「从需求到证据：ADC 采样校准 验收标准与追踪矩阵」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D03-new-004）（补充：见「从需求到证据：ADC 采样校准 验收标准与追踪矩阵」）
- [ ] 已为 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… 准备失败注入或反例检查（D03-new-004）（补充：见「从需求到证据：ADC 采样校准 验收标准与追踪矩阵」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D03-new-004）（补充：见「从需求到证据：ADC 采样校准 验收标准与追踪矩阵」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D03-new-004）（补充：见「从需求到证据：ADC 采样校准 验收标准与追踪矩阵」）
- [ ] 已将本页与相关 R04 页面互链并在团队模板/记录中归档（D03-new-004）（补充：见「从需求到证据：ADC 采样校准 验收标准与追踪矩阵」）

## 延伸页面（D03-new-004）

- R04 配套深化页：[r04-deepen-004-adc-sample-acceptance-error-timeout.md](r04-deepen-004-adc-sample-acceptance-error-timeout.md)
- R04 原位补强原页：[r01-004-topic.md](r01-004-topic.md)
- 同模块关联：[r04-012-buck-power-prd.md](r04-012-buck-power-prd.md)
- 跨模块阅读 D06：[r04-001-adc-unit-tests.md](../d06-ai-testing/r04-001-adc-unit-tests.md)（补充：见「从需求到证据：ADC 采样校准 验收标准与追踪矩阵」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「从需求到证据：ADC 采样校准 验收标准与追踪矩阵」）

## 来源与核验日期（D03-new-004）

以下来源用于「从需求到证据：ADC 采样校准 验收标准与追踪矩阵」口径核对（记录 D03-new-004），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 ADC oneshot 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-004）（补充：见「从需求到证据：ADC 采样校准 验收标准与追踪矩阵」）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-004）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-004）（补充：见「从需求到证据：ADC 采样校准 验收标准与追踪矩阵」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-004）（补充：见「从需求到证据：ADC 采样校准 验收标准与追踪矩阵」）
- ADR 官方索引：[https://adr.github.io/](https://adr.github.io/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-004）（补充：见「从需求到证据：ADC 采样校准 验收标准与追踪矩阵」）
- Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-004）（补充：见「从需求到证据：ADC 采样校准 验收标准与追踪矩阵」）
