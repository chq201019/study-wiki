---
title: "PWM 死区与互补输出场景下的API 迁移与兼容适配层"
description: "保留旧接口并逐步迁移调用方，记录行为差异；结合 PWM 死区与互补输出（STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040 PWM）给出可执行步骤、模板、反例与验收证据（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d08", "AI 辅助重构与迁移", "pwm-deadtime"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 MCPWM 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Rust 官方书 · https://doc.rust-lang.org/book/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Cargo Book · https://doc.rust-lang.org/cargo/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# PWM 死区与互补输出场景下的API 迁移与兼容适配层

用「PWM 死区与互补输出场景下的API 迁移与兼容适配层」完成一次闭环交付，需要同时照顾参数正确、证据可追溯与权限可控；下面按这三点组织内容。本页记录 D08-new-002：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界…」，核验日期 2026-12-16。

## 本页信息卡：PWM 死区与互补输出场景下的API…（D08-new-002）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040 PWM（PWM 死区与互补输出） · 记录 D08-new-002 |
| 主题焦点 | 保留旧接口并逐步迁移调用方，记录行为差异；结合 PWM 死区与互补输出（STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040 PWM）给出可执行步骤、模板、反例与验收证据 · 记录 D08-new-002 |
| 关键参数/锚点 | PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100…；PWM 20 kHz（周期 50 µs），互补死区 200–500 ns…；记录 D08-new-002 · 记录 D08-new-002 |
| 寄存器/事实/环境 | STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM 死区与故障配置；RP2040 PWM_CC/PWM_CSR；手册依据：STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册… · 记录 D08-new-002 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D08-new-002 |
| 验收指标 | 双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界；证据可追溯到需求编号与官方手册章节（D08-new-002） · 记录 D08-new-002 |
| 适用版本/核验日期 | STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册 PWM 章节；核验日期 2026-12-16（D08-new-002）；核验日期：2026-12-16 · 记录 D08-new-002 |

## 可核验事实清单（10 项）（D08-new-002）

- **事实 1：** 故障输入 FAULT/BKIN 拉低后应在硬件路径封波并锁存，不依赖软件轮询（D08-new-002）（补充：见「PWM 死区与互补输出场景下的API 迁移与兼容适配层」）
- **事实 2：** 示波器双通道测量上下管边沿间隔，探头地线接功率地、使用短接地弹簧（D08-new-002）（补充：见「PWM 死区与互补输出场景下的API 迁移与兼容适配层」）
- **事实 3：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、ESP-IDF v5.x 与 RP2040 数据手册（D08-new-002）（补充：见「PWM 死区与互补输出场景下的API 迁移与兼容适配层」）
- **事实 4：** 验收证据包含互补波形截图、故障封波时间与 0%/100% 占空比边界输出（D08-new-002）（补充：见「PWM 死区与互补输出场景下的API 迁移与兼容适配层」）
- **事实 5：** STM32G4 TIM1 为高级定时器，BDTR 寄存器配置死区与刹车输入 BKIN（D08-new-002）（补充：见「PWM 死区与互补输出场景下的API 迁移与兼容适配层」）
- **事实 6：** STM32G4 TIM1 死区发生器时钟来自定时器时钟，BDTR 中 DTG 位域编码死区时长（D08-new-002）（补充：见「PWM 死区与互补输出场景下的API 迁移与兼容适配层」）
- **事实 7：** ESP32-S3 MCPWM 文档提供 deadtime 与 fault/brake 配置，可用于半桥互补输出（D08-new-002）（补充：见「PWM 死区与互补输出场景下的API 迁移与兼容适配层」）
- **事实 8：** RP2040 PWM 有 16 个通道、8 个 PWM 切片，PWM_CC 寄存占空比比较值（D08-new-002）（补充：见「PWM 死区与互补输出场景下的API 迁移与兼容适配层」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 74/4095、Vref 3300 mV 换算约 59 mV；PWM 周期 1266 tick、占空比 356‰ 对应比较值 451（D08-new-002）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D08-new-002）（补充：见「PWM 死区与互补输出场景下的API 迁移与兼容适配层」）

## 场景拆解与适用边界：PWM 死区与互补输出场景下的API…（D08-new-002）

这是一页可以照着执行的「PWM 死区与互补输出场景下的API 迁移与兼容适配层」记录：先看事实锚点与边界，再运行示例，最后用检查清单逐项签字。

记录 D08-new-002 的成本与权限边界：评审工时、回归测试时间与代理上下文 token 预算（D08-new-002）；只开放完成任务必需的目录与网络端点，敏感日志先脱敏，超出预算先缩小范围而不是无限重试。

对 api-migration-layer 的后续维护：关注 STM32G4 参考手册 RM0440 的版本更新与条款变化，定期检查死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步模板（D08-new-002）。

