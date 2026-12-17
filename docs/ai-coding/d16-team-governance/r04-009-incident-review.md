---
title: "R04 专题：事故复盘与改进闭环（ADC 采样校准）"
description: "记录影响、时间线、根因、修复与预防措施；结合 ADC 采样与校准（ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040 ADC）给出可执行步骤、模板、反例与验收证据（第2层 R04，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d16", "round/r04", "团队流程与治理", "新写", "adc-sample"]
category: AI 辅助开发
round: R04
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "ESP-IDF ESP32-S3 ADC oneshot 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "NIST SSDF · https://csrc.nist.gov/projects/ssdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "SLSA 供应链框架 · https://slsa.dev/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# R04 专题：事故复盘与改进闭环（ADC 采样校准）

「R04 专题：事故复盘与改进闭环（ADC 采样校准）」面向需要交付结果的读者：读完应能说清对象 ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040…、关键参数 模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换… 与如何证明结果正确。 本页记录 D16-new-009：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码…」，核验日期 2026-12-16。

## 输入与约束锚点：R04 专题：事故复盘与改进闭环…（D16-new-009）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040 ADC（ADC 采样与校准） · 记录 D16-new-009 |
| 主题焦点 | 记录影响、时间线、根因、修复与预防措施；结合 ADC 采样与校准（ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040 ADC）给出可执行步骤、模板、反例与验收证据 · 记录 D16-new-009 |
| 关键参数/锚点 | 模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10 kSPS、采样保持 ≥2 µs、DMA 半缓冲 128 点；输入…；记录 D16-new-009 · 记录 D16-new-009 |
| 寄存器/事实/环境 | STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot 衰减与校准配置；RP2040 ADC_CS/ADC_FIFO（12 位）；手册依据：ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4… · 记录 D16-new-009 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D16-new-009 |
| 验收指标 | 输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码；证据可追溯到需求编号与官方手册章节（D16-new-009） · 记录 D16-new-009 |
| 适用版本/核验日期 | ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节；RP2040 数据手册 ADC 章节；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D16-new-009 |

## 事实与参数记录（D16-new-009）

- **事实 1：** VDDA 与 VREF+ 就近放置 100 nF 去耦电容，高阻源源阻抗控制在 10 kΩ 以内（D16-new-009）（补充：见「R04 专题：事故复盘与改进闭环（ADC 采样校准）」）
- **事实 2：** 示例采样率 10 kSPS 对应周期 100 µs，采样保持时间设置 ≥2 µs（D16-new-009）（补充：见「R04 专题：事故复盘与改进闭环（ADC 采样校准）」）
- **事实 3：** DMA 半缓冲 128 点，12 位单通道双缓冲约 256 B 数据（D16-new-009）（补充：见「R04 专题：事故复盘与改进闭环（ADC 采样校准）」）
- **事实 4：** 超量程注入用例：raw=4096（12 位）必须返回参数错误而不是回绕（D16-new-009）（补充：见「R04 专题：事故复盘与改进闭环（ADC 采样校准）」）
- **事实 5：** 文档核验日期 2026-12-16，适用 ESP-IDF v5.x、STM32G4 RM0440 与 RP2040 数据手册（D16-new-009）（补充：见「R04 专题：事故复盘与改进闭环（ADC 采样校准）」）
- **事实 6：** 验收命令输出必须包含转换次数、丢点计数与测试退出码（D16-new-009）（补充：见「R04 专题：事故复盘与改进闭环（ADC 采样校准）」）
- **事实 7：** ESP32-S3 ADC1 通道 CH0–CH9 对应 GPIO1–GPIO10（ESP-IDF esp-adc 文档）（D16-new-009）（补充：见「R04 专题：事故复盘与改进闭环（ADC 采样校准）」）
- **事实 8：** ESP32-S3 ADC oneshot 文档给出衰减、位宽与校准接口，默认 12 位结果 0–4095（D16-new-009）（补充：见「R04 专题：事故复盘与改进闭环（ADC 采样校准）」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 2948/4095、Vref 3300 mV 换算约 2375 mV；PWM 周期 4044 tick、占空比 736‰ 对应比较值 2976（D16-new-009）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 ESP-IDF ESP32-S3 ADC oneshot 文档（https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html），核验日期 2026-12-16（D16-new-009）（补充：见「R04 专题：事故复盘与改进闭环（ADC 采样校准）」）

## 场景拆解与适用边界：R04 专题：事故复盘与改进闭环…（D16-new-009）

