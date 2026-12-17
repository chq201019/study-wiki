---
title: "深化：参数规模与任务匹配：PWM 死区 R04 实战——失败案例与反例复盘"
description: "失败案例与反例复盘：围绕「参数规模与任务匹配：PWM 死区 R04 实战」补充 PWM 死区与互补输出 场景的失败证据、对比维度、团队清单与可复现记录（第2层 R04，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d11", "round/r04", "本地与云端模型选型", "深化", "pwm-deadtime"]
category: AI 辅助开发
round: R04
updated: 2026-12-16
verified_at: 2026-12-16
deepened_in: 第2层R04
base_page: "d11-model-selection/r04-001-params-task-fit.md"
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 MCPWM 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Ollama 文档 · https://docs.ollama.com/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "vLLM 文档 · https://docs.vllm.ai/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 深化：参数规模与任务匹配：PWM 死区 R04 实战——失败案例与反例复盘

把「深化：参数规模与任务匹配：PWM 死区 R04 实战——失败案例与反例复盘」当作一个可复跑的小工程来读：先固定版本和来源，再执行示例并用清单验收。 本页记录 D11-deepen-001：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界…」，核验日期 2026-12-16。

## 工程锚点表：深化：参数规模与任务匹配：PWM…（D11-deepen-001）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040 PWM（PWM 死区与互补输出） · 记录 D11-deepen-001 |
| 主题焦点 | 失败案例与反例复盘：围绕「参数规模与任务匹配：PWM 死区 R04 实战」补充 PWM 死区与互补输出 场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D11-deepen-001 |
| 关键参数/锚点 | PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100…；PWM 20 kHz（周期 50 µs），互补死区 200–500 ns…；记录 D11-deepen-001 · 记录 D11-deepen-001 |
| 寄存器/事实/环境 | STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM 死区与故障配置；RP2040 PWM_CC/PWM_CSR；手册依据：STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册… · 记录 D11-deepen-001 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D11-deepen-001 |
| 验收指标 | 双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界；证据可追溯到需求编号与官方手册章节（D11-deepen-001） · 记录 D11-deepen-001 |
| 适用版本/核验日期 | STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册 PWM 章节；核验日期 2026-12-16（D11-deepen-001…；核验日期：2026-12-16 · 记录 D11-deepen-001 |

## 核验事实列表（D11-deepen-001）

- **事实 1：** 故障输入 FAULT/BKIN 拉低后应在硬件路径封波并锁存，不依赖软件轮询（D11-deepen-001）（补充：见「深化：参数规模与任务匹配：PWM 死区 R04 实战——失败案例与反例复盘」）
- **事实 2：** 示波器双通道测量上下管边沿间隔，探头地线接功率地、使用短接地弹簧（D11-deepen-001）（补充：见「深化：参数规模与任务匹配：PWM 死区 R04 实战——失败案例与反例复盘」）
- **事实 3：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、ESP-IDF v5.x 与 RP2040 数据手册（D11-deepen-001）（补充：见「深化：参数规模与任务匹配：PWM 死区 R04 实战——失败案例与反例复盘」）
- **事实 4：** 验收证据包含互补波形截图、故障封波时间与 0%/100% 占空比边界输出（D11-deepen-001）（补充：见「深化：参数规模与任务匹配：PWM 死区 R04 实战——失败案例与反例复盘」）
- **事实 5：** STM32G4 TIM1 为高级定时器，BDTR 寄存器配置死区与刹车输入 BKIN（D11-deepen-001）（补充：见「深化：参数规模与任务匹配：PWM 死区 R04 实战——失败案例与反例复盘」）
- **事实 6：** STM32G4 TIM1 死区发生器时钟来自定时器时钟，BDTR 中 DTG 位域编码死区时长（D11-deepen-001）（补充：见「深化：参数规模与任务匹配：PWM 死区 R04 实战——失败案例与反例复盘」）
- **事实 7：** ESP32-S3 MCPWM 文档提供 deadtime 与 fault/brake 配置，可用于半桥互补输出（D11-deepen-001）（补充：见「深化：参数规模与任务匹配：PWM 死区 R04 实战——失败案例与反例复盘」）
- **事实 8：** RP2040 PWM 有 16 个通道、8 个 PWM 切片，PWM_CC 寄存占空比比较值（D11-deepen-001）（补充：见「深化：参数规模与任务匹配：PWM 死区 R04 实战——失败案例与反例复盘」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 1236/4095、Vref 3300 mV 换算约 996 mV；PWM 周期 2236 tick、占空比 535‰ 对应比较值 1196（D11-deepen-001）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D11-deepen-001）（补充：见「深化：参数规模与任务匹配：PWM 死区 R04 实战——失败案例与反例复盘」）

