---
title: "深化：DAC 波形与滤波输出场景下的数据手册阅读与章节引用——跨工具对比"
description: "跨工具对比：围绕「DAC 波形与滤波输出场景下的数据手册阅读与章节引用」补充 DAC 波形与滤波输出场景的失败证据、对比维度、团队清单与可复现记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d15", "嵌入式与硬件开发场景", "dac-waveform"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d15-embedded-hardware/r04-002-datasheet-reading.md"
manual_ref: "STM32G4 RM0440 DAC/DMA/TIM 章节；RP2040 数据手册 PWM 章节；ESP-IDF ESP32-S3 MCPWM 文档"
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 MCPWM 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# DAC 波形与滤波输出场景下的数据手册阅读与章节引用——跨工具对比

用「深化：DAC 波形与滤波输出场景下的数据手册阅读与章节引用——跨工具对比」完成一次闭环交付，需要同时照顾参数正确、证据可追溯与权限可控；下面按这三点组织内容。本页记录 D15-deepen-002：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「示波器/频谱测频率、幅值、失真与直流偏置，检查 DMA 下溢/欠载计数与边界码 0/满量程…」，核验日期 2026-12-16。

## 本页信息卡：深化：DAC 波形与滤波输出场景下的…（D15-deepen-002）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 DAC+DMA / RP2040 PWM / ESP32-S3 MCPWM/I2S（DAC 波形与滤波输出） · 记录 D15-deepen-002 |
| 主题焦点 | 跨工具对比：围绕「DAC 波形与滤波输出场景下的数据手册阅读与章节引用」补充 DAC 波形与滤波输出场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D15-deepen-002 |
| 关键参数/锚点 | DAC 输出经运放缓冲与 RC 低通，负载电阻与隔直电容；PWM 模拟输出需更高阶滤波；查表 64 点正弦，采样率 10 kHz 输出 1 kHz，建立时间与负载满足缓冲器规格…；记录 D15-deepen-002 · 记录 D15-deepen-002 |
| 寄存器/事实/环境 | STM32G4 DAC_CR/DHR12R1 与 TIM6 触发、DMA 循环模式；RP2040 PWM 占空比与 PWM_CSR；手册依据：STM32G4 RM0440 DAC/DMA/TIM 章节；RP2040 数据手册 PWM 章节；ESP-IDF ESP32-S3 MCPWM 文档 · 记录 D15-deepen-002 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D15-deepen-002 |
| 验收指标 | 示波器/频谱测频率、幅值、失真与直流偏置，检查 DMA 下溢/欠载计数与边界码 0/满量程；证据可追溯到需求编号与官方手册章节（D15-deepen-002） · 记录 D15-deepen-002 |
| 适用版本/核验日期 | STM32G4 RM0440 DAC/DMA/TIM 章节；RP2040 数据手册 PWM 章节；ESP-IDF ESP32-S3 MCPWM 文档；核验日期 2026-12-16（D15-deepen-002）；核验日期：2026-12-16 · 记录 D15-deepen-002 |

## 可核验事实清单（10 项）（D15-deepen-002）