「R04 专题：事故复盘与改进闭环（ADC 采样校准）」的讨论对象是 ESP32-S3 ADC1 / STM32G4 ADC1+DMA /…，验收锚点为 `idf.py set-target esp32s3 && idf.py build`；本文把操作顺序、事实来源与反例放在同一页便于复核。

从风险控制看，VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐 必须前置检查；同时要防止 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「R04 专题：事故复盘与改进闭环（ADC 采样校准）」）。建议把两项写成失败注入或反例，并在 idf.py set-target esp32s3 && idf.py build 的复验记录中附上原始输出与结论（D16-new-009）（补充：见「R04 专题：事故复盘与改进闭环（ADC 采样校准）」）。

对 incident-review 的后续维护：关注 ESP-IDF ESP32-S3 ADC oneshot 文档 的版本更新与条款变化，定期检查 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐 相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步模板（D16-new-009）。

## 操作要点（8 条）（D16-new-009）

1. **范围与完成定义。** 处理「R04 专题：事故复盘与改进闭环（ADC 采样校准）」时先把完成定义落成可执行条件：输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码…；改动范围限定在 ADC 采样与校准 的规格、实现、测试与验收证据（D16-new-009），不顺手重构无关模块。 记录 D16-new-009 的对象为 ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040…，范围为 ADC 采样与校准 的规格、实现、测试与验收证据（D16-new-009）。
2. **输入证据与上下文。** 上下文从 ESP-IDF ESP32-S3 ADC oneshot 文档 和当前工作区状态构建：先贴版本输出与文件清单，再按需引用与 记录影响、时间线、根因、修复与预防措施；结合 ADC 采样与校准（ESP32-S3 ADC1… 直接相关的行号窗口。 本页输入标识 incident-review，来源锚点 ESP-IDF ESP32-S3 ADC oneshot 文档，禁止噪声 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 把「R04 专题：事故复盘与改进闭环（ADC 采样校准）」的易变事实（价格、版本、寄存器、API、库行为）全部标注核验日期 2026-12-16 与适用版本，禁止把某一时点信息写成永久结论。 核验口径 D16-new-009：参数 模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10…；手册依据 ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节…。
4. **执行步骤与复现。** 用 `git diff --stat && git diff --check && idf.py…` 确认起始状态后，仅修改允许目录内文件；每次修改立即运行 `idf.py set-target esp32s3 && idf.py build` 并记录耗时与失败原因，连续两轮不收敛就回到最小复现（补充：见「R04 专题：事故复盘与改进闭环（ADC 采样校准）」）。 步骤记录 D16-new-009：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 「R04 专题：事故复盘与改进闭环（ADC 采样校准）」的通过标准不是“能跑”，而是 输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码… 可重复复现；涉及硬件时明确区分主机模型验证与上板验证，不得混写。 通过标准（D16-new-009）：输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码…；证据形态 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（ADC 采样与校准）（补充：见「R04 专题：事故复盘与改进闭环（ADC 采样校准）」）。
6. **失败模式与纠偏。** 失败模式按现象、假设、证据、修复、回归五栏记录；针对 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐 做一次故障注入，确认失败可复现且修复真实生效（补充：见「R04 专题：事故复盘与改进闭环（ADC 采样校准）」）。 反例记录（D16-new-009）：VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐；次级风险 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「R04 专题：事故复盘与改进闭环（ADC 采样校准）」）。
7. **权限数据与成本边界。** 执行前确认工具权限档位、沙箱范围与可写目录；不确定的命令先只读或干跑，再决定是否放行，并保存审批记录（补充：见「R04 专题：事故复盘与改进闭环（ADC 采样校准）」）。 边界记录（D16-new-009）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径 评审工时、回归测试时间与代理上下文 token 预算（D16-new-009）（补充：见「R04 专题：事故复盘与改进闭环（ADC 采样校准）」）。
8. **归档复查与迁移。** 复盘时保留成功路径、失败尝试与返工轮数，统计人工耗时与证据完整率，用趋势而非单次印象判断改进（补充：见「R04 专题：事故复盘与改进闭环（ADC 采样校准）」）。 复查安排（D16-new-009）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节…（补充：见「R04 专题：事故复盘与改进闭环（ADC 采样校准）」）。

### 团队规则、所有权与门禁（D16-new-009）

```yaml
# R04 团队规则示例（D16-new-009）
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
  review_sla_hours: 33
```

| 治理对象 | 负责人角色 | 门禁/检查 | 证据（D16-new-009） |
| --- | --- | --- | --- |
| 提示/规则文件 | @team-lead | 变更评审+版本号 | 记录 D16-new-009 |
| 硬件驱动 | @firmware-owner | 实测+上板证据 | 评审记录 |
| CI 门禁 | @infra-owner | 构建/测试/密钥扫描 | 流水线日志 |
| 成本与配额 | @budget-owner | 月度对账 | 记录 D16-new-009 |

