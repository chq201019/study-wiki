---
title: "固件崩溃 core dump 与 GDB 回溯——面向PWM 死区的操作与验收"
description: "采集寄存器、调用栈、反汇编窗口与符号表版本要求；结合 PWM 死区与互补输出（STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040 PWM）给出可执行步骤、模板、反例与验收证据（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d05", "AI 辅助调试", "pwm-deadtime"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 MCPWM 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "GDB 文档 · https://sourceware.org/gdb/documentation/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Git bisect 文档 · https://git-scm.com/docs/git-bisect · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 固件崩溃 core dump 与 GDB 回溯——面向PWM 死区的操作与验收

这是一页可以照着执行的「固件崩溃 core dump 与 GDB 回溯——面向PWM 死区的操作与验收」记录：先看事实锚点与边界，再运行示例，最后用检查清单逐项签字。本页记录 D05-new-003：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界…」，核验日期 2026-12-16。

## 对象、参数与验收锚点：固件崩溃 core dump 与…（D05-new-003）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040 PWM（PWM 死区与互补输出） · 记录 D05-new-003 |
| 主题焦点 | 采集寄存器、调用栈、反汇编窗口与符号表版本要求；结合 PWM 死区与互补输出（STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040 PWM）给出可执行步骤、模板、反例与验收证据 · 记录 D05-new-003 |
| 关键参数/锚点 | PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100…；PWM 20 kHz（周期 50 µs），互补死区 200–500 ns…；记录 D05-new-003 · 记录 D05-new-003 |
| 寄存器/事实/环境 | STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM 死区与故障配置；RP2040 PWM_CC/PWM_CSR；手册依据：STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册… · 记录 D05-new-003 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D05-new-003 |
| 验收指标 | 双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界；证据可追溯到需求编号与官方手册章节（D05-new-003） · 记录 D05-new-003 |
| 适用版本/核验日期 | STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册 PWM 章节；核验日期 2026-12-16（D05-new-003）；核验日期：2026-12-16 · 记录 D05-new-003 |

## 数据与来源事实（D05-new-003）

- **事实 1：** 故障输入 FAULT/BKIN 拉低后应在硬件路径封波并锁存，不依赖软件轮询（D05-new-003）（补充：见「固件崩溃 core dump 与 GDB 回溯——面向PWM 死区的操作与验收」）
- **事实 2：** 示波器双通道测量上下管边沿间隔，探头地线接功率地、使用短接地弹簧（D05-new-003）（补充：见「固件崩溃 core dump 与 GDB 回溯——面向PWM 死区的操作与验收」）
- **事实 3：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、ESP-IDF v5.x 与 RP2040 数据手册（D05-new-003）（补充：见「固件崩溃 core dump 与 GDB 回溯——面向PWM 死区的操作与验收」）
- **事实 4：** 验收证据包含互补波形截图、故障封波时间与 0%/100% 占空比边界输出（D05-new-003）（补充：见「固件崩溃 core dump 与 GDB 回溯——面向PWM 死区的操作与验收」）
- **事实 5：** STM32G4 TIM1 为高级定时器，BDTR 寄存器配置死区与刹车输入 BKIN（D05-new-003）（补充：见「固件崩溃 core dump 与 GDB 回溯——面向PWM 死区的操作与验收」）
- **事实 6：** STM32G4 TIM1 死区发生器时钟来自定时器时钟，BDTR 中 DTG 位域编码死区时长（D05-new-003）（补充：见「固件崩溃 core dump 与 GDB 回溯——面向PWM 死区的操作与验收」）
- **事实 7：** ESP32-S3 MCPWM 文档提供 deadtime 与 fault/brake 配置，可用于半桥互补输出（D05-new-003）（补充：见「固件崩溃 core dump 与 GDB 回溯——面向PWM 死区的操作与验收」）
- **事实 8：** RP2040 PWM 有 16 个通道、8 个 PWM 切片，PWM_CC 寄存占空比比较值（D05-new-003）（补充：见「固件崩溃 core dump 与 GDB 回溯——面向PWM 死区的操作与验收」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 1240/4095、Vref 3300 mV 换算约 999 mV；PWM 周期 2336 tick、占空比 630‰ 对应比较值 1472（D05-new-003）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D05-new-003）（补充：见「固件崩溃 core dump 与 GDB 回溯——面向PWM 死区的操作与验收」）

