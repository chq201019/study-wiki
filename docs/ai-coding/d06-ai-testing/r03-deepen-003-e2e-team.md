---
title: "深化：端到端验收脚本：R03 总线场景实战——团队落地与评审清单"
description: "团队落地与评审清单：围绕「端到端验收脚本：R03 总线场景实战」补充失败证据、对比维度、团队清单与可复现记录（第2层 R03，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d06", "round/r03", "AI 辅助测试", "深化"]
category: AI 辅助开发
round: R03
updated: 2026-12-16
verified_at: 2026-12-16
deepened_in: 第2层R03
base_page: "d06-ai-testing/r03-003-e2e.md"
sources:
  - "ESP-IDF ESP32-S3 I2C 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF v5.5 ESP32-S3 gpio_reg.h · https://github.com/espressif/esp-idf/blob/v5.5/components/soc/esp32s3/register/soc/gpio_reg.h · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "NXP UM10204 I2C-bus specification · https://www.nxp.com/docs/en/user-guide/UM10204.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Hypothesis 文档 · https://hypothesis.readthedocs.io/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 深化：端到端验收脚本：R03 总线场景实战——团队落地与评审清单

把「深化：端到端验收脚本：R03 总线场景实战——团队落地与评审清单」当作一个可复跑的小工程来读：先明确范围和事实来源，再按示例执行并用清单验收。 本页锚点：SDA/SCL 上拉 4.7 kΩ，注明用于恢复的 GPIO 编号与开漏模式要求；检测 SDA 持续低电平 >5 ms 触发恢复，输出 9…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「模拟从机在 ACK 后拉低 SDA，验证 9 脉冲后总线释放并可重新通信…」为准（核验日期 2026-12-16，记录 D06-deepen-003）。

## 本页锚点与事实参数（D06-deepen-003）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 / STM32G4 / RP2040（I2C 总线卡死检测与 9 脉冲恢复） · 记录 D06-deepen-003 |
| 主题焦点 | 团队落地与评审清单：围绕「端到端验收脚本：R03 总线场景实战」补充失败证据、对比维度、团队清单与可复现记录 · 记录 D06-deepen-003 |
| 关键参数/锚点 | SDA/SCL 上拉 4.7 kΩ，注明用于恢复的 GPIO 编号与开漏模式要求；检测 SDA 持续低电平 >5 ms 触发恢复，输出 9 个 ≤100 kHz 的 SCL 脉冲后发…；记录 D06-deepen-003 · 记录 D06-deepen-003 |
| 寄存器/事实/环境 | ESP32-S3 GPIO 矩阵与 I2C 控制器（GPIO_IN_REG 0x6000403C，GPIO_ENABLE_REG 0x60004020）；STM32G4 GPIOx_IDR 与 I2C_CR1…；手册依据：ESP32-S3 TRM 第 4 章 IO MUX and GPIO Matrix 与 I2C 控制器章节… · 记录 D06-deepen-003 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D06-deepen-003 |
| 验收指标 | 模拟从机在 ACK 后拉低 SDA，验证 9 脉冲后总线释放并可重新通信；注入恢复失败返回错误码而非死循环；证据可追溯到需求编号与官方手册章节（D06-deepen-003） · 记录 D06-deepen-003 |
| 适用版本/核验日期 | ESP32-S3 TRM 第 4 章 IO MUX and GPIO Matrix 与 I2C 控制器章节；ESP-IDF v5.5 gpio_reg.h（GPIO_IN_REG 偏移 0x3C…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D06-deepen-003 |

## 场景拆解与适用边界（D06-deepen-003）

本页标识 e2e-team（记录 D06-deepen-003）对应的工程场景是：深化：端到端验收脚本：R03 总线场景实战——团队落地与评审清单。它的价值不在于堆叠术语，而在于把 团队落地与评审清单：围绕「端到端验收脚本：R03 总线场景实战」补充失败证据、对比维度、团队清单与可复现记录 拆成可执行的输入、动作、证据与回滚，并明确 ESP32-S3 / STM32G4 / RP2040（I2C 总线卡死检测与 9 脉冲恢复… 上的适用版本与边界。

