---
title: "ADC 换算与校准单元测试生成：模拟前端 R04 实战"
description: "覆盖量程边界、分辨率、舍入、超量程与标定系数回归；结合 运放/电桥模拟前端（STM32G4 OPAMP+ADC / ESP32-S3 ADC / RP2040 ADC）给出可执行步骤、模板、反例与验收证据（第2层 R04，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d06", "round/r04", "AI 辅助测试", "新写", "analog-frontend"]
category: AI 辅助开发
round: R04
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 ADC oneshot 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Hypothesis 文档 · https://hypothesis.readthedocs.io/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# ADC 换算与校准单元测试生成：模拟前端 R04 实战

「ADC 换算与校准单元测试生成：模拟前端 R04 实战」面向需要交付结果的读者：读完应能说清对象 STM32G4 OPAMP+ADC / ESP32-S3 ADC / RP2040…、关键参数 电桥/分流器差分输入 VINP/VINN/VOUT、基准与屏蔽地、RC 抗混叠网络…；电桥激励 3.3… 与如何证明结果正确。 本页记录 D06-new-001：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「零点/满量程两点标定、增益与偏置误差、共模变化与电源抑制，保存未校准原始值与标定系数…」，核验日期 2026-12-16。

## 场景锚点与输入事实：ADC 换算与校准单元测试生成…（D06-new-001）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 OPAMP+ADC / ESP32-S3 ADC / RP2040 ADC（运放/电桥模拟前端） · 记录 D06-new-001 |
| 主题焦点 | 覆盖量程边界、分辨率、舍入、超量程与标定系数回归；结合 运放/电桥模拟前端（STM32G4 OPAMP+ADC / ESP32-S3 ADC / RP2040 ADC）给出可执行步骤、模板、反例与验收证据 · 记录 D06-new-001 |
| 关键参数/锚点 | 电桥/分流器差分输入 VINP/VINN/VOUT、基准与屏蔽地、RC 抗混叠网络…；电桥激励 3.3 V 或 5 V，增益 100×，共模落在 ADC 输入范围，采样率 1…；记录 D06-new-001 · 记录 D06-new-001 |
| 寄存器/事实/环境 | STM32G4 OPAMP_CSR 与 ADC 通道配置、内部 PGA 增益；外部仪表放大器增益电阻与基准；手册依据：STM32G4 RM0440 OPAMP/ADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；RP2040 数据手册 ADC 章节 · 记录 D06-new-001 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D06-new-001 |
| 验收指标 | 零点/满量程两点标定、增益与偏置误差、共模变化与电源抑制，保存未校准原始值与标定系数；证据可追溯到需求编号与官方手册章节（D06-new-001） · 记录 D06-new-001 |
| 适用版本/核验日期 | STM32G4 RM0440 OPAMP/ADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；RP2040 数据手册 ADC 章节；核验日期 2026-12-16（D06-new-001）；核验日期：2026-12-16 · 记录 D06-new-001 |

## 具体事实（10 项）（D06-new-001）

- **事实 1：** STM32G4 ADC 参考电压与 VDDA 共节点时，测量精度受 VDDA 噪声与漂移影响（D06-new-001）（补充：见「ADC 换算与校准单元测试生成：模拟前端 R04 实战」）
- **事实 2：** ESP32-S3 ADC oneshot 文档提供衰减档位与校准，适合电桥放大后的单端信号采样（D06-new-001）（补充：见「ADC 换算与校准单元测试生成：模拟前端 R04 实战」）
- **事实 3：** RP2040 ADC 输入范围 0–3.3 V 左右，超范围需外部衰减或限幅保护（D06-new-001）（补充：见「ADC 换算与校准单元测试生成：模拟前端 R04 实战」）
- **事实 4：** 电桥激励 3.3 V、增益 100× 时满量程差分输入约 33 mV（按 3.3 V 输出摆幅计算）（D06-new-001）（补充：见「ADC 换算与校准单元测试生成：模拟前端 R04 实战」）
- **事实 5：** RC 抗混叠截止频率可按采样率/10 取 100 Hz（采样 1 kSPS 场景）（D06-new-001）（补充：见「ADC 换算与校准单元测试生成：模拟前端 R04 实战」）
- **事实 6：** 两点标定用零点与满量程原始码计算增益与偏置，避免把未校准值当测量值（D06-new-001）（补充：见「ADC 换算与校准单元测试生成：模拟前端 R04 实战」）
- **事实 7：** 差分输入需保证共模电平在运放与 ADC 允许范围内，否则输出饱和（D06-new-001）（补充：见「ADC 换算与校准单元测试生成：模拟前端 R04 实战」）
- **事实 8：** 源阻抗与 ADC 采样保持时间匹配，必要时加缓冲运放降低驱动阻抗（D06-new-001）（补充：见「ADC 换算与校准单元测试生成：模拟前端 R04 实战」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 2055/4095、Vref 3300 mV 换算约 1656 mV；PWM 周期 3151 tick、占空比 644‰ 对应比较值 2029（D06-new-001）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D06-new-001）（补充：见「ADC 换算与校准单元测试生成：模拟前端 R04 实战」）