- **事实 1：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、RP2040 数据手册与 ESP-IDF v5.x（D15-deepen-002）（补充：见「深化：DAC 波形与滤波输出场景下的数据手册阅读与章节引用——跨工具对比」）
- **事实 2：** STM32G4 DAC 支持 12 位右对齐/左对齐数据，DHR12R1 写入后由触发更新输出（D15-deepen-002）（补充：见「深化：DAC 波形与滤波输出场景下的数据手册阅读与章节引用——跨工具对比」）
- **事实 3：** STM32G4 DAC 可由定时器 TRGO 触发并由 DMA 循环搬运波形表，降低 CPU 抖动（D15-deepen-002）（补充：见「深化：DAC 波形与滤波输出场景下的数据手册阅读与章节引用——跨工具对比」）
- **事实 4：** RP2040 无内置 DAC，可用 PWM+RC 低通或外部 DAC 实现模拟输出，需核算滤波阶数（D15-deepen-002）（补充：见「深化：DAC 波形与滤波输出场景下的数据手册阅读与章节引用——跨工具对比」）
- **事实 5：** ESP32-S3 无内置 DAC，可借助 MCPWM/PWM 或 I2S+外部器件实现波形输出（以官方文档为准）（D15-deepen-002）（补充：见「深化：DAC 波形与滤波输出场景下的数据手册阅读与章节引用——跨工具对比」）
- **事实 6：** 64 点正弦表在 10 kHz 采样率下输出基波 10000/64=156.25 Hz，若需 1 kHz 需每周期 10 点或 640 点表（D15-deepen-002）（补充：见「深化：DAC 波形与滤波输出场景下的数据手册阅读与章节引用——跨工具对比」）
- **事实 7：** DMA 循环模式传输半传输/传输完成中断计数用于监控欠载与断流（D15-deepen-002）（补充：见「深化：DAC 波形与滤波输出场景下的数据手册阅读与章节引用——跨工具对比」）
- **事实 8：** 输出缓冲运放需按负载电阻与建立时间选型，避免直接带载造成幅值跌落（D15-deepen-002）（补充：见「深化：DAC 波形与滤波输出场景下的数据手册阅读与章节引用——跨工具对比」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 1273/4095、Vref 3300 mV 换算约 1025 mV；PWM 周期 2369 tick、占空比 663‰ 对应比较值 1571（D15-deepen-002）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D15-deepen-002）（补充：见「深化：DAC 波形与滤波输出场景下的数据手册阅读与章节引用——跨工具对比」）

## 场景拆解与适用边界：深化：DAC 波形与滤波输出场景下的…（D15-deepen-002）

本页处理「深化：DAC 波形与滤波输出场景下的数据手册阅读与章节引用——跨工具对比」中的具体环节——「跨工具对比：围绕「DAC 波形与滤波输出场景下的数据手册阅读与章节引用」补充 DAC…」，所有建议都落到命令、表格、代码块或检查项上。

实施时先记录基线：运行 idf.py set-target esp32s3 && idf.py build 保存退出码、输出摘要与时间；再按单变量原则处理跨工具对比：围绕「DAC 波形与滤波输出场景下的数据手册阅读与章节引用」补充 DAC…。若出现查表位宽与对齐错误、DMA 循环未配、输出无缓冲带载跌落、RC 截止频率算错，停止叠加补丁，回到最小复现并对照官方来源修正（datasheet-reading-cross-tool）。

页面 D15-deepen-002 的算例只用于说明口径：本页算例（示例条件，非实测）：12 位原始码 1273/4095、Vref 3300 mV → 1025 mV；周期 2369 tick、占空比 663‰ → 比较值 1571；769 mA 经 29 mΩ 检流 → 223 mV；输入 1069 token、输出 1069 token 按 0.30/1.20 美元每百万 token 估算 \$0.001603。；涉及硬件实测值时需补充仪器型号、量程、环境与原始波形，不得把示例计算冒充台架实测（补充：见「深化：DAC 波形与滤波输出场景下的数据手册阅读与章节引用——跨工具对比」）。

## 关键结论与口径（D15-deepen-002）

