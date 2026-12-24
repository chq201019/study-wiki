---
title: "DAC 波形项目代码所有权与 CODEOWNERS指南"
description: "为驱动、CI、硬件配置与文档配置责任人与复核要求；结合 DAC 波形与滤波输出（STM32G4 DAC+DMA / RP2040 PWM / ESP32-S3 MCPWM/I2S）给出可执行步骤、模板、反例与验收证据（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d16", "团队流程与治理", "dac-waveform"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 MCPWM 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "NIST SSDF · https://csrc.nist.gov/projects/ssdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "SLSA 供应链框架 · https://slsa.dev/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# DAC 波形项目代码所有权与 CODEOWNERS指南

本页从工程落地角度拆解「DAC 波形项目代码所有权与 CODEOWNERS指南」，把「为驱动、CI、硬件配置与文档配置责任人与复核要求；结合 DAC 波形与滤波输出（STM32G4…」转成可执行的输入、动作、产物与证据，覆盖 STM32G4 DAC+DMA / RP2040 PWM / ESP32-S3…。本页记录 D16-new-005：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「示波器/频谱测频率、幅值、失真与直流偏置，检查 DMA 下溢/欠载计数与边界码 0/满量程…」，核验日期 2026-12-16。

## 本页事实锚点：DAC 波形项目代码所有权与…（D16-new-005）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 DAC+DMA / RP2040 PWM / ESP32-S3 MCPWM/I2S（DAC 波形与滤波输出） · 记录 D16-new-005 |
| 主题焦点 | 为驱动、CI、硬件配置与文档配置责任人与复核要求；结合 DAC 波形与滤波输出（STM32G4 DAC+DMA / RP2040 PWM / ESP32-S3 MCPWM/I2S）给出可执行步骤、模板… · 记录 D16-new-005 |
| 关键参数/锚点 | DAC 输出经运放缓冲与 RC 低通，负载电阻与隔直电容；PWM 模拟输出需更高阶滤波；查表 64 点正弦，采样率 10 kHz 输出 1 kHz，建立时间与负载满足缓冲器规格…；记录 D16-new-005 · 记录 D16-new-005 |
| 寄存器/事实/环境 | STM32G4 DAC_CR/DHR12R1 与 TIM6 触发、DMA 循环模式；RP2040 PWM 占空比与 PWM_CSR；手册依据：STM32G4 RM0440 DAC/DMA/TIM 章节；RP2040 数据手册 PWM 章节；ESP-IDF ESP32-S3 MCPWM 文档 · 记录 D16-new-005 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D16-new-005 |
| 验收指标 | 示波器/频谱测频率、幅值、失真与直流偏置，检查 DMA 下溢/欠载计数与边界码 0/满量程；证据可追溯到需求编号与官方手册章节（D16-new-005） · 记录 D16-new-005 |
| 适用版本/核验日期 | STM32G4 RM0440 DAC/DMA/TIM 章节；RP2040 数据手册 PWM 章节；ESP-IDF ESP32-S3 MCPWM 文档；核验日期 2026-12-16（D16-new-005）；核验日期：2026-12-16 · 记录 D16-new-005 |

## 可核验事实清单（D16-new-005）

- **事实 1：** 输出缓冲运放需按负载电阻与建立时间选型，避免直接带载造成幅值跌落（D16-new-005）（补充：见「DAC 波形项目代码所有权与 CODEOWNERS指南」）
- **事实 2：** RC 低通截止频率需低于采样率/2 并按目标谐波衰减计算阶数（D16-new-005）（补充：见「DAC 波形项目代码所有权与 CODEOWNERS指南」）
- **事实 3：** 验收记录频率、幅值、失真与直流偏置，并注明示波器探头与负载条件（D16-new-005）（补充：见「DAC 波形项目代码所有权与 CODEOWNERS指南」）
- **事实 4：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、RP2040 数据手册与 ESP-IDF v5.x（D16-new-005）（补充：见「DAC 波形项目代码所有权与 CODEOWNERS指南」）
- **事实 5：** STM32G4 DAC 支持 12 位右对齐/左对齐数据，DHR12R1 写入后由触发更新输出（D16-new-005）（补充：见「DAC 波形项目代码所有权与 CODEOWNERS指南」）
- **事实 6：** STM32G4 DAC 可由定时器 TRGO 触发并由 DMA 循环搬运波形表，降低 CPU 抖动（D16-new-005）（补充：见「DAC 波形项目代码所有权与 CODEOWNERS指南」）
- **事实 7：** RP2040 无内置 DAC，可用 PWM+RC 低通或外部 DAC 实现模拟输出，需核算滤波阶数（D16-new-005）（补充：见「DAC 波形项目代码所有权与 CODEOWNERS指南」）
- **事实 8：** ESP32-S3 无内置 DAC，可借助 MCPWM/PWM 或 I2S+外部器件实现波形输出（以官方文档为准）（D16-new-005）（补充：见「DAC 波形项目代码所有权与 CODEOWNERS指南」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 2560/4095、Vref 3300 mV 换算约 2063 mV；PWM 周期 3656 tick、占空比 348‰ 对应比较值 1272（D16-new-005）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D16-new-005）（补充：见「DAC 波形项目代码所有权与 CODEOWNERS指南」）

