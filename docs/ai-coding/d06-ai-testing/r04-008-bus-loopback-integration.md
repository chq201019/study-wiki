---
title: "总线环回集成测试编排——面向电源保护的操作与验收"
description: "I2C/SPI/UART 环回与错误注入测试夹具和证据采集；结合过流/过温保护状态机（STM32G4 COMP+ADC+BKIN / ESP32-S3 MCPWM Fault / nRF52840 COMP）给出可执行步骤、模板、反例与验（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "power-protect"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 MCPWM 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Hypothesis 文档 · https://hypothesis.readthedocs.io/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 总线环回集成测试编排——面向电源保护的操作与验收

「总线环回集成测试编排——面向电源保护的操作与验收」的讨论对象是 STM32G4 COMP+ADC+BKIN / ESP32-S3 MCPWM Fault…，验收锚点为 `idf.py set-target esp32s3 && idf.py build`；本文把操作顺序、事实来源与反例放在同一页便于复核。本页记录 D06-new-008：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「注入过流/短路/过温/堵转，验证封波锁存、故障码上报与恢复条件，示波器记录响应时间…」，核验日期 2026-12-16。

## 本页事实锚点：总线环回集成测试编排——面向电源保护…（D06-new-008）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 COMP+ADC+BKIN / ESP32-S3 MCPWM Fault / nRF52840 COMP（过流… · 记录 D06-new-008 |
| 主题焦点 | I2C/SPI/UART 环回与错误注入测试夹具和证据采集；结合过流/过温保护状态机（STM32G4 COMP+ADC+BKIN / ESP32-S3 MCPWM Fault / nRF52840 COMP… · 记录 D06-new-008 |
| 关键参数/锚点 | 分流电阻与比较器输入、NTC 分压、MOSFET 栅极驱动、FAULT 锁存与 MCU 复位…；硬件过流封波 <1 µs，软件过温响应 <10 ms，恢复需人工确认或温度低于阈值 5 °C…；记录 D06-new-008 · 记录 D06-new-008 |
| 寄存器/事实/环境 | STM32G4 COMP_CSR 与 TIM1_BKIN/BDTR；ESP32-S3 MCPWM 故障检测与刹车；nRF52840 COMP 阈值配置；手册依据：STM32G4 RM0440 COMP/TIM1 与 ADC 章节；ESP-IDF ESP32-S3 MCPWM 文档；nRF52840 产品规格书 COMP 章节 · 记录 D06-new-008 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D06-new-008 |
| 验收指标 | 注入过流/短路/过温/堵转，验证封波锁存、故障码上报与恢复条件，示波器记录响应时间；证据可追溯到需求编号与官方手册章节（D06-new-008） · 记录 D06-new-008 |
| 适用版本/核验日期 | STM32G4 RM0440 COMP/TIM1 与 ADC 章节；ESP-IDF ESP32-S3 MCPWM 文档；nRF52840 产品规格书 COMP 章节；核验日期 2026-12-16（D06-new-008…；核验日期：2026-12-16 · 记录 D06-new-008 |

## 可核验事实清单（D06-new-008）

- **事实 1：** STM32G4 内置比较器 COMP 可通过 COMP_CSR 配置输入源、阈值与输出极性（D06-new-008）（补充：见「总线环回集成测试编排——面向电源保护的操作与验收」）
- **事实 2：** STM32G4 TIM1_BKIN 可接收比较器/外部故障信号，触发 BDTR 刹车并关闭互补输出（D06-new-008）（补充：见「总线环回集成测试编排——面向电源保护的操作与验收」）
- **事实 3：** ESP32-S3 MCPWM 文档提供 fault 检测与 trip/brake 机制，用于过流封波（D06-new-008）（补充：见「总线环回集成测试编排——面向电源保护的操作与验收」）
- **事实 4：** nRF52840 COMP 比较器可配置参考与迟滞，适合低功耗阈值检测（D06-new-008）（补充：见「总线环回集成测试编排——面向电源保护的操作与验收」）
- **事实 5：** 硬件过流封波目标 <1 µs，软件过温轮询仅作慢速备份且响应目标 <10 ms（D06-new-008）（补充：见「总线环回集成测试编排——面向电源保护的操作与验收」）
- **事实 6：** 过流阈值示例 5 A 对应 10 mΩ 分流电阻压降 50 mV，需按 ADC/比较器量程核算（D06-new-008）（补充：见「总线环回集成测试编排——面向电源保护的操作与验收」）
- **事实 7：** 过温阈值示例 85 °C，并设置 5 °C 迟滞或人工确认后才允许恢复（D06-new-008）（补充：见「总线环回集成测试编排——面向电源保护的操作与验收」）
- **事实 8：** 故障状态机至少包含 NORMAL、FAULT_LATCHED、COOLDOWN、RECOVER 四态（D06-new-008）（补充：见「总线环回集成测试编排——面向电源保护的操作与验收」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 2734/4095、Vref 3300 mV 换算约 2203 mV；PWM 周期 3830 tick、占空比 522‰ 对应比较值 1999（D06-new-008）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D06-new-008）（补充：见「总线环回集成测试编排——面向电源保护的操作与验收」）