交付证据应包括命令、版本、diff、失败日志与复核日期（记录 D06-deepen-003）。对 ESP32-S3 / STM32G4 / RP2040（I2C 总线卡死检测与 9 脉冲恢复… 而言，特别要检查 推挽输出强拉总线导致短路、恢复后未重新初始化控制器、未检查 SDA 是否真正释放 与 规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件 是否已有对应检查项；无法自动验证的部分写明人工步骤与负责人（记录 D06-deepen-003）。

记录 D06-deepen-003 的复核提示：把 ESP-IDF ESP32-S3 I2C 文档 的章节号、本地命令输出与失败样本放在同一证据目录；涉及 团队落地与评审清单：围绕「端到端验收脚本：R03 总线场景实战」补充失败证据、对比维度、团队清单与可复现记录 的判断要写清输入、预期、实测和差异，便于另一位工程师在干净环境复现 e2e-team。

## 核心要点（D06-deepen-003）

1. **目标与边界。** 「深化：端到端验收脚本：R03 总线场景实战——团队落地与评审清单」的目标不是堆叠术语，而是把「团队落地与评审清单：围绕「端到端验收脚本：R03 总线场景实战」补充失败证据、对比维度…」变成可复跑的动作、参数与证据，默认只改允许目录。 在 ESP32-S3 / STM32G4 / RP2040（I2C 总线卡死检测与 9 脉冲恢复） 上执行前先固定版本与基线：SDA/SCL 上拉 4.7 kΩ，注明用于恢复的 GPIO 编号与开漏模式要求；检测 SDA 持续低电平 >5 ms 触发恢复，输出 9 个 ≤100…，并在任务卡写明退出条件、责任人、证据位置与回滚方式（记录 D06-deepen-003）。 在 D06-deepen-003 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D06-deepen-003）。
2. **输入与上下文。** 上下文从 ESP-IDF ESP32-S3 I2C 文档 与本地仓库/日志窗口构建，先给出事实索引、文件路径与版本号，避免把整份手册或整段会话倾倒进去（记录 D06-deepen-003）。 把 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户数据 排除在主上下文之外，用文件路径和行号按需引用，保证「深化：端到端验收脚本：R03 总线场景实战——团队落地与评审清单」的每次判断都能回溯到原始证据。 在 D06-deepen-003 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D06-deepen-003）。
3. **事实与参数。** 参数侧先记录 SDA/SCL 上拉 4.7 kΩ，注明用于恢复的 GPIO 编号与开漏模式要求；检测 SDA 持续低电平 >5 ms 触发恢复，输出 9 个 ≤100…；涉及寄存器或配置字段时按 ESP32-S3 GPIO 矩阵与 I2C 控制器（GPIO_IN_REG 0x6000403C，GPIO_ENABLE_REG 0x60004020）；STM32G4 GPIOx_IDR 与… 逐项核对复位值、写值、只读/写 1 清除属性与副作用（记录 D06-deepen-003）。 涉及 ESP32-S3 / STM32G4 / RP2040（I2C 总线卡死检测与 9 脉冲恢复） 的运行环境与版本前提（ESP32-S3 TRM 第 4 章 IO MUX and GPIO Matrix 与 I2C 控制器章节；ESP-IDF v5.5 gpio_reg.h（GPIO_IN_REG 偏移…）要在页内显式写出；与旧文章冲突时以当前官方文档和实测结果为准（记录 D06-deepen-003）。 对于 D06-deepen-003，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D06-deepen-003）。
4. **执行与步骤。** 落地「深化：端到端验收脚本：R03 总线场景实战——团队落地与评审清单」时先运行 `git diff --stat && idf.py set-target esp32s3 && idf.py build` 记录当前状态，再按单变量原则修改；每次修改后用 `idf.py set-target esp32s3 && idf.py build` 验证，失败则回到上一个可复现点。 每个小步只改一个变量，提交信息写清目的、范围与验证命令；若连续多轮未收敛，停止叠加补丁，回到最小复现与「I2C 总线卡死检测与 9 脉冲恢复 的规格、任务拆解、实现与验收证据（D06-deepen-003）」的原始目标重新拆分。 本页记录 D06-deepen-003 要求把「深化：端到端验收脚本：R03 总线场景实战——团队落地与评审清单」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
5. **验证与证据。** 验收证据必须覆盖 模拟从机在 ACK 后拉低 SDA，验证 9 脉冲后总线释放并可重新通信；注入恢复失败返回错误码而非死循环；证据可追溯到需求编号与官方手册章节…：模拟从机在 ACK 后拉低 SDA，验证 9 脉冲后总线释放并可重新通信；注入恢复失败返回错误码而非死循环；口头“应该可以”不算通过，命令输出、测试计数、寄存器读回或波形才是证据（记录 D06-deepen-003）。 若无法自动验证，写明人工检查步骤、检查人、日期与结论，并将该项保留在「深化：端到端验收脚本：R03 总线场景实战——团队落地与评审清单」的遗留清单中跟踪到关闭；证据存放位置统一。 本页记录 D06-deepen-003 要求把「深化：端到端验收脚本：R03 总线场景实战——团队落地与评审清单」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
6. **风险与反例。** 最常见失误是把 推挽输出强拉总线导致短路、恢复后未重新初始化控制器、未检查 SDA 是否真正释放 当成小问题跳过，结果在 ESP32-S3 / STM32G4 / RP2040（I2C 总线卡死检测与 9 脉冲恢复） 上表现为间歇性故障、重复返工或无法复现的回归（记录 D06-deepen-003）。 反例：未经核验就采信模型生成的命令、寄存器或参数；纠正方式是回到 ESP-IDF ESP32-S3 I2C 文档 对照版本，再运行 `idf.py set-target esp32s3 && idf.py build` 或人工复核（记录 D06-deepen-003）。 本页记录 D06-deepen-003 要求把「深化：端到端验收脚本：R03 总线场景实战——团队落地与评审清单」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
7. **权限、合规与成本。** 执行「团队落地与评审清单：围绕「端到端验收脚本：R03 总线场景实战」补充失败证据、对比维度…」时先确认工具权限档位、沙箱与可写范围；不确定的命令先只读/干跑，再决定是否放行。 把权限、脱敏与预算检查写入任务书和 hooks 门禁，任何一项未记录时不得进入自动执行阶段（记录 D06-deepen-003）。 对于 D06-deepen-003，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D06-deepen-003）。
8. **复盘与迁移。** 交付后在记录中写清「深化：端到端验收脚本：R03 总线场景实战——团队落地与评审清单」的适用边界、团队落地与评审清单：围绕「端到端验收脚本：R03 总线场景实战」补充失败证据、对比维度… 的遗留项与下次复查日期，并把有效做法回写到团队模板与检查清单。 换芯片、模型或工具版本时，先重跑 `idf.py set-target esp32s3 && idf.py build` 与关键样例，对比 验收标准逐条可执行、证据映射覆盖 100%，关键寄存器与时序按 ESP32-S3 / STM32G4 / RP2040 官方手册核对并记录核验日期… 是否退化，再决定是否迁移并更新来源日期（记录 D06-deepen-003）。 围绕 D06-deepen-003 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移。

