---
title: "DAC 波形与滤波输出场景下的PWM 死区逻辑分析仪抓包解码"
description: "把双通道边沿、死区与故障封波采样整理成时间线证据供代理定位；结合 DAC 波形与滤波输出（STM32G4 DAC+DMA / RP2040 PWM / ESP32-S3 MCPWM/I2S）给出可执行步骤、模板、反例与验收证据（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d05", "AI 辅助调试", "dac-waveform"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 MCPWM 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "GDB 文档 · https://sourceware.org/gdb/documentation/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Git bisect 文档 · https://git-scm.com/docs/git-bisect · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# DAC 波形与滤波输出场景下的PWM 死区逻辑分析仪抓包解码

围绕「DAC 波形与滤波输出场景下的PWM 死区逻辑分析仪抓包解码」，下面给出可直接复制的示例、参数表、反例与验收口径，核心焦点是「把双通道边沿、死区与故障封波采样整理成时间线证据供代理定位；结合 DAC 波形与滤波输出（STM32G4…」。本页记录 D05-new-002：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「示波器/频谱测频率、幅值、失真与直流偏置，检查 DMA 下溢/欠载计数与边界码 0/满量程…」，核验日期 2026-12-16。

## 本页信息卡：DAC 波形与滤波输出场景下的PWM…（D05-new-002）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 DAC+DMA / RP2040 PWM / ESP32-S3 MCPWM/I2S（DAC 波形与滤波输出） · 记录 D05-new-002 |
| 主题焦点 | 把双通道边沿、死区与故障封波采样整理成时间线证据供代理定位；结合 DAC 波形与滤波输出（STM32G4 DAC+DMA / RP2040 PWM / ESP32-S3 MCPWM/I2S）给出可执行步骤、模板… · 记录 D05-new-002 |
| 关键参数/锚点 | DAC 输出经运放缓冲与 RC 低通，负载电阻与隔直电容；PWM 模拟输出需更高阶滤波；查表 64 点正弦，采样率 10 kHz 输出 1 kHz，建立时间与负载满足缓冲器规格…；记录 D05-new-002 · 记录 D05-new-002 |
| 寄存器/事实/环境 | STM32G4 DAC_CR/DHR12R1 与 TIM6 触发、DMA 循环模式；RP2040 PWM 占空比与 PWM_CSR；手册依据：STM32G4 RM0440 DAC/DMA/TIM 章节；RP2040 数据手册 PWM 章节；ESP-IDF ESP32-S3 MCPWM 文档 · 记录 D05-new-002 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D05-new-002 |
| 验收指标 | 示波器/频谱测频率、幅值、失真与直流偏置，检查 DMA 下溢/欠载计数与边界码 0/满量程；证据可追溯到需求编号与官方手册章节（D05-new-002） · 记录 D05-new-002 |
| 适用版本/核验日期 | STM32G4 RM0440 DAC/DMA/TIM 章节；RP2040 数据手册 PWM 章节；ESP-IDF ESP32-S3 MCPWM 文档；核验日期 2026-12-16（D05-new-002）；核验日期：2026-12-16 · 记录 D05-new-002 |

## 可核验事实清单（10 项）（D05-new-002）

- **事实 1：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、RP2040 数据手册与 ESP-IDF v5.x（D05-new-002）（补充：见「DAC 波形与滤波输出场景下的PWM 死区逻辑分析仪抓包解码」）
- **事实 2：** STM32G4 DAC 支持 12 位右对齐/左对齐数据，DHR12R1 写入后由触发更新输出（D05-new-002）（补充：见「DAC 波形与滤波输出场景下的PWM 死区逻辑分析仪抓包解码」）
- **事实 3：** STM32G4 DAC 可由定时器 TRGO 触发并由 DMA 循环搬运波形表，降低 CPU 抖动（D05-new-002）（补充：见「DAC 波形与滤波输出场景下的PWM 死区逻辑分析仪抓包解码」）
- **事实 4：** RP2040 无内置 DAC，可用 PWM+RC 低通或外部 DAC 实现模拟输出，需核算滤波阶数（D05-new-002）（补充：见「DAC 波形与滤波输出场景下的PWM 死区逻辑分析仪抓包解码」）
- **事实 5：** ESP32-S3 无内置 DAC，可借助 MCPWM/PWM 或 I2S+外部器件实现波形输出（以官方文档为准）（D05-new-002）（补充：见「DAC 波形与滤波输出场景下的PWM 死区逻辑分析仪抓包解码」）
- **事实 6：** 64 点正弦表在 10 kHz 采样率下输出基波 10000/64=156.25 Hz，若需 1 kHz 需每周期 10 点或 640 点表（D05-new-002）（补充：见「DAC 波形与滤波输出场景下的PWM 死区逻辑分析仪抓包解码」）
- **事实 7：** DMA 循环模式传输半传输/传输完成中断计数用于监控欠载与断流（D05-new-002）（补充：见「DAC 波形与滤波输出场景下的PWM 死区逻辑分析仪抓包解码」）
- **事实 8：** 输出缓冲运放需按负载电阻与建立时间选型，避免直接带载造成幅值跌落（D05-new-002）（补充：见「DAC 波形与滤波输出场景下的PWM 死区逻辑分析仪抓包解码」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 1143/4095、Vref 3300 mV 换算约 921 mV；PWM 周期 2239 tick、占空比 533‰ 对应比较值 1193（D05-new-002）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D05-new-002）（补充：见「DAC 波形与滤波输出场景下的PWM 死区逻辑分析仪抓包解码」）