## 场景拆解与适用边界：固件崩溃 core dump 与…（D05-new-003）

用「固件崩溃 core dump 与 GDB 回溯——面向PWM 死区的操作与验收」完成一次闭环交付，需要同时照顾参数正确、证据可追溯与权限可控；下面按这三点组织内容。

交付证据应包括命令、版本、diff、失败日志与复核日期（补充：见「固件崩溃 core dump 与 GDB 回溯——面向PWM 死区的操作与验收」）。对 STM32G4 TIM1 互补 / ESP32-S3 MCPWM /… 而言，特别要检查死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足与规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件是否已有对应检查项；无法自动验证的部分写明人工步骤与责任人（D05-new-003）（补充：见「固件崩溃 core dump 与 GDB 回溯——面向PWM 死区的操作与验收」）。

场景补充（firmware-core-dump）：对象为 STM32G4 TIM1 互补 / ESP32-S3 MCPWM /…，当前核验版本与日期是 STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册…。执行时只开放必要目录与工具，敏感数据先脱敏，预算按评审工时、回归测试时间与代理上下文 token 预算（D05-new-003） 记录（D05-new-003）（补充：见「固件崩溃 core dump 与 GDB 回溯——面向PWM 死区的操作与验收」）。

## 方法要点（8 条）（D05-new-003）

1. **范围与完成定义。** 「固件崩溃 core dump 与 GDB 回溯——面向PWM 死区的操作与验收」的第一项约束是写清目标与禁止项：只围绕采集寄存器、调用栈、反汇编窗口与符号表版本要求；结合 PWM 死区与互补输出（STM32G4… 交付可复查改动，任何范围外优化另开任务并留存基线。记录 D05-new-003 的对象为 STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040…，范围为 PWM 死区与互补输出的规格、实现、测试与验收证据（D05-new-003）。
2. **输入证据与上下文。** 输入上下文先给路径、章节与版本：主来源 STM32G4 参考手册 RM0440，并附 STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM 死区与故障配置；RP2040 PWM_CC… 的最小事实集；缺失字段先补来源，不让模型凭记忆猜测（补充：见「固件崩溃 core dump 与 GDB 回溯——面向PWM 死区的操作与验收」）。本页输入标识 firmware-core-dump，来源锚点 STM32G4 参考手册 RM0440，禁止噪声未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 「固件崩溃 core dump 与 GDB 回溯——面向PWM 死区的操作与验收」涉及的核心事实包括 PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100…；PWM 20 kHz（周期 50… 与 STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM 死区与故障配置；RP2040 PWM_CC…；引用官方手册时保留版本、章节、URL 与核验日期 2026-12-16，无法核验的标为待上板/待手册核对。核验口径 D05-new-003：参数 PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100…；PWM 20 kHz（周期 50…；手册依据 STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册…。
4. **执行步骤与复现。** 落地「固件崩溃 core dump 与 GDB 回溯——面向PWM 死区的操作与验收」的步骤是预检 → 最小改动 → `idf.py set-target esp32s3 && idf.py build` 验证 → 归档证据；`git diff --stat && git diff --check && idf.py…` 用来确认工作区干净与基线可复现，单步只改一个变量。步骤记录 D05-new-003：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 「固件崩溃 core dump 与 GDB 回溯——面向PWM 死区的操作与验收」的通过标准不是“能跑”，而是双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界… 可重复复现；涉及硬件时明确区分主机模型验证与上板验证，不得混写。通过标准（D05-new-003）：双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界…；证据形态规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（PWM 死区与互补输出…（补充：见「固件崩溃 core dump 与 GDB 回溯——面向PWM 死区的操作与验收」）。
6. **失败模式与纠偏。** 反例排查从规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件开始：若只保留成功日志、删测试或关闭警告换取“变绿”，立即恢复现场并回到 STM32G4 参考手册 RM0440 核对版本（补充：见「固件崩溃 core dump 与 GDB 回溯——面向PWM 死区的操作与验收」）。反例记录（D05-new-003）：死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足；次级风险规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「固件崩溃 core dump 与 GDB 回溯——面向PWM 死区的操作与验收」）。
7. **权限数据与成本边界。** 执行前确认工具权限档位、沙箱范围与可写目录；不确定的命令先只读或干跑，再决定是否放行，并保存审批记录（补充：见「固件崩溃 core dump 与 GDB 回溯——面向PWM 死区的操作与验收」）。边界记录（D05-new-003）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径评审工时、回归测试时间与代理上下文 token 预算（D05-new-003）（补充：见「固件崩溃 core dump 与 GDB 回溯——面向PWM 死区的操作与验收」）。
8. **归档复查与迁移。** 交付后写清「固件崩溃 core dump 与 GDB 回溯——面向PWM 死区的操作与验收」的适用边界、采集寄存器、调用栈、反汇编窗口与符号表版本要求；结合 PWM 死区与互补输出（STM32G4… 的遗留项与下次复查日期，把有效做法回写团队模板与检查清单。复查安排（D05-new-003）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册…（补充：见「固件崩溃 core dump 与 GDB 回溯——面向PWM 死区的操作与验收」）。

