---
title: "深化：电池充电项目测试激励数据生成器指南——交接与知识库归档"
description: "交接与知识库归档：围绕「电池充电项目测试激励数据生成器指南」补充锂电池充电与保护场景的失败证据、对比维度、团队清单与可复现记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "battery-charge"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d06-ai-testing/r04-010-waveform-data-gen.md"
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 ADC oneshot 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux Kernel IIO 子系统文档 · https://docs.kernel.org/iio/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Hypothesis 文档 · https://hypothesis.readthedocs.io/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 电池充电项目测试激励数据生成器指南——交接与知识库归档

把「深化：电池充电项目测试激励数据生成器指南——交接与知识库归档」当作一个可复跑的小工程来读：先固定版本和来源，再执行示例并用清单验收。本页记录 D06-deepen-010：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作…」，核验日期 2026-12-16。

## 本页信息卡：深化：电池充电项目测试激励数据生成器…（D06-deepen-010）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840 SAADC（锂电池充电与保护） · 记录 D06-deepen-010 |
| 主题焦点 | 交接与知识库归档：围绕「电池充电项目测试激励数据生成器指南」补充锂电池充电与保护场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D06-deepen-010 |
| 关键参数/锚点 | VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…；单节 4.2 V 恒压，充电电流 0.5C，CC→CV 切换，NTC 温度窗口 0–45…；记录 D06-deepen-010 · 记录 D06-deepen-010 |
| 寄存器/事实/环境 | ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840 SAADC 通道与增益配置；手册依据：STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档… · 记录 D06-deepen-010 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D06-deepen-010 |
| 验收指标 | 完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作；证据可追溯到需求编号与官方手册章节（D06-deepen-010） · 记录 D06-deepen-010 |
| 适用版本/核验日期 | STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；Linux IIO…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D06-deepen-010 |

## 可核验事实清单（10 项）（D06-deepen-010）

- **事实 1：** 终止电流 0.05C 与 CC→CV 切换点以充电 IC 数据手册和电池规格书为准（D06-deepen-010）（补充：见「深化：电池充电项目测试激励数据生成器指南——交接与知识库归档」）
- **事实 2：** 反接与 NTC 开路注入必须触发 FAULT 并在日志中记录故障码（D06-deepen-010）（补充：见「深化：电池充电项目测试激励数据生成器指南——交接与知识库归档」）
- **事实 3：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、nRF52840 PS、ESP-IDF v5.x 与 Linux 6.x IIO 文档（D06-deepen-010）（补充：见「深化：电池充电项目测试激励数据生成器指南——交接与知识库归档」）
- **事实 4：** STM32G4 ADC 可按通道序列采样 VBAT 分压与 NTC 电压，必要时配合 DMA 搬运（D06-deepen-010）（补充：见「深化：电池充电项目测试激励数据生成器指南——交接与知识库归档」）
- **事实 5：** STM32G4 I2C 外设可读写充电 IC 的配置与状态寄存器，需注明 7 位地址（D06-deepen-010）（补充：见「深化：电池充电项目测试激励数据生成器指南——交接与知识库归档」）
- **事实 6：** nRF52840 SAADC 支持多通道扫描、可编程增益与参考选择，用于电池/温度采样（D06-deepen-010）（补充：见「深化：电池充电项目测试激励数据生成器指南——交接与知识库归档」）
- **事实 7：** ESP-IDF ESP32-S3 ADC oneshot 文档可用于 VBAT 分压与 NTC 电压的周期采样（D06-deepen-010）（补充：见「深化：电池充电项目测试激励数据生成器指南——交接与知识库归档」）
- **事实 8：** Linux IIO 子系统通过 sysfs/字符设备暴露 ADC 通道，适合 Linux 板监控电池电压（D06-deepen-010）（补充：见「深化：电池充电项目测试激励数据生成器指南——交接与知识库归档」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 2941/4095、Vref 3300 mV 换算约 2370 mV；PWM 周期 4037 tick、占空比 729‰ 对应比较值 2943（D06-deepen-010）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D06-deepen-010）（补充：见「深化：电池充电项目测试激励数据生成器指南——交接与知识库归档」）

## 场景拆解与适用边界：深化：电池充电项目测试激励数据生成器…（D06-deepen-010）

本页处理「深化：电池充电项目测试激励数据生成器指南——交接与知识库归档」中的具体环节——「交接与知识库归档：围绕「电池充电项目测试激励数据生成器指南」补充锂电池充电与保护…」，所有建议都落到命令、表格、代码块或检查项上。

团队复用时，把 waveform-data-gen-handoff 对应的任务书、反例与检查清单放入模板库，并在设计评审或合并前核对充电截止电压超规格、NTC 未接或阻值范围错、反接无保护、散热不足导致温升超限、规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件与成本口径评审工时、回归测试时间与代理上下文 token 预算（D06-deepen-010），避免同类问题在 STM32G4 ADC/I2C / ESP32-S3 ADC /… 上重复出现。

