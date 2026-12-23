---
title: "深化：ADC 采样校准项目测试计划与红绿记录字段与判定表——时序预算边界核对"
description: "时序预算边界核对：围绕「ADC 采样校准项目测试计划与红绿记录字段与判定表」补规格变更、证据链、追踪矩阵与反例（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d03", "规格驱动开发", "adc-sample"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d03-spec-driven/r04-005-adc-sample-testplan.md"
manual_ref: "ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节；RP2040 数据手册 ADC 章节"
sources:
  - "ESP-IDF ESP32-S3 ADC oneshot 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ADR 官方索引 · https://adr.github.io/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Gherkin 参考 · https://cucumber.io/docs/gherkin/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# ADC 采样校准项目测试计划与红绿记录字段与判定表——时序预算边界核对

「深化：ADC 采样校准项目测试计划与红绿记录字段与判定表——时序预算边界核对」面向需要交付结果的读者：读完应能说清对象 ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040…、关键参数模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换… 与如何证明结果正确。本页记录 D03-deepen-005：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码…」，核验日期 2026-12-16。

## 工程锚点表：深化：ADC 采样校准项目…（D03-deepen-005）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040 ADC（ADC 采样与校准） · 记录 D03-deepen-005 |
| 主题焦点 | 时序预算边界核对：围绕「ADC 采样校准项目测试计划与红绿记录字段与判定表」补规格变更、证据链、追踪矩阵与反例 · 记录 D03-deepen-005 |
| 关键参数/锚点 | 模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10 kSPS、采样保持 ≥2 µs、DMA 半缓冲 128 点；输入…；记录 D03-deepen-005 · 记录 D03-deepen-005 |
| 寄存器/事实/环境 | STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot 衰减与校准配置；RP2040 ADC_CS/ADC_FIFO（12 位）；手册依据：ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4… · 记录 D03-deepen-005 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D03-deepen-005 |
| 验收指标 | 输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码；证据可追溯到需求编号与官方手册章节（D03-deepen-005） · 记录 D03-deepen-005 |
| 适用版本/核验日期 | ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节；RP2040 数据手册 ADC 章节；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D03-deepen-005 |

## 核验事实列表（D03-deepen-005）

- **事实 1：** 示例采样率 10 kSPS 对应周期 100 µs，采样保持时间设置 ≥2 µs（D03-deepen-005）（补充：见「深化：ADC 采样校准项目测试计划与红绿记录字段与判定表——时序预算边界核对」）
- **事实 2：** DMA 半缓冲 128 点，12 位单通道双缓冲约 256 B 数据（D03-deepen-005）（补充：见「深化：ADC 采样校准项目测试计划与红绿记录字段与判定表——时序预算边界核对」）
- **事实 3：** 超量程注入用例：raw=4096（12 位）必须返回参数错误而不是回绕（D03-deepen-005）（补充：见「深化：ADC 采样校准项目测试计划与红绿记录字段与判定表——时序预算边界核对」）
- **事实 4：** 文档核验日期 2026-12-16，适用 ESP-IDF v5.x、STM32G4 RM0440 与 RP2040 数据手册（D03-deepen-005）（补充：见「深化：ADC 采样校准项目测试计划与红绿记录字段与判定表——时序预算边界核对」）
- **事实 5：** 验收命令输出必须包含转换次数、丢点计数与测试退出码（D03-deepen-005）（补充：见「深化：ADC 采样校准项目测试计划与红绿记录字段与判定表——时序预算边界核对」）
- **事实 6：** ESP32-S3 ADC1 通道 CH0–CH9 对应 GPIO1–GPIO10（ESP-IDF esp-adc 文档）（D03-deepen-005）（补充：见「深化：ADC 采样校准项目测试计划与红绿记录字段与判定表——时序预算边界核对」）
- **事实 7：** ESP32-S3 ADC oneshot 文档给出衰减、位宽与校准接口，默认 12 位结果 0–4095（D03-deepen-005）（补充：见「深化：ADC 采样校准项目测试计划与红绿记录字段与判定表——时序预算边界核对」）
- **事实 8：** STM32G4 ADC 转换结果位于 ADC_DR，序列由 SQR1/SQR2 配置，可选 DMA 循环搬运（D03-deepen-005）（补充：见「深化：ADC 采样校准项目测试计划与红绿记录字段与判定表——时序预算边界核对」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 3525/4095、Vref 3300 mV 换算约 2840 mV；PWM 周期 4525 tick、占空比 421‰ 对应比较值 1905（D03-deepen-005）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 ESP-IDF ESP32-S3 ADC oneshot 文档（https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html），核验日期 2026-12-16（D03-deepen-005）（补充：见「深化：ADC 采样校准项目测试计划与红绿记录字段与判定表——时序预算边界核对」）

