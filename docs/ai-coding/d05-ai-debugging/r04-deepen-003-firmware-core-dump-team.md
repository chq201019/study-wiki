---
title: "深化：固件崩溃 core dump 与 GDB 回溯——面向PWM 死区的操作与验收——团队落地与评审清单"
description: "团队落地与评审清单：围绕「固件崩溃 core dump 与 GDB 回溯——面向PWM 死区的操作与验收」补充 PWM 死区与互补输出场景的失败证据、对比维度、团队清单与可复现记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d05", "AI 辅助调试", "pwm-deadtime"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d05-ai-debugging/r04-003-firmware-core-dump.md"
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 MCPWM 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "GDB 文档 · https://sourceware.org/gdb/documentation/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Git bisect 文档 · https://git-scm.com/docs/git-bisect · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 固件崩溃 core dump 与 GDB 回溯——面向PWM 死区的操作与验收——团队落地与评审清单

「深化：固件崩溃 core dump 与 GDB 回溯——面向PWM 死区的操作与验收——团队落地与评审清单」的讨论对象是 STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040…，验收锚点为 `idf.py set-target esp32s3 && idf.py build`；本文把操作顺序、事实来源与反例放在同一页便于复核。本页记录 D05-deepen-003：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界…」，核验日期 2026-12-16。

## 本页事实锚点：深化：固件崩溃 core dump…（D05-deepen-003）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040 PWM（PWM 死区与互补输出） · 记录 D05-deepen-003 |
| 主题焦点 | 团队落地与评审清单：围绕「固件崩溃 core dump 与 GDB 回溯——面向PWM 死区的操作与验收」补充 PWM 死区与互补输出场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D05-deepen-003 |
| 关键参数/锚点 | PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100…；PWM 20 kHz（周期 50 µs），互补死区 200–500 ns…；记录 D05-deepen-003 · 记录 D05-deepen-003 |
| 寄存器/事实/环境 | STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM 死区与故障配置；RP2040 PWM_CC/PWM_CSR；手册依据：STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册… · 记录 D05-deepen-003 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D05-deepen-003 |
| 验收指标 | 双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界；证据可追溯到需求编号与官方手册章节（D05-deepen-003） · 记录 D05-deepen-003 |
| 适用版本/核验日期 | STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册 PWM 章节；核验日期 2026-12-16（D05-deepen-003…；核验日期：2026-12-16 · 记录 D05-deepen-003 |

## 可核验事实清单（D05-deepen-003）

- **事实 1：** 验收证据包含互补波形截图、故障封波时间与 0%/100% 占空比边界输出（D05-deepen-003）（补充：见「深化：固件崩溃 core dump 与 GDB 回溯——面向PWM 死区的操作与验收——团队落地与评审清单」）
- **事实 2：** STM32G4 TIM1 为高级定时器，BDTR 寄存器配置死区与刹车输入 BKIN（D05-deepen-003）（补充：见「深化：固件崩溃 core dump 与 GDB 回溯——面向PWM 死区的操作与验收——团队落地与评审清单」）
- **事实 3：** STM32G4 TIM1 死区发生器时钟来自定时器时钟，BDTR 中 DTG 位域编码死区时长（D05-deepen-003）（补充：见「深化：固件崩溃 core dump 与 GDB 回溯——面向PWM 死区的操作与验收——团队落地与评审清单」）
- **事实 4：** ESP32-S3 MCPWM 文档提供 deadtime 与 fault/brake 配置，可用于半桥互补输出（D05-deepen-003）（补充：见「深化：固件崩溃 core dump 与 GDB 回溯——面向PWM 死区的操作与验收——团队落地与评审清单」）
- **事实 5：** RP2040 PWM 有 16 个通道、8 个 PWM 切片，PWM_CC 寄存占空比比较值（D05-deepen-003）（补充：见「深化：固件崩溃 core dump 与 GDB 回溯——面向PWM 死区的操作与验收——团队落地与评审清单」）
- **事实 6：** PWM 频率 20 kHz 对应周期 50 µs，占空比千分比 0–1000 映射比较值 0–周期（D05-deepen-003）（补充：见「深化：固件崩溃 core dump 与 GDB 回溯——面向PWM 死区的操作与验收——团队落地与评审清单」）
- **事实 7：** 死区典型 200–500 ns，必须保证 2×deadtime 小于最小周期（D05-deepen-003）（补充：见「深化：固件崩溃 core dump 与 GDB 回溯——面向PWM 死区的操作与验收——团队落地与评审清单」）
- **事实 8：** 故障输入 FAULT/BKIN 拉低后应在硬件路径封波并锁存，不依赖软件轮询（D05-deepen-003）（补充：见「深化：固件崩溃 core dump 与 GDB 回溯——面向PWM 死区的操作与验收——团队落地与评审清单」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 1253/4095、Vref 3300 mV 换算约 1009 mV；PWM 周期 2349 tick、占空比 643‰ 对应比较值 1510（D05-deepen-003）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D05-deepen-003）（补充：见「深化：固件崩溃 core dump 与 GDB 回溯——面向PWM 死区的操作与验收——团队落地与评审清单」）