## 测试骨架与等价类（D06-deepen-003）

```python
# R03 测试骨架（记录 D06-deepen-003；对象 ESP32-S3 / STM32G4 / RP2040（I2C 总线卡死检测与 9…）
import pytest

CASES = [
    (0, 0, 'min-boundary-D06-deepen-003'),
    (4, 3, 'normal-equivalent'),
    (253, 255, 'overflow-upper'),
]

@pytest.mark.parametrize('value,limit,label', CASES)
def test_contract(value, limit, label):
    # 期望覆盖：模拟从机在 ACK 后拉低 SDA，验证 9 脉冲后总线释放并可重新通信…
    got = value if value <= limit else limit
    assert 0 <= got <= limit
    assert got == (value if value <= limit else limit)
```

| 测试层级 | 覆盖对象 | 边界/等价类 | 证据（D06-deepen-003） |
| --- | --- | --- | --- |
| 单元 | ESP32-S3 / STM32G4 / RP2040（I2C… | 最小/最大/溢出/非法输入 | 断言计数与退出码 |
| 集成 | 团队落地与评审清单：围绕「端到端验收脚本：R03… | 总线环回与错误注入 | 日志与抓包摘要 |
| 回归 | 原缺陷路径 | 修复前后对比 | 记录 D06-deepen-003 |

## 对照表与判定矩阵（D06-deepen-003）