## 场景拆解与适用边界：深化：参数规模与任务匹配：PWM…（D11-deepen-001）

「深化：参数规模与任务匹配：PWM 死区 R04 实战——失败案例与反例复盘」面向需要交付结果的读者：读完应能说清对象 STM32G4 TIM1 互补 / ESP32-S3 MCPWM /…、关键参数 PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100…；PWM 20 kHz（周期 50… 与如何证明结果正确。

团队复用时，把 params-task-fit-failure 对应的任务书、反例与检查清单放入模板库，并在设计评审或合并前核对 死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足、规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件 与成本口径 评审工时、回归测试时间与代理上下文 token 预算（D11-deepen-001），避免同类问题在 STM32G4 TIM1 互补 / ESP32-S3 MCPWM /… 上重复出现。

场景补充（params-task-fit-failure）：对象为 STM32G4 TIM1 互补 / ESP32-S3 MCPWM /…，当前核验版本与日期是 STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册…。执行时只开放必要目录与工具，敏感数据先脱敏，预算按 评审工时、回归测试时间与代理上下文 token 预算（D11-deepen-001） 记录（D11-deepen-001）（补充：见「深化：参数规模与任务匹配：PWM 死区 R04 实战——失败案例与反例复盘」）。

## 交付要点（8 条）（D11-deepen-001）

1. **范围与完成定义。** 「深化：参数规模与任务匹配：PWM 死区 R04 实战——失败案例与反例复盘」的第一项约束是写清目标与禁止项：只围绕 失败案例与反例复盘：围绕「参数规模与任务匹配：PWM 死区 R04 实战」补充 PWM… 交付可复查改动，任何范围外优化另开任务并留存基线。 记录 D11-deepen-001 的对象为 STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040…，范围为 PWM 死区与互补输出 的规格、实现、测试与验收证据（D11-deepen-001）。
2. **输入证据与上下文。** 输入上下文先给路径、章节与版本：主来源 STM32G4 参考手册 RM0440，并附 STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM 死区与故障配置；RP2040 PWM_CC… 的最小事实集；缺失字段先补来源，不让模型凭记忆猜测（补充：见「深化：参数规模与任务匹配：PWM 死区 R04 实战——失败案例与反例复盘」）。 本页输入标识 params-task-fit-failure，来源锚点 STM32G4 参考手册 RM0440，禁止噪声 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 「深化：参数规模与任务匹配：PWM 死区 R04 实战——失败案例与反例复盘」涉及的核心事实包括 PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100…；PWM 20 kHz（周期 50… 与 STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM 死区与故障配置；RP2040 PWM_CC…；引用官方手册时保留版本、章节、URL 与核验日期 2026-12-16，无法核验的标为待上板/待手册核对。 核验口径 D11-deepen-001：参数 PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100…；PWM 20 kHz（周期 50…；手册依据 STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册…。
4. **执行步骤与复现。** 用 `git diff --stat && git diff --check && idf.py…` 确认起始状态后，仅修改允许目录内文件；每次修改立即运行 `idf.py set-target esp32s3 && idf.py build` 并记录耗时与失败原因，连续两轮不收敛就回到最小复现（补充：见「深化：参数规模与任务匹配：PWM 死区 R04 实战——失败案例与反例复盘」）。 步骤记录 D11-deepen-001：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 以 `idf.py set-target esp32s3 && idf.py build` 为主验证命令，记录 验收标准逐条可执行，证据映射覆盖 100%，关键寄存器/时序按 STM32G4 TIM1 互补 / ESP32-S3 MCPWM…，并把未覆盖边界、人工复核项与原始日志一并归档（补充：见「深化：参数规模与任务匹配：PWM 死区 R04 实战——失败案例与反例复盘」）。 通过标准（D11-deepen-001）：双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界…；证据形态 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（PWM 死区与互补输出…（补充：见「深化：参数规模与任务匹配：PWM 死区 R04 实战——失败案例与反例复盘」）。
6. **失败模式与纠偏。** 重点检查 死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足 与 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件：前者影响功能正确性，后者影响可追溯性与验收有效性，两者都应有对应检查项或测试用例（补充：见「深化：参数规模与任务匹配：PWM 死区 R04 实战——失败案例与反例复盘」）。 反例记录（D11-deepen-001）：死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足；次级风险 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「深化：参数规模与任务匹配：PWM 死区 R04 实战——失败案例与反例复盘」）。
7. **权限数据与成本边界。** 成本口径按 评审工时、回归测试时间与代理上下文 token 预算（D11-deepen-001） 记录；调用量或工时超限时先压缩上下文、缩小任务或切换更小模型，而不是无上限重试（补充：见「深化：参数规模与任务匹配：PWM 死区 R04 实战——失败案例与反例复盘」）。 边界记录（D11-deepen-001）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径 评审工时、回归测试时间与代理上下文 token 预算（D11-deepen-001）（补充：见「深化：参数规模与任务匹配：PWM 死区 R04 实战——失败案例与反例复盘」）。
8. **归档复查与迁移。** 跨芯片、SDK、模型或工具版本迁移前，重跑 `idf.py set-target esp32s3 && idf.py build` 与关键边界样例，确认 验收标准逐条可执行，证据映射覆盖 100%，关键寄存器/时序按 STM32G4 TIM1 互补 / ESP32-S3 MCPWM… 未退化后再切换并保留回滚路径（补充：见「深化：参数规模与任务匹配：PWM 死区 R04 实战——失败案例与反例复盘」）。 复查安排（D11-deepen-001）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册…（补充：见「深化：参数规模与任务匹配：PWM 死区 R04 实战——失败案例与反例复盘」）。