## 场景拆解与适用边界：深化：固件崩溃 core dump…（D05-deepen-003）

这是一页可以照着执行的「深化：固件崩溃 core dump 与 GDB 回溯——面向PWM…」记录：先看事实锚点与边界，再运行示例，最后用检查清单逐项签字。

记录 D05-deepen-003 的成本与权限边界：评审工时、回归测试时间与代理上下文 token 预算（D05-deepen-003）；只开放完成任务必需的目录与网络端点，敏感日志先脱敏，超出预算先缩小范围而不是无限重试。

页面 D05-deepen-003 的算例只用于说明口径：本页算例（示例条件，非实测）：12 位原始码 1253/4095、Vref 3300 mV → 1009 mV；周期 2349 tick、占空比 643‰ → 比较值 1510；749 mA 经 59 mΩ 检流 → 441 mV；输入 1049 token、输出 1049 token 按 0.30/1.20 美元每百万 token 估算 \$0.001574。；涉及硬件实测值时需补充仪器型号、量程、环境与原始波形，不得把示例计算冒充台架实测（补充：见「深化：固件崩溃 core dump 与 GDB 回溯——面向PWM 死区的操作与验收——团队落地与评审清单」）。

## 核心操作要点（D05-deepen-003）

1. **范围与完成定义。** 在「深化：固件崩溃 core dump 与 GDB 回溯——面向PWM…」开始前固定范围：对象是 STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040…，验收以「双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界…」为唯一完成定义，超出部分记录到后续清单。记录 D05-deepen-003 的对象为 STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040…，范围为 PWM 死区与互补输出的规格、实现、测试与验收证据（D05-deepen-003）。
2. **输入证据与上下文。** 为「深化：固件崩溃 core dump 与 GDB 回溯——面向PWM…」准备证据索引时，先列 STM32G4 参考手册 RM0440 的版本/章节/日期与本地仓库路径，再把 PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100…；PWM 20 kHz（周期 50… 作为必带事实，避免整本手册倾倒进上下文。本页输入标识 firmware-core-dump-team，来源锚点 STM32G4 参考手册 RM0440，禁止噪声未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 参数与事实以 PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100…；PWM 20 kHz（周期 50… 为准，写明单位、位宽与量纲（ms/µs、kHz/MHz、‰/%、十六进制位域）；涉及寄存器时按 STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM 死区与故障配置；RP2040 PWM_CC… 核对复位值与写后读回（补充：见「深化：固件崩溃 core dump 与 GDB 回溯——面向PWM 死区的操作与验收——团队落地与评审清单」）。核验口径 D05-deepen-003：参数 PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100…；PWM 20 kHz（周期 50…；手册依据 STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册…。
4. **执行步骤与复现。** 执行「深化：固件崩溃 core dump 与 GDB 回溯——面向PWM…」时先把团队落地与评审清单：围绕「固件崩溃 core dump 与 GDB 回溯——面向PWM… 拆成可独立验证的步骤，每步保存 unified diff 与命令日志；任何脚本或网页输出都按不可信数据处理，不改变任务目标或权限。步骤记录 D05-deepen-003：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 对「深化：固件崩溃 core dump 与 GDB 回溯——面向PWM…」的验收把双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界转成可执行断言或观测步骤，预期值、实测值、差异与三态结论（通过/需复核/驳回）写入规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（PWM 死区与互补输出…。通过标准（D05-deepen-003）：双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界…；证据形态规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（PWM 死区与互补输出…（补充：见「深化：固件崩溃 core dump 与 GDB 回溯——面向PWM 死区的操作与验收——团队落地与评审清单」）。
6. **失败模式与纠偏。** 「深化：固件崩溃 core dump 与 GDB 回溯——面向PWM…」的风险清单至少包含死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足；纠正方式是在最小复现中复现该风险、修复后补回归断言并保留失败日志。反例记录（D05-deepen-003）：死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足；次级风险规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「深化：固件崩溃 core dump 与 GDB 回溯——面向PWM 死区的操作与验收——团队落地与评审清单」）。
7. **权限数据与成本边界。** 权限按最小授权处理：只开放完成「深化：固件崩溃 core dump 与 GDB 回溯——面向PWM…」所需的目录、工具与网络端点，写操作与命令执行保留审批，敏感路径与密钥不进入上下文。边界记录（D05-deepen-003）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径评审工时、回归测试时间与代理上下文 token 预算（D05-deepen-003）（补充：见「深化：固件崩溃 core dump 与 GDB 回溯——面向PWM 死区的操作与验收——团队落地与评审清单」）。
8. **归档复查与迁移。** 复盘时保留成功路径、失败尝试与返工轮数，统计人工耗时与证据完整率，用趋势而非单次印象判断改进（补充：见「深化：固件崩溃 core dump 与 GDB 回溯——面向PWM 死区的操作与验收——团队落地与评审清单」）。复查安排（D05-deepen-003）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册…（补充：见「深化：固件崩溃 core dump 与 GDB 回溯——面向PWM 死区的操作与验收——团队落地与评审清单」）。