## 场景拆解与适用边界：DAC 波形项目代码所有权与…（D16-new-005）

围绕「DAC 波形项目代码所有权与 CODEOWNERS指南」，下面给出可直接复制的示例、参数表、反例与验收口径，核心焦点是「为驱动、CI、硬件配置与文档配置责任人与复核要求；结合 DAC 波形与滤波输出…」。

实施时先记录基线：运行 idf.py set-target esp32s3 && idf.py build 保存退出码、输出摘要与时间；再按单变量原则处理为驱动、CI、硬件配置与文档配置责任人与复核要求；结合 DAC 波形与滤波输出…。若出现查表位宽与对齐错误、DMA 循环未配、输出无缓冲带载跌落、RC 截止频率算错，停止叠加补丁，回到最小复现并对照官方来源修正（code-owners）。

页面 D16-new-005 的算例只用于说明口径：本页算例（示例条件，非实测）：12 位原始码 2560/4095、Vref 3300 mV → 2063 mV；周期 3656 tick、占空比 348‰ → 比较值 1272；2056 mA 经 16 mΩ 检流 → 328 mV；输入 2356 token、输出 556 token 按 0.30/1.20 美元每百万 token 估算 \$0.001374。；涉及硬件实测值时需补充仪器型号、量程、环境与原始波形，不得把示例计算冒充台架实测（补充：见「DAC 波形项目代码所有权与 CODEOWNERS指南」）。

## 核心操作要点（D16-new-005）

