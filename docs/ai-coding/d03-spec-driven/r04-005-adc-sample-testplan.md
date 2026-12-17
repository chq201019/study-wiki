---
title: "ADC 采样校准项目 测试计划与红绿记录 字段与判定表"
description: "为 ADC 采样与校准（ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040 ADC）编写 测试计划与红绿记录：测试层级、故障注入、夹具与回归门禁；寄存器/引脚/时序逐条附官方手册章节与版本（第2层 R04，核验日期 2026-12-16）。"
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

# ADC 采样校准项目 测试计划与红绿记录 字段与判定表

「ADC 采样校准项目 测试计划与红绿记录 字段与判定表」面向需要交付结果的读者：读完应能说清对象 ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040…、关键参数 模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换… 与如何证明结果正确。 本页记录 D03-new-005：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码…」，核验日期 2026-12-16。

## 工程锚点表：ADC 采样校准项目 测试计划与红绿…（D03-new-005）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040 ADC（ADC 采样与校准） · 记录 D03-new-005 |
| 主题焦点 | 为 ADC 采样与校准（ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040 ADC）编写 测试计划与红绿记录：测试层级、故障注入、夹具与回归门禁；寄存器/引脚… · 记录 D03-new-005 |
| 关键参数/锚点 | 模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10 kSPS、采样保持 ≥2 µs、DMA 半缓冲 128 点；输入…；记录 D03-new-005 · 记录 D03-new-005 |
| 寄存器/事实/环境 | STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot 衰减与校准配置；RP2040 ADC_CS/ADC_FIFO（12 位）；手册依据：ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4… · 记录 D03-new-005 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D03-new-005 |
| 验收指标 | 输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码；证据可追溯到需求编号与官方手册章节（D03-new-005） · 记录 D03-new-005 |
| 适用版本/核验日期 | ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节；RP2040 数据手册 ADC 章节；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D03-new-005 |

## 核验事实列表（D03-new-005）

- **事实 1：** STM32G4 ADC 转换结果位于 ADC_DR，序列由 SQR1/SQR2 配置，可选 DMA 循环搬运（D03-new-005）
- **事实 2：** RP2040 ADC 为 12 位逐次逼近型，输入引脚为 GPIO26–GPIO29，参考为 ADC_AVDD（D03-new-005）
- **事实 3：** VDDA 与 VREF+ 就近放置 100 nF 去耦电容，高阻源源阻抗控制在 10 kΩ 以内（D03-new-005）
- **事实 4：** 示例采样率 10 kSPS 对应周期 100 µs，采样保持时间设置 ≥2 µs（D03-new-005）
- **事实 5：** DMA 半缓冲 128 点，12 位单通道双缓冲约 256 B 数据（D03-new-005）
- **事实 6：** 超量程注入用例：raw=4096（12 位）必须返回参数错误而不是回绕（D03-new-005）
- **事实 7：** 文档核验日期 2026-12-16，适用 ESP-IDF v5.x、STM32G4 RM0440 与 RP2040 数据手册（D03-new-005）
- **事实 8：** 验收命令输出必须包含转换次数、丢点计数与测试退出码（D03-new-005）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 3512/4095、Vref 3300 mV 换算约 2830 mV；PWM 周期 4512 tick、占空比 408‰ 对应比较值 1841（D03-new-005）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 ESP-IDF ESP32-S3 ADC oneshot 文档（https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html），核验日期 2026-12-16（D03-new-005）（补充：见「ADC 采样校准项目 测试计划与红绿记录 字段与判定表」）

## 场景拆解与适用边界：ADC 采样校准项目 测试计划与红绿…（D03-new-005）

把「ADC 采样校准项目 测试计划与红绿记录 字段与判定表」当作一个可复跑的小工程来读：先固定版本和来源，再执行示例并用清单验收。

记录 D03-new-005 的成本与权限边界：评审工时、回归测试时间与代理上下文 token 预算（D03-new-005）；只开放完成任务必需的目录与网络端点，敏感日志先脱敏，超出预算先缩小范围而不是无限重试。

记录 D03-new-005 的复核提示：把 ESP-IDF ESP32-S3 ADC oneshot 文档 的章节号、本地命令输出与失败样本放进同一证据目录；涉及 为 ADC 采样与校准（ESP32-S3 ADC1 / STM32G4 ADC1+DMA /… 的判断写清输入、预期、实测和差异，便于另一位工程师复现 adc-sample-testplan。

## 交付要点（8 条）（D03-new-005）