## 场景拆解与适用边界：深化：ADC 采样校准项目…（D03-deepen-005）

把「深化：ADC 采样校准项目测试计划与红绿记录字段与判定表——时序预算边界核对」当作一个可复跑的小工程来读：先固定版本和来源，再执行示例并用清单验收。

实施时先记录基线：运行 idf.py set-target esp32s3 && idf.py build 保存退出码、输出摘要与时间；再按单变量原则处理时序预算边界核对：围绕「ADC 采样校准项目测试计划与红绿记录字段与判定表」补规格变更…。若出现 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐，停止叠加补丁，回到最小复现并对照官方来源修正（adc-sample-testplan-timing-budget）。

对 adc-sample-testplan-timing-budget 的后续维护：关注 ESP-IDF ESP32-S3 ADC oneshot 文档的版本更新与条款变化，定期检查 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步模板（D03-deepen-005）。

## 交付要点（8 条）（D03-deepen-005）

1. **范围与完成定义。** 把「深化：ADC 采样校准项目测试计划与红绿记录字段与判定表——时序预算边界核对」当作一次可回滚的小工程：目标、禁止项与回滚点先写入任务卡，再启动任何命令或补丁。记录 D03-deepen-005 的对象为 ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040…，范围为 ADC 采样与校准的规格、实现、测试与验收证据（D03-deepen-005）。
2. **输入证据与上下文。** 为「深化：ADC 采样校准项目测试计划与红绿记录字段与判定表——时序预算边界核对」准备证据索引时，先列 ESP-IDF ESP32-S3 ADC oneshot 文档的版本/章节/日期与本地仓库路径，再把模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10… 作为必带事实，避免整本手册倾倒进上下文。本页输入标识 adc-sample-testplan-timing-budget，来源锚点 ESP-IDF ESP32-S3 ADC oneshot 文档，禁止噪声未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 参数与事实以模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10… 为准，写明单位、位宽与量纲（ms/µs、kHz/MHz、‰/%、十六进制位域）；涉及寄存器时按 STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot 衰减与校准配置；RP2040… 核对复位值与写后读回（补充：见「深化：ADC 采样校准项目测试计划与红绿记录字段与判定表——时序预算边界核对」）。核验口径 D03-deepen-005：参数模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10…；手册依据 ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节…。
4. **执行步骤与复现。** 执行按小步推进：先运行 `git diff --stat && git diff --check && idf.py…` 记录基线，再实施与时序预算边界核对：围绕「ADC 采样校准项目测试计划与红绿记录字段与判定表」补规格变更… 相关的最小改动，每步运行 `idf.py set-target esp32s3 && idf.py build` 并保存退出码、输出摘要与耗时。步骤记录 D03-deepen-005：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 对「深化：ADC 采样校准项目测试计划与红绿记录字段与判定表——时序预算边界核对」的验收把输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码转成可执行断言或观测步骤，预期值、实测值、差异与三态结论（通过/需复核/驳回）写入规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（ADC 采样与校准）。通过标准（D03-deepen-005）：输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码…；证据形态规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（ADC 采样与校准）（补充：见「深化：ADC 采样校准项目测试计划与红绿记录字段与判定表——时序预算边界核对」）。
6. **失败模式与纠偏。** 「深化：ADC 采样校准项目测试计划与红绿记录字段与判定表——时序预算边界核对」的风险清单至少包含 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐；纠正方式是在最小复现中复现该风险、修复后补回归断言并保留失败日志。反例记录（D03-deepen-005）：VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐；次级风险规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「深化：ADC 采样校准项目测试计划与红绿记录字段与判定表——时序预算边界核对」）。
7. **权限数据与成本边界。** 成本口径按评审工时、回归测试时间与代理上下文 token 预算（D03-deepen-005） 记录；调用量或工时超限时先压缩上下文、缩小任务或切换更小模型，而不是无上限重试（补充：见「深化：ADC 采样校准项目测试计划与红绿记录字段与判定表——时序预算边界核对」）。边界记录（D03-deepen-005）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径评审工时、回归测试时间与代理上下文 token 预算（D03-deepen-005）（补充：见「深化：ADC 采样校准项目测试计划与红绿记录字段与判定表——时序预算边界核对」）。
8. **归档复查与迁移。** 把规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（ADC 采样与校准） 归档到约定目录，字段含命令、版本、日期、结论与遗留项；下次任务开始前先读上次记录避免重复踩坑（补充：见「深化：ADC 采样校准项目测试计划与红绿记录字段与判定表——时序预算边界核对」）。复查安排（D03-deepen-005）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节…（补充：见「深化：ADC 采样校准项目测试计划与红绿记录字段与判定表——时序预算边界核对」）。