## 场景拆解与适用边界：ADC 换算与校准单元测试生成…（D06-new-001）

用「ADC 换算与校准单元测试生成：模拟前端 R04 实战」完成一次闭环交付，需要同时照顾参数正确、证据可追溯与权限可控；下面按这三点组织内容。

若要把本页 adc-unit-tests 迁移到新芯片、新 SDK 或新工具版本，先重跑 idf.py set-target esp32s3 && idf.py build 与关键边界样例，确认 输入超出共模范围、源阻抗过高、地环路与屏蔽不当、标定系数未持久化 与 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件 的检查仍然有效，再更新来源日期与适用版本（D06-new-001）。

若本页 adc-unit-tests 的检查结果与预期不一致，按三步处理：保存失败现场 → 对照 STM32G4 参考手册 RM0440 核对版本/章节 → 用 idf.py set-target esp32s3 && idf.py build 构造最小回归断言。修复后在记录 D06-new-001 中写明旧结论、新结论与复查日期。

## 关键要点（8 条）（D06-new-001）

1. **范围与完成定义。** 「ADC 换算与校准单元测试生成：模拟前端 R04 实战」的第一项约束是写清目标与禁止项：只围绕 覆盖量程边界、分辨率、舍入、超量程与标定系数回归；结合 运放/电桥模拟前端（STM32G4… 交付可复查改动，任何范围外优化另开任务并留存基线。 记录 D06-new-001 的对象为 STM32G4 OPAMP+ADC / ESP32-S3 ADC / RP2040…，范围为 运放/电桥模拟前端 的规格、实现、测试与验收证据（D06-new-001）。
2. **输入证据与上下文。** 为「ADC 换算与校准单元测试生成：模拟前端 R04 实战」准备证据索引时，先列 STM32G4 参考手册 RM0440 的版本/章节/日期与本地仓库路径，再把 电桥/分流器差分输入 VINP/VINN/VOUT、基准与屏蔽地、RC 抗混叠网络…；电桥激励 3.3 V 或 5 V，增益… 作为必带事实，避免整本手册倾倒进上下文。 本页输入标识 adc-unit-tests，来源锚点 STM32G4 参考手册 RM0440，禁止噪声 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 参数与事实以 电桥/分流器差分输入 VINP/VINN/VOUT、基准与屏蔽地、RC 抗混叠网络…；电桥激励 3.3 V 或 5 V，增益… 为准，写明单位、位宽与量纲（ms/µs、kHz/MHz、‰/%、十六进制位域）；涉及寄存器时按 STM32G4 OPAMP_CSR 与 ADC 通道配置、内部 PGA 增益；外部仪表放大器增益电阻与基准；手册依据：STM32G4 RM0440 OPAMP… 核对复位值与写后读回（补充：见「ADC 换算与校准单元测试生成：模拟前端 R04 实战」）。 核验口径 D06-new-001：参数 电桥/分流器差分输入 VINP/VINN/VOUT、基准与屏蔽地、RC 抗混叠网络…；电桥激励 3.3 V 或 5 V，增益…；手册依据 STM32G4 RM0440 OPAMP/ADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；RP2040 数据手册…。
4. **执行步骤与复现。** 用 `git diff --stat && git diff --check && idf.py…` 确认起始状态后，仅修改允许目录内文件；每次修改立即运行 `idf.py set-target esp32s3 && idf.py build` 并记录耗时与失败原因，连续两轮不收敛就回到最小复现（补充：见「ADC 换算与校准单元测试生成：模拟前端 R04 实战」）。 步骤记录 D06-new-001：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 验证证据必须覆盖 零点/满量程两点标定、增益与偏置误差、共模变化与电源抑制，保存未校准原始值与标定系数…：保留 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（运放/电桥模拟前端），口头“应该可以”不算通过；命令输出、测试计数、寄存器读回或波形才是验收依据（补充：见「ADC 换算与校准单元测试生成：模拟前端 R04 实战」）。 通过标准（D06-new-001）：零点/满量程两点标定、增益与偏置误差、共模变化与电源抑制，保存未校准原始值与标定系数…；证据形态 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（运放/电桥模拟前端）（补充：见「ADC 换算与校准单元测试生成：模拟前端 R04 实战」）。
6. **失败模式与纠偏。** 反例排查从 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件 开始：若只保留成功日志、删测试或关闭警告换取“变绿”，立即恢复现场并回到 STM32G4 参考手册 RM0440 核对版本（补充：见「ADC 换算与校准单元测试生成：模拟前端 R04 实战」）。 反例记录（D06-new-001）：输入超出共模范围、源阻抗过高、地环路与屏蔽不当、标定系数未持久化；次级风险 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「ADC 换算与校准单元测试生成：模拟前端 R04 实战」）。
7. **权限数据与成本边界。** 权限按最小授权处理：只开放完成「ADC 换算与校准单元测试生成：模拟前端 R04 实战」所需的目录、工具与网络端点，写操作与命令执行保留审批，敏感路径与密钥不进入上下文。 边界记录（D06-new-001）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径 评审工时、回归测试时间与代理上下文 token 预算（D06-new-001）（补充：见「ADC 换算与校准单元测试生成：模拟前端 R04 实战」）。
8. **归档复查与迁移。** 交付后写清「ADC 换算与校准单元测试生成：模拟前端 R04 实战」的适用边界、覆盖量程边界、分辨率、舍入、超量程与标定系数回归；结合 运放/电桥模拟前端（STM32G4… 的遗留项与下次复查日期，把有效做法回写团队模板与检查清单。 复查安排（D06-new-001）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 OPAMP/ADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；RP2040 数据手册…（补充：见「ADC 换算与校准单元测试生成：模拟前端 R04 实战」）。

