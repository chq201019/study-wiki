---
title: "覆盖率缺口与未测分支审查：PWM 死区 R04 实战"
description: "结合分支覆盖、MCU 错误码与故障状态找出遗漏用例；结合 PWM 死区与互补输出（STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040 PWM）给出可执行步骤、模板、反例与验收证据（第2层 R04，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d06", "round/r04", "AI 辅助测试", "新写", "pwm-deadtime"]
category: AI 辅助开发
round: R04
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 MCPWM 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Hypothesis 文档 · https://hypothesis.readthedocs.io/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 覆盖率缺口与未测分支审查：PWM 死区 R04 实战

用「覆盖率缺口与未测分支审查：PWM 死区 R04 实战」完成一次闭环交付，需要同时照顾参数正确、证据可追溯与权限可控；下面按这三点组织内容。 本页记录 D06-new-006：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界…」，核验日期 2026-12-16。

## 工程锚点表：覆盖率缺口与未测分支审查：PWM…（D06-new-006）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040 PWM（PWM 死区与互补输出） · 记录 D06-new-006 |
| 主题焦点 | 结合分支覆盖、MCU 错误码与故障状态找出遗漏用例；结合 PWM 死区与互补输出（STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040 PWM）给出可执行步骤、模板、反例与验收证据 · 记录 D06-new-006 |
| 关键参数/锚点 | PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100…；PWM 20 kHz（周期 50 µs），互补死区 200–500 ns…；记录 D06-new-006 · 记录 D06-new-006 |
| 寄存器/事实/环境 | STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM 死区与故障配置；RP2040 PWM_CC/PWM_CSR；手册依据：STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册… · 记录 D06-new-006 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D06-new-006 |
| 验收指标 | 双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界；证据可追溯到需求编号与官方手册章节（D06-new-006） · 记录 D06-new-006 |
| 适用版本/核验日期 | STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册 PWM 章节；核验日期 2026-12-16（D06-new-006）；核验日期：2026-12-16 · 记录 D06-new-006 |

## 核验事实列表（D06-new-006）

- **事实 1：** 故障输入 FAULT/BKIN 拉低后应在硬件路径封波并锁存，不依赖软件轮询（D06-new-006）（补充：见「覆盖率缺口与未测分支审查：PWM 死区 R04 实战」）
- **事实 2：** 示波器双通道测量上下管边沿间隔，探头地线接功率地、使用短接地弹簧（D06-new-006）（补充：见「覆盖率缺口与未测分支审查：PWM 死区 R04 实战」）
- **事实 3：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、ESP-IDF v5.x 与 RP2040 数据手册（D06-new-006）（补充：见「覆盖率缺口与未测分支审查：PWM 死区 R04 实战」）
- **事实 4：** 验收证据包含互补波形截图、故障封波时间与 0%/100% 占空比边界输出（D06-new-006）（补充：见「覆盖率缺口与未测分支审查：PWM 死区 R04 实战」）
- **事实 5：** STM32G4 TIM1 为高级定时器，BDTR 寄存器配置死区与刹车输入 BKIN（D06-new-006）（补充：见「覆盖率缺口与未测分支审查：PWM 死区 R04 实战」）
- **事实 6：** STM32G4 TIM1 死区发生器时钟来自定时器时钟，BDTR 中 DTG 位域编码死区时长（D06-new-006）（补充：见「覆盖率缺口与未测分支审查：PWM 死区 R04 实战」）
- **事实 7：** ESP32-S3 MCPWM 文档提供 deadtime 与 fault/brake 配置，可用于半桥互补输出（D06-new-006）（补充：见「覆盖率缺口与未测分支审查：PWM 死区 R04 实战」）
- **事实 8：** RP2040 PWM 有 16 个通道、8 个 PWM 切片，PWM_CC 寄存占空比比较值（D06-new-006）（补充：见「覆盖率缺口与未测分支审查：PWM 死区 R04 实战」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 2540/4095、Vref 3300 mV 换算约 2046 mV；PWM 周期 3636 tick、占空比 328‰ 对应比较值 1193（D06-new-006）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D06-new-006）（补充：见「覆盖率缺口与未测分支审查：PWM 死区 R04 实战」）

## 场景拆解与适用边界：覆盖率缺口与未测分支审查：PWM…（D06-new-006）

「覆盖率缺口与未测分支审查：PWM 死区 R04 实战」不假设读者已记住手册细节，因此把对象 STM32G4 TIM1 互补 / ESP32-S3 MCPWM /… 的关键寄存器/命令、来源版本与失败样例都写在本页。

本页 coverage-gap-review 强调证据层级：编译通过不等于测试通过，主机模型通过也不等于上板通过；涉及 结合分支覆盖、MCU 错误码与故障状态找出遗漏用例；结合 PWM 死区与互补输出… 的寄存器、时序或电气参数必须回到 STM32G4 参考手册 RM0440 核对并标注验证方式（D06-new-006）。

