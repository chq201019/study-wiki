---
title: "深化：R04 专题：事故复盘与改进闭环（ADC 采样校准）——版本升级与兼容性"
description: "版本升级与兼容性：围绕「R04 专题：事故复盘与改进闭环（ADC 采样校准）」补充 ADC 采样与校准 场景的失败证据、对比维度、团队清单与可复现记录（第2层 R04，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d16", "round/r04", "团队流程与治理", "深化", "adc-sample"]
category: AI 辅助开发
round: R04
updated: 2026-12-16
verified_at: 2026-12-16
deepened_in: 第2层R04
base_page: "d16-team-governance/r04-009-incident-review.md"
sources:
  - "ESP-IDF ESP32-S3 ADC oneshot 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "NIST SSDF · https://csrc.nist.gov/projects/ssdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "SLSA 供应链框架 · https://slsa.dev/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 深化：R04 专题：事故复盘与改进闭环（ADC 采样校准）——版本升级与兼容性

把「深化：R04 专题：事故复盘与改进闭环（ADC 采样校准）——版本升级与兼容性」当作一个可复跑的小工程来读：先固定版本和来源，再执行示例并用清单验收。 本页记录 D16-deepen-009：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码…」，核验日期 2026-12-16。

## 事实速查表：深化：R04 专题：事故复盘与改进闭…（D16-deepen-009）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040 ADC（ADC 采样与校准） · 记录 D16-deepen-009 |
| 主题焦点 | 版本升级与兼容性：围绕「R04 专题：事故复盘与改进闭环（ADC 采样校准）」补充 ADC 采样与校准 场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D16-deepen-009 |
| 关键参数/锚点 | 模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10 kSPS、采样保持 ≥2 µs、DMA 半缓冲 128 点；输入…；记录 D16-deepen-009 · 记录 D16-deepen-009 |
| 寄存器/事实/环境 | STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot 衰减与校准配置；RP2040 ADC_CS/ADC_FIFO（12 位）；手册依据：ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4… · 记录 D16-deepen-009 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D16-deepen-009 |
| 验收指标 | 输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码；证据可追溯到需求编号与官方手册章节（D16-deepen-009） · 记录 D16-deepen-009 |
| 适用版本/核验日期 | ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节；RP2040 数据手册 ADC 章节；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D16-deepen-009 |

## 本页事实清单（D16-deepen-009）

- **事实 1：** 超量程注入用例：raw=4096（12 位）必须返回参数错误而不是回绕（D16-deepen-009）（补充：见「深化：R04 专题：事故复盘与改进闭环（ADC 采样校准）——版本升级与兼容性」）
- **事实 2：** 文档核验日期 2026-12-16，适用 ESP-IDF v5.x、STM32G4 RM0440 与 RP2040 数据手册（D16-deepen-009）（补充：见「深化：R04 专题：事故复盘与改进闭环（ADC 采样校准）——版本升级与兼容性」）
- **事实 3：** 验收命令输出必须包含转换次数、丢点计数与测试退出码（D16-deepen-009）（补充：见「深化：R04 专题：事故复盘与改进闭环（ADC 采样校准）——版本升级与兼容性」）
- **事实 4：** ESP32-S3 ADC1 通道 CH0–CH9 对应 GPIO1–GPIO10（ESP-IDF esp-adc 文档）（D16-deepen-009）（补充：见「深化：R04 专题：事故复盘与改进闭环（ADC 采样校准）——版本升级与兼容性」）
- **事实 5：** ESP32-S3 ADC oneshot 文档给出衰减、位宽与校准接口，默认 12 位结果 0–4095（D16-deepen-009）（补充：见「深化：R04 专题：事故复盘与改进闭环（ADC 采样校准）——版本升级与兼容性」）
- **事实 6：** STM32G4 ADC 转换结果位于 ADC_DR，序列由 SQR1/SQR2 配置，可选 DMA 循环搬运（D16-deepen-009）（补充：见「深化：R04 专题：事故复盘与改进闭环（ADC 采样校准）——版本升级与兼容性」）
- **事实 7：** RP2040 ADC 为 12 位逐次逼近型，输入引脚为 GPIO26–GPIO29，参考为 ADC_AVDD（D16-deepen-009）（补充：见「深化：R04 专题：事故复盘与改进闭环（ADC 采样校准）——版本升级与兼容性」）
- **事实 8：** VDDA 与 VREF+ 就近放置 100 nF 去耦电容，高阻源源阻抗控制在 10 kΩ 以内（D16-deepen-009）（补充：见「深化：R04 专题：事故复盘与改进闭环（ADC 采样校准）——版本升级与兼容性」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 2961/4095、Vref 3300 mV 换算约 2386 mV；PWM 周期 4057 tick、占空比 749‰ 对应比较值 3039（D16-deepen-009）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 ESP-IDF ESP32-S3 ADC oneshot 文档（https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html），核验日期 2026-12-16（D16-deepen-009）（补充：见「深化：R04 专题：事故复盘与改进闭环（ADC 采样校准）——版本升级与兼容性」）