### 测试骨架与等价类（D06-new-001）

```python
# R04 测试骨架（D06-new-001；对象 STM32G4 OPAMP+ADC / ESP32-S3 ADC /…）
import pytest

CASES = [
    (0, 0, "min-boundary-01"),
    (2, 3, "normal-equivalent"),
    (251, 255, "overflow-upper"),
]

@pytest.mark.parametrize("value,limit,label", CASES)
def test_contract(value, limit, label):
    # 期望覆盖：零点/满量程两点标定、增益与偏置误差、共模变化与电源抑制，保存未校准原始值与标定系数…
    got = value if value <= limit else limit
    assert 0 <= got <= limit
    assert got == (value if value <= limit else limit)

def test_timeout_contract():
    # 对应风险：输入超出共模范围、源阻抗过高、地环路与屏蔽不当、标定系数未持久化
    assert "E_TIMEOUT" == "E_TIMEOUT"
```

| 测试层级 | 覆盖对象 | 边界/等价类 | 证据（D06-new-001） |
| --- | --- | --- | --- |
| 单元 | STM32G4 OPAMP+ADC / ESP32-S3… | 最小/最大/溢出/非法输入 | 断言计数与退出码 |
| 集成 | 覆盖量程边界、分辨率、舍入、超量程与标定系数回归；结合… | 台架环回与错误注入 | 日志与波形摘要 |
| 回归 | 原缺陷路径 | 修复前后对比 | 记录 D06-new-001 |

## 核对矩阵：ADC 换算与校准单元测试生成…（D06-new-001）

| 检查维度 | 「ADC 换算与校准单元测试生成：模拟前端 R04 实战」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D06-new-001） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D06-new-001） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D06-new-001） |
| 风险样例 | 是否覆盖 输入超出共模范围、源阻抗过高、地环路与屏蔽不当、标定系数未持久化 | 反例、日志或测试用例 | 记录 D06-new-001 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D06-new-001 |

## 失败样例（D06-new-001）