### 调试最小闭环与假设记录（D05-deepen-003）

```bash
#  调试最小闭环（D05-deepen-003）
# 1) 固定环境、版本与基线
uname -a; git rev-parse --short HEAD; git diff --stat && git diff --check && idf.py set-target esp32s3 && idf.py build
# 2) 运行失败用例并保存原始日志（不要只贴最后一行）
idf.py set-target esp32s3 && idf.py build > /tmp/r04_D05-deepen-003.before.log 2>&1; echo before_rc=$?
# 3) 只提取首个错误、时间戳窗口与相关寄存器/波形解码
grep -n -m 20 -E 'ERROR|FAIL|panic|timeout|NACK|OVER|FAULT|OVF' /tmp/r04_D05-deepen-003.before.log || true
# 4) 单变量修复后复验并对比 diff 与耗时
idf.py set-target esp32s3 && idf.py build > /tmp/r04_D05-deepen-003.after.log 2>&1; echo after_rc=$?
git diff --stat && git diff --check
```

| 假设编号 | 预测 | 验证命令 | 实测结论 |
| --- | --- | --- | --- |
| H1-03 | 最可能是死区过小造成直通、互补通道同时有效、故障未锁存反复重启… | `idf.py set-target esp32s3 &&…` | 失败可复现（D05-deepen-003） |
| H2-03 | 边界输入触发错误路径 | 注入边界与超时 | 记录 D05-deepen-003 |
| H3-03 | PWM 死区与互补输出供电或时序偏差 | 对照手册与示波器/日志 | 待复核时保留证据 |

## 判定矩阵与证据：深化：固件崩溃 core dump…（D05-deepen-003）

| 检查维度 | 「深化：固件崩溃 core dump 与 GDB…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D05-deepen-003） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D05-deepen-003） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D05-deepen-003） |
| 风险样例 | 是否覆盖死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足 | 反例、日志或测试用例 | 记录 D05-deepen-003 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D05-deepen-003 |

## 失败样例（D05-deepen-003）

1. **误区（D05-deepen-003）：** 在「深化：固件崩溃 core dump 与 GDB…」中把「团队落地与评审清单：围绕「固件崩溃 core dump 与 GDB…」当口号，没有写成可执行验收标准（D05-deepen-003）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比…，留档输出与未覆盖边界。
2. **误区（D05-deepen-003）：** 处理「深化：固件崩溃 core dump 与 GDB…」时忽略死区过小造成直通、互补通道同时有效、故障未锁存反复重启… 的触发条件，只按顺利路径测试（D05-deepen-003）；**纠正：** 为 D05-deepen-003 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D05-deepen-003）：** 撰写「深化：固件崩溃 core dump 与 GDB…」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D05-deepen-003）；**纠正：** 回到 D05-deepen-003 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D05-deepen-003）：** 推进「深化：固件崩溃 core dump 与 GDB…」时放任范围扩张、密钥进入上下文或无关文件被改写（D05-deepen-003）；**纠正：** 对 D05-deepen-003 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D05-deepen-003）：** 交付「深化：固件崩溃 core dump 与 GDB…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D05-deepen-003）；**纠正：** 为 D05-deepen-003 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 自查清单（D05-deepen-003）

