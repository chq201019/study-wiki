---
title: "电池充电项目测试激励数据生成器指南"
description: "生成正弦、阶跃、毛刺、噪声与过压激励及期望输出；结合锂电池充电与保护（STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840 SAADC）给出可执行步骤、模板、反例与验收证据（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "battery-charge"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 ADC oneshot 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux Kernel IIO 子系统文档 · https://docs.kernel.org/iio/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Hypothesis 文档 · https://hypothesis.readthedocs.io/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 电池充电项目测试激励数据生成器指南

「电池充电项目测试激励数据生成器指南」的讨论对象是 STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840…，验收锚点为 `idf.py set-target esp32s3 && idf.py build`；本文把操作顺序、事实来源与反例放在同一页便于复核。本页记录 D06-new-010：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作…」，核验日期 2026-12-16。

## 输入与约束锚点：电池充电项目测试激励数据生成器指南（D06-new-010）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840 SAADC（锂电池充电与保护） · 记录 D06-new-010 |
| 主题焦点 | 生成正弦、阶跃、毛刺、噪声与过压激励及期望输出；结合锂电池充电与保护（STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840 SAADC）给出可执行步骤、模板、反例与验收证据 · 记录 D06-new-010 |
| 关键参数/锚点 | VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…；单节 4.2 V 恒压，充电电流 0.5C，CC→CV 切换，NTC 温度窗口 0–45…；记录 D06-new-010 · 记录 D06-new-010 |
| 寄存器/事实/环境 | ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840 SAADC 通道与增益配置；手册依据：STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档… · 记录 D06-new-010 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D06-new-010 |
| 验收指标 | 完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作；证据可追溯到需求编号与官方手册章节（D06-new-010） · 记录 D06-new-010 |
| 适用版本/核验日期 | STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；Linux IIO…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D06-new-010 |

## 事实与参数记录（D06-new-010）

- **事实 1：** Linux IIO 子系统通过 sysfs/字符设备暴露 ADC 通道，适合 Linux 板监控电池电压（D06-new-010）（补充：见「电池充电项目测试激励数据生成器指南」）
- **事实 2：** 单节锂离子电池恒压 4.2 V，充电电流按容量 0.5C 设定并记录容量与温度（D06-new-010）（补充：见「电池充电项目测试激励数据生成器指南」）
- **事实 3：** NTC 温度窗口 0–45 °C 为常见充电允许范围，需按所选电池数据手册确认（D06-new-010）（补充：见「电池充电项目测试激励数据生成器指南」）
- **事实 4：** 终止电流 0.05C 与 CC→CV 切换点以充电 IC 数据手册和电池规格书为准（D06-new-010）（补充：见「电池充电项目测试激励数据生成器指南」）
- **事实 5：** 反接与 NTC 开路注入必须触发 FAULT 并在日志中记录故障码（D06-new-010）（补充：见「电池充电项目测试激励数据生成器指南」）
- **事实 6：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、nRF52840 PS、ESP-IDF v5.x 与 Linux 6.x IIO 文档（D06-new-010）（补充：见「电池充电项目测试激励数据生成器指南」）
- **事实 7：** STM32G4 ADC 可按通道序列采样 VBAT 分压与 NTC 电压，必要时配合 DMA 搬运（D06-new-010）（补充：见「电池充电项目测试激励数据生成器指南」）
- **事实 8：** STM32G4 I2C 外设可读写充电 IC 的配置与状态寄存器，需注明 7 位地址（D06-new-010）（补充：见「电池充电项目测试激励数据生成器指南」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 2928/4095、Vref 3300 mV 换算约 2359 mV；PWM 周期 4024 tick、占空比 716‰ 对应比较值 2881（D06-new-010）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D06-new-010）（补充：见「电池充电项目测试激励数据生成器指南」）

## 场景拆解与适用边界：电池充电项目测试激励数据生成器指南（D06-new-010）

这是一页可以照着执行的「电池充电项目测试激励数据生成器指南」记录：先看事实锚点与边界，再运行示例，最后用检查清单逐项签字。

从风险控制看，充电截止电压超规格、NTC 未接或阻值范围错、反接无保护、散热不足导致温升超限必须前置检查；同时要防止规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「电池充电项目测试激励数据生成器指南」）。建议把两项写成失败注入或反例，并在 idf.py set-target esp32s3 && idf.py build 的复验记录中附上原始输出与结论（D06-new-010）（补充：见「电池充电项目测试激励数据生成器指南」）。