1. **范围与完成定义。** 把「DAC 波形项目代码所有权与 CODEOWNERS指南」当作一次可回滚的小工程：目标、禁止项与回滚点先写入任务卡，再启动任何命令或补丁。记录 D16-new-005 的对象为 STM32G4 DAC+DMA / RP2040 PWM / ESP32-S3…，范围为 DAC 波形与滤波输出的规格、实现、测试与验收证据（D16-new-005）。
2. **输入证据与上下文。** 输入上下文先给路径、章节与版本：主来源 STM32G4 参考手册 RM0440，并附 STM32G4 DAC_CR/DHR12R1 与 TIM6 触发、DMA 循环模式；RP2040 PWM 占空比与 PWM_CSR；手册依据：STM32G4… 的最小事实集；缺失字段先补来源，不让模型凭记忆猜测（补充：见「DAC 波形项目代码所有权与 CODEOWNERS指南」）。本页输入标识 code-owners，来源锚点 STM32G4 参考手册 RM0440，禁止噪声未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 「DAC 波形项目代码所有权与 CODEOWNERS指南」涉及的核心事实包括 DAC 输出经运放缓冲与 RC 低通，负载电阻与隔直电容；PWM 模拟输出需更高阶滤波；查表 64 点正弦，采样率 10… 与 STM32G4 DAC_CR/DHR12R1 与 TIM6 触发、DMA 循环模式；RP2040 PWM 占空比与 PWM_CSR；手册依据：STM32G4…；引用官方手册时保留版本、章节、URL 与核验日期 2026-12-16，无法核验的标为待上板/待手册核对。核验口径 D16-new-005：参数 DAC 输出经运放缓冲与 RC 低通，负载电阻与隔直电容；PWM 模拟输出需更高阶滤波；查表 64 点正弦，采样率 10…；手册依据 STM32G4 RM0440 DAC/DMA/TIM 章节；RP2040 数据手册 PWM 章节；ESP-IDF ESP32-S3 MCPWM 文档…。
4. **执行步骤与复现。** 用 `git diff --stat && git diff --check && idf.py…` 确认起始状态后，仅修改允许目录内文件；每次修改立即运行 `idf.py set-target esp32s3 && idf.py build` 并记录耗时与失败原因，连续两轮不收敛就回到最小复现（补充：见「DAC 波形项目代码所有权与 CODEOWNERS指南」）。步骤记录 D16-new-005：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 验收时先核对版本与基线，再复跑 `idf.py set-target esp32s3 && idf.py build`：证据需包含验收标准逐条可执行，证据映射覆盖 100%，关键寄存器/时序按 STM32G4 DAC+DMA / RP2040 PWM /…、失败日志原文与结论；无法自动验证的部分写明人工步骤、检查人与日期（补充：见「DAC 波形项目代码所有权与 CODEOWNERS指南」）。通过标准（D16-new-005）：示波器/频谱测频率、幅值、失真与直流偏置，检查 DMA 下溢/欠载计数与边界码 0/满量程…；证据形态规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（DAC 波形与滤波输出…（补充：见「DAC 波形项目代码所有权与 CODEOWNERS指南」）。
6. **失败模式与纠偏。** 最常见失误是把查表位宽与对齐错误、DMA 循环未配、输出无缓冲带载跌落、RC 截止频率算错当成小问题跳过，结果在 STM32G4 DAC+DMA / RP2040 PWM / ESP32-S3… 上表现为间歇性故障、重复返工或无法复现的回归；把它写成反例与失败注入（补充：见「DAC 波形项目代码所有权与 CODEOWNERS指南」）。反例记录（D16-new-005）：查表位宽与对齐错误、DMA 循环未配、输出无缓冲带载跌落、RC 截止频率算错；次级风险规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「DAC 波形项目代码所有权与 CODEOWNERS指南」）。
7. **权限数据与成本边界。** 权限按最小授权处理：只开放完成「DAC 波形项目代码所有权与 CODEOWNERS指南」所需的目录、工具与网络端点，写操作与命令执行保留审批，敏感路径与密钥不进入上下文。边界记录（D16-new-005）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径评审工时、回归测试时间与代理上下文 token 预算（D16-new-005）（补充：见「DAC 波形项目代码所有权与 CODEOWNERS指南」）。
8. **归档复查与迁移。** 交付后写清「DAC 波形项目代码所有权与 CODEOWNERS指南」的适用边界、为驱动、CI、硬件配置与文档配置责任人与复核要求；结合 DAC 波形与滤波输出… 的遗留项与下次复查日期，把有效做法回写团队模板与检查清单。复查安排（D16-new-005）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 DAC/DMA/TIM 章节；RP2040 数据手册 PWM 章节；ESP-IDF ESP32-S3 MCPWM 文档…（补充：见「DAC 波形项目代码所有权与 CODEOWNERS指南」）。

### 团队规则、所有权与门禁（D16-new-005）

```yaml
#  团队规则示例（D16-new-005）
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
  review_sla_hours: 29
```

| 治理对象 | 负责人角色 | 门禁/检查 | 证据（D16-new-005） |
| --- | --- | --- | --- |
| 提示/规则文件 | @team-lead | 变更评审+版本号 | 记录 D16-new-005 |
| 硬件驱动 | @firmware-owner | 实测+上板证据 | 评审记录 |
| CI 门禁 | @infra-owner | 构建/测试/密钥扫描 | 流水线日志 |
| 成本与配额 | @budget-owner | 月度对账 | 记录 D16-new-005 |

## 判定矩阵与证据：DAC 波形项目代码所有权与…（D16-new-005）

| 检查维度 | 「DAC 波形项目代码所有权与 CODEOWNERS指南」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D16-new-005） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D16-new-005） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D16-new-005） |
| 风险样例 | 是否覆盖查表位宽与对齐错误、DMA 循环未配、输出无缓冲带载跌落、RC… | 反例、日志或测试用例 | 记录 D16-new-005 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D16-new-005 |

