---
title: "深化：台架测试与仪器协作清单：DAC 波形 R04 实战——边界条件与故障注入"
description: "边界条件与故障注入：围绕「台架测试与仪器协作清单：DAC 波形 R04 实战」补充 DAC 波形与滤波输出 场景的失败证据、对比维度、团队清单与可复现记录（第2层 R04，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d18", "round/r04", "清单与模板库", "深化", "dac-waveform"]
category: AI 辅助开发
round: R04
updated: 2026-12-16
verified_at: 2026-12-16
deepened_in: 第2层R04
base_page: "d18-checklists-templates/r04-011-bench-checklist.md"
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 MCPWM 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 提示工程指南 · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Anthropic 上下文工程 · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 深化：台架测试与仪器协作清单：DAC 波形 R04 实战——边界条件与故障注入

这是一页可以照着执行的「深化：台架测试与仪器协作清单：DAC 波形 R04 实战——边界条件与故障注入」记录：先看事实锚点与边界，再运行示例，最后用检查清单逐项签字。 本页记录 D18-deepen-011：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「示波器/频谱测频率、幅值、失真与直流偏置，检查 DMA 下溢/欠载计数与边界码 0/满量程…」，核验日期 2026-12-16。

## 事实速查表：深化：台架测试与仪器协作清单：DAC…（D18-deepen-011）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 DAC+DMA / RP2040 PWM / ESP32-S3 MCPWM/I2S（DAC 波形与滤波输出） · 记录 D18-deepen-011 |
| 主题焦点 | 边界条件与故障注入：围绕「台架测试与仪器协作清单：DAC 波形 R04 实战」补充 DAC 波形与滤波输出 场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D18-deepen-011 |
| 关键参数/锚点 | DAC 输出经运放缓冲与 RC 低通，负载电阻与隔直电容；PWM 模拟输出需更高阶滤波；查表 64 点正弦，采样率 10 kHz 输出 1 kHz，建立时间与负载满足缓冲器规格…；记录 D18-deepen-011 · 记录 D18-deepen-011 |
| 寄存器/事实/环境 | STM32G4 DAC_CR/DHR12R1 与 TIM6 触发、DMA 循环模式；RP2040 PWM 占空比与 PWM_CSR；手册依据：STM32G4 RM0440 DAC/DMA/TIM 章节；RP2040 数据手册 PWM 章节；ESP-IDF ESP32-S3 MCPWM 文档 · 记录 D18-deepen-011 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D18-deepen-011 |
| 验收指标 | 示波器/频谱测频率、幅值、失真与直流偏置，检查 DMA 下溢/欠载计数与边界码 0/满量程；证据可追溯到需求编号与官方手册章节（D18-deepen-011） · 记录 D18-deepen-011 |
| 适用版本/核验日期 | STM32G4 RM0440 DAC/DMA/TIM 章节；RP2040 数据手册 PWM 章节；ESP-IDF ESP32-S3 MCPWM 文档；核验日期 2026-12-16（D18-deepen-011）；核验日期：2026-12-16 · 记录 D18-deepen-011 |

## 本页事实清单（D18-deepen-011）

- **事实 1：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、RP2040 数据手册与 ESP-IDF v5.x（D18-deepen-011）（补充：见「深化：台架测试与仪器协作清单：DAC 波形 R04 实战——边界条件与故障注入」）
- **事实 2：** STM32G4 DAC 支持 12 位右对齐/左对齐数据，DHR12R1 写入后由触发更新输出（D18-deepen-011）（补充：见「深化：台架测试与仪器协作清单：DAC 波形 R04 实战——边界条件与故障注入」）
- **事实 3：** STM32G4 DAC 可由定时器 TRGO 触发并由 DMA 循环搬运波形表，降低 CPU 抖动（D18-deepen-011）（补充：见「深化：台架测试与仪器协作清单：DAC 波形 R04 实战——边界条件与故障注入」）
- **事实 4：** RP2040 无内置 DAC，可用 PWM+RC 低通或外部 DAC 实现模拟输出，需核算滤波阶数（D18-deepen-011）（补充：见「深化：台架测试与仪器协作清单：DAC 波形 R04 实战——边界条件与故障注入」）
- **事实 5：** ESP32-S3 无内置 DAC，可借助 MCPWM/PWM 或 I2S+外部器件实现波形输出（以官方文档为准）（D18-deepen-011）（补充：见「深化：台架测试与仪器协作清单：DAC 波形 R04 实战——边界条件与故障注入」）
- **事实 6：** 64 点正弦表在 10 kHz 采样率下输出基波 10000/64=156.25 Hz，若需 1 kHz 需每周期 10 点或 640 点表（D18-deepen-011）（补充：见「深化：台架测试与仪器协作清单：DAC 波形 R04 实战——边界条件与故障注入」）
- **事实 7：** DMA 循环模式传输半传输/传输完成中断计数用于监控欠载与断流（D18-deepen-011）（补充：见「深化：台架测试与仪器协作清单：DAC 波形 R04 实战——边界条件与故障注入」）
- **事实 8：** 输出缓冲运放需按负载电阻与建立时间选型，避免直接带载造成幅值跌落（D18-deepen-011）（补充：见「深化：台架测试与仪器协作清单：DAC 波形 R04 实战——边界条件与故障注入」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 1077/4095、Vref 3300 mV 换算约 867 mV；PWM 周期 2269 tick、占空比 558‰ 对应比较值 1266（D18-deepen-011）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D18-deepen-011）（补充：见「深化：台架测试与仪器协作清单：DAC 波形 R04 实战——边界条件与故障注入」）