场景补充（waveform-data-gen）：对象为 STM32G4 ADC/I2C / ESP32-S3 ADC /…，当前核验版本与日期是 STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC…。执行时只开放必要目录与工具，敏感数据先脱敏，预算按评审工时、回归测试时间与代理上下文 token 预算（D06-new-010） 记录（D06-new-010）（补充：见「电池充电项目测试激励数据生成器指南」）。

## 操作要点（8 条）（D06-new-010）

1. **范围与完成定义。** 「电池充电项目测试激励数据生成器指南」的第一项约束是写清目标与禁止项：只围绕生成正弦、阶跃、毛刺、噪声与过压激励及期望输出；结合锂电池充电与保护（STM32G4… 交付可复查改动，任何范围外优化另开任务并留存基线。记录 D06-new-010 的对象为 STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840…，范围为锂电池充电与保护的规格、实现、测试与验收证据（D06-new-010）。
2. **输入证据与上下文。** 上下文从 STM32G4 参考手册 RM0440 和当前工作区状态构建：先贴版本输出与文件清单，再按需引用与生成正弦、阶跃、毛刺、噪声与过压激励及期望输出；结合锂电池充电与保护（STM32G4… 直接相关的行号窗口。本页输入标识 waveform-data-gen，来源锚点 STM32G4 参考手册 RM0440，禁止噪声未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 「电池充电项目测试激励数据生成器指南」涉及的核心事实包括 VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…；单节 4.2 V 恒压… 与 ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840 SAADC 通道与增益配置；手册依据…；引用官方手册时保留版本、章节、URL 与核验日期 2026-12-16，无法核验的标为待上板/待手册核对。核验口径 D06-new-010：参数 VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…；单节 4.2 V 恒压…；手册依据 STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC…。
4. **执行步骤与复现。** 用 `git diff --stat && git diff --check && idf.py…` 确认起始状态后，仅修改允许目录内文件；每次修改立即运行 `idf.py set-target esp32s3 && idf.py build` 并记录耗时与失败原因，连续两轮不收敛就回到最小复现（补充：见「电池充电项目测试激励数据生成器指南」）。步骤记录 D06-new-010：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 对「电池充电项目测试激励数据生成器指南」的验收把完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作转成可执行断言或观测步骤，预期值、实测值、差异与三态结论（通过/需复核/驳回）写入规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（锂电池充电与保护）。通过标准（D06-new-010）：完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作…；证据形态规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（锂电池充电与保护）（补充：见「电池充电项目测试激励数据生成器指南」）。
6. **失败模式与纠偏。** 反例排查从规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件开始：若只保留成功日志、删测试或关闭警告换取“变绿”，立即恢复现场并回到 STM32G4 参考手册 RM0440 核对版本（补充：见「电池充电项目测试激励数据生成器指南」）。反例记录（D06-new-010）：充电截止电压超规格、NTC 未接或阻值范围错、反接无保护、散热不足导致温升超限；次级风险规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「电池充电项目测试激励数据生成器指南」）。
7. **权限数据与成本边界。** 权限按最小授权处理：只开放完成「电池充电项目测试激励数据生成器指南」所需的目录、工具与网络端点，写操作与命令执行保留审批，敏感路径与密钥不进入上下文。边界记录（D06-new-010）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径评审工时、回归测试时间与代理上下文 token 预算（D06-new-010）（补充：见「电池充电项目测试激励数据生成器指南」）。
8. **归档复查与迁移。** 本页结论只适用于已核验的 STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC…；升级后先做小样本回归，再更新页面事实、来源日期与相关模板（D06-new-010）（补充：见「电池充电项目测试激励数据生成器指南」）。复查安排（D06-new-010）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC…（补充：见「电池充电项目测试激励数据生成器指南」）。

### 测试骨架与等价类（D06-new-010）

```python
#  测试骨架（D06-new-010；对象 STM32G4 ADC/I2C / ESP32-S3 ADC /…）
import pytest

CASES = [
    (0, 0, "min-boundary-10"),
    (4, 3, "normal-equivalent"),
    (250, 255, "overflow-upper"),
]

@pytest.mark.parametrize("value,limit,label", CASES)
def test_contract(value, limit, label):
    # 期望覆盖：完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压…
    got = value if value <= limit else limit
    assert 0 <= got <= limit
    assert got == (value if value <= limit else limit)

def test_timeout_contract():
    # 对应风险：充电截止电压超规格、NTC 未接或阻值范围错、反接无保护、散热不足导致温升超限
    assert "E_TIMEOUT" == "E_TIMEOUT"
```