## 常见误区（D16-new-005）

1. **误区（D16-new-005）：** 在「DAC 波形项目代码所有权与 CODEOWNERS指南」中把「为驱动、CI、硬件配置与文档配置责任人与复核要求；结合 DAC…」当口号，没有写成可执行验收标准（D16-new-005）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过示波器/频谱测频率、幅值、失真与直流偏置，检查 DMA 下溢/欠载计数与边界码 0…，留档输出与未覆盖边界。
2. **误区（D16-new-005）：** 处理「DAC 波形项目代码所有权与 CODEOWNERS指南」时忽略查表位宽与对齐错误、DMA 循环未配、输出无缓冲带载跌落、RC… 的触发条件，只按顺利路径测试（D16-new-005）；**纠正：** 为 D16-new-005 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D16-new-005）：** 撰写「DAC 波形项目代码所有权与 CODEOWNERS指南」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D16-new-005）；**纠正：** 回到 D16-new-005 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D16-new-005）：** 推进「DAC 波形项目代码所有权与 CODEOWNERS指南」时放任范围扩张、密钥进入上下文或无关文件被改写（D16-new-005）；**纠正：** 对 D16-new-005 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D16-new-005）：** 交付「DAC 波形项目代码所有权与 CODEOWNERS指南」时只记录成功结果，不保存失败尝试、耗时与成本口径（D16-new-005）；**纠正：** 为 D16-new-005 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收检查清单（D16-new-005）

- [ ] 已写明「DAC 波形项目代码所有权与 CODEOWNERS指南」的范围、禁止项与完成定义（D16-new-005）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D16-new-005）（补充：见「DAC 波形项目代码所有权与 CODEOWNERS指南」）
- [ ] 已确认关键参数 DAC 输出经运放缓冲与 RC 低通，负载电阻与隔直电容；PWM… 与 STM32G4 DAC+DMA / RP2040 PWM /… 实际版本一致（D16-new-005）（补充：见「DAC 波形项目代码所有权与 CODEOWNERS指南」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D16-new-005）（补充：见「DAC 波形项目代码所有权与 CODEOWNERS指南」）
- [ ] 已为查表位宽与对齐错误、DMA 循环未配、输出无缓冲带载跌落、RC… 准备失败注入或反例检查（D16-new-005）（补充：见「DAC 波形项目代码所有权与 CODEOWNERS指南」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D16-new-005）（补充：见「DAC 波形项目代码所有权与 CODEOWNERS指南」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D16-new-005）（补充：见「DAC 波形项目代码所有权与 CODEOWNERS指南」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D16-new-005）（补充：见「DAC 波形项目代码所有权与 CODEOWNERS指南」）

## 关联页面（D16-new-005）

- 配套深化页：[r04-deepen-005-code-owners-template.md](r04-deepen-005-code-owners-template.md)
- 同模块关联：[r04-009-incident-review.md](r04-009-incident-review.md)
- 跨模块阅读 D19：[r04-001-benchmark-taskset.md](../d19-evaluation-improvement/r04-001-benchmark-taskset.md)（补充：见「DAC 波形项目代码所有权与 CODEOWNERS指南」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「DAC 波形项目代码所有权与 CODEOWNERS指南」）

## 来源与核验日期（D16-new-005）

以下来源用于「DAC 波形项目代码所有权与 CODEOWNERS指南」口径核对（记录 D16-new-005），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-new-005）（补充：见「DAC 波形项目代码所有权与 CODEOWNERS指南」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-new-005）（补充：见「DAC 波形项目代码所有权与 CODEOWNERS指南」）
- ESP-IDF ESP32-S3 MCPWM 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-new-005）（补充：见「DAC 波形项目代码所有权与 CODEOWNERS指南」）
- NIST SSDF：[https://csrc.nist.gov/projects/ssdf](https://csrc.nist.gov/projects/ssdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-new-005）
- SLSA 供应链框架：[https://slsa.dev/](https://slsa.dev/)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-new-005）（补充：见「DAC 波形项目代码所有权与 CODEOWNERS指南」）

---

**上一篇**：[专题：权限分级与审批（电机编码器）](./r04-004-permission-tiers.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[团队度量与看板：PWM 死区实战](./r04-006-team-metrics.md)