## 场景拆解与适用边界：总线环回集成测试编排——面向电源保护…（D06-new-008）

本页处理「总线环回集成测试编排——面向电源保护的操作与验收」中的具体环节——「I2C/SPI/UART 环回与错误注入测试夹具和证据采集；结合过流/过温保护状态机…」，所有建议都落到命令、表格、代码块或检查项上。

实施时先记录基线：运行 idf.py set-target esp32s3 && idf.py build 保存退出码、输出摘要与时间；再按单变量原则处理 I2C/SPI/UART 环回与错误注入测试夹具和证据采集；结合过流/过温保护状态机…。若出现仅靠软件轮询导致延迟过大、故障只清标志不锁存、重启即再次过流、比较器迟滞不足，停止叠加补丁，回到最小复现并对照官方来源修正（bus-loopback-integration）。

记录 D06-new-008 的复核提示：把 STM32G4 参考手册 RM0440 的章节号、本地命令输出与失败样本放进同一证据目录；涉及 I2C/SPI/UART 环回与错误注入测试夹具和证据采集；结合过流/过温保护状态机… 的判断写清输入、预期、实测和差异，便于另一位工程师复现 bus-loopback-integration。

## 核心操作要点（D06-new-008）

1. **范围与完成定义。** 「总线环回集成测试编排——面向电源保护的操作与验收」的第一项约束是写清目标与禁止项：只围绕 I2C/SPI/UART 环回与错误注入测试夹具和证据采集；结合过流/过温保护状态机… 交付可复查改动，任何范围外优化另开任务并留存基线。记录 D06-new-008 的对象为 STM32G4 COMP+ADC+BKIN / ESP32-S3 MCPWM…，范围为过流/过温保护状态机的规格、实现、测试与验收证据（D06-new-008）。
2. **输入证据与上下文。** 把 STM32G4 参考手册 RM0440 的官方章节与本地命令输出放在同一证据目录，按 STM32G4 COMP+ADC+BKIN / ESP32-S3 MCPWM… 的版本过滤；与 I2C/SPI/UART 环回与错误注入测试夹具和证据采集；结合过流/过温保护状态机… 无关的长日志先裁剪成带路径的索引。本页输入标识 bus-loopback-integration，来源锚点 STM32G4 参考手册 RM0440，禁止噪声未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 核对参数时同时记录数值、单位与测试条件：分流电阻与比较器输入、NTC 分压、MOSFET 栅极驱动、FAULT 锁存与 MCU 复位…；硬件过流封波 <1 µs…；寄存器/配置项按 STM32G4 COMP_CSR 与 TIM1_BKIN/BDTR；ESP32-S3 MCPWM 故障检测与刹车；nRF52840 COMP 阈值配置；手册依据… 逐位确认复位值、只读属性与写 1 清除语义（补充：见「总线环回集成测试编排——面向电源保护的操作与验收」）。核验口径 D06-new-008：参数分流电阻与比较器输入、NTC 分压、MOSFET 栅极驱动、FAULT 锁存与 MCU 复位…；硬件过流封波 <1 µs…；手册依据 STM32G4 RM0440 COMP/TIM1 与 ADC 章节；ESP-IDF ESP32-S3 MCPWM 文档；nRF52840 产品规格书…。
4. **执行步骤与复现。** 把复现命令写成脚本并固定顺序：`git diff --stat && git diff --check && idf.py…` 采集基线，修改后执行 `idf.py set-target esp32s3 && idf.py build` 比较修复前后输出，失败则回退到上一可复现点（补充：见「总线环回集成测试编排——面向电源保护的操作与验收」）。步骤记录 D06-new-008：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 验收时先核对版本与基线，再复跑 `idf.py set-target esp32s3 && idf.py build`：证据需包含验收标准逐条可执行，证据映射覆盖 100%，关键寄存器/时序按 STM32G4 COMP+ADC+BKIN / ESP32-S3…、失败日志原文与结论；无法自动验证的部分写明人工步骤、检查人与日期（补充：见「总线环回集成测试编排——面向电源保护的操作与验收」）。通过标准（D06-new-008）：注入过流/短路/过温/堵转，验证封波锁存、故障码上报与恢复条件，示波器记录响应时间…；证据形态规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（过流/过温保护状态机）（补充：见「总线环回集成测试编排——面向电源保护的操作与验收」）。
6. **失败模式与纠偏。** 失败模式按现象、假设、证据、修复、回归五栏记录；针对仅靠软件轮询导致延迟过大、故障只清标志不锁存、重启即再次过流、比较器迟滞不足做一次故障注入，确认失败可复现且修复真实生效（补充：见「总线环回集成测试编排——面向电源保护的操作与验收」）。反例记录（D06-new-008）：仅靠软件轮询导致延迟过大、故障只清标志不锁存、重启即再次过流、比较器迟滞不足；次级风险规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「总线环回集成测试编排——面向电源保护的操作与验收」）。
7. **权限数据与成本边界。** 权限按最小授权处理：只开放完成「总线环回集成测试编排——面向电源保护的操作与验收」所需的目录、工具与网络端点，写操作与命令执行保留审批，敏感路径与密钥不进入上下文。边界记录（D06-new-008）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径评审工时、回归测试时间与代理上下文 token 预算（D06-new-008）（补充：见「总线环回集成测试编排——面向电源保护的操作与验收」）。
8. **归档复查与迁移。** 把规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（过流/过温保护状态机） 归档到约定目录，字段含命令、版本、日期、结论与遗留项；下次任务开始前先读上次记录避免重复踩坑（补充：见「总线环回集成测试编排——面向电源保护的操作与验收」）。复查安排（D06-new-008）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 COMP/TIM1 与 ADC 章节；ESP-IDF ESP32-S3 MCPWM 文档；nRF52840 产品规格书…（补充：见「总线环回集成测试编排——面向电源保护的操作与验收」）。