## 场景拆解与适用边界：DAC 波形与滤波输出场景下的PWM…（D05-new-002）

本页处理「DAC 波形与滤波输出场景下的PWM 死区逻辑分析仪抓包解码」中的具体环节——「把双通道边沿、死区与故障封波采样整理成时间线证据供代理定位；结合 DAC 波形与滤波输出…」，所有建议都落到命令、表格、代码块或检查项上。

若要把本页 pwm-logic-capture 迁移到新芯片、新 SDK 或新工具版本，先重跑 idf.py set-target esp32s3 && idf.py build 与关键边界样例，确认查表位宽与对齐错误、DMA 循环未配、输出无缓冲带载跌落、RC 截止频率算错与规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件的检查仍然有效，再更新来源日期与适用版本（D05-new-002）。

记录 D05-new-002 的复核提示：把 STM32G4 参考手册 RM0440 的章节号、本地命令输出与失败样本放进同一证据目录；涉及把双通道边沿、死区与故障封波采样整理成时间线证据供代理定位；结合 DAC 波形与滤波输出… 的判断写清输入、预期、实测和差异，便于另一位工程师复现 pwm-logic-capture。

## 关键结论与口径（D05-new-002）

1. **范围与完成定义。** 处理「DAC 波形与滤波输出场景下的PWM 死区逻辑分析仪抓包解码」时先把完成定义落成可执行条件：示波器/频谱测频率、幅值、失真与直流偏置，检查 DMA 下溢/欠载计数与边界码 0/满量程…；改动范围限定在 DAC 波形与滤波输出的规格、实现、测试与验收证据（D05-new-002），不顺手重构无关模块。记录 D05-new-002 的对象为 STM32G4 DAC+DMA / RP2040 PWM / ESP32-S3…，范围为 DAC 波形与滤波输出的规格、实现、测试与验收证据（D05-new-002）。
2. **输入证据与上下文。** 为「DAC 波形与滤波输出场景下的PWM 死区逻辑分析仪抓包解码」准备证据索引时，先列 STM32G4 参考手册 RM0440 的版本/章节/日期与本地仓库路径，再把 DAC 输出经运放缓冲与 RC 低通，负载电阻与隔直电容；PWM 模拟输出需更高阶滤波；查表 64 点正弦，采样率 10… 作为必带事实，避免整本手册倾倒进上下文。本页输入标识 pwm-logic-capture，来源锚点 STM32G4 参考手册 RM0440，禁止噪声未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 参数与事实以 DAC 输出经运放缓冲与 RC 低通，负载电阻与隔直电容；PWM 模拟输出需更高阶滤波；查表 64 点正弦，采样率 10… 为准，写明单位、位宽与量纲（ms/µs、kHz/MHz、‰/%、十六进制位域）；涉及寄存器时按 STM32G4 DAC_CR/DHR12R1 与 TIM6 触发、DMA 循环模式；RP2040 PWM 占空比与 PWM_CSR；手册依据：STM32G4… 核对复位值与写后读回（补充：见「DAC 波形与滤波输出场景下的PWM 死区逻辑分析仪抓包解码」）。核验口径 D05-new-002：参数 DAC 输出经运放缓冲与 RC 低通，负载电阻与隔直电容；PWM 模拟输出需更高阶滤波；查表 64 点正弦，采样率 10…；手册依据 STM32G4 RM0440 DAC/DMA/TIM 章节；RP2040 数据手册 PWM 章节；ESP-IDF ESP32-S3 MCPWM 文档…。
4. **执行步骤与复现。** 落地「DAC 波形与滤波输出场景下的PWM 死区逻辑分析仪抓包解码」的步骤是预检 → 最小改动 → `idf.py set-target esp32s3 && idf.py build` 验证 → 归档证据；`git diff --stat && git diff --check && idf.py…` 用来确认工作区干净与基线可复现，单步只改一个变量。步骤记录 D05-new-002：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 「DAC 波形与滤波输出场景下的PWM 死区逻辑分析仪抓包解码」的通过标准不是“能跑”，而是示波器/频谱测频率、幅值、失真与直流偏置，检查 DMA 下溢/欠载计数与边界码 0/满量程… 可重复复现；涉及硬件时明确区分主机模型验证与上板验证，不得混写。通过标准（D05-new-002）：示波器/频谱测频率、幅值、失真与直流偏置，检查 DMA 下溢/欠载计数与边界码 0/满量程…；证据形态规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（DAC 波形与滤波输出…（补充：见「DAC 波形与滤波输出场景下的PWM 死区逻辑分析仪抓包解码」）。
6. **失败模式与纠偏。** 最常见失误是把查表位宽与对齐错误、DMA 循环未配、输出无缓冲带载跌落、RC 截止频率算错当成小问题跳过，结果在 STM32G4 DAC+DMA / RP2040 PWM / ESP32-S3… 上表现为间歇性故障、重复返工或无法复现的回归；把它写成反例与失败注入（补充：见「DAC 波形与滤波输出场景下的PWM 死区逻辑分析仪抓包解码」）。反例记录（D05-new-002）：查表位宽与对齐错误、DMA 循环未配、输出无缓冲带载跌落、RC 截止频率算错；次级风险规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「DAC 波形与滤波输出场景下的PWM 死区逻辑分析仪抓包解码」）。
7. **权限数据与成本边界。** 执行前确认工具权限档位、沙箱范围与可写目录；不确定的命令先只读或干跑，再决定是否放行，并保存审批记录（补充：见「DAC 波形与滤波输出场景下的PWM 死区逻辑分析仪抓包解码」）。边界记录（D05-new-002）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径评审工时、回归测试时间与代理上下文 token 预算（D05-new-002）（补充：见「DAC 波形与滤波输出场景下的PWM 死区逻辑分析仪抓包解码」）。
8. **归档复查与迁移。** 交付后写清「DAC 波形与滤波输出场景下的PWM 死区逻辑分析仪抓包解码」的适用边界、把双通道边沿、死区与故障封波采样整理成时间线证据供代理定位；结合 DAC 波形与滤波输出… 的遗留项与下次复查日期，把有效做法回写团队模板与检查清单。复查安排（D05-new-002）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 DAC/DMA/TIM 章节；RP2040 数据手册 PWM 章节；ESP-IDF ESP32-S3 MCPWM 文档…（补充：见「DAC 波形与滤波输出场景下的PWM 死区逻辑分析仪抓包解码」）。