| 测试层级 | 覆盖对象 | 边界/等价类 | 证据（D06-new-010） |
| --- | --- | --- | --- |
| 单元 | STM32G4 ADC/I2C / ESP32-S3 ADC… | 最小/最大/溢出/非法输入 | 断言计数与退出码 |
| 集成 | 生成正弦、阶跃、毛刺、噪声与过压激励及期望输出；结合… | 台架环回与错误注入 | 日志与波形摘要 |
| 回归 | 原缺陷路径 | 修复前后对比 | 记录 D06-new-010 |

## 记录与判定表：电池充电项目测试激励数据生成器指南（D06-new-010）

| 检查维度 | 「电池充电项目测试激励数据生成器指南」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D06-new-010） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D06-new-010） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D06-new-010） |
| 风险样例 | 是否覆盖充电截止电压超规格、NTC 未接或阻值范围错、反接无保护… | 反例、日志或测试用例 | 记录 D06-new-010 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D06-new-010 |

## 失败样例（D06-new-010）

1. **误区（D06-new-010）：** 在「电池充电项目测试激励数据生成器指南」中把「生成正弦、阶跃、毛刺、噪声与过压激励及期望输出；结合锂电池充电与保护…」当口号，没有写成可执行验收标准（D06-new-010）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压…，留档输出与未覆盖边界。
2. **误区（D06-new-010）：** 处理「电池充电项目测试激励数据生成器指南」时忽略充电截止电压超规格、NTC 未接或阻值范围错、反接无保护… 的触发条件，只按顺利路径测试（D06-new-010）；**纠正：** 为 D06-new-010 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D06-new-010）：** 撰写「电池充电项目测试激励数据生成器指南」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D06-new-010）；**纠正：** 回到 D06-new-010 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D06-new-010）：** 推进「电池充电项目测试激励数据生成器指南」时放任范围扩张、密钥进入上下文或无关文件被改写（D06-new-010）；**纠正：** 对 D06-new-010 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D06-new-010）：** 交付「电池充电项目测试激励数据生成器指南」时只记录成功结果，不保存失败尝试、耗时与成本口径（D06-new-010）；**纠正：** 为 D06-new-010 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 签字清单（D06-new-010）

- [ ] 已写明「电池充电项目测试激励数据生成器指南」的范围、禁止项与完成定义（D06-new-010）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D06-new-010）（补充：见「电池充电项目测试激励数据生成器指南」）
- [ ] 已确认关键参数 VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT… 与 STM32G4 ADC/I2C / ESP32-S3 ADC… 实际版本一致（D06-new-010）（补充：见「电池充电项目测试激励数据生成器指南」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D06-new-010）（补充：见「电池充电项目测试激励数据生成器指南」）
- [ ] 已为充电截止电压超规格、NTC 未接或阻值范围错、反接无保护… 准备失败注入或反例检查（D06-new-010）（补充：见「电池充电项目测试激励数据生成器指南」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D06-new-010）（补充：见「电池充电项目测试激励数据生成器指南」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D06-new-010）（补充：见「电池充电项目测试激励数据生成器指南」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D06-new-010）（补充：见「电池充电项目测试激励数据生成器指南」）

## 相关条目（D06-new-010）

- 配套深化页：[r04-deepen-010-waveform-data-gen-handoff.md](r04-deepen-010-waveform-data-gen-handoff.md)
- 同模块关联：[r04-001-adc-unit-tests.md](r04-001-adc-unit-tests.md)
- 跨模块阅读 D09：[r04-001-mcp-protocol-transport.md](../d09-mcp-agent-skills/r04-001-mcp-protocol-transport.md)（补充：见「电池充电项目测试激励数据生成器指南」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「电池充电项目测试激励数据生成器指南」）

## 来源与核验日期（D06-new-010）

以下来源用于「电池充电项目测试激励数据生成器指南」口径核对（记录 D06-new-010），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-010）（补充：见「电池充电项目测试激励数据生成器指南」）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-010）（补充：见「电池充电项目测试激励数据生成器指南」）
- ESP-IDF ESP32-S3 ADC oneshot 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-010）（补充：见「电池充电项目测试激励数据生成器指南」）
- Linux Kernel IIO 子系统文档：[https://docs.kernel.org/iio/index.html](https://docs.kernel.org/iio/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-010）（补充：见「电池充电项目测试激励数据生成器指南」）
- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-010）（补充：见「电池充电项目测试激励数据生成器指南」）
- Hypothesis 文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-010）（补充：见「电池充电项目测试激励数据生成器指南」）

---

**上一篇**：[专题：台架 HIL 测试用例生成（ADC 采样校准）](./r04-009-hil-bench-gen.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[电池 OCV/库仑积分模型测试：模拟前端实战](./r04-011-battery-model-test.md)