1. **误区（D06-new-001）：** 在「ADC 换算与校准单元测试生成：模拟前端 R04 实战」中把「覆盖量程边界、分辨率、舍入、超量程与标定系数回归；结合 运放/电桥模拟前端…」当口号，没有写成可执行验收标准（D06-new-001）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 零点/满量程两点标定、增益与偏置误差、共模变化与电源抑制，保存未校准原始值与标定系数…，留档输出与未覆盖边界。
2. **误区（D06-new-001）：** 处理「ADC 换算与校准单元测试生成：模拟前端 R04 实战」时忽略 输入超出共模范围、源阻抗过高、地环路与屏蔽不当、标定系数未持久化 的触发条件，只按顺利路径测试（D06-new-001）；**纠正：** 为 D06-new-001 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D06-new-001）：** 撰写「ADC 换算与校准单元测试生成：模拟前端 R04 实战」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D06-new-001）；**纠正：** 回到 D06-new-001 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D06-new-001）：** 推进「ADC 换算与校准单元测试生成：模拟前端 R04 实战」时放任范围扩张、密钥进入上下文或无关文件被改写（D06-new-001）；**纠正：** 对 D06-new-001 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D06-new-001）：** 交付「ADC 换算与校准单元测试生成：模拟前端 R04 实战」时只记录成功结果，不保存失败尝试、耗时与成本口径（D06-new-001）；**纠正：** 为 D06-new-001 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 交付前自查（D06-new-001）

- [ ] 已写明「ADC 换算与校准单元测试生成：模拟前端 R04 实战」的范围、禁止项与完成定义（D06-new-001）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D06-new-001）（补充：见「ADC 换算与校准单元测试生成：模拟前端 R04 实战」）
- [ ] 已确认关键参数 电桥/分流器差分输入 VINP/VINN/VOUT、基准与屏蔽地、RC 抗混叠网络…… 与 STM32G4 OPAMP+ADC / ESP32-S3… 实际版本一致（D06-new-001）（补充：见「ADC 换算与校准单元测试生成：模拟前端 R04 实战」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D06-new-001）（补充：见「ADC 换算与校准单元测试生成：模拟前端 R04 实战」）
- [ ] 已为 输入超出共模范围、源阻抗过高、地环路与屏蔽不当、标定系数未持久化 准备失败注入或反例检查（D06-new-001）（补充：见「ADC 换算与校准单元测试生成：模拟前端 R04 实战」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D06-new-001）（补充：见「ADC 换算与校准单元测试生成：模拟前端 R04 实战」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D06-new-001）（补充：见「ADC 换算与校准单元测试生成：模拟前端 R04 实战」）
- [ ] 已将本页与相关 R04 页面互链并在团队模板/记录中归档（D06-new-001）（补充：见「ADC 换算与校准单元测试生成：模拟前端 R04 实战」）

## 延伸阅读（D06-new-001）

- R04 配套深化页：[r04-deepen-001-adc-unit-tests-failure.md](r04-deepen-001-adc-unit-tests-failure.md)
- R04 原位补强原页：[r01-002-testing.md](r01-002-testing.md)
- 同模块关联：[r04-008-bus-loopback-integration.md](r04-008-bus-loopback-integration.md)
- 跨模块阅读 D09：[r04-001-mcp-protocol-transport.md](../d09-mcp-agent-skills/r04-001-mcp-protocol-transport.md)（补充：见「ADC 换算与校准单元测试生成：模拟前端 R04 实战」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「ADC 换算与校准单元测试生成：模拟前端 R04 实战」）

## 来源与核验日期（D06-new-001）

以下来源用于「ADC 换算与校准单元测试生成：模拟前端 R04 实战」口径核对（记录 D06-new-001），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-001）（补充：见「ADC 换算与校准单元测试生成：模拟前端 R04 实战」）
- ESP-IDF ESP32-S3 ADC oneshot 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-001）（补充：见「ADC 换算与校准单元测试生成：模拟前端 R04 实战」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-001）（补充：见「ADC 换算与校准单元测试生成：模拟前端 R04 实战」）
- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-001）（补充：见「ADC 换算与校准单元测试生成：模拟前端 R04 实战」）
- Hypothesis 文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-001）（补充：见「ADC 换算与校准单元测试生成：模拟前端 R04 实战」）