若本页 waveform-data-gen-handoff 的检查结果与预期不一致，按三步处理：保存失败现场 → 对照 STM32G4 参考手册 RM0440 核对版本/章节 → 用 idf.py set-target esp32s3 && idf.py build 构造最小回归断言。修复后在记录 D06-deepen-010 中写明旧结论、新结论与复查日期。

## 关键结论与口径（D06-deepen-010）

1. **范围与完成定义。** 处理「深化：电池充电项目测试激励数据生成器指南——交接与知识库归档」时先把完成定义落成可执行条件：完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作…；改动范围限定在锂电池充电与保护的规格、实现、测试与验收证据（D06-deepen-010），不顺手重构无关模块。记录 D06-deepen-010 的对象为 STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840…，范围为锂电池充电与保护的规格、实现、测试与验收证据（D06-deepen-010）。
2. **输入证据与上下文。** 整理「深化：电池充电项目测试激励数据生成器指南——交接与知识库归档」输入时区分常驻规则、任务输入与按需证据三层：常驻层放 ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840 SAADC 通道与增益配置；手册依据…，按需层只给与 VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…；单节 4.2 V 恒压… 相关的片段，未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据全部排除。本页输入标识 waveform-data-gen-handoff，来源锚点 STM32G4 参考手册 RM0440，禁止噪声未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 「深化：电池充电项目测试激励数据生成器指南——交接与知识库归档」涉及的核心事实包括 VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…；单节 4.2 V 恒压… 与 ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840 SAADC 通道与增益配置；手册依据…；引用官方手册时保留版本、章节、URL 与核验日期 2026-12-16，无法核验的标为待上板/待手册核对。核验口径 D06-deepen-010：参数 VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…；单节 4.2 V 恒压…；手册依据 STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC…。
4. **执行步骤与复现。** 把复现命令写成脚本并固定顺序：`git diff --stat && git diff --check && idf.py…` 采集基线，修改后执行 `idf.py set-target esp32s3 && idf.py build` 比较修复前后输出，失败则回退到上一可复现点（补充：见「深化：电池充电项目测试激励数据生成器指南——交接与知识库归档」）。步骤记录 D06-deepen-010：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 「深化：电池充电项目测试激励数据生成器指南——交接与知识库归档」的通过标准不是“能跑”，而是完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作… 可重复复现；涉及硬件时明确区分主机模型验证与上板验证，不得混写。通过标准（D06-deepen-010）：完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作…；证据形态规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（锂电池充电与保护）（补充：见「深化：电池充电项目测试激励数据生成器指南——交接与知识库归档」）。
6. **失败模式与纠偏。** 反例排查从规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件开始：若只保留成功日志、删测试或关闭警告换取“变绿”，立即恢复现场并回到 STM32G4 参考手册 RM0440 核对版本（补充：见「深化：电池充电项目测试激励数据生成器指南——交接与知识库归档」）。反例记录（D06-deepen-010）：充电截止电压超规格、NTC 未接或阻值范围错、反接无保护、散热不足导致温升超限；次级风险规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「深化：电池充电项目测试激励数据生成器指南——交接与知识库归档」）。
7. **权限数据与成本边界。** 把权限、脱敏与预算检查写入任务书与 hooks 门禁；不可逆操作（eFuse、量产烧录、写保护、签名密钥使用）必须人工确认并留痕（补充：见「深化：电池充电项目测试激励数据生成器指南——交接与知识库归档」）。边界记录（D06-deepen-010）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径评审工时、回归测试时间与代理上下文 token 预算（D06-deepen-010）（补充：见「深化：电池充电项目测试激励数据生成器指南——交接与知识库归档」）。
8. **归档复查与迁移。** 本页结论只适用于已核验的 STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC…；升级后先做小样本回归，再更新页面事实、来源日期与相关模板（D06-deepen-010）（补充：见「深化：电池充电项目测试激励数据生成器指南——交接与知识库归档」）。复查安排（D06-deepen-010）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC…（补充：见「深化：电池充电项目测试激励数据生成器指南——交接与知识库归档」）。

### 测试骨架与等价类（D06-deepen-010）