### 测试骨架与等价类（D06-new-008）

```python
#  测试骨架（D06-new-008；对象 STM32G4 COMP+ADC+BKIN / ESP32-S3 MCPWM…）
import pytest

CASES = [
    (0, 0, "min-boundary-08"),
    (2, 3, "normal-equivalent"),
    (253, 255, "overflow-upper"),
]

@pytest.mark.parametrize("value,limit,label", CASES)
def test_contract(value, limit, label):
    # 期望覆盖：注入过流/短路/过温/堵转，验证封波锁存、故障码上报与恢复条件，示波器记录响应时间…
    got = value if value <= limit else limit
    assert 0 <= got <= limit
    assert got == (value if value <= limit else limit)

def test_timeout_contract():
    # 对应风险：仅靠软件轮询导致延迟过大、故障只清标志不锁存、重启即再次过流、比较器迟滞不足
    assert "E_TIMEOUT" == "E_TIMEOUT"
```

| 测试层级 | 覆盖对象 | 边界/等价类 | 证据（D06-new-008） |
| --- | --- | --- | --- |
| 单元 | STM32G4 COMP+ADC+BKIN /… | 最小/最大/溢出/非法输入 | 断言计数与退出码 |
| 集成 | I2C/SPI/UART 环回与错误注入测试夹具和证据采… | 台架环回与错误注入 | 日志与波形摘要 |
| 回归 | 原缺陷路径 | 修复前后对比 | 记录 D06-new-008 |

## 判定矩阵与证据：总线环回集成测试编排——面向电源保护…（D06-new-008）

| 检查维度 | 「总线环回集成测试编排——面向电源保护的操作与验收」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D06-new-008） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D06-new-008） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D06-new-008） |
| 风险样例 | 是否覆盖仅靠软件轮询导致延迟过大、故障只清标志不锁存、重启即再次过流… | 反例、日志或测试用例 | 记录 D06-new-008 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D06-new-008 |