## 场景拆解与适用边界：深化：台架测试与仪器协作清单：DAC…（D18-deepen-011）

本页处理「深化：台架测试与仪器协作清单：DAC 波形 R04 实战——边界条件与故障注入」中的具体环节——「边界条件与故障注入：围绕「台架测试与仪器协作清单：DAC 波形 R04 实战」补充 DAC…」，所有建议都落到命令、表格、代码块或检查项上。

记录 D18-deepen-011 的成本与权限边界：评审工时、回归测试时间与代理上下文 token 预算（D18-deepen-011）；只开放完成任务必需的目录与网络端点，敏感日志先脱敏，超出预算先缩小范围而不是无限重试。

场景补充（bench-checklist-boundary）：对象为 STM32G4 DAC+DMA / RP2040 PWM / ESP32-S3…，当前核验版本与日期是 STM32G4 RM0440 DAC/DMA/TIM 章节；RP2040 数据手册 PWM 章节；ESP-IDF ESP32-S3 MCPWM 文档…。执行时只开放必要目录与工具，敏感数据先脱敏，预算按 评审工时、回归测试时间与代理上下文 token 预算（D18-deepen-011） 记录（D18-deepen-011）（补充：见「深化：台架测试与仪器协作清单：DAC 波形 R04 实战——边界条件与故障注入」）。

## 实践要点速览（D18-deepen-011）

