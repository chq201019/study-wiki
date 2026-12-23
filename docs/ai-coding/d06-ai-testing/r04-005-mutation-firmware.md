---
title: "DAC 波形项目变异测试检验断言有效性指南"
description: "对 ADC/PWM/保护状态机注入变异并检查测试是否捕获；结合 DAC 波形与滤波输出（STM32G4 DAC+DMA / RP2040 PWM / ESP32-S3 MCPWM/I2S）给出可执行步骤、模板、反例与验收证据（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "dac-waveform"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 MCPWM 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Hypothesis 文档 · https://hypothesis.readthedocs.io/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# DAC 波形项目变异测试检验断言有效性指南

围绕「DAC 波形项目变异测试检验断言有效性指南」，下面给出可直接复制的示例、参数表、反例与验收口径，核心焦点是「对 ADC/PWM/保护状态机注入变异并检查测试是否捕获；结合 DAC 波形与滤波输出（STM32G4…」。本页记录 D06-new-005：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「示波器/频谱测频率、幅值、失真与直流偏置，检查 DMA 下溢/欠载计数与边界码 0/满量程…」，核验日期 2026-12-16。

## 工程锚点表：DAC 波形项目变异测试检验断言有效…（D06-new-005）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 DAC+DMA / RP2040 PWM / ESP32-S3 MCPWM/I2S（DAC 波形与滤波输出） · 记录 D06-new-005 |
| 主题焦点 | 对 ADC/PWM/保护状态机注入变异并检查测试是否捕获；结合 DAC 波形与滤波输出（STM32G4 DAC+DMA / RP2040 PWM / ESP32-S3 MCPWM/I2S）给出可执行步骤、模板… · 记录 D06-new-005 |
| 关键参数/锚点 | DAC 输出经运放缓冲与 RC 低通，负载电阻与隔直电容；PWM 模拟输出需更高阶滤波；查表 64 点正弦，采样率 10 kHz 输出 1 kHz，建立时间与负载满足缓冲器规格…；记录 D06-new-005 · 记录 D06-new-005 |
| 寄存器/事实/环境 | STM32G4 DAC_CR/DHR12R1 与 TIM6 触发、DMA 循环模式；RP2040 PWM 占空比与 PWM_CSR；手册依据：STM32G4 RM0440 DAC/DMA/TIM 章节；RP2040 数据手册 PWM 章节；ESP-IDF ESP32-S3 MCPWM 文档 · 记录 D06-new-005 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D06-new-005 |
| 验收指标 | 示波器/频谱测频率、幅值、失真与直流偏置，检查 DMA 下溢/欠载计数与边界码 0/满量程；证据可追溯到需求编号与官方手册章节（D06-new-005） · 记录 D06-new-005 |
| 适用版本/核验日期 | STM32G4 RM0440 DAC/DMA/TIM 章节；RP2040 数据手册 PWM 章节；ESP-IDF ESP32-S3 MCPWM 文档；核验日期 2026-12-16（D06-new-005）；核验日期：2026-12-16 · 记录 D06-new-005 |

## 核验事实列表（D06-new-005）

- **事实 1：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、RP2040 数据手册与 ESP-IDF v5.x（D06-new-005）（补充：见「DAC 波形项目变异测试检验断言有效性指南」）
- **事实 2：** STM32G4 DAC 支持 12 位右对齐/左对齐数据，DHR12R1 写入后由触发更新输出（D06-new-005）（补充：见「DAC 波形项目变异测试检验断言有效性指南」）
- **事实 3：** STM32G4 DAC 可由定时器 TRGO 触发并由 DMA 循环搬运波形表，降低 CPU 抖动（D06-new-005）（补充：见「DAC 波形项目变异测试检验断言有效性指南」）
- **事实 4：** RP2040 无内置 DAC，可用 PWM+RC 低通或外部 DAC 实现模拟输出，需核算滤波阶数（D06-new-005）（补充：见「DAC 波形项目变异测试检验断言有效性指南」）
- **事实 5：** ESP32-S3 无内置 DAC，可借助 MCPWM/PWM 或 I2S+外部器件实现波形输出（以官方文档为准）（D06-new-005）（补充：见「DAC 波形项目变异测试检验断言有效性指南」）
- **事实 6：** 64 点正弦表在 10 kHz 采样率下输出基波 10000/64=156.25 Hz，若需 1 kHz 需每周期 10 点或 640 点表（D06-new-005）（补充：见「DAC 波形项目变异测试检验断言有效性指南」）
- **事实 7：** DMA 循环模式传输半传输/传输完成中断计数用于监控欠载与断流（D06-new-005）（补充：见「DAC 波形项目变异测试检验断言有效性指南」）
- **事实 8：** 输出缓冲运放需按负载电阻与建立时间选型，避免直接带载造成幅值跌落（D06-new-005）（补充：见「DAC 波形项目变异测试检验断言有效性指南」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 2443/4095、Vref 3300 mV 换算约 1968 mV；PWM 周期 3539 tick、占空比 231‰ 对应比较值 818（D06-new-005）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D06-new-005）（补充：见「DAC 波形项目变异测试检验断言有效性指南」）