1. **范围与完成定义。** 把「深化：DAC 波形与滤波输出场景下的数据手册阅读与章节引用——跨工具对比」当作一次可回滚的小工程：目标、禁止项与回滚点先写入任务卡，再启动任何命令或补丁。记录 D15-deepen-002 的对象为 STM32G4 DAC+DMA / RP2040 PWM / ESP32-S3…，范围为 DAC 波形与滤波输出的规格、实现、测试与验收证据（D15-deepen-002）。
2. **输入证据与上下文。** 为「深化：DAC 波形与滤波输出场景下的数据手册阅读与章节引用——跨工具对比」准备证据索引时，先列 STM32G4 参考手册 RM0440 的版本/章节/日期与本地仓库路径，再把 DAC 输出经运放缓冲与 RC 低通，负载电阻与隔直电容；PWM 模拟输出需更高阶滤波；查表 64 点正弦，采样率 10… 作为必带事实，避免整本手册倾倒进上下文。本页输入标识 datasheet-reading-cross-tool，来源锚点 STM32G4 参考手册 RM0440，禁止噪声未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 参数与事实以 DAC 输出经运放缓冲与 RC 低通，负载电阻与隔直电容；PWM 模拟输出需更高阶滤波；查表 64 点正弦，采样率 10… 为准，写明单位、位宽与量纲（ms/µs、kHz/MHz、‰/%、十六进制位域）；涉及寄存器时按 STM32G4 DAC_CR/DHR12R1 与 TIM6 触发、DMA 循环模式；RP2040 PWM 占空比与 PWM_CSR；手册依据：STM32G4… 核对复位值与写后读回（补充：见「深化：DAC 波形与滤波输出场景下的数据手册阅读与章节引用——跨工具对比」）。核验口径 D15-deepen-002：参数 DAC 输出经运放缓冲与 RC 低通，负载电阻与隔直电容；PWM 模拟输出需更高阶滤波；查表 64 点正弦，采样率 10…；手册依据 STM32G4 RM0440 DAC/DMA/TIM 章节；RP2040 数据手册 PWM 章节；ESP-IDF ESP32-S3 MCPWM 文档…。
4. **执行步骤与复现。** 执行按小步推进：先运行 `git diff --stat && git diff --check && idf.py…` 记录基线，再实施与跨工具对比：围绕「DAC 波形与滤波输出场景下的数据手册阅读与章节引用」补充 DAC… 相关的最小改动，每步运行 `idf.py set-target esp32s3 && idf.py build` 并保存退出码、输出摘要与耗时。步骤记录 D15-deepen-002：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 以 `idf.py set-target esp32s3 && idf.py build` 为主验证命令，记录验收标准逐条可执行，证据映射覆盖 100%，关键寄存器/时序按 STM32G4 DAC+DMA / RP2040 PWM /…，并把未覆盖边界、人工复核项与原始日志一并归档（补充：见「深化：DAC 波形与滤波输出场景下的数据手册阅读与章节引用——跨工具对比」）。通过标准（D15-deepen-002）：示波器/频谱测频率、幅值、失真与直流偏置，检查 DMA 下溢/欠载计数与边界码 0/满量程…；证据形态规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（DAC 波形与滤波输出…（补充：见「深化：DAC 波形与滤波输出场景下的数据手册阅读与章节引用——跨工具对比」）。
6. **失败模式与纠偏。** 失败模式按现象、假设、证据、修复、回归五栏记录；针对查表位宽与对齐错误、DMA 循环未配、输出无缓冲带载跌落、RC 截止频率算错做一次故障注入，确认失败可复现且修复真实生效（补充：见「深化：DAC 波形与滤波输出场景下的数据手册阅读与章节引用——跨工具对比」）。反例记录（D15-deepen-002）：查表位宽与对齐错误、DMA 循环未配、输出无缓冲带载跌落、RC 截止频率算错；次级风险规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「深化：DAC 波形与滤波输出场景下的数据手册阅读与章节引用——跨工具对比」）。
7. **权限数据与成本边界。** 权限按最小授权处理：只开放完成「深化：DAC 波形与滤波输出场景下的数据手册阅读与章节引用——跨工具对比」所需的目录、工具与网络端点，写操作与命令执行保留审批，敏感路径与密钥不进入上下文。边界记录（D15-deepen-002）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径评审工时、回归测试时间与代理上下文 token 预算（D15-deepen-002）（补充：见「深化：DAC 波形与滤波输出场景下的数据手册阅读与章节引用——跨工具对比」）。
8. **归档复查与迁移。** 复盘时保留成功路径、失败尝试与返工轮数，统计人工耗时与证据完整率，用趋势而非单次印象判断改进（补充：见「深化：DAC 波形与滤波输出场景下的数据手册阅读与章节引用——跨工具对比」）。复查安排（D15-deepen-002）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 DAC/DMA/TIM 章节；RP2040 数据手册 PWM 章节；ESP-IDF ESP32-S3 MCPWM 文档…（补充：见「深化：DAC 波形与滤波输出场景下的数据手册阅读与章节引用——跨工具对比」）。