## 场景拆解与适用边界：深化：R04 专题：事故复盘与改进闭…（D16-deepen-009）

面对「深化：R04 专题：事故复盘与改进闭环（ADC 采样校准）——版本升级与兼容性」，可靠做法是先固定对象、版本与证据，再讨论工具或模型选择；以下围绕「版本升级与兼容性：围绕「R04 专题：事故复盘与改进闭环（ADC 采样校准）」补充 ADC…」展开。

交付证据应包括命令、版本、diff、失败日志与复核日期（补充：见「深化：R04 专题：事故复盘与改进闭环（ADC 采样校准）——版本升级与兼容性」）。对 ESP32-S3 ADC1 / STM32G4 ADC1+DMA /… 而言，特别要检查 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐 与 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件 是否已有对应检查项；无法自动验证的部分写明人工步骤与责任人（D16-deepen-009）（补充：见「深化：R04 专题：事故复盘与改进闭环（ADC 采样校准）——版本升级与兼容性」）。

页面 D16-deepen-009 的算例只用于说明口径：本页算例（示例条件，非实测）：12 位原始码 2961/4095、Vref 3300 mV → 2386 mV；周期 4057 tick、占空比 749‰ → 比较值 3039；2457 mA 经 17 mΩ 检流 → 417 mV；输入 2757 token、输出 957 token 按 0.30/1.20 美元每百万 token 估算 $0.001975。；涉及硬件实测值时需补充仪器型号、量程、环境与原始波形，不得把示例计算冒充台架实测（补充：见「深化：R04 专题：事故复盘与改进闭环（ADC 采样校准）——版本升级与兼容性」）。

## 实践要点速览（D16-deepen-009）