## 关键结论与口径（D08-new-002）

1. **范围与完成定义。** 在「PWM 死区与互补输出场景下的API 迁移与兼容适配层」开始前固定范围：对象是 STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040…，验收以「双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界…」为唯一完成定义，超出部分记录到后续清单。记录 D08-new-002 的对象为 STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040…，范围为 PWM 死区与互补输出的规格、实现、测试与验收证据（D08-new-002）。
2. **输入证据与上下文。** 输入上下文先给路径、章节与版本：主来源 STM32G4 参考手册 RM0440，并附 STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM 死区与故障配置；RP2040 PWM_CC… 的最小事实集；缺失字段先补来源，不让模型凭记忆猜测（补充：见「PWM 死区与互补输出场景下的API 迁移与兼容适配层」）。本页输入标识 api-migration-layer，来源锚点 STM32G4 参考手册 RM0440，禁止噪声未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 「PWM 死区与互补输出场景下的API 迁移与兼容适配层」涉及的核心事实包括 PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100…；PWM 20 kHz（周期 50… 与 STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM 死区与故障配置；RP2040 PWM_CC…；引用官方手册时保留版本、章节、URL 与核验日期 2026-12-16，无法核验的标为待上板/待手册核对。核验口径 D08-new-002：参数 PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100…；PWM 20 kHz（周期 50…；手册依据 STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册…。
4. **执行步骤与复现。** 执行「PWM 死区与互补输出场景下的API 迁移与兼容适配层」时先把保留旧接口并逐步迁移调用方，记录行为差异；结合 PWM 死区与互补输出（STM32G4… 拆成可独立验证的步骤，每步保存 unified diff 与命令日志；任何脚本或网页输出都按不可信数据处理，不改变任务目标或权限。步骤记录 D08-new-002：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 「PWM 死区与互补输出场景下的API 迁移与兼容适配层」的通过标准不是“能跑”，而是双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界… 可重复复现；涉及硬件时明确区分主机模型验证与上板验证，不得混写。通过标准（D08-new-002）：双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界…；证据形态规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（PWM 死区与互补输出…（补充：见「PWM 死区与互补输出场景下的API 迁移与兼容适配层」）。
6. **失败模式与纠偏。** 最常见失误是把死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足当成小问题跳过，结果在 STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040… 上表现为间歇性故障、重复返工或无法复现的回归；把它写成反例与失败注入（补充：见「PWM 死区与互补输出场景下的API 迁移与兼容适配层」）。反例记录（D08-new-002）：死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足；次级风险规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「PWM 死区与互补输出场景下的API 迁移与兼容适配层」）。
7. **权限数据与成本边界。** 权限按最小授权处理：只开放完成「PWM 死区与互补输出场景下的API 迁移与兼容适配层」所需的目录、工具与网络端点，写操作与命令执行保留审批，敏感路径与密钥不进入上下文。边界记录（D08-new-002）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径评审工时、回归测试时间与代理上下文 token 预算（D08-new-002）（补充：见「PWM 死区与互补输出场景下的API 迁移与兼容适配层」）。
8. **归档复查与迁移。** 跨芯片、SDK、模型或工具版本迁移前，重跑 `idf.py set-target esp32s3 && idf.py build` 与关键边界样例，确认验收标准逐条可执行，证据映射覆盖 100%，关键寄存器/时序按 STM32G4 TIM1 互补 / ESP32-S3 MCPWM… 未退化后再切换并保留回滚路径（补充：见「PWM 死区与互补输出场景下的API 迁移与兼容适配层」）。复查安排（D08-new-002）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册…（补充：见「PWM 死区与互补输出场景下的API 迁移与兼容适配层」）。

### 重构拆步与回滚（D08-new-002）

```bash
#  重构保护网（D08-new-002）
git switch -c refactor/r04-002
# 1) 基线验证并保存黄金输出：双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰…
idf.py set-target esp32s3 && idf.py build | tee /tmp/r04_D08-new-002.baseline.log
# 2) 每次只做一个等价变换并立即复验
# git diff --stat && idf.py set-target esp32s3 && idf.py build
# 3) 失败时回滚到上一可复现提交，保留失败日志
# git reset --hard HEAD~1
```

| 阶段 | 允许改动 | 退出条件 | 回滚方式（D08-new-002） |
| --- | --- | --- | --- |
| 抽取接口 | 只移动代码不改行为 | 基线测试全绿 | git reset --hard HEAD~1 |
| 替换实现 | 一次一个调用点 | 双通道示波器测上下管死区与互补性，注入 FAULT… | 保留开关与旧实现（D08-new-002） |
| 清理旧代码 | 删除无引用路径 | diff 最小且文档同步 | 回滚到清理前提交 |