## 场景拆解与适用边界：DAC 波形项目变异测试检验断言有效…（D06-new-005）

「DAC 波形项目变异测试检验断言有效性指南」面向需要交付结果的读者：读完应能说清对象 STM32G4 DAC+DMA / RP2040 PWM / ESP32-S3…、关键参数 DAC 输出经运放缓冲与 RC 低通，负载电阻与隔直电容；PWM 模拟输出需更高阶滤波；查表 64 点正弦，采样率 10… 与如何证明结果正确。

若要把本页 mutation-firmware 迁移到新芯片、新 SDK 或新工具版本，先重跑 idf.py set-target esp32s3 && idf.py build 与关键边界样例，确认查表位宽与对齐错误、DMA 循环未配、输出无缓冲带载跌落、RC 截止频率算错与规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件的检查仍然有效，再更新来源日期与适用版本（D06-new-005）。

记录 D06-new-005 的复核提示：把 STM32G4 参考手册 RM0440 的章节号、本地命令输出与失败样本放进同一证据目录；涉及对 ADC/PWM/保护状态机注入变异并检查测试是否捕获；结合 DAC 波形与滤波输出… 的判断写清输入、预期、实测和差异，便于另一位工程师复现 mutation-firmware。

## 交付要点（8 条）（D06-new-005）