1. **范围与完成定义。** 面向「ADC 采样校准项目 测试计划与红绿记录 字段与判定表」，先签任务卡再动手：完成条件为 输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码…，禁止修改与 ADC 采样与校准 的规格、实现、测试与验收证据（D03-new-005） 无关的文件、配置与依赖。 记录 D03-new-005 的对象为 ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040…，范围为 ADC 采样与校准 的规格、实现、测试与验收证据（D03-new-005）。
2. **输入证据与上下文。** 输入上下文先给路径、章节与版本：主来源 ESP-IDF ESP32-S3 ADC oneshot 文档，并附 STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot 衰减与校准配置；RP2040… 的最小事实集；缺失字段先补来源，不让模型凭记忆猜测（补充：见「ADC 采样校准项目 测试计划与红绿记录 字段与判定表」）。 本页输入标识 adc-sample-testplan，来源锚点 ESP-IDF ESP32-S3 ADC oneshot 文档，禁止噪声 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 事实层先锁定版本前提（ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节…），再引用 STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot 衰减与校准配置；RP2040… 与 模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10…；旧文章与当前官方文档冲突时以当前官方文档和可复现实验为准（补充：见「ADC 采样校准项目 测试计划与红绿记录 字段与判定表」）。 核验口径 D03-new-005：参数 模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10…；手册依据 ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节…。
4. **执行步骤与复现。** 执行按小步推进：先运行 `git diff --stat && git diff --check && idf.py…` 记录基线，再实施与 为 ADC 采样与校准（ESP32-S3 ADC1 / STM32G4 ADC1+DMA /… 相关的最小改动，每步运行 `idf.py set-target esp32s3 && idf.py build` 并保存退出码、输出摘要与耗时（补充：见「ADC 采样校准项目 测试计划与红绿记录 字段与判定表」）。 步骤记录 D03-new-005：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 对「ADC 采样校准项目 测试计划与红绿记录 字段与判定表」的验收把 输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码 转成可执行断言或观测步骤，预期值、实测值、差异与三态结论（通过/需复核/驳回）写入 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（ADC 采样与校准）。 通过标准（D03-new-005）：输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码…；证据形态 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（ADC 采样与校准）（补充：见「ADC 采样校准项目 测试计划与红绿记录 字段与判定表」）。
6. **失败模式与纠偏。** 「ADC 采样校准项目 测试计划与红绿记录 字段与判定表」的风险清单至少包含 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐；纠正方式是在最小复现中复现该风险、修复后补回归断言并保留失败日志。 反例记录（D03-new-005）：VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐；次级风险 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「ADC 采样校准项目 测试计划与红绿记录 字段与判定表」）。
7. **权限数据与成本边界。** 权限按最小授权处理：只开放完成「ADC 采样校准项目 测试计划与红绿记录 字段与判定表」所需的目录、工具与网络端点，写操作与命令执行保留审批，敏感路径与密钥不进入上下文。 边界记录（D03-new-005）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径 评审工时、回归测试时间与代理上下文 token 预算（D03-new-005）（补充：见「ADC 采样校准项目 测试计划与红绿记录 字段与判定表」）。
8. **归档复查与迁移。** 交付后写清「ADC 采样校准项目 测试计划与红绿记录 字段与判定表」的适用边界、为 ADC 采样与校准（ESP32-S3 ADC1 / STM32G4 ADC1+DMA /… 的遗留项与下次复查日期，把有效做法回写团队模板与检查清单。 复查安排（D03-new-005）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节…（补充：见「ADC 采样校准项目 测试计划与红绿记录 字段与判定表」）。

### 规格模板：测试计划与红绿记录（D03-new-005）

```yaml
# R04 测试计划与红绿记录（D03-new-005）
test_plan_id: R04-TP-005
target: "ADC 采样与校准 / ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040 ADC"
levels:
  - name: unit_host_model
    cmd: "python3 -m pytest -q"
    red: "首版断言失败，保存 rc=1 与失败尾行"
    green: "最小修复后全部通过，保存 rc=0"
  - name: integration
    cmd: "idf.py set-target esp32s3 && idf.py build"
    evidence: "输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码"
fault_injection:
  - scenario: "VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐"
    expected: "返回约定错误码，不静默继续运行"
regression_gate:
  required: [exit_code_0, evidence_archived, no_secret_in_log]
  source_check: "ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC…（2026-12-16）"
```

### Spec→Plan→Tasks→Implement→Verify 与手册核对（D03-new-005）

| 阶段 | 「ADC 采样校准项目 测试计划与红绿记录…」产物 | 记录 |
| --- | --- | --- |
| Spec | 规格对象：ADC 采样与校准（ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040 ADC），手册：ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4… | 记录 D03-new-005 |
| Plan | 先核对 STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC… 与官方章节/版本，无法核验标待上板/待手册核对 | 记录 D03-new-005 |
| Tasks | 拆成接线/寄存器/时序/测试 4 类小任务，验收命令 `idf.py set-target esp32s3 && idf.py build` | 记录 D03-new-005 |
| Implement | 仅改允许目录，保留 diff、失败日志与版本说明 | 记录 D03-new-005 |
| Verify | 输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码；人工复核 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… | 记录 D03-new-005 |

| 寄存器/引脚/时序项 | 官方手册章节与版本（2026-12-16 核对） |
| --- | --- |
| 引脚与复用 | 模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10、RP2040 GPIO26–GPIO29），VDDA/VREF+ 就近 100 nF 去耦…（D03-new-005） |
| 寄存器/地址/位域 | STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot 衰减与校准配置；RP2040 ADC_CS/ADC_FIFO（12 位）（D03-new-005） |
| 时序约束 | 12 位转换、目标 10 kSPS、采样保持 ≥2 µs、DMA 半缓冲 128 点；输入 0–VREF 不得超量程（D03-new-005） |
| 手册依据与版本 | ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节；RP2040 数据手册 ADC 章节（D03-new-005） |
| 上板验证状态 | 主机模型/静态核对不等于上板；波形、寄存器读回与电气参数需在目标板复核并归档（D03-new-005） |