### 规格模板：测试计划与红绿记录（D03-deepen-005）

```yaml
#  测试计划与红绿记录（D03-deepen-005）
test_plan_id: 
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

### Spec→Plan→Tasks→Implement→Verify 与手册核对（D03-deepen-005）

| 阶段 | 「深化：ADC 采样校准项目测试计划与红绿记录…」产物 | 记录 |
| --- | --- | --- |
| Spec | 规格对象：ADC 采样与校准（ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040 ADC），手册：ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4… | 记录 D03-deepen-005 |
| Plan | 先核对 STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC… 与官方章节/版本，无法核验标待上板/待手册核对 | 记录 D03-deepen-005 |
| Tasks | 拆成接线/寄存器/时序/测试 4 类小任务，验收命令 `idf.py set-target esp32s3 && idf.py build` | 记录 D03-deepen-005 |
| Implement | 仅改允许目录，保留 diff、失败日志与版本说明 | 记录 D03-deepen-005 |
| Verify | 输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码；人工复核 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… | 记录 D03-deepen-005 |

| 寄存器/引脚/时序项 | 官方手册章节与版本（2026-12-16 核对） |
| --- | --- |
| 引脚与复用 | 模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10、RP2040 GPIO26–GPIO29），VDDA/VREF+ 就近 100 nF 去耦…（D03-deepen-005） |
| 寄存器/地址/位域 | STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot 衰减与校准配置；RP2040 ADC_CS/ADC_FIFO（12 位）（D03-deepen-005） |
| 时序约束 | 12 位转换、目标 10 kSPS、采样保持 ≥2 µs、DMA 半缓冲 128 点；输入 0–VREF 不得超量程（D03-deepen-005） |
| 手册依据与版本 | ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节；RP2040 数据手册 ADC 章节（D03-deepen-005） |
| 上板验证状态 | 主机模型/静态核对不等于上板；波形、寄存器读回与电气参数需在目标板复核并归档（D03-deepen-005） |

## 风险矩阵：深化：ADC 采样校准项目…（D03-deepen-005）

| 检查维度 | 「深化：ADC 采样校准项目测试计划与红绿记录…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D03-deepen-005） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 ADC oneshot 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D03-deepen-005） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D03-deepen-005） |
| 风险样例 | 是否覆盖 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… | 反例、日志或测试用例 | 记录 D03-deepen-005 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D03-deepen-005 |

## 常见误区（D03-deepen-005）

1. **误区（D03-deepen-005）：** 在「深化：ADC 采样校准项目测试计划与红绿记录…」中把「时序预算边界核对：围绕「ADC 采样校准项目测试计划与红绿记录…」当口号，没有写成可执行验收标准（D03-deepen-005）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA…，留档输出与未覆盖边界。
2. **误区（D03-deepen-005）：** 处理「深化：ADC 采样校准项目测试计划与红绿记录…」时忽略 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… 的触发条件，只按顺利路径测试（D03-deepen-005）；**纠正：** 为 D03-deepen-005 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D03-deepen-005）：** 撰写「深化：ADC 采样校准项目测试计划与红绿记录…」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 ADC oneshot 文档（D03-deepen-005）；**纠正：** 回到 D03-deepen-005 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D03-deepen-005）：** 推进「深化：ADC 采样校准项目测试计划与红绿记录…」时放任范围扩张、密钥进入上下文或无关文件被改写（D03-deepen-005）；**纠正：** 对 D03-deepen-005 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D03-deepen-005）：** 交付「深化：ADC 采样校准项目测试计划与红绿记录…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D03-deepen-005）；**纠正：** 为 D03-deepen-005 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 签字清单（D03-deepen-005）

- [ ] 已写明「深化：ADC 采样校准项目测试计划与红绿记录字段与判定表——时序预算边界…」的范围、禁止项与完成定义（D03-deepen-005）
- [ ] 已核对 ESP-IDF ESP32-S3 ADC oneshot 文档的版本/章节并记录核验日期 2026-12-16（D03-deepen-005）（补充：见「深化：ADC 采样校准项目测试计划与红绿记录字段与判定表——时序预算边界核对」）
- [ ] 已确认关键参数模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应… 与 ESP32-S3 ADC1 / STM32G4… 实际版本一致（D03-deepen-005）（补充：见「深化：ADC 采样校准项目测试计划与红绿记录字段与判定表——时序预算边界核对」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D03-deepen-005）（补充：见「深化：ADC 采样校准项目测试计划与红绿记录字段与判定表——时序预算边界核对」）
- [ ] 已为 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… 准备失败注入或反例检查（D03-deepen-005）（补充：见「深化：ADC 采样校准项目测试计划与红绿记录字段与判定表——时序预算边界核对」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D03-deepen-005）（补充：见「深化：ADC 采样校准项目测试计划与红绿记录字段与判定表——时序预算边界核对」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D03-deepen-005）（补充：见「深化：ADC 采样校准项目测试计划与红绿记录字段与判定表——时序预算边界核对」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D03-deepen-005）（补充：见「深化：ADC 采样校准项目测试计划与红绿记录字段与判定表——时序预算边界核对」）

## 参考与互链（D03-deepen-005）

- 基础页：[r04-005-adc-sample-testplan.md](r04-005-adc-sample-testplan.md)
- 同模块关联：[r04-deepen-018-battery-charge-adr-template-trim.md](r04-deepen-018-battery-charge-adr-template-trim.md)（补充：见「深化：ADC 采样校准项目测试计划与红绿记录字段与判定表——时序预算边界核对」）
- 跨模块阅读 D06：[r04-001-adc-unit-tests.md](../d06-ai-testing/r04-001-adc-unit-tests.md)（补充：见「深化：ADC 采样校准项目测试计划与红绿记录字段与判定表——时序预算边界核对」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：ADC 采样校准项目测试计划与红绿记录字段与判定表——时序预算边界核对」）

## 来源与核验日期（D03-deepen-005）

以下来源用于「深化：ADC 采样校准项目测试计划与红绿记录…」口径核对（记录 D03-deepen-005），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 ADC oneshot 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-005）（补充：见「深化：ADC 采样校准项目测试计划与红绿记录字段与判定表——时序预算边界核对」）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-005）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-005）（补充：见「深化：ADC 采样校准项目测试计划与红绿记录字段与判定表——时序预算边界核对」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-005）（补充：见「深化：ADC 采样校准项目测试计划与红绿记录字段与判定表——时序预算边界核对」）
- ADR 官方索引：[https://adr.github.io/](https://adr.github.io/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-005）（补充：见「深化：ADC 采样校准项目测试计划与红绿记录字段与判定表——时序预算边界核对」）
- Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-005）（补充：见「深化：ADC 采样校准项目测试计划与红绿记录字段与判定表——时序预算边界核对」）

---

**上一篇**：[从需求到证据：ADC 采样校准验收标准与追踪矩阵——错误码超时契约细化](./r04-deepen-004-adc-sample-acceptance-error-timeout.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[PWM 死区与互补输出接口契约规格：规格与验收——规格评审反例](./r04-deepen-006-pwm-deadtime-contract-review-counter.md)