### 调试最小闭环与假设记录（D05-new-003）

```bash
#  调试最小闭环（D05-new-003）
# 1) 固定环境、版本与基线
uname -a; git rev-parse --short HEAD; git diff --stat && git diff --check && idf.py set-target esp32s3 && idf.py build
# 2) 运行失败用例并保存原始日志（不要只贴最后一行）
idf.py set-target esp32s3 && idf.py build > /tmp/r04_D05-new-003.before.log 2>&1; echo before_rc=$?
# 3) 只提取首个错误、时间戳窗口与相关寄存器/波形解码
grep -n -m 20 -E 'ERROR|FAIL|panic|timeout|NACK|OVER|FAULT|OVF' /tmp/r04_D05-new-003.before.log || true
# 4) 单变量修复后复验并对比 diff 与耗时
idf.py set-target esp32s3 && idf.py build > /tmp/r04_D05-new-003.after.log 2>&1; echo after_rc=$?
git diff --stat && git diff --check
```

| 假设编号 | 预测 | 验证命令 | 实测结论 |
| --- | --- | --- | --- |
| H1-03 | 最可能是死区过小造成直通、互补通道同时有效、故障未锁存反复重启… | `idf.py set-target esp32s3 &&…` | 失败可复现（D05-new-003） |
| H2-03 | 边界输入触发错误路径 | 注入边界与超时 | 记录 D05-new-003 |
| H3-03 | PWM 死区与互补输出供电或时序偏差 | 对照手册与示波器/日志 | 待复核时保留证据 |

## 风险与证据矩阵：固件崩溃 core dump 与…（D05-new-003）

| 检查维度 | 「固件崩溃 core dump 与 GDB…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D05-new-003） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D05-new-003） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D05-new-003） |
| 风险样例 | 是否覆盖死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足 | 反例、日志或测试用例 | 记录 D05-new-003 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D05-new-003 |

## 误区与纠正（D05-new-003）