## 记录与判定表：R04 专题：事故复盘与改进闭环…（D16-new-009）

| 检查维度 | 「R04 专题：事故复盘与改进闭环（ADC 采样校准）」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D16-new-009） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 ADC oneshot 文档 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D16-new-009） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D16-new-009） |
| 风险样例 | 是否覆盖 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… | 反例、日志或测试用例 | 记录 D16-new-009 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D16-new-009 |

## 失败样例（D16-new-009）

1. **误区（D16-new-009）：** 在「R04 专题：事故复盘与改进闭环（ADC 采样校准）」中把「记录影响、时间线、根因、修复与预防措施；结合 ADC 采样与校准…」当口号，没有写成可执行验收标准（D16-new-009）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA…，留档输出与未覆盖边界。
2. **误区（D16-new-009）：** 处理「R04 专题：事故复盘与改进闭环（ADC 采样校准）」时忽略 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… 的触发条件，只按顺利路径测试（D16-new-009）；**纠正：** 为 D16-new-009 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D16-new-009）：** 撰写「R04 专题：事故复盘与改进闭环（ADC 采样校准）」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 ADC oneshot 文档（D16-new-009）；**纠正：** 回到 D16-new-009 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D16-new-009）：** 推进「R04 专题：事故复盘与改进闭环（ADC 采样校准）」时放任范围扩张、密钥进入上下文或无关文件被改写（D16-new-009）；**纠正：** 对 D16-new-009 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D16-new-009）：** 交付「R04 专题：事故复盘与改进闭环（ADC 采样校准）」时只记录成功结果，不保存失败尝试、耗时与成本口径（D16-new-009）；**纠正：** 为 D16-new-009 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 放行检查（D16-new-009）

- [ ] 已写明「R04 专题：事故复盘与改进闭环（ADC 采样校准）」的范围、禁止项与完成定义（D16-new-009）
- [ ] 已核对 ESP-IDF ESP32-S3 ADC oneshot 文档 的版本/章节并记录核验日期 2026-12-16（D16-new-009）（补充：见「R04 专题：事故复盘与改进闭环（ADC 采样校准）」）
- [ ] 已确认关键参数 模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应… 与 ESP32-S3 ADC1 / STM32G4… 实际版本一致（D16-new-009）（补充：见「R04 专题：事故复盘与改进闭环（ADC 采样校准）」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D16-new-009）（补充：见「R04 专题：事故复盘与改进闭环（ADC 采样校准）」）
- [ ] 已为 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… 准备失败注入或反例检查（D16-new-009）（补充：见「R04 专题：事故复盘与改进闭环（ADC 采样校准）」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D16-new-009）（补充：见「R04 专题：事故复盘与改进闭环（ADC 采样校准）」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D16-new-009）（补充：见「R04 专题：事故复盘与改进闭环（ADC 采样校准）」）
- [ ] 已将本页与相关 R04 页面互链并在团队模板/记录中归档（D16-new-009）（补充：见「R04 专题：事故复盘与改进闭环（ADC 采样校准）」）

## 相关条目（D16-new-009）

- R04 配套深化页：[r04-deepen-009-incident-review-version.md](r04-deepen-009-incident-review-version.md)
- 同模块关联：[r04-010-procurement.md](r04-010-procurement.md)
- 跨模块阅读 D19：[r04-001-benchmark-taskset.md](../d19-evaluation-improvement/r04-001-benchmark-taskset.md)（补充：见「R04 专题：事故复盘与改进闭环（ADC 采样校准）」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「R04 专题：事故复盘与改进闭环（ADC 采样校准）」）

## 来源与核验日期（D16-new-009）

以下来源用于「R04 专题：事故复盘与改进闭环（ADC 采样校准）」口径核对（记录 D16-new-009），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 ADC oneshot 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-new-009）（补充：见「R04 专题：事故复盘与改进闭环（ADC 采样校准）」）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-new-009）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-new-009）（补充：见「R04 专题：事故复盘与改进闭环（ADC 采样校准）」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-new-009）（补充：见「R04 专题：事故复盘与改进闭环（ADC 采样校准）」）
- NIST SSDF：[https://csrc.nist.gov/projects/ssdf](https://csrc.nist.gov/projects/ssdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-new-009）
- SLSA 供应链框架：[https://slsa.dev/](https://slsa.dev/)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-new-009）（补充：见「R04 专题：事故复盘与改进闭环（ADC 采样校准）」）