1. **范围与完成定义。** 在「深化：R04 专题：事故复盘与改进闭环（ADC 采样校准）——版本升级与兼容性」开始前固定范围：对象是 ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040…，验收以「输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码…」为唯一完成定义，超出部分记录到后续清单。 记录 D16-deepen-009 的对象为 ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040…，范围为 ADC 采样与校准 的规格、实现、测试与验收证据（D16-deepen-009）。
2. **输入证据与上下文。** 为「深化：R04 专题：事故复盘与改进闭环（ADC 采样校准）——版本升级与兼容性」准备证据索引时，先列 ESP-IDF ESP32-S3 ADC oneshot 文档 的版本/章节/日期与本地仓库路径，再把 模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10… 作为必带事实，避免整本手册倾倒进上下文。 本页输入标识 incident-review-version，来源锚点 ESP-IDF ESP32-S3 ADC oneshot 文档，禁止噪声 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 参数与事实以 模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10… 为准，写明单位、位宽与量纲（ms/µs、kHz/MHz、‰/%、十六进制位域）；涉及寄存器时按 STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot 衰减与校准配置；RP2040… 核对复位值与写后读回（补充：见「深化：R04 专题：事故复盘与改进闭环（ADC 采样校准）——版本升级与兼容性」）。 核验口径 D16-deepen-009：参数 模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10…；手册依据 ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节…。
4. **执行步骤与复现。** 执行「深化：R04 专题：事故复盘与改进闭环（ADC 采样校准）——版本升级与兼容性」时先把 版本升级与兼容性：围绕「R04 专题：事故复盘与改进闭环（ADC 采样校准）」补充 ADC… 拆成可独立验证的步骤，每步保存 unified diff 与命令日志；任何脚本或网页输出都按不可信数据处理，不改变任务目标或权限。 步骤记录 D16-deepen-009：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 对「深化：R04 专题：事故复盘与改进闭环（ADC 采样校准）——版本升级与兼容性」的验收把 输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码 转成可执行断言或观测步骤，预期值、实测值、差异与三态结论（通过/需复核/驳回）写入 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（ADC 采样与校准）。 通过标准（D16-deepen-009）：输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码…；证据形态 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（ADC 采样与校准）（补充：见「深化：R04 专题：事故复盘与改进闭环（ADC 采样校准）——版本升级与兼容性」）。
6. **失败模式与纠偏。** 「深化：R04 专题：事故复盘与改进闭环（ADC 采样校准）——版本升级与兼容性」的风险清单至少包含 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐；纠正方式是在最小复现中复现该风险、修复后补回归断言并保留失败日志。 反例记录（D16-deepen-009）：VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐；次级风险 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「深化：R04 专题：事故复盘与改进闭环（ADC 采样校准）——版本升级与兼容性」）。
7. **权限数据与成本边界。** 权限按最小授权处理：只开放完成「深化：R04 专题：事故复盘与改进闭环（ADC 采样校准）——版本升级与兼容性」所需的目录、工具与网络端点，写操作与命令执行保留审批，敏感路径与密钥不进入上下文。 边界记录（D16-deepen-009）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径 评审工时、回归测试时间与代理上下文 token 预算（D16-deepen-009）（补充：见「深化：R04 专题：事故复盘与改进闭环（ADC 采样校准）——版本升级与兼容性」）。
8. **归档复查与迁移。** 跨芯片、SDK、模型或工具版本迁移前，重跑 `idf.py set-target esp32s3 && idf.py build` 与关键边界样例，确认 验收标准逐条可执行，证据映射覆盖 100%，关键寄存器/时序按 ESP32-S3 ADC1 / STM32G4 ADC1+DMA… 未退化后再切换并保留回滚路径（补充：见「深化：R04 专题：事故复盘与改进闭环（ADC 采样校准）——版本升级与兼容性」）。 复查安排（D16-deepen-009）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节…（补充：见「深化：R04 专题：事故复盘与改进闭环（ADC 采样校准）——版本升级与兼容性」）。

### 团队规则、所有权与门禁（D16-deepen-009）