### 数据手册协作任务书与硬件核对（D15-deepen-002）

```markdown
#  嵌入式任务书（D15-deepen-002）
- 芯片/封装/版本：STM32G4 DAC+DMA / RP2040 PWM / ESP32-S3 MCPWM/I2S（实际型号、封装与板卡 revision 在任务卡中填写具体值）
- 一手来源：STM32G4 RM0440 DAC/DMA/TIM 章节；RP2040 数据手册 PWM 章节；ESP-IDF ESP32-S3 MCPWM 文档
- 引脚与复用：DAC 输出经运放缓冲与 RC 低通，负载电阻与隔直电容；PWM 模拟输出需更高阶滤波
- 寄存器/地址/位域：STM32G4 DAC_CR/DHR12R1 与 TIM6 触发、DMA 循环模式；RP2040 PWM 占空比与 PWM_CSR
- 时序/电气约束：查表 64 点正弦，采样率 10 kHz 输出 1 kHz，建立时间与负载满足缓冲器规格，纹波与失真记录条件
- 任务：跨工具对比：围绕「DAC 波形与滤波输出场景下的数据手册阅读与章节引用」补充 DAC 波形与滤波输出 场景的失败证据…
- 验收证据：示波器/频谱测频率、幅值、失真与直流偏置，检查 DMA 下溢/欠载计数与边界码 0/满量程
- 禁止：未标注手册版本的寄存器地址、凭记忆编造 API、跳过上板证据
- 核验命令：idf.py set-target esp32s3 && idf.py build
```

| 核对项 | 官方依据（章节/版本/日期） | 证据形式 | 状态（D15-deepen-002） |
| --- | --- | --- | --- |
| 引脚/复用 | STM32G4 RM0440 DAC/DMA/TIM 章节；RP2040 数据手册 PWM 章节；ESP-IDF… | 原理图+寄存器读回 | 记录 D15-deepen-002 |
| 寄存器/位域 | STM32G4 DAC_CR/DHR12R1 与 TIM6 触发、DMA 循环模式；RP2040 PWM 占空比与… | 手册章节+头文件对照 | 待上板核对 |
| 时序/电气 | 查表 64 点正弦，采样率 10 kHz 输出 1 kHz，建立时间与负载满足缓冲器规格… | 示波器/逻辑分析仪 | 主机模型与上板分开标注 |
| 风险与边界 | 查表位宽与对齐错误、DMA 循环未配、输出无缓冲带载跌落、RC 截止频率算错 | 反例与故障注入 | 记录 D15-deepen-002 |

## 检查维度对照：深化：DAC 波形与滤波输出场景下的…（D15-deepen-002）

| 检查维度 | 「深化：DAC 波形与滤波输出场景下的数据手册阅读与章节引…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D15-deepen-002） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D15-deepen-002） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D15-deepen-002） |
| 风险样例 | 是否覆盖查表位宽与对齐错误、DMA 循环未配、输出无缓冲带载跌落、RC… | 反例、日志或测试用例 | 记录 D15-deepen-002 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D15-deepen-002 |

## 反例与修正（D15-deepen-002）