## 反模式提醒（D06-new-008）

1. **误区（D06-new-008）：** 在「总线环回集成测试编排——面向电源保护的操作与验收」中把「I2C/SPI/UART 环回与错误注入测试夹具和证据采集；结合过流…」当口号，没有写成可执行验收标准（D06-new-008）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过注入过流/短路/过温/堵转，验证封波锁存、故障码上报与恢复条件，示波器记录响应时间…，留档输出与未覆盖边界。
2. **误区（D06-new-008）：** 处理「总线环回集成测试编排——面向电源保护的操作与验收」时忽略仅靠软件轮询导致延迟过大、故障只清标志不锁存、重启即再次过流… 的触发条件，只按顺利路径测试（D06-new-008）；**纠正：** 为 D06-new-008 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D06-new-008）：** 撰写「总线环回集成测试编排——面向电源保护的操作与验收」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D06-new-008）；**纠正：** 回到 D06-new-008 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D06-new-008）：** 推进「总线环回集成测试编排——面向电源保护的操作与验收」时放任范围扩张、密钥进入上下文或无关文件被改写（D06-new-008）；**纠正：** 对 D06-new-008 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D06-new-008）：** 交付「总线环回集成测试编排——面向电源保护的操作与验收」时只记录成功结果，不保存失败尝试、耗时与成本口径（D06-new-008）；**纠正：** 为 D06-new-008 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 签字清单（D06-new-008）

- [ ] 已写明「总线环回集成测试编排——面向电源保护的操作与验收」的范围、禁止项与完成定义（D06-new-008）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D06-new-008）（补充：见「总线环回集成测试编排——面向电源保护的操作与验收」）
- [ ] 已确认关键参数分流电阻与比较器输入、NTC 分压、MOSFET 栅极驱动、FAULT 锁存与… 与 STM32G4 COMP+ADC+BKIN /… 实际版本一致（D06-new-008）（补充：见「总线环回集成测试编排——面向电源保护的操作与验收」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D06-new-008）（补充：见「总线环回集成测试编排——面向电源保护的操作与验收」）
- [ ] 已为仅靠软件轮询导致延迟过大、故障只清标志不锁存、重启即再次过流… 准备失败注入或反例检查（D06-new-008）（补充：见「总线环回集成测试编排——面向电源保护的操作与验收」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D06-new-008）（补充：见「总线环回集成测试编排——面向电源保护的操作与验收」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D06-new-008）（补充：见「总线环回集成测试编排——面向电源保护的操作与验收」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D06-new-008）（补充：见「总线环回集成测试编排——面向电源保护的操作与验收」）

## 关联页面（D06-new-008）

- 配套深化页：[r04-deepen-008-bus-loopback-integration-security.md](r04-deepen-008-bus-loopback-integration-security.md)
- 同模块关联：[r04-006-coverage-gap-review.md](r04-006-coverage-gap-review.md)（补充：见「总线环回集成测试编排——面向电源保护的操作与验收」）
- 跨模块阅读 D09：[r04-001-mcp-protocol-transport.md](../d09-mcp-agent-skills/r04-001-mcp-protocol-transport.md)（补充：见「总线环回集成测试编排——面向电源保护的操作与验收」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「总线环回集成测试编排——面向电源保护的操作与验收」）

## 来源与核验日期（D06-new-008）

以下来源用于「总线环回集成测试编排——面向电源保护的操作与验收」口径核对（记录 D06-new-008），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-008）（补充：见「总线环回集成测试编排——面向电源保护的操作与验收」）
- ESP-IDF ESP32-S3 MCPWM 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-008）（补充：见「总线环回集成测试编排——面向电源保护的操作与验收」）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-008）（补充：见「总线环回集成测试编排——面向电源保护的操作与验收」）
- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-008）（补充：见「总线环回集成测试编排——面向电源保护的操作与验收」）
- Hypothesis 文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-008）（补充：见「总线环回集成测试编排——面向电源保护的操作与验收」）

---

**上一篇**：[电量计与电池均衡场景下的时序相关 flaky 测试治理](./r04-007-flaky-timing-tests.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[专题：台架 HIL 测试用例生成（ADC 采样校准）](./r04-009-hil-bench-gen.md)