1. **范围与完成定义。** 处理「深化：台架测试与仪器协作清单：DAC 波形 R04 实战——边界条件与故障注入」时先把完成定义落成可执行条件：示波器/频谱测频率、幅值、失真与直流偏置，检查 DMA 下溢/欠载计数与边界码 0/满量程…；改动范围限定在 DAC 波形与滤波输出 的规格、实现、测试与验收证据（D18-deepen-011），不顺手重构无关模块。 记录 D18-deepen-011 的对象为 STM32G4 DAC+DMA / RP2040 PWM / ESP32-S3…，范围为 DAC 波形与滤波输出 的规格、实现、测试与验收证据（D18-deepen-011）。
2. **输入证据与上下文。** 为「深化：台架测试与仪器协作清单：DAC 波形 R04 实战——边界条件与故障注入」准备证据索引时，先列 STM32G4 参考手册 RM0440 的版本/章节/日期与本地仓库路径，再把 DAC 输出经运放缓冲与 RC 低通，负载电阻与隔直电容；PWM 模拟输出需更高阶滤波；查表 64 点正弦，采样率 10… 作为必带事实，避免整本手册倾倒进上下文。 本页输入标识 bench-checklist-boundary，来源锚点 STM32G4 参考手册 RM0440，禁止噪声 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 「深化：台架测试与仪器协作清单：DAC 波形 R04 实战——边界条件与故障注入」涉及的核心事实包括 DAC 输出经运放缓冲与 RC 低通，负载电阻与隔直电容；PWM 模拟输出需更高阶滤波；查表 64 点正弦，采样率 10… 与 STM32G4 DAC_CR/DHR12R1 与 TIM6 触发、DMA 循环模式；RP2040 PWM 占空比与 PWM_CSR；手册依据：STM32G4…；引用官方手册时保留版本、章节、URL 与核验日期 2026-12-16，无法核验的标为待上板/待手册核对。 核验口径 D18-deepen-011：参数 DAC 输出经运放缓冲与 RC 低通，负载电阻与隔直电容；PWM 模拟输出需更高阶滤波；查表 64 点正弦，采样率 10…；手册依据 STM32G4 RM0440 DAC/DMA/TIM 章节；RP2040 数据手册 PWM 章节；ESP-IDF ESP32-S3 MCPWM 文档…。
4. **执行步骤与复现。** 落地「深化：台架测试与仪器协作清单：DAC 波形 R04 实战——边界条件与故障注入」的步骤是预检 → 最小改动 → `idf.py set-target esp32s3 && idf.py build` 验证 → 归档证据；`git diff --stat && git diff --check && idf.py…` 用来确认工作区干净与基线可复现，单步只改一个变量。 步骤记录 D18-deepen-011：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 以 `idf.py set-target esp32s3 && idf.py build` 为主验证命令，记录 验收标准逐条可执行，证据映射覆盖 100%，关键寄存器/时序按 STM32G4 DAC+DMA / RP2040 PWM /…，并把未覆盖边界、人工复核项与原始日志一并归档（补充：见「深化：台架测试与仪器协作清单：DAC 波形 R04 实战——边界条件与故障注入」）。 通过标准（D18-deepen-011）：示波器/频谱测频率、幅值、失真与直流偏置，检查 DMA 下溢/欠载计数与边界码 0/满量程…；证据形态 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（DAC 波形与滤波输出…（补充：见「深化：台架测试与仪器协作清单：DAC 波形 R04 实战——边界条件与故障注入」）。
6. **失败模式与纠偏。** 反例排查从 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件 开始：若只保留成功日志、删测试或关闭警告换取“变绿”，立即恢复现场并回到 STM32G4 参考手册 RM0440 核对版本（补充：见「深化：台架测试与仪器协作清单：DAC 波形 R04 实战——边界条件与故障注入」）。 反例记录（D18-deepen-011）：查表位宽与对齐错误、DMA 循环未配、输出无缓冲带载跌落、RC 截止频率算错；次级风险 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「深化：台架测试与仪器协作清单：DAC 波形 R04 实战——边界条件与故障注入」）。
7. **权限数据与成本边界。** 把权限、脱敏与预算检查写入任务书与 hooks 门禁；不可逆操作（eFuse、量产烧录、写保护、签名密钥使用）必须人工确认并留痕（补充：见「深化：台架测试与仪器协作清单：DAC 波形 R04 实战——边界条件与故障注入」）。 边界记录（D18-deepen-011）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径 评审工时、回归测试时间与代理上下文 token 预算（D18-deepen-011）（补充：见「深化：台架测试与仪器协作清单：DAC 波形 R04 实战——边界条件与故障注入」）。
8. **归档复查与迁移。** 本页结论只适用于已核验的 STM32G4 RM0440 DAC/DMA/TIM 章节；RP2040 数据手册 PWM 章节；ESP-IDF ESP32-S3 MCPWM 文档…；升级后先做小样本回归，再更新页面事实、来源日期与相关模板（D18-deepen-011）（补充：见「深化：台架测试与仪器协作清单：DAC 波形 R04 实战——边界条件与故障注入」）。 复查安排（D18-deepen-011）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 DAC/DMA/TIM 章节；RP2040 数据手册 PWM 章节；ESP-IDF ESP32-S3 MCPWM 文档…（补充：见「深化：台架测试与仪器协作清单：DAC 波形 R04 实战——边界条件与故障注入」）。

### 模板与检查清单（D18-deepen-011）

```markdown
# R04 清单模板（D18-deepen-011）
- [ ] 范围与禁止项已写清：边界条件与故障注入：围绕「台架测试与仪器协作清单：DAC 波形 R04 实战」补充 DAC 波形与滤波输出…
- [ ] 对象版本已记录：STM32G4 DAC+DMA / RP2040 PWM / ESP32-S3 MCPWM/I2S…
- [ ] 引脚/寄存器/时序已对照来源：DAC 输出经运放缓冲与 RC 低通，负载电阻与隔直电容；PWM 模拟输出需更高阶滤波；查表 64 点正弦，采样率 10 kHz 输出…
- [ ] 主验证命令可运行：`idf.py set-target esp32s3 && idf.py build`
- [ ] 失败注入覆盖：查表位宽与对齐错误、DMA 循环未配、输出无缓冲带载跌落、RC 截止频率算错
- [ ] 证据归档：命令输出 + diff + 日志/波形 + 来源日期
- [ ] 权限最小化与数据脱敏已确认
- [ ] 验收结论：通过 / 需复核 / 驳回（附负责人与日期）
```

| 模板字段 | 必填/可选 | 填写口径 | 证据位置（D18-deepen-011） |
| --- | --- | --- | --- |
| 目标与边界 | 必填 | 单一目标+禁止项 | 任务卡（D18-deepen-011） |
| 环境与版本 | 必填 | OS/工具/芯片/手册版本 | 页内事实表 |
| 验收命令 | 必填 | 可复跑且附退出码 | 命令日志 |
| 风险与回滚 | 必填 | 失败注入+回滚提交 | 记录 D18-deepen-011 |

## 证据与判定表：深化：台架测试与仪器协作清单：DAC…（D18-deepen-011）

| 检查维度 | 「深化：台架测试与仪器协作清单：DAC 波形 R04…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D18-deepen-011） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D18-deepen-011） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D18-deepen-011） |
| 风险样例 | 是否覆盖 查表位宽与对齐错误、DMA 循环未配、输出无缓冲带载跌落、RC… | 反例、日志或测试用例 | 记录 D18-deepen-011 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D18-deepen-011 |