## 风险矩阵：ADC 采样校准项目 测试计划与红绿…（D03-new-005）

| 检查维度 | 「ADC 采样校准项目 测试计划与红绿记录 字段与判定表」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D03-new-005） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 ADC oneshot 文档 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D03-new-005） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D03-new-005） |
| 风险样例 | 是否覆盖 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… | 反例、日志或测试用例 | 记录 D03-new-005 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D03-new-005 |

## 误区与纠正（D03-new-005）

1. **误区（D03-new-005）：** 在「ADC 采样校准项目 测试计划与红绿记录 字段与判定表」中把「为 ADC 采样与校准（ESP32-S3 ADC1 / STM32G4…」当口号，没有写成可执行验收标准（D03-new-005）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA…，留档输出与未覆盖边界。
2. **误区（D03-new-005）：** 处理「ADC 采样校准项目 测试计划与红绿记录 字段与判定表」时忽略 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… 的触发条件，只按顺利路径测试（D03-new-005）；**纠正：** 为 D03-new-005 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D03-new-005）：** 撰写「ADC 采样校准项目 测试计划与红绿记录 字段与判定表」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 ADC oneshot 文档（D03-new-005）；**纠正：** 回到 D03-new-005 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D03-new-005）：** 推进「ADC 采样校准项目 测试计划与红绿记录 字段与判定表」时放任范围扩张、密钥进入上下文或无关文件被改写（D03-new-005）；**纠正：** 对 D03-new-005 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D03-new-005）：** 交付「ADC 采样校准项目 测试计划与红绿记录 字段与判定表」时只记录成功结果，不保存失败尝试、耗时与成本口径（D03-new-005）；**纠正：** 为 D03-new-005 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收检查清单（D03-new-005）

- [ ] 已写明「ADC 采样校准项目 测试计划与红绿记录 字段与判定表」的范围、禁止项与完成定义（D03-new-005）
- [ ] 已核对 ESP-IDF ESP32-S3 ADC oneshot 文档 的版本/章节并记录核验日期 2026-12-16（D03-new-005）（补充：见「ADC 采样校准项目 测试计划与红绿记录 字段与判定表」）
- [ ] 已确认关键参数 模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应… 与 ESP32-S3 ADC1 / STM32G4… 实际版本一致（D03-new-005）（补充：见「ADC 采样校准项目 测试计划与红绿记录 字段与判定表」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D03-new-005）（补充：见「ADC 采样校准项目 测试计划与红绿记录 字段与判定表」）
- [ ] 已为 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… 准备失败注入或反例检查（D03-new-005）（补充：见「ADC 采样校准项目 测试计划与红绿记录 字段与判定表」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D03-new-005）（补充：见「ADC 采样校准项目 测试计划与红绿记录 字段与判定表」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D03-new-005）（补充：见「ADC 采样校准项目 测试计划与红绿记录 字段与判定表」）
- [ ] 已将本页与相关 R04 页面互链并在团队模板/记录中归档（D03-new-005）（补充：见「ADC 采样校准项目 测试计划与红绿记录 字段与判定表」）

## 参考与互链（D03-new-005）

- R04 配套深化页：[r04-deepen-005-adc-sample-testplan-timing-budget.md](r04-deepen-005-adc-sample-testplan-timing-budget.md)
- R04 原位补强原页：[r01-005-interface-contract-api.md](r01-005-interface-contract-api.md)
- 同模块关联：[r04-015-buck-power-testplan.md](r04-015-buck-power-testplan.md)（补充：见「ADC 采样校准项目 测试计划与红绿记录 字段与判定表」）
- 跨模块阅读 D06：[r04-001-adc-unit-tests.md](../d06-ai-testing/r04-001-adc-unit-tests.md)（补充：见「ADC 采样校准项目 测试计划与红绿记录 字段与判定表」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「ADC 采样校准项目 测试计划与红绿记录 字段与判定表」）

## 来源与核验日期（D03-new-005）

以下来源用于「ADC 采样校准项目 测试计划与红绿记录 字段与判定表」口径核对（记录 D03-new-005），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 ADC oneshot 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-005）（补充：见「ADC 采样校准项目 测试计划与红绿记录 字段与判定表」）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-005）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-005）（补充：见「ADC 采样校准项目 测试计划与红绿记录 字段与判定表」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-005）（补充：见「ADC 采样校准项目 测试计划与红绿记录 字段与判定表」）
- ADR 官方索引：[https://adr.github.io/](https://adr.github.io/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-005）（补充：见「ADC 采样校准项目 测试计划与红绿记录 字段与判定表」）
- Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-005）（补充：见「ADC 采样校准项目 测试计划与红绿记录 字段与判定表」）