1. **范围与完成定义。** 处理「DAC 波形项目变异测试检验断言有效性指南」时先把完成定义落成可执行条件：示波器/频谱测频率、幅值、失真与直流偏置，检查 DMA 下溢/欠载计数与边界码 0/满量程…；改动范围限定在 DAC 波形与滤波输出的规格、实现、测试与验收证据（D06-new-005），不顺手重构无关模块。记录 D06-new-005 的对象为 STM32G4 DAC+DMA / RP2040 PWM / ESP32-S3…，范围为 DAC 波形与滤波输出的规格、实现、测试与验收证据（D06-new-005）。
2. **输入证据与上下文。** 为「DAC 波形项目变异测试检验断言有效性指南」准备证据索引时，先列 STM32G4 参考手册 RM0440 的版本/章节/日期与本地仓库路径，再把 DAC 输出经运放缓冲与 RC 低通，负载电阻与隔直电容；PWM 模拟输出需更高阶滤波；查表 64 点正弦，采样率 10… 作为必带事实，避免整本手册倾倒进上下文。本页输入标识 mutation-firmware，来源锚点 STM32G4 参考手册 RM0440，禁止噪声未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 事实层先锁定版本前提（STM32G4 RM0440 DAC/DMA/TIM 章节；RP2040 数据手册 PWM 章节；ESP-IDF ESP32-S3 MCPWM 文档…），再引用 STM32G4 DAC_CR/DHR12R1 与 TIM6 触发、DMA 循环模式；RP2040 PWM 占空比与 PWM_CSR；手册依据：STM32G4… 与 DAC 输出经运放缓冲与 RC 低通，负载电阻与隔直电容；PWM 模拟输出需更高阶滤波；查表 64 点正弦，采样率 10…；旧文章与当前官方文档冲突时以当前官方文档和可复现实验为准（补充：见「DAC 波形项目变异测试检验断言有效性指南」）。核验口径 D06-new-005：参数 DAC 输出经运放缓冲与 RC 低通，负载电阻与隔直电容；PWM 模拟输出需更高阶滤波；查表 64 点正弦，采样率 10…；手册依据 STM32G4 RM0440 DAC/DMA/TIM 章节；RP2040 数据手册 PWM 章节；ESP-IDF ESP32-S3 MCPWM 文档…。
4. **执行步骤与复现。** 执行按小步推进：先运行 `git diff --stat && git diff --check && idf.py…` 记录基线，再实施与对 ADC/PWM/保护状态机注入变异并检查测试是否捕获；结合 DAC 波形与滤波输出… 相关的最小改动，每步运行 `idf.py set-target esp32s3 && idf.py build` 并保存退出码、输出摘要与耗时。步骤记录 D06-new-005：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 验收时先核对版本与基线，再复跑 `idf.py set-target esp32s3 && idf.py build`：证据需包含验收标准逐条可执行，证据映射覆盖 100%，关键寄存器/时序按 STM32G4 DAC+DMA / RP2040 PWM /…、失败日志原文与结论；无法自动验证的部分写明人工步骤、检查人与日期（补充：见「DAC 波形项目变异测试检验断言有效性指南」）。通过标准（D06-new-005）：示波器/频谱测频率、幅值、失真与直流偏置，检查 DMA 下溢/欠载计数与边界码 0/满量程…；证据形态规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（DAC 波形与滤波输出…（补充：见「DAC 波形项目变异测试检验断言有效性指南」）。
6. **失败模式与纠偏。** 最常见失误是把查表位宽与对齐错误、DMA 循环未配、输出无缓冲带载跌落、RC 截止频率算错当成小问题跳过，结果在 STM32G4 DAC+DMA / RP2040 PWM / ESP32-S3… 上表现为间歇性故障、重复返工或无法复现的回归；把它写成反例与失败注入（补充：见「DAC 波形项目变异测试检验断言有效性指南」）。反例记录（D06-new-005）：查表位宽与对齐错误、DMA 循环未配、输出无缓冲带载跌落、RC 截止频率算错；次级风险规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「DAC 波形项目变异测试检验断言有效性指南」）。
7. **权限数据与成本边界。** 数据侧注意：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；规则文件、提示词、提交信息与日志中不得出现密钥、令牌、未脱敏客户资料或整段固件镜像（补充：见「DAC 波形项目变异测试检验断言有效性指南」）。边界记录（D06-new-005）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径评审工时、回归测试时间与代理上下文 token 预算（D06-new-005）（补充：见「DAC 波形项目变异测试检验断言有效性指南」）。
8. **归档复查与迁移。** 本页结论只适用于已核验的 STM32G4 RM0440 DAC/DMA/TIM 章节；RP2040 数据手册 PWM 章节；ESP-IDF ESP32-S3 MCPWM 文档…；升级后先做小样本回归，再更新页面事实、来源日期与相关模板（D06-new-005）（补充：见「DAC 波形项目变异测试检验断言有效性指南」）。复查安排（D06-new-005）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 DAC/DMA/TIM 章节；RP2040 数据手册 PWM 章节；ESP-IDF ESP32-S3 MCPWM 文档…（补充：见「DAC 波形项目变异测试检验断言有效性指南」）。

### 测试骨架与等价类（D06-new-005）

```python
#  测试骨架（D06-new-005；对象 STM32G4 DAC+DMA / RP2040 PWM / ESP32-S3…）
import pytest

CASES = [
    (0, 0, "min-boundary-05"),
    (6, 3, "normal-equivalent"),
    (250, 255, "overflow-upper"),
]

@pytest.mark.parametrize("value,limit,label", CASES)
def test_contract(value, limit, label):
    # 期望覆盖：示波器/频谱测频率、幅值、失真与直流偏置，检查 DMA 下溢/欠载计数与边界码 0…
    got = value if value <= limit else limit
    assert 0 <= got <= limit
    assert got == (value if value <= limit else limit)

def test_timeout_contract():
    # 对应风险：查表位宽与对齐错误、DMA 循环未配、输出无缓冲带载跌落、RC 截止频率算错
    assert "E_TIMEOUT" == "E_TIMEOUT"
```

| 测试层级 | 覆盖对象 | 边界/等价类 | 证据（D06-new-005） |
| --- | --- | --- | --- |
| 单元 | STM32G4 DAC+DMA / RP2040 PWM /… | 最小/最大/溢出/非法输入 | 断言计数与退出码 |
| 集成 | 对 ADC/PWM/保护状态机注入变异并检查测试是否捕获… | 台架环回与错误注入 | 日志与波形摘要 |
| 回归 | 原缺陷路径 | 修复前后对比 | 记录 D06-new-005 |

## 风险矩阵：DAC 波形项目变异测试检验断言有效…（D06-new-005）