### 模型容量测算与基准脚本（D11-deepen-001）

```bash
# R04 模型选型核验（D11-deepen-001）
# 1) 查看本机资源与已安装模型
nproc; free -h; nvidia-smi --query-gpu=name,memory.total,memory.used --format=csv 2>/dev/null || true
ollama list 2>/dev/null || true
# 2) 固定任务集与上下文长度，记录 TTFT、tokens/s、峰值内存
idf.py set-target esp32s3 && idf.py build
# 3) 预算口径：评审工时、回归测试时间与代理上下文 token 预算（D11-deepen-001）
# 4) 核对模型 ID、版本日期与官方价格页，避免使用已弃用模型
```

| 选型维度 | 本地/云端核对项 | 估算口径 | 证据（D11-deepen-001） |
| --- | --- | --- | --- |
| 内存/显存 | 权重 + KV cache + 运行时开销 | 参数量×量化位宽/8 + cache | 记录 D11-deepen-001 |
| 延迟 | TTFT 与 tokens/s | 固定 10 个任务重复 3 次 | 均值/最大值 |
| 成本 | GPU 小时或每百万 token | 按任务总输入输出折算 | 记录 D11-deepen-001 |
| 降级 | 云端失败切本地或小模型 | 阈值与回退顺序 | 演练记录 |

## 风险矩阵：深化：参数规模与任务匹配：PWM…（D11-deepen-001）

| 检查维度 | 「深化：参数规模与任务匹配：PWM 死区 R04…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D11-deepen-001） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D11-deepen-001） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D11-deepen-001） |
| 风险样例 | 是否覆盖 死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足 | 反例、日志或测试用例 | 记录 D11-deepen-001 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D11-deepen-001 |

## 易错点对照（D11-deepen-001）