1. **误区（D15-deepen-002）：** 在「深化：DAC 波形与滤波输出场景下的数据手册阅读与章节引用——跨…」中把「跨工具对比：围绕「DAC 波形与滤波输出场景下的数据手册阅读与章节引用」补充…」当口号，没有写成可执行验收标准（D15-deepen-002）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过示波器/频谱测频率、幅值、失真与直流偏置，检查 DMA 下溢/欠载计数与边界码 0…，留档输出与未覆盖边界。
2. **误区（D15-deepen-002）：** 处理「深化：DAC 波形与滤波输出场景下的数据手册阅读与章节引用——跨…」时忽略查表位宽与对齐错误、DMA 循环未配、输出无缓冲带载跌落、RC… 的触发条件，只按顺利路径测试（D15-deepen-002）；**纠正：** 为 D15-deepen-002 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D15-deepen-002）：** 撰写「深化：DAC 波形与滤波输出场景下的数据手册阅读与章节引用——跨…」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D15-deepen-002）；**纠正：** 回到 D15-deepen-002 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D15-deepen-002）：** 推进「深化：DAC 波形与滤波输出场景下的数据手册阅读与章节引用——跨…」时放任范围扩张、密钥进入上下文或无关文件被改写（D15-deepen-002）；**纠正：** 对 D15-deepen-002 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D15-deepen-002）：** 交付「深化：DAC 波形与滤波输出场景下的数据手册阅读与章节引用——跨…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D15-deepen-002）；**纠正：** 为 D15-deepen-002 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 签字清单（D15-deepen-002）

- [ ] 已写明「深化：DAC 波形与滤波输出场景下的数据手册阅读与章节引用——跨工具对比」的范围、禁止项与完成定义（D15-deepen-002）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D15-deepen-002）（补充：见「深化：DAC 波形与滤波输出场景下的数据手册阅读与章节引用——跨工具对比」）
- [ ] 已确认关键参数 DAC 输出经运放缓冲与 RC 低通，负载电阻与隔直电容；PWM… 与 STM32G4 DAC+DMA / RP2040 PWM /… 实际版本一致（D15-deepen-002）（补充：见「深化：DAC 波形与滤波输出场景下的数据手册阅读与章节引用——跨工具对比」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D15-deepen-002）（补充：见「深化：DAC 波形与滤波输出场景下的数据手册阅读与章节引用——跨工具对比」）
- [ ] 已为查表位宽与对齐错误、DMA 循环未配、输出无缓冲带载跌落、RC… 准备失败注入或反例检查（D15-deepen-002）（补充：见「深化：DAC 波形与滤波输出场景下的数据手册阅读与章节引用——跨工具对比」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D15-deepen-002）（补充：见「深化：DAC 波形与滤波输出场景下的数据手册阅读与章节引用——跨工具对比」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D15-deepen-002）（补充：见「深化：DAC 波形与滤波输出场景下的数据手册阅读与章节引用——跨工具对比」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D15-deepen-002）（补充：见「深化：DAC 波形与滤波输出场景下的数据手册阅读与章节引用——跨工具对比」）

## 深化与延伸（D15-deepen-002）

- 基础页：[r04-002-datasheet-reading.md](r04-002-datasheet-reading.md)
- 同模块关联：[r04-deepen-008-battery-bms-security.md](r04-deepen-008-battery-bms-security.md)
- 跨模块阅读 D18：[r04-001-task-brief-tpl.md](../d18-checklists-templates/r04-001-task-brief-tpl.md)（补充：见「深化：DAC 波形与滤波输出场景下的数据手册阅读与章节引用——跨工具对比」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：DAC 波形与滤波输出场景下的数据手册阅读与章节引用——跨工具对比」）

## 来源与核验日期（D15-deepen-002）

以下来源用于「深化：DAC 波形与滤波输出场景下的数据手册阅读与章节引用—…」口径核对（记录 D15-deepen-002），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-deepen-002）（补充：见「深化：DAC 波形与滤波输出场景下的数据手册阅读与章节引用——跨工具对比」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-deepen-002）（补充：见「深化：DAC 波形与滤波输出场景下的数据手册阅读与章节引用——跨工具对比」）
- ESP-IDF ESP32-S3 MCPWM 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-deepen-002）（补充：见「深化：DAC 波形与滤波输出场景下的数据手册阅读与章节引用——跨工具对比」）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-deepen-002）

---

**上一篇**：[固件编写任务书与边界：电机编码器实战——失败案例与反例复盘](./r04-deepen-001-firmware-brief-failure.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[寄存器与时钟树配置核对——面向PWM 死区的操作与验收——团队落地与评审清单](./r04-deepen-003-register-clock-tree-team.md)