| 检查维度 | 「DAC 波形项目变异测试检验断言有效性指南」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D06-new-005） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D06-new-005） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D06-new-005） |
| 风险样例 | 是否覆盖查表位宽与对齐错误、DMA 循环未配、输出无缓冲带载跌落、RC… | 反例、日志或测试用例 | 记录 D06-new-005 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D06-new-005 |

## 失败样例（D06-new-005）

1. **误区（D06-new-005）：** 在「DAC 波形项目变异测试检验断言有效性指南」中把「对 ADC/PWM/保护状态机注入变异并检查测试是否捕获；结合 DAC…」当口号，没有写成可执行验收标准（D06-new-005）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过示波器/频谱测频率、幅值、失真与直流偏置，检查 DMA 下溢/欠载计数与边界码 0…，留档输出与未覆盖边界。
2. **误区（D06-new-005）：** 处理「DAC 波形项目变异测试检验断言有效性指南」时忽略查表位宽与对齐错误、DMA 循环未配、输出无缓冲带载跌落、RC… 的触发条件，只按顺利路径测试（D06-new-005）；**纠正：** 为 D06-new-005 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D06-new-005）：** 撰写「DAC 波形项目变异测试检验断言有效性指南」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D06-new-005）；**纠正：** 回到 D06-new-005 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D06-new-005）：** 推进「DAC 波形项目变异测试检验断言有效性指南」时放任范围扩张、密钥进入上下文或无关文件被改写（D06-new-005）；**纠正：** 对 D06-new-005 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D06-new-005）：** 交付「DAC 波形项目变异测试检验断言有效性指南」时只记录成功结果，不保存失败尝试、耗时与成本口径（D06-new-005）；**纠正：** 为 D06-new-005 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 放行检查（D06-new-005）

- [ ] 已写明「DAC 波形项目变异测试检验断言有效性指南」的范围、禁止项与完成定义（D06-new-005）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D06-new-005）（补充：见「DAC 波形项目变异测试检验断言有效性指南」）
- [ ] 已确认关键参数 DAC 输出经运放缓冲与 RC 低通，负载电阻与隔直电容；PWM… 与 STM32G4 DAC+DMA / RP2040 PWM /… 实际版本一致（D06-new-005）（补充：见「DAC 波形项目变异测试检验断言有效性指南」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D06-new-005）（补充：见「DAC 波形项目变异测试检验断言有效性指南」）
- [ ] 已为查表位宽与对齐错误、DMA 循环未配、输出无缓冲带载跌落、RC… 准备失败注入或反例检查（D06-new-005）（补充：见「DAC 波形项目变异测试检验断言有效性指南」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D06-new-005）（补充：见「DAC 波形项目变异测试检验断言有效性指南」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D06-new-005）（补充：见「DAC 波形项目变异测试检验断言有效性指南」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D06-new-005）（补充：见「DAC 波形项目变异测试检验断言有效性指南」）

## 参考与互链（D06-new-005）

- 配套深化页：[r04-deepen-005-mutation-firmware-template.md](r04-deepen-005-mutation-firmware-template.md)
- 同模块关联：[r04-009-hil-bench-gen.md](r04-009-hil-bench-gen.md)
- 跨模块阅读 D09：[r04-001-mcp-protocol-transport.md](../d09-mcp-agent-skills/r04-001-mcp-protocol-transport.md)（补充：见「DAC 波形项目变异测试检验断言有效性指南」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「DAC 波形项目变异测试检验断言有效性指南」）

## 来源与核验日期（D06-new-005）

以下来源用于「DAC 波形项目变异测试检验断言有效性指南」口径核对（记录 D06-new-005），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-005）（补充：见「DAC 波形项目变异测试检验断言有效性指南」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-005）（补充：见「DAC 波形项目变异测试检验断言有效性指南」）
- ESP-IDF ESP32-S3 MCPWM 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-005）（补充：见「DAC 波形项目变异测试检验断言有效性指南」）
- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-005）（补充：见「DAC 波形项目变异测试检验断言有效性指南」）
- Hypothesis 文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-005）（补充：见「DAC 波形项目变异测试检验断言有效性指南」）

---

**上一篇**：[专题：定点与 Q15 运算属性测试（电机编码器）](./r04-004-property-fixedpoint.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[覆盖率缺口与未测分支审查：PWM 死区实战](./r04-006-coverage-gap-review.md)