1. **误区（D11-deepen-001）：** 在「深化：参数规模与任务匹配：PWM 死区 R04…」中把「失败案例与反例复盘：围绕「参数规模与任务匹配：PWM 死区 R04…」当口号，没有写成可执行验收标准（D11-deepen-001）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比…，留档输出与未覆盖边界。
2. **误区（D11-deepen-001）：** 处理「深化：参数规模与任务匹配：PWM 死区 R04…」时忽略 死区过小造成直通、互补通道同时有效、故障未锁存反复重启… 的触发条件，只按顺利路径测试（D11-deepen-001）；**纠正：** 为 D11-deepen-001 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D11-deepen-001）：** 撰写「深化：参数规模与任务匹配：PWM 死区 R04…」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D11-deepen-001）；**纠正：** 回到 D11-deepen-001 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D11-deepen-001）：** 推进「深化：参数规模与任务匹配：PWM 死区 R04…」时放任范围扩张、密钥进入上下文或无关文件被改写（D11-deepen-001）；**纠正：** 对 D11-deepen-001 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D11-deepen-001）：** 交付「深化：参数规模与任务匹配：PWM 死区 R04…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D11-deepen-001）；**纠正：** 为 D11-deepen-001 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 交付前自查（D11-deepen-001）

- [ ] 已写明「深化：参数规模与任务匹配：PWM 死区 R04 实战——失败案例与反例复盘」的范围、禁止项与完成定义（D11-deepen-001）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D11-deepen-001）（补充：见「深化：参数规模与任务匹配：PWM 死区 R04 实战——失败案例与反例复盘」）
- [ ] 已确认关键参数 PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容… 与 STM32G4 TIM1 互补 / ESP32-S3… 实际版本一致（D11-deepen-001）（补充：见「深化：参数规模与任务匹配：PWM 死区 R04 实战——失败案例与反例复盘」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D11-deepen-001）（补充：见「深化：参数规模与任务匹配：PWM 死区 R04 实战——失败案例与反例复盘」）
- [ ] 已为 死区过小造成直通、互补通道同时有效、故障未锁存反复重启… 准备失败注入或反例检查（D11-deepen-001）（补充：见「深化：参数规模与任务匹配：PWM 死区 R04 实战——失败案例与反例复盘」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D11-deepen-001）（补充：见「深化：参数规模与任务匹配：PWM 死区 R04 实战——失败案例与反例复盘」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D11-deepen-001）（补充：见「深化：参数规模与任务匹配：PWM 死区 R04 实战——失败案例与反例复盘」）
- [ ] 已将本页与相关 R04 页面互链并在团队模板/记录中归档（D11-deepen-001）（补充：见「深化：参数规模与任务匹配：PWM 死区 R04 实战——失败案例与反例复盘」）

## 参考与互链（D11-deepen-001）

- R04 基础页：[r04-001-params-task-fit.md](r04-001-params-task-fit.md)
- 同模块关联：[r04-deepen-007-latency-cost-bench-cost.md](r04-deepen-007-latency-cost-bench-cost.md)（补充：见「深化：参数规模与任务匹配：PWM 死区 R04 实战——失败案例与反例复盘」）
- 跨模块阅读 D14：[r04-001-fake-api.md](../d14-hallucination-verification/r04-001-fake-api.md)（补充：见「深化：参数规模与任务匹配：PWM 死区 R04 实战——失败案例与反例复盘」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：参数规模与任务匹配：PWM 死区 R04 实战——失败案例与反例复盘」）

## 来源与核验日期（D11-deepen-001）

以下来源用于「深化：参数规模与任务匹配：PWM 死区 R04…」口径核对（记录 D11-deepen-001），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-deepen-001）（补充：见「深化：参数规模与任务匹配：PWM 死区 R04 实战——失败案例与反例复盘」）
- ESP-IDF ESP32-S3 MCPWM 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-deepen-001）（补充：见「深化：参数规模与任务匹配：PWM 死区 R04 实战——失败案例与反例复盘」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-deepen-001）（补充：见「深化：参数规模与任务匹配：PWM 死区 R04 实战——失败案例与反例复盘」）
- Ollama 文档：[https://docs.ollama.com/](https://docs.ollama.com/)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-deepen-001）（补充：见「深化：参数规模与任务匹配：PWM 死区 R04 实战——失败案例与反例复盘」）
- vLLM 文档：[https://docs.vllm.ai/](https://docs.vllm.ai/)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-deepen-001）（补充：见「深化：参数规模与任务匹配：PWM 死区 R04 实战——失败案例与反例复盘」）