### 调试最小闭环与假设记录（D05-new-002）

```bash
#  调试最小闭环（D05-new-002）
# 1) 固定环境、版本与基线
uname -a; git rev-parse --short HEAD; git diff --stat && git diff --check && idf.py set-target esp32s3 && idf.py build
# 2) 运行失败用例并保存原始日志（不要只贴最后一行）
idf.py set-target esp32s3 && idf.py build > /tmp/r04_D05-new-002.before.log 2>&1; echo before_rc=$?
# 3) 只提取首个错误、时间戳窗口与相关寄存器/波形解码
grep -n -m 20 -E 'ERROR|FAIL|panic|timeout|NACK|OVER|FAULT|OVF' /tmp/r04_D05-new-002.before.log || true
# 4) 单变量修复后复验并对比 diff 与耗时
idf.py set-target esp32s3 && idf.py build > /tmp/r04_D05-new-002.after.log 2>&1; echo after_rc=$?
git diff --stat && git diff --check
```

| 假设编号 | 预测 | 验证命令 | 实测结论 |
| --- | --- | --- | --- |
| H1-02 | 最可能是查表位宽与对齐错误、DMA 循环未配、输出无缓冲带载跌落、RC… | `idf.py set-target esp32s3 &&…` | 失败可复现（D05-new-002） |
| H2-02 | 边界输入触发错误路径 | 注入边界与超时 | 记录 D05-new-002 |
| H3-02 | DAC 波形与滤波输出供电或时序偏差 | 对照手册与示波器/日志 | 待复核时保留证据 |

## 检查维度对照：DAC 波形与滤波输出场景下的PWM…（D05-new-002）

| 检查维度 | 「DAC 波形与滤波输出场景下的PWM…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D05-new-002） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D05-new-002） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D05-new-002） |
| 风险样例 | 是否覆盖查表位宽与对齐错误、DMA 循环未配、输出无缓冲带载跌落、RC… | 反例、日志或测试用例 | 记录 D05-new-002 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D05-new-002 |

## 反例与修正（D05-new-002）