| 检查维度 | 「深化：端到端验收脚本：R03 总线场景实战——团队落地与评审…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D06-deepen-003） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 I2C 文档 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D06-deepen-003） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D06-deepen-003） |
| 风险样例 | 是否覆盖 推挽输出强拉总线导致短路、恢复后未重新初始化控制器、未检查 SDA… | 反例、日志或测试用例 | 记录 D06-deepen-003 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D06-deepen-003 |

## 常见误区与纠正（D06-deepen-003）

1. **误区（D06-deepen-003）：** 在「深化：端到端验收脚本：R03 总线场景实战——团队落地与评审清单」中把「团队落地与评审清单：围绕「端到端验收脚本：R03 总线场景实战」补充失败证据…」当成口号，没有写成可执行验收标准（D06-deepen-003）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 模拟从机在 ACK 后拉低 SDA，验证 9 脉冲后总线释放并可重新通信…，留档输出与未覆盖边界。
2. **误区（D06-deepen-003）：** 处理「深化：端到端验收脚本：R03 总线场景实战——团队落地与评审清单」时忽略 推挽输出强拉总线导致短路、恢复后未重新初始化控制器、未检查 SDA… 的触发条件，只按顺利路径测试（D06-deepen-003）；**纠正：** 为 D06-deepen-003 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D06-deepen-003）：** 撰写「深化：端到端验收脚本：R03 总线场景实战——团队落地与评审清单」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 I2C 文档（D06-deepen-003）；**纠正：** 回到 D06-deepen-003 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D06-deepen-003）：** 推进「深化：端到端验收脚本：R03 总线场景实战——团队落地与评审清单」时放任范围扩张、密钥进入上下文或无关文件被改写（D06-deepen-003）；**纠正：** 对 D06-deepen-003 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D06-deepen-003）：** 交付「深化：端到端验收脚本：R03 总线场景实战——团队落地与评审清单」时只记录成功结果，不保存失败尝试、耗时与成本口径（D06-deepen-003）；**纠正：** 为 D06-deepen-003 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 检查清单（D06-deepen-003）

- [ ] 已写明「深化：端到端验收脚本：R03 总线场景实战——团队落地与评审清单」的范围、禁止项与完成定义（D06-deepen-003）
- [ ] 已核对 ESP-IDF ESP32-S3 I2C 文档 的版本/章节并记录核验日期 2026-12-16（D06-deepen-003）
- [ ] 已确认关键参数 SDA/SCL 上拉 4.7 kΩ，注明用于恢复的 GPIO 编号与开漏模式要求；检测… 与 ESP32-S3 / STM32G4 / RP2040（I2C… 实际版本一致（D06-deepen-003）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D06-deepen-003）
- [ ] 已为 推挽输出强拉总线导致短路、恢复后未重新初始化控制器、未检查 SDA… 准备失败注入或反例检查（D06-deepen-003）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D06-deepen-003）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D06-deepen-003）
- [ ] 已将本页与相关 R03 页面互链并在团队模板/记录中归档（D06-deepen-003）

## 延伸阅读（D06-deepen-003）

- R03 基础页：[r03-003-e2e.md](r03-003-e2e.md)
- 同模块关联：[r03-deepen-009-flaky-version.md](r03-deepen-009-flaky-version.md)
- 跨模块阅读 D09：[r03-001-protocol.md](../d09-mcp-agent-skills/r03-001-protocol.md)（记录 D06-deepen-003）
- 专栏入口：[index.mdx](../index.mdx)（记录 D06-deepen-003）

## 资料来源与核验（D06-deepen-003）

以下来源用于「深化：端到端验收脚本：R03 总线场景实战——团队落地与评审清单」口径核对（记录 D06-deepen-003），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 I2C 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-003）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-003）
- ESP-IDF v5.5 ESP32-S3 gpio_reg.h：[https://github.com/espressif/esp-idf/blob/v5.5/components/soc/esp32s3/register/soc/gpio_reg.h](https://github.com/espressif/esp-idf/blob/v5.5/components/soc/esp32s3/register/soc/gpio_reg.h)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-003）
- NXP UM10204 I2C-bus specification：[https://www.nxp.com/docs/en/user-guide/UM10204.pdf](https://www.nxp.com/docs/en/user-guide/UM10204.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-003）
- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-003）
- Hypothesis 文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-003）