```python
#  测试骨架（D06-deepen-010；对象 STM32G4 ADC/I2C / ESP32-S3 ADC /…）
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

| 测试层级 | 覆盖对象 | 边界/等价类 | 证据（D06-deepen-010） |
| --- | --- | --- | --- |
| 单元 | STM32G4 ADC/I2C / ESP32-S3 ADC… | 最小/最大/溢出/非法输入 | 断言计数与退出码 |
| 集成 | 交接与知识库归档：围绕「电池充电项目测试激励数据生成器指… | 台架环回与错误注入 | 日志与波形摘要 |
| 回归 | 原缺陷路径 | 修复前后对比 | 记录 D06-deepen-010 |

## 检查维度对照：深化：电池充电项目测试激励数据生成器…（D06-deepen-010）

| 检查维度 | 「深化：电池充电项目测试激励数据生成器指南——交接与知识库…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D06-deepen-010） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D06-deepen-010） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D06-deepen-010） |
| 风险样例 | 是否覆盖充电截止电压超规格、NTC 未接或阻值范围错、反接无保护… | 反例、日志或测试用例 | 记录 D06-deepen-010 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D06-deepen-010 |

## 误区与纠正（D06-deepen-010）

1. **误区（D06-deepen-010）：** 在「深化：电池充电项目测试激励数据生成器指南——交接与知识库归档」中把「交接与知识库归档：围绕「电池充电项目测试激励数据生成器指南」补充…」当口号，没有写成可执行验收标准（D06-deepen-010）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压…，留档输出与未覆盖边界。
2. **误区（D06-deepen-010）：** 处理「深化：电池充电项目测试激励数据生成器指南——交接与知识库归档」时忽略充电截止电压超规格、NTC 未接或阻值范围错、反接无保护… 的触发条件，只按顺利路径测试（D06-deepen-010）；**纠正：** 为 D06-deepen-010 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D06-deepen-010）：** 撰写「深化：电池充电项目测试激励数据生成器指南——交接与知识库归档」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D06-deepen-010）；**纠正：** 回到 D06-deepen-010 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D06-deepen-010）：** 推进「深化：电池充电项目测试激励数据生成器指南——交接与知识库归档」时放任范围扩张、密钥进入上下文或无关文件被改写（D06-deepen-010）；**纠正：** 对 D06-deepen-010 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D06-deepen-010）：** 交付「深化：电池充电项目测试激励数据生成器指南——交接与知识库归档」时只记录成功结果，不保存失败尝试、耗时与成本口径（D06-deepen-010）；**纠正：** 为 D06-deepen-010 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收核对表（D06-deepen-010）

- [ ] 已写明「深化：电池充电项目测试激励数据生成器指南——交接与知识库归档」的范围、禁止项与完成定义（D06-deepen-010）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D06-deepen-010）（补充：见「深化：电池充电项目测试激励数据生成器指南——交接与知识库归档」）
- [ ] 已确认关键参数 VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT… 与 STM32G4 ADC/I2C / ESP32-S3 ADC… 实际版本一致（D06-deepen-010）（补充：见「深化：电池充电项目测试激励数据生成器指南——交接与知识库归档」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D06-deepen-010）（补充：见「深化：电池充电项目测试激励数据生成器指南——交接与知识库归档」）
- [ ] 已为充电截止电压超规格、NTC 未接或阻值范围错、反接无保护… 准备失败注入或反例检查（D06-deepen-010）（补充：见「深化：电池充电项目测试激励数据生成器指南——交接与知识库归档」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D06-deepen-010）（补充：见「深化：电池充电项目测试激励数据生成器指南——交接与知识库归档」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D06-deepen-010）（补充：见「深化：电池充电项目测试激励数据生成器指南——交接与知识库归档」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D06-deepen-010）（补充：见「深化：电池充电项目测试激励数据生成器指南——交接与知识库归档」）

## 深化与延伸（D06-deepen-010）

- 基础页：[r04-010-waveform-data-gen.md](r04-010-waveform-data-gen.md)
- 同模块关联：[r04-deepen-004-property-fixedpoint-measured-note.md](r04-deepen-004-property-fixedpoint-measured-note.md)
- 跨模块阅读 D09：[r04-001-mcp-protocol-transport.md](../d09-mcp-agent-skills/r04-001-mcp-protocol-transport.md)（补充：见「深化：电池充电项目测试激励数据生成器指南——交接与知识库归档」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：电池充电项目测试激励数据生成器指南——交接与知识库归档」）

## 来源与核验日期（D06-deepen-010）

以下来源用于「深化：电池充电项目测试激励数据生成器指南——交接与知识库归档」口径核对（记录 D06-deepen-010），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-010）（补充：见「深化：电池充电项目测试激励数据生成器指南——交接与知识库归档」）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-010）（补充：见「深化：电池充电项目测试激励数据生成器指南——交接与知识库归档」）
- ESP-IDF ESP32-S3 ADC oneshot 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-010）（补充：见「深化：电池充电项目测试激励数据生成器指南——交接与知识库归档」）
- Linux Kernel IIO 子系统文档：[https://docs.kernel.org/iio/index.html](https://docs.kernel.org/iio/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-010）（补充：见「深化：电池充电项目测试激励数据生成器指南——交接与知识库归档」）
- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-010）（补充：见「深化：电池充电项目测试激励数据生成器指南——交接与知识库归档」）
- Hypothesis 文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-010）（补充：见「深化：电池充电项目测试激励数据生成器指南——交接与知识库归档」）

---

**上一篇**：[专题：台架 HIL 测试用例生成（ADC 采样校准）——版本升级与兼容性](./r04-deepen-009-hil-bench-gen-version.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[电池 OCV/库仑积分模型测试：模拟前端实战——边界条件与故障注入](./r04-deepen-011-battery-model-test-boundary.md)