## 反例与修正（D18-deepen-011）

1. **误区（D18-deepen-011）：** 在「深化：台架测试与仪器协作清单：DAC 波形 R04…」中把「边界条件与故障注入：围绕「台架测试与仪器协作清单：DAC 波形 R04…」当口号，没有写成可执行验收标准（D18-deepen-011）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 示波器/频谱测频率、幅值、失真与直流偏置，检查 DMA 下溢/欠载计数与边界码 0…，留档输出与未覆盖边界。
2. **误区（D18-deepen-011）：** 处理「深化：台架测试与仪器协作清单：DAC 波形 R04…」时忽略 查表位宽与对齐错误、DMA 循环未配、输出无缓冲带载跌落、RC… 的触发条件，只按顺利路径测试（D18-deepen-011）；**纠正：** 为 D18-deepen-011 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D18-deepen-011）：** 撰写「深化：台架测试与仪器协作清单：DAC 波形 R04…」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D18-deepen-011）；**纠正：** 回到 D18-deepen-011 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D18-deepen-011）：** 推进「深化：台架测试与仪器协作清单：DAC 波形 R04…」时放任范围扩张、密钥进入上下文或无关文件被改写（D18-deepen-011）；**纠正：** 对 D18-deepen-011 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D18-deepen-011）：** 交付「深化：台架测试与仪器协作清单：DAC 波形 R04…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D18-deepen-011）；**纠正：** 为 D18-deepen-011 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 签字清单（D18-deepen-011）

- [ ] 已写明「深化：台架测试与仪器协作清单：DAC 波形 R04…」的范围、禁止项与完成定义（D18-deepen-011）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D18-deepen-011）（补充：见「深化：台架测试与仪器协作清单：DAC 波形 R04 实战——边界条件与故障注入」）
- [ ] 已确认关键参数 DAC 输出经运放缓冲与 RC 低通，负载电阻与隔直电容；PWM… 与 STM32G4 DAC+DMA / RP2040 PWM /… 实际版本一致（D18-deepen-011）（补充：见「深化：台架测试与仪器协作清单：DAC 波形 R04 实战——边界条件与故障注入」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D18-deepen-011）（补充：见「深化：台架测试与仪器协作清单：DAC 波形 R04 实战——边界条件与故障注入」）
- [ ] 已为 查表位宽与对齐错误、DMA 循环未配、输出无缓冲带载跌落、RC… 准备失败注入或反例检查（D18-deepen-011）（补充：见「深化：台架测试与仪器协作清单：DAC 波形 R04 实战——边界条件与故障注入」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D18-deepen-011）（补充：见「深化：台架测试与仪器协作清单：DAC 波形 R04 实战——边界条件与故障注入」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D18-deepen-011）（补充：见「深化：台架测试与仪器协作清单：DAC 波形 R04 实战——边界条件与故障注入」）
- [ ] 已将本页与相关 R04 页面互链并在团队模板/记录中归档（D18-deepen-011）（补充：见「深化：台架测试与仪器协作清单：DAC 波形 R04 实战——边界条件与故障注入」）

## 相关页面（D18-deepen-011）

- R04 基础页：[r04-011-bench-checklist.md](r04-011-bench-checklist.md)
- 同模块关联：[r04-deepen-008-analog-power-motor-accept-security.md](r04-deepen-008-analog-power-motor-accept-security.md)
- 跨模块阅读 D01：[r04-001-tool-01-capability.md](../d01-overview-tools/r04-001-tool-01-capability.md)（补充：见「深化：台架测试与仪器协作清单：DAC 波形 R04 实战——边界条件与故障注入」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：台架测试与仪器协作清单：DAC 波形 R04 实战——边界条件与故障注入」）

## 来源与核验日期（D18-deepen-011）

以下来源用于「深化：台架测试与仪器协作清单：DAC 波形 R04…」口径核对（记录 D18-deepen-011），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-deepen-011）（补充：见「深化：台架测试与仪器协作清单：DAC 波形 R04 实战——边界条件与故障注入」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-deepen-011）（补充：见「深化：台架测试与仪器协作清单：DAC 波形 R04 实战——边界条件与故障注入」）
- ESP-IDF ESP32-S3 MCPWM 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-deepen-011）（补充：见「深化：台架测试与仪器协作清单：DAC 波形 R04 实战——边界条件与故障注入」）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-deepen-011）（补充：见「深化：台架测试与仪器协作清单：DAC 波形 R04 实战——边界条件与故障注入」）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-deepen-011）（补充：见「深化：台架测试与仪器协作清单：DAC 波形 R04 实战——边界条件与故障注入」）