## 检查维度对照：PWM 死区与互补输出场景下的API…（D08-new-002）

| 检查维度 | 「PWM 死区与互补输出场景下的API 迁移与兼容适配层」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D08-new-002） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D08-new-002） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D08-new-002） |
| 风险样例 | 是否覆盖死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足 | 反例、日志或测试用例 | 记录 D08-new-002 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D08-new-002 |

## 反例与修正（D08-new-002）

1. **误区（D08-new-002）：** 在「PWM 死区与互补输出场景下的API 迁移与兼容适配层」中把「保留旧接口并逐步迁移调用方，记录行为差异；结合 PWM 死区与互补输出…」当口号，没有写成可执行验收标准（D08-new-002）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比…，留档输出与未覆盖边界。
2. **误区（D08-new-002）：** 处理「PWM 死区与互补输出场景下的API 迁移与兼容适配层」时忽略死区过小造成直通、互补通道同时有效、故障未锁存反复重启… 的触发条件，只按顺利路径测试（D08-new-002）；**纠正：** 为 D08-new-002 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D08-new-002）：** 撰写「PWM 死区与互补输出场景下的API 迁移与兼容适配层」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D08-new-002）；**纠正：** 回到 D08-new-002 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D08-new-002）：** 推进「PWM 死区与互补输出场景下的API 迁移与兼容适配层」时放任范围扩张、密钥进入上下文或无关文件被改写（D08-new-002）；**纠正：** 对 D08-new-002 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D08-new-002）：** 交付「PWM 死区与互补输出场景下的API 迁移与兼容适配层」时只记录成功结果，不保存失败尝试、耗时与成本口径（D08-new-002）；**纠正：** 为 D08-new-002 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 交付前自查（D08-new-002）

- [ ] 已写明「PWM 死区与互补输出场景下的API 迁移与兼容适配层」的范围、禁止项与完成定义（D08-new-002）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D08-new-002）（补充：见「PWM 死区与互补输出场景下的API 迁移与兼容适配层」）
- [ ] 已确认关键参数 PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容… 与 STM32G4 TIM1 互补 / ESP32-S3… 实际版本一致（D08-new-002）（补充：见「PWM 死区与互补输出场景下的API 迁移与兼容适配层」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D08-new-002）（补充：见「PWM 死区与互补输出场景下的API 迁移与兼容适配层」）
- [ ] 已为死区过小造成直通、互补通道同时有效、故障未锁存反复重启… 准备失败注入或反例检查（D08-new-002）（补充：见「PWM 死区与互补输出场景下的API 迁移与兼容适配层」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D08-new-002）（补充：见「PWM 死区与互补输出场景下的API 迁移与兼容适配层」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D08-new-002）（补充：见「PWM 死区与互补输出场景下的API 迁移与兼容适配层」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D08-new-002）（补充：见「PWM 死区与互补输出场景下的API 迁移与兼容适配层」）

## 深化与延伸（D08-new-002）

- 配套深化页：[r04-deepen-002-api-migration-layer-cross-tool.md](r04-deepen-002-api-migration-layer-cross-tool.md)
- 同模块关联：[r04-012-isr-to-task.md](r04-012-isr-to-task.md)
- 跨模块阅读 D11：[r04-001-params-task-fit.md](../d11-model-selection/r04-001-params-task-fit.md)（补充：见「PWM 死区与互补输出场景下的API 迁移与兼容适配层」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「PWM 死区与互补输出场景下的API 迁移与兼容适配层」）

## 来源与核验日期（D08-new-002）

以下来源用于「PWM 死区与互补输出场景下的API 迁移与兼容适配层」口径核对（记录 D08-new-002），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D08-new-002）（补充：见「PWM 死区与互补输出场景下的API 迁移与兼容适配层」）
- ESP-IDF ESP32-S3 MCPWM 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D08-new-002）（补充：见「PWM 死区与互补输出场景下的API 迁移与兼容适配层」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D08-new-002）（补充：见「PWM 死区与互补输出场景下的API 迁移与兼容适配层」）
- Rust 官方书：[https://doc.rust-lang.org/book/](https://doc.rust-lang.org/book/)（2026-12-16 访问；核验日期：2026-12-16；记录 D08-new-002）（补充：见「PWM 死区与互补输出场景下的API 迁移与兼容适配层」）
- Cargo Book：[https://doc.rust-lang.org/cargo/](https://doc.rust-lang.org/cargo/)（2026-12-16 访问；核验日期：2026-12-16；记录 D08-new-002）

---

**上一篇**：[大重构拆步与阶段门：DAC 波形实战](./r04-001-large-refactor-split.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[HAL/框架迁移与行为对齐——面向电量计均衡的操作与验收](./r04-003-hal-framework-migrate.md)