1. **误区（D05-new-003）：** 在「固件崩溃 core dump 与 GDB 回溯——面向PWM…」中把「采集寄存器、调用栈、反汇编窗口与符号表版本要求；结合 PWM 死区与互补输出…」当口号，没有写成可执行验收标准（D05-new-003）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比…，留档输出与未覆盖边界。
2. **误区（D05-new-003）：** 处理「固件崩溃 core dump 与 GDB 回溯——面向PWM…」时忽略死区过小造成直通、互补通道同时有效、故障未锁存反复重启… 的触发条件，只按顺利路径测试（D05-new-003）；**纠正：** 为 D05-new-003 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D05-new-003）：** 撰写「固件崩溃 core dump 与 GDB 回溯——面向PWM…」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D05-new-003）；**纠正：** 回到 D05-new-003 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D05-new-003）：** 推进「固件崩溃 core dump 与 GDB 回溯——面向PWM…」时放任范围扩张、密钥进入上下文或无关文件被改写（D05-new-003）；**纠正：** 对 D05-new-003 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D05-new-003）：** 交付「固件崩溃 core dump 与 GDB 回溯——面向PWM…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D05-new-003）；**纠正：** 为 D05-new-003 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 放行检查（D05-new-003）

- [ ] 已写明「固件崩溃 core dump 与 GDB 回溯——面向PWM…」的范围、禁止项与完成定义（D05-new-003）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D05-new-003）（补充：见「固件崩溃 core dump 与 GDB 回溯——面向PWM 死区的操作与验收」）
- [ ] 已确认关键参数 PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容… 与 STM32G4 TIM1 互补 / ESP32-S3… 实际版本一致（D05-new-003）（补充：见「固件崩溃 core dump 与 GDB 回溯——面向PWM 死区的操作与验收」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D05-new-003）（补充：见「固件崩溃 core dump 与 GDB 回溯——面向PWM 死区的操作与验收」）
- [ ] 已为死区过小造成直通、互补通道同时有效、故障未锁存反复重启… 准备失败注入或反例检查（D05-new-003）（补充：见「固件崩溃 core dump 与 GDB 回溯——面向PWM 死区的操作与验收」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D05-new-003）（补充：见「固件崩溃 core dump 与 GDB 回溯——面向PWM 死区的操作与验收」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D05-new-003）（补充：见「固件崩溃 core dump 与 GDB 回溯——面向PWM 死区的操作与验收」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D05-new-003）（补充：见「固件崩溃 core dump 与 GDB 回溯——面向PWM 死区的操作与验收」）

## 关联阅读（D05-new-003）

- 配套深化页：[r04-deepen-003-firmware-core-dump-team.md](r04-deepen-003-firmware-core-dump-team.md)
- 同模块关联：[r04-002-pwm-logic-capture.md](r04-002-pwm-logic-capture.md)（补充：见「固件崩溃 core dump 与 GDB 回溯——面向PWM 死区的操作与验收」）
- 跨模块阅读 D08：[r04-001-large-refactor-split.md](../d08-ai-refactoring/r04-001-large-refactor-split.md)（补充：见「固件崩溃 core dump 与 GDB 回溯——面向PWM 死区的操作与验收」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「固件崩溃 core dump 与 GDB 回溯——面向PWM 死区的操作与验收」）

## 来源与核验日期（D05-new-003）

以下来源用于「固件崩溃 core dump 与 GDB 回溯——面向PWM…」口径核对（记录 D05-new-003），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-003）（补充：见「固件崩溃 core dump 与 GDB 回溯——面向PWM 死区的操作与验收」）
- ESP-IDF ESP32-S3 MCPWM 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-003）（补充：见「固件崩溃 core dump 与 GDB 回溯——面向PWM 死区的操作与验收」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-003）（补充：见「固件崩溃 core dump 与 GDB 回溯——面向PWM 死区的操作与验收」）
- GDB 文档：[https://sourceware.org/gdb/documentation/](https://sourceware.org/gdb/documentation/)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-003）（补充：见「固件崩溃 core dump 与 GDB 回溯——面向PWM 死区的操作与验收」）
- Git bisect 文档：[https://git-scm.com/docs/git-bisect](https://git-scm.com/docs/git-bisect)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-003）（补充：见「固件崩溃 core dump 与 GDB 回溯——面向PWM 死区的操作与验收」）

---

**上一篇**：[DAC 波形与滤波输出场景下的PWM 死区逻辑分析仪抓包解码](./r04-002-pwm-logic-capture.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[专题：git bisect 定位电源控制回归提交（电量计均衡）](./r04-004-git-bisect-regression.md)