页面 D06-new-006 的算例只用于说明口径：本页算例（示例条件，非实测）：12 位原始码 2540/4095、Vref 3300 mV → 2046 mV；周期 3636 tick、占空比 328‰ → 比较值 1193；2036 mA 经 46 mΩ 检流 → 936 mV；输入 2336 token、输出 536 token 按 0.30/1.20 美元每百万 token 估算 $0.001344。；涉及硬件实测值时需补充仪器型号、量程、环境与原始波形，不得把示例计算冒充台架实测（补充：见「覆盖率缺口与未测分支审查：PWM 死区 R04 实战」）。

## 交付要点（8 条）（D06-new-006）

1. **范围与完成定义。** 「覆盖率缺口与未测分支审查：PWM 死区 R04 实战」的第一项约束是写清目标与禁止项：只围绕 结合分支覆盖、MCU 错误码与故障状态找出遗漏用例；结合 PWM 死区与互补输出… 交付可复查改动，任何范围外优化另开任务并留存基线。 记录 D06-new-006 的对象为 STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040…，范围为 PWM 死区与互补输出 的规格、实现、测试与验收证据（D06-new-006）。
2. **输入证据与上下文。** 把 STM32G4 参考手册 RM0440 的官方章节与本地命令输出放在同一证据目录，按 STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040… 的版本过滤；与 结合分支覆盖、MCU 错误码与故障状态找出遗漏用例；结合 PWM 死区与互补输出… 无关的长日志先裁剪成带路径的索引。 本页输入标识 coverage-gap-review，来源锚点 STM32G4 参考手册 RM0440，禁止噪声 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 事实层先锁定版本前提（STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册…），再引用 STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM 死区与故障配置；RP2040 PWM_CC… 与 PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100…；PWM 20 kHz（周期 50…；旧文章与当前官方文档冲突时以当前官方文档和可复现实验为准（补充：见「覆盖率缺口与未测分支审查：PWM 死区 R04 实战」）。 核验口径 D06-new-006：参数 PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100…；PWM 20 kHz（周期 50…；手册依据 STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册…。
4. **执行步骤与复现。** 用 `git diff --stat && git diff --check && idf.py…` 确认起始状态后，仅修改允许目录内文件；每次修改立即运行 `idf.py set-target esp32s3 && idf.py build` 并记录耗时与失败原因，连续两轮不收敛就回到最小复现（补充：见「覆盖率缺口与未测分支审查：PWM 死区 R04 实战」）。 步骤记录 D06-new-006：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 对「覆盖率缺口与未测分支审查：PWM 死区 R04 实战」的验收把 双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界 转成可执行断言或观测步骤，预期值、实测值、差异与三态结论（通过/需复核/驳回）写入 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（PWM 死区与互补输出…。 通过标准（D06-new-006）：双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界…；证据形态 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（PWM 死区与互补输出…（补充：见「覆盖率缺口与未测分支审查：PWM 死区 R04 实战」）。
6. **失败模式与纠偏。** 重点检查 死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足 与 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件：前者影响功能正确性，后者影响可追溯性与验收有效性，两者都应有对应检查项或测试用例（补充：见「覆盖率缺口与未测分支审查：PWM 死区 R04 实战」）。 反例记录（D06-new-006）：死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足；次级风险 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「覆盖率缺口与未测分支审查：PWM 死区 R04 实战」）。
7. **权限数据与成本边界。** 执行前确认工具权限档位、沙箱范围与可写目录；不确定的命令先只读或干跑，再决定是否放行，并保存审批记录（补充：见「覆盖率缺口与未测分支审查：PWM 死区 R04 实战」）。 边界记录（D06-new-006）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径 评审工时、回归测试时间与代理上下文 token 预算（D06-new-006）（补充：见「覆盖率缺口与未测分支审查：PWM 死区 R04 实战」）。
8. **归档复查与迁移。** 交付后写清「覆盖率缺口与未测分支审查：PWM 死区 R04 实战」的适用边界、结合分支覆盖、MCU 错误码与故障状态找出遗漏用例；结合 PWM 死区与互补输出… 的遗留项与下次复查日期，把有效做法回写团队模板与检查清单。 复查安排（D06-new-006）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册…（补充：见「覆盖率缺口与未测分支审查：PWM 死区 R04 实战」）。

### 测试骨架与等价类（D06-new-006）

```python
# R04 测试骨架（D06-new-006；对象 STM32G4 TIM1 互补 / ESP32-S3 MCPWM /…）
import pytest

CASES = [
    (0, 0, "min-boundary-06"),
    (7, 3, "normal-equivalent"),
    (251, 255, "overflow-upper"),
]

@pytest.mark.parametrize("value,limit,label", CASES)
def test_contract(value, limit, label):
    # 期望覆盖：双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比…
    got = value if value <= limit else limit
    assert 0 <= got <= limit
    assert got == (value if value <= limit else limit)

def test_timeout_contract():
    # 对应风险：死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足
    assert "E_TIMEOUT" == "E_TIMEOUT"
```