1. **误区（D05-new-002）：** 在「DAC 波形与滤波输出场景下的PWM 死区逻辑分析仪抓包解码」中把「把双通道边沿、死区与故障封波采样整理成时间线证据供代理定位；结合 DAC…」当口号，没有写成可执行验收标准（D05-new-002）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过示波器/频谱测频率、幅值、失真与直流偏置，检查 DMA 下溢/欠载计数与边界码 0…，留档输出与未覆盖边界。
2. **误区（D05-new-002）：** 处理「DAC 波形与滤波输出场景下的PWM 死区逻辑分析仪抓包解码」时忽略查表位宽与对齐错误、DMA 循环未配、输出无缓冲带载跌落、RC… 的触发条件，只按顺利路径测试（D05-new-002）；**纠正：** 为 D05-new-002 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D05-new-002）：** 撰写「DAC 波形与滤波输出场景下的PWM 死区逻辑分析仪抓包解码」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D05-new-002）；**纠正：** 回到 D05-new-002 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D05-new-002）：** 推进「DAC 波形与滤波输出场景下的PWM 死区逻辑分析仪抓包解码」时放任范围扩张、密钥进入上下文或无关文件被改写（D05-new-002）；**纠正：** 对 D05-new-002 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D05-new-002）：** 交付「DAC 波形与滤波输出场景下的PWM 死区逻辑分析仪抓包解码」时只记录成功结果，不保存失败尝试、耗时与成本口径（D05-new-002）；**纠正：** 为 D05-new-002 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 签字清单（D05-new-002）

- [ ] 已写明「DAC 波形与滤波输出场景下的PWM 死区逻辑分析仪抓包解码」的范围、禁止项与完成定义（D05-new-002）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D05-new-002）（补充：见「DAC 波形与滤波输出场景下的PWM 死区逻辑分析仪抓包解码」）
- [ ] 已确认关键参数 DAC 输出经运放缓冲与 RC 低通，负载电阻与隔直电容；PWM… 与 STM32G4 DAC+DMA / RP2040 PWM /… 实际版本一致（D05-new-002）（补充：见「DAC 波形与滤波输出场景下的PWM 死区逻辑分析仪抓包解码」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D05-new-002）（补充：见「DAC 波形与滤波输出场景下的PWM 死区逻辑分析仪抓包解码」）
- [ ] 已为查表位宽与对齐错误、DMA 循环未配、输出无缓冲带载跌落、RC… 准备失败注入或反例检查（D05-new-002）（补充：见「DAC 波形与滤波输出场景下的PWM 死区逻辑分析仪抓包解码」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D05-new-002）（补充：见「DAC 波形与滤波输出场景下的PWM 死区逻辑分析仪抓包解码」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D05-new-002）（补充：见「DAC 波形与滤波输出场景下的PWM 死区逻辑分析仪抓包解码」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D05-new-002）（补充：见「DAC 波形与滤波输出场景下的PWM 死区逻辑分析仪抓包解码」）

## 深化与延伸（D05-new-002）

- 配套深化页：[r04-deepen-002-pwm-logic-capture-cross-tool.md](r04-deepen-002-pwm-logic-capture-cross-tool.md)
- 同模块关联：[r04-012-charge-fail-debug.md](r04-012-charge-fail-debug.md)（补充：见「DAC 波形与滤波输出场景下的PWM 死区逻辑分析仪抓包解码」）
- 跨模块阅读 D08：[r04-001-large-refactor-split.md](../d08-ai-refactoring/r04-001-large-refactor-split.md)（补充：见「DAC 波形与滤波输出场景下的PWM 死区逻辑分析仪抓包解码」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「DAC 波形与滤波输出场景下的PWM 死区逻辑分析仪抓包解码」）

## 来源与核验日期（D05-new-002）

以下来源用于「DAC 波形与滤波输出场景下的PWM 死区逻辑分析仪抓包解码」口径核对（记录 D05-new-002），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-002）（补充：见「DAC 波形与滤波输出场景下的PWM 死区逻辑分析仪抓包解码」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-002）（补充：见「DAC 波形与滤波输出场景下的PWM 死区逻辑分析仪抓包解码」）
- ESP-IDF ESP32-S3 MCPWM 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-002）（补充：见「DAC 波形与滤波输出场景下的PWM 死区逻辑分析仪抓包解码」）
- GDB 文档：[https://sourceware.org/gdb/documentation/](https://sourceware.org/gdb/documentation/)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-002）（补充：见「DAC 波形与滤波输出场景下的PWM 死区逻辑分析仪抓包解码」）
- Git bisect 文档：[https://git-scm.com/docs/git-bisect](https://git-scm.com/docs/git-bisect)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-002）（补充：见「DAC 波形与滤波输出场景下的PWM 死区逻辑分析仪抓包解码」）

---

**上一篇**：[ADC 跳动最小复现构造：电机编码器实战](./r04-001-adc-noise-repro.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[固件崩溃 core dump 与 GDB 回溯——面向PWM 死区的操作与验收](./r04-003-firmware-core-dump.md)