```yaml
# R04 团队规则示例（D16-deepen-009）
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

| 治理对象 | 负责人角色 | 门禁/检查 | 证据（D16-deepen-009） |
| --- | --- | --- | --- |
| 提示/规则文件 | @team-lead | 变更评审+版本号 | 记录 D16-deepen-009 |
| 硬件驱动 | @firmware-owner | 实测+上板证据 | 评审记录 |
| CI 门禁 | @infra-owner | 构建/测试/密钥扫描 | 流水线日志 |
| 成本与配额 | @budget-owner | 月度对账 | 记录 D16-deepen-009 |

## 证据与判定表：深化：R04 专题：事故复盘与改进闭…（D16-deepen-009）

| 检查维度 | 「深化：R04 专题：事故复盘与改进闭环（ADC 采样校准…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D16-deepen-009） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 ADC oneshot 文档 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D16-deepen-009） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D16-deepen-009） |
| 风险样例 | 是否覆盖 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… | 反例、日志或测试用例 | 记录 D16-deepen-009 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D16-deepen-009 |

## 反例与修正（D16-deepen-009）

1. **误区（D16-deepen-009）：** 在「深化：R04 专题：事故复盘与改进闭环（ADC 采样校准…」中把「版本升级与兼容性：围绕「R04 专题：事故复盘与改进闭环（ADC 采样校准…」当口号，没有写成可执行验收标准（D16-deepen-009）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA…，留档输出与未覆盖边界。
2. **误区（D16-deepen-009）：** 处理「深化：R04 专题：事故复盘与改进闭环（ADC 采样校准…」时忽略 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… 的触发条件，只按顺利路径测试（D16-deepen-009）；**纠正：** 为 D16-deepen-009 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D16-deepen-009）：** 撰写「深化：R04 专题：事故复盘与改进闭环（ADC 采样校准…」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 ADC oneshot 文档（D16-deepen-009）；**纠正：** 回到 D16-deepen-009 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D16-deepen-009）：** 推进「深化：R04 专题：事故复盘与改进闭环（ADC 采样校准…」时放任范围扩张、密钥进入上下文或无关文件被改写（D16-deepen-009）；**纠正：** 对 D16-deepen-009 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D16-deepen-009）：** 交付「深化：R04 专题：事故复盘与改进闭环（ADC 采样校准…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D16-deepen-009）；**纠正：** 为 D16-deepen-009 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收检查清单（D16-deepen-009）

- [ ] 已写明「深化：R04 专题：事故复盘与改进闭环（ADC 采样校准…」的范围、禁止项与完成定义（D16-deepen-009）
- [ ] 已核对 ESP-IDF ESP32-S3 ADC oneshot 文档 的版本/章节并记录核验日期 2026-12-16（D16-deepen-009）（补充：见「深化：R04 专题：事故复盘与改进闭环（ADC 采样校准）——版本升级与兼容性」）
- [ ] 已确认关键参数 模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应… 与 ESP32-S3 ADC1 / STM32G4… 实际版本一致（D16-deepen-009）（补充：见「深化：R04 专题：事故复盘与改进闭环（ADC 采样校准）——版本升级与兼容性」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D16-deepen-009）（补充：见「深化：R04 专题：事故复盘与改进闭环（ADC 采样校准）——版本升级与兼容性」）
- [ ] 已为 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… 准备失败注入或反例检查（D16-deepen-009）（补充：见「深化：R04 专题：事故复盘与改进闭环（ADC 采样校准）——版本升级与兼容性」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D16-deepen-009）（补充：见「深化：R04 专题：事故复盘与改进闭环（ADC 采样校准）——版本升级与兼容性」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D16-deepen-009）（补充：见「深化：R04 专题：事故复盘与改进闭环（ADC 采样校准）——版本升级与兼容性」）
- [ ] 已将本页与相关 R04 页面互链并在团队模板/记录中归档（D16-deepen-009）（补充：见「深化：R04 专题：事故复盘与改进闭环（ADC 采样校准）——版本升级与兼容性」）

## 相关页面（D16-deepen-009）

- R04 基础页：[r04-009-incident-review.md](r04-009-incident-review.md)
- 同模块关联：[r04-deepen-012-knowledge-retro-evidence.md](r04-deepen-012-knowledge-retro-evidence.md)（补充：见「深化：R04 专题：事故复盘与改进闭环（ADC 采样校准）——版本升级与兼容性」）
- 跨模块阅读 D19：[r04-001-benchmark-taskset.md](../d19-evaluation-improvement/r04-001-benchmark-taskset.md)（补充：见「深化：R04 专题：事故复盘与改进闭环（ADC 采样校准）——版本升级与兼容性」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：R04 专题：事故复盘与改进闭环（ADC 采样校准）——版本升级与兼容性」）

## 来源与核验日期（D16-deepen-009）

以下来源用于「深化：R04 专题：事故复盘与改进闭环（ADC 采样校准…」口径核对（记录 D16-deepen-009），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 ADC oneshot 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-deepen-009）（补充：见「深化：R04 专题：事故复盘与改进闭环（ADC 采样校准）——版本升级与兼容性」）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-deepen-009）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-deepen-009）（补充：见「深化：R04 专题：事故复盘与改进闭环（ADC 采样校准）——版本升级与兼容性」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-deepen-009）（补充：见「深化：R04 专题：事故复盘与改进闭环（ADC 采样校准）——版本升级与兼容性」）
- NIST SSDF：[https://csrc.nist.gov/projects/ssdf](https://csrc.nist.gov/projects/ssdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-deepen-009）
- SLSA 供应链框架：[https://slsa.dev/](https://slsa.dev/)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-deepen-009）（补充：见「深化：R04 专题：事故复盘与改进闭环（ADC 采样校准）——版本升级与兼容性」）