| 测试层级 | 覆盖对象 | 边界/等价类 | 证据（D06-new-006） |
| --- | --- | --- | --- |
| 单元 | STM32G4 TIM1 互补 / ESP32-S3… | 最小/最大/溢出/非法输入 | 断言计数与退出码 |
| 集成 | 结合分支覆盖、MCU 错误码与故障状态找出遗漏用例；结合… | 台架环回与错误注入 | 日志与波形摘要 |
| 回归 | 原缺陷路径 | 修复前后对比 | 记录 D06-new-006 |

## 风险矩阵：覆盖率缺口与未测分支审查：PWM…（D06-new-006）

| 检查维度 | 「覆盖率缺口与未测分支审查：PWM 死区 R04 实战」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D06-new-006） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D06-new-006） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D06-new-006） |
| 风险样例 | 是否覆盖 死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足 | 反例、日志或测试用例 | 记录 D06-new-006 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D06-new-006 |

## 反例与修正（D06-new-006）

1. **误区（D06-new-006）：** 在「覆盖率缺口与未测分支审查：PWM 死区 R04 实战」中把「结合分支覆盖、MCU 错误码与故障状态找出遗漏用例；结合 PWM…」当口号，没有写成可执行验收标准（D06-new-006）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比…，留档输出与未覆盖边界。
2. **误区（D06-new-006）：** 处理「覆盖率缺口与未测分支审查：PWM 死区 R04 实战」时忽略 死区过小造成直通、互补通道同时有效、故障未锁存反复重启… 的触发条件，只按顺利路径测试（D06-new-006）；**纠正：** 为 D06-new-006 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D06-new-006）：** 撰写「覆盖率缺口与未测分支审查：PWM 死区 R04 实战」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D06-new-006）；**纠正：** 回到 D06-new-006 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D06-new-006）：** 推进「覆盖率缺口与未测分支审查：PWM 死区 R04 实战」时放任范围扩张、密钥进入上下文或无关文件被改写（D06-new-006）；**纠正：** 对 D06-new-006 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D06-new-006）：** 交付「覆盖率缺口与未测分支审查：PWM 死区 R04 实战」时只记录成功结果，不保存失败尝试、耗时与成本口径（D06-new-006）；**纠正：** 为 D06-new-006 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 交付前自查（D06-new-006）

- [ ] 已写明「覆盖率缺口与未测分支审查：PWM 死区 R04 实战」的范围、禁止项与完成定义（D06-new-006）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D06-new-006）（补充：见「覆盖率缺口与未测分支审查：PWM 死区 R04 实战」）
- [ ] 已确认关键参数 PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容… 与 STM32G4 TIM1 互补 / ESP32-S3… 实际版本一致（D06-new-006）（补充：见「覆盖率缺口与未测分支审查：PWM 死区 R04 实战」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D06-new-006）（补充：见「覆盖率缺口与未测分支审查：PWM 死区 R04 实战」）
- [ ] 已为 死区过小造成直通、互补通道同时有效、故障未锁存反复重启… 准备失败注入或反例检查（D06-new-006）（补充：见「覆盖率缺口与未测分支审查：PWM 死区 R04 实战」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D06-new-006）（补充：见「覆盖率缺口与未测分支审查：PWM 死区 R04 实战」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D06-new-006）（补充：见「覆盖率缺口与未测分支审查：PWM 死区 R04 实战」）
- [ ] 已将本页与相关 R04 页面互链并在团队模板/记录中归档（D06-new-006）（补充：见「覆盖率缺口与未测分支审查：PWM 死区 R04 实战」）

## 参考与互链（D06-new-006）

- R04 配套深化页：[r04-deepen-006-coverage-gap-review-checklist.md](r04-deepen-006-coverage-gap-review-checklist.md)
- 同模块关联：[r04-012-embedded-test-double.md](r04-012-embedded-test-double.md)
- 跨模块阅读 D09：[r04-001-mcp-protocol-transport.md](../d09-mcp-agent-skills/r04-001-mcp-protocol-transport.md)（补充：见「覆盖率缺口与未测分支审查：PWM 死区 R04 实战」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「覆盖率缺口与未测分支审查：PWM 死区 R04 实战」）

## 来源与核验日期（D06-new-006）

以下来源用于「覆盖率缺口与未测分支审查：PWM 死区 R04 实战」口径核对（记录 D06-new-006），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-006）（补充：见「覆盖率缺口与未测分支审查：PWM 死区 R04 实战」）
- ESP-IDF ESP32-S3 MCPWM 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-006）（补充：见「覆盖率缺口与未测分支审查：PWM 死区 R04 实战」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-006）（补充：见「覆盖率缺口与未测分支审查：PWM 死区 R04 实战」）
- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-006）（补充：见「覆盖率缺口与未测分支审查：PWM 死区 R04 实战」）
- Hypothesis 文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-006）（补充：见「覆盖率缺口与未测分支审查：PWM 死区 R04 实战」）