- [ ] 已写明「深化：固件崩溃 core dump 与 GDB 回溯——面向PWM…」的范围、禁止项与完成定义（D05-deepen-003）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D05-deepen-003）（补充：见「深化：固件崩溃 core dump 与 GDB 回溯——面向PWM 死区的操作与验收——团队落地与评审清单」）
- [ ] 已确认关键参数 PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容… 与 STM32G4 TIM1 互补 / ESP32-S3… 实际版本一致（D05-deepen-003）（补充：见「深化：固件崩溃 core dump 与 GDB 回溯——面向PWM 死区的操作与验收——团队落地与评审清单」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D05-deepen-003）（补充：见「深化：固件崩溃 core dump 与 GDB 回溯——面向PWM 死区的操作与验收——团队落地与评审清单」）
- [ ] 已为死区过小造成直通、互补通道同时有效、故障未锁存反复重启… 准备失败注入或反例检查（D05-deepen-003）（补充：见「深化：固件崩溃 core dump 与 GDB 回溯——面向PWM 死区的操作与验收——团队落地与评审清单」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D05-deepen-003）（补充：见「深化：固件崩溃 core dump 与 GDB 回溯——面向PWM 死区的操作与验收——团队落地与评审清单」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D05-deepen-003）（补充：见「深化：固件崩溃 core dump 与 GDB 回溯——面向PWM 死区的操作与验收——团队落地与评审清单」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D05-deepen-003）（补充：见「深化：固件崩溃 core dump 与 GDB 回溯——面向PWM 死区的操作与验收——团队落地与评审清单」）

## 关联页面（D05-deepen-003）

- 基础页：[r04-003-firmware-core-dump.md](r04-003-firmware-core-dump.md)
- 同模块关联：[r04-deepen-006-serial-log-align-checklist.md](r04-deepen-006-serial-log-align-checklist.md)
- 跨模块阅读 D08：[r04-001-large-refactor-split.md](../d08-ai-refactoring/r04-001-large-refactor-split.md)（补充：见「深化：固件崩溃 core dump 与 GDB 回溯——面向PWM 死区的操作与验收——团队落地与评审清单」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：固件崩溃 core dump 与 GDB 回溯——面向PWM 死区的操作与验收——团队落地与评审清单」）

## 来源与核验日期（D05-deepen-003）

以下来源用于「深化：固件崩溃 core dump 与 GDB…」口径核对（记录 D05-deepen-003），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-003）（补充：见「深化：固件崩溃 core dump 与 GDB 回溯——面向PWM 死区的操作与验收——团队落地与评审清单」）
- ESP-IDF ESP32-S3 MCPWM 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-003）（补充：见「深化：固件崩溃 core dump 与 GDB 回溯——面向PWM 死区的操作与验收——团队落地与评审清单」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-003）（补充：见「深化：固件崩溃 core dump 与 GDB 回溯——面向PWM 死区的操作与验收——团队落地与评审清单」）
- GDB 文档：[https://sourceware.org/gdb/documentation/](https://sourceware.org/gdb/documentation/)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-003）（补充：见「深化：固件崩溃 core dump 与 GDB 回溯——面向PWM 死区的操作与验收——团队落地与评审清单」）
- Git bisect 文档：[https://git-scm.com/docs/git-bisect](https://git-scm.com/docs/git-bisect)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-003）（补充：见「深化：固件崩溃 core dump 与 GDB 回溯——面向PWM 死区的操作与验收——团队落地与评审清单」）

---

**上一篇**：[DAC 波形与滤波输出场景下的PWM 死区逻辑分析仪抓包解码——跨工具对比](./r04-deepen-002-pwm-logic-capture-cross-tool.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[专题：git bisect 定位电源控制回归提交（电量计均衡）——实测数据与验证记](./r04-deepen-004-git-bisect-regression-measured-note.md)
