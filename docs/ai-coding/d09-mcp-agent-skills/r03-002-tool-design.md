---
title: "工具描述与参数 schema：R03 总线场景实战"
description: "写出机器可读的 schema、错误码与幂等语义；围绕 I2C 总线卡死检测与 9 脉冲恢复（ESP32-S3 / STM32G4 / RP2040）给出步骤、模板、反例与验收证据（第2层 R03，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d09", "round/r03", "MCP/工具调用/Agent/Skills", "新写"]
category: AI 辅助开发
round: R03
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "ESP-IDF ESP32-S3 I2C 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF v5.5 ESP32-S3 gpio_reg.h · https://github.com/espressif/esp-idf/blob/v5.5/components/soc/esp32s3/register/soc/gpio_reg.h · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "NXP UM10204 I2C-bus specification · https://www.nxp.com/docs/en/user-guide/UM10204.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Model Context Protocol 规范 · https://modelcontextprotocol.io/specification · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "MCP 安全指南 · https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 工具描述与参数 schema：R03 总线场景实战

本页解决「工具描述与参数 schema：R03 总线场景实战」中的具体环节——「写出机器可读的 schema、错误码与幂等语义；围绕 I2C 总线卡死检测与 9 脉冲恢复…」，所有建议都落到命令、表格、代码块或检查项上。 本页锚点：SDA/SCL 上拉 4.7 kΩ，注明用于恢复的 GPIO 编号与开漏模式要求；检测 SDA 持续低电平 >5 ms 触发恢复，输出 9…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「模拟从机在 ACK 后拉低 SDA，验证 9 脉冲后总线释放并可重新通信…」为准（核验日期 2026-12-16，记录 D09-new-002）。

## 本页锚点与事实参数（D09-new-002）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 / STM32G4 / RP2040（I2C 总线卡死检测与 9 脉冲恢复） · 记录 D09-new-002 |
| 主题焦点 | 写出机器可读的 schema、错误码与幂等语义；围绕 I2C 总线卡死检测与 9 脉冲恢复（ESP32-S3 / STM32G4 / RP2040）给出步骤、模板、反例与验收证据 · 记录 D09-new-002 |
| 关键参数/锚点 | SDA/SCL 上拉 4.7 kΩ，注明用于恢复的 GPIO 编号与开漏模式要求；检测 SDA 持续低电平 >5 ms 触发恢复，输出 9 个 ≤100 kHz 的 SCL 脉冲后发…；记录 D09-new-002 · 记录 D09-new-002 |
| 寄存器/事实/环境 | ESP32-S3 GPIO 矩阵与 I2C 控制器（GPIO_IN_REG 0x6000403C，GPIO_ENABLE_REG 0x60004020）；STM32G4 GPIOx_IDR 与 I2C_CR1…；手册依据：ESP32-S3 TRM 第 4 章 IO MUX and GPIO Matrix 与 I2C 控制器章节… · 记录 D09-new-002 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D09-new-002 |
| 验收指标 | 模拟从机在 ACK 后拉低 SDA，验证 9 脉冲后总线释放并可重新通信；注入恢复失败返回错误码而非死循环；证据可追溯到需求编号与官方手册章节（D09-new-002） · 记录 D09-new-002 |
| 适用版本/核验日期 | ESP32-S3 TRM 第 4 章 IO MUX and GPIO Matrix 与 I2C 控制器章节；ESP-IDF v5.5 gpio_reg.h（GPIO_IN_REG 偏移 0x3C…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D09-new-002 |

## 场景拆解与适用边界（D09-new-002）

页面 tool-design（D09-new-002）讨论的主题是「工具描述与参数 schema：R03 总线场景实战」。实际落地时，把 写出机器可读的 schema、错误码与幂等语义；围绕 I2C 总线卡死检测与 9 脉冲恢复（ESP32-S3… 写成任务卡与检查项，并让所有结论都能回到 ESP-IDF ESP32-S3 I2C 文档 的当前版本与日期。

实施时先记录基线：运行 idf.py set-target esp32s3 && idf.py build 保存退出码、输出摘要与时间；再按单变量原则执行 写出机器可读的 schema、错误码与幂等语义；围绕 I2C 总线卡死检测与 9 脉冲恢复（ESP32-S3…。若出现 推挽输出强拉总线导致短路、恢复后未重新初始化控制器、未检查 SDA 是否真正释放，停止叠加补丁，回到最小复现并对照官方来源修正（编号 tool-design）。

对 tool-design 的后续维护：关注 ESP-IDF ESP32-S3 I2C 文档 的版本更新与条款变化，定期检查 推挽输出强拉总线导致短路、恢复后未重新初始化控制器、未检查 SDA 是否真正释放 相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步相关模板（记录 D09-new-002）。

## 核心要点（D09-new-002）

1. **目标与边界。** 「工具描述与参数 schema：R03 总线场景实战」的目标不是堆叠术语，而是把「写出机器可读的 schema、错误码与幂等语义；围绕 I2C 总线卡死检测与 9 脉冲恢复…」变成可复跑的动作、参数与证据，默认只改允许目录。 本页的适用对象为 ESP32-S3 / STM32G4 / RP2040（I2C 总线卡死检测与 9 脉冲恢复），先对照 ESP32-S3 TRM 第 4 章 IO MUX and GPIO Matrix 与 I2C 控制器章节；ESP-IDF v5.5 gpio_reg.h（GPIO_IN_REG 偏移… 确认前提，再决定采用哪条命令、模板或规格（记录 D09-new-002）。 本页记录 D09-new-002 要求把「工具描述与参数 schema：R03 总线场景实战」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
2. **输入与上下文。** 为「工具描述与参数 schema：R03 总线场景实战」收集证据时优先给路径、章节号与版本：ESP-IDF ESP32-S3 I2C 文档 为主来源，ESP32-S3 GPIO 矩阵与 I2C 控制器（GPIO_IN_REG 0x6000403C，GPIO_ENABLE_REG 0x60004020）；STM32G4 GPIOx_IDR 与… 作为核对字段与反例来源。 与本页无关的内容如 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户数据 应裁剪或摘要成带路径的索引；长材料只保留与「写出机器可读的 schema、错误码与幂等语义；围绕 I2C 总线卡死检测与 9 脉冲恢复…」直接相关的片段。 本页记录 D09-new-002 要求把「工具描述与参数 schema：R03 总线场景实战」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
3. **事实与参数。** 参数侧先记录 SDA/SCL 上拉 4.7 kΩ，注明用于恢复的 GPIO 编号与开漏模式要求；检测 SDA 持续低电平 >5 ms 触发恢复，输出 9 个 ≤100…；涉及寄存器或配置字段时按 ESP32-S3 GPIO 矩阵与 I2C 控制器（GPIO_IN_REG 0x6000403C，GPIO_ENABLE_REG 0x60004020）；STM32G4 GPIOx_IDR 与… 逐项核对复位值、写值、只读/写 1 清除属性与副作用（记录 D09-new-002）。 在本页场景下，先确认 ESP32-S3 TRM 第 4 章 IO MUX and GPIO Matrix 与 I2C 控制器章节；ESP-IDF v5.5 gpio_reg.h（GPIO_IN_REG 偏移… 与硬件/仓库实际版本一致，再引用 SDA/SCL 上拉 4.7 kΩ，注明用于恢复的 GPIO 编号与开漏模式要求；检测 SDA 持续低电平 >5 ms 触发恢复，输出 9 个 ≤100… 的数字、章节或条款；无法核验的项标注待上板/待手册核对（记录 D09-new-002）。 对于 D09-new-002，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D09-new-002）。
4. **执行与步骤。** 落地「工具描述与参数 schema：R03 总线场景实战」时先运行 `git diff --stat && idf.py set-target esp32s3 && idf.py build` 记录当前状态，再按单变量原则修改；每次修改后用 `idf.py set-target esp32s3 && idf.py build` 验证，失败则回到上一个可复现点。 改动范围与禁止项在任务开始前写明；配置、命令、diff 与输出摘要一起留档，保证另一位工程师在干净环境可复现「工具描述与参数 schema：R03 总线场景实战」的结果。 在 D09-new-002 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实。
5. **验证与证据。** 验证侧以 `idf.py set-target esp32s3 && idf.py build` 为主命令，记录 验收标准逐条可执行、证据映射覆盖 100%，关键寄存器与时序按 ESP32-S3 / STM32G4 / RP2040 官方手册核对并记录核验日期…，并注明未覆盖边界与需人工复核项；失败时保留原始失败日志与现场（记录 D09-new-002）。 验证结论按“通过/需复核/驳回”三态记录，附原始命令与日期；任何一步失败都不得用删除测试或关闭警告的方式变绿（记录 D09-new-002）。 本页记录 D09-new-002 要求把「工具描述与参数 schema：R03 总线场景实战」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
6. **风险与反例。** 最常见失误是把 推挽输出强拉总线导致短路、恢复后未重新初始化控制器、未检查 SDA 是否真正释放 当成小问题跳过，结果在 ESP32-S3 / STM32G4 / RP2040（I2C 总线卡死检测与 9 脉冲恢复） 上表现为间歇性故障、重复返工或无法复现的回归（记录 D09-new-002）。 反例：把 规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件 留到交付后再说；纠正方式是在任务卡与检查清单中前置该项，并指定证据位置与负责人（记录 D09-new-002）。 围绕 D09-new-002 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移。
7. **权限、合规与成本。** 执行「写出机器可读的 schema、错误码与幂等语义；围绕 I2C 总线卡死检测与 9 脉冲恢复…」时先确认工具权限档位、沙箱与可写范围；不确定的命令先只读/干跑，再决定是否放行。 把权限、脱敏与预算检查写入任务书和 hooks 门禁，任何一项未记录时不得进入自动执行阶段（记录 D09-new-002）。 对于 D09-new-002，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D09-new-002）。
8. **复盘与迁移。** 交付后在记录中写清「工具描述与参数 schema：R03 总线场景实战」的适用边界、写出机器可读的 schema、错误码与幂等语义；围绕 I2C 总线卡死检测与 9 脉冲恢复… 的遗留项与下次复查日期，并把有效做法回写到团队模板与检查清单。 跨工具或跨版本迁移前，把「写出机器可读的 schema、错误码与幂等语义；围绕 I2C 总线卡死检测与 9 脉冲恢复…」的规则、命令与验收项映射到新环境，逐项确认等价后再切换，保留旧方案回滚路径。 对于 D09-new-002，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D09-new-002）。

## MCP 配置与最小授权（D09-new-002）

```json
{
  "mcpServers": {
    "r03-bus-inspect-002": {
      "command": "python3",
      "args": ["mcp_bus_server.py", "--read-only", "--chip", "ESP32-S3 / STM32G4 /…"],
      "env": {"BUS_READONLY": "1"}
    }
  },
  "toolPolicy": {"allow": ["bus.read", "regs.get", "status.check"], "deny": ["regs.write", "flash.erase", "reset.hard"]},
  "verify": "idf.py set-target esp32s3 && idf.py build", "record": "D09-new-002"
}
```

| 工具/资源 | 权限 | 参数 schema 要点 | 审计与拒绝样例（D09-new-002） |
| --- | --- | --- | --- |
| bus.read | 只读 | chip, bus, address(7-bit) | 非法地址返回 E_INVALID_ARG |
| regs.get | 只读 | base, offset, width | 越界地址拒绝并记录 |
| regs.write | 默认拒绝 | 需人工审批与回滚 | 记录 D09-new-002 |

## 对照表与判定矩阵（D09-new-002）

| 检查维度 | 「工具描述与参数 schema：R03 总线场景实战」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D09-new-002） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 I2C 文档 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D09-new-002） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D09-new-002） |
| 风险样例 | 是否覆盖 推挽输出强拉总线导致短路、恢复后未重新初始化控制器、未检查 SDA… | 反例、日志或测试用例 | 记录 D09-new-002 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D09-new-002 |

## 常见误区与纠正（D09-new-002）

1. **误区（D09-new-002）：** 在「工具描述与参数 schema：R03 总线场景实战」中把「写出机器可读的 schema、错误码与幂等语义；围绕 I2C 总线卡死检测与 9…」当成口号，没有写成可执行验收标准（D09-new-002）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 模拟从机在 ACK 后拉低 SDA，验证 9 脉冲后总线释放并可重新通信…，留档输出与未覆盖边界。
2. **误区（D09-new-002）：** 处理「工具描述与参数 schema：R03 总线场景实战」时忽略 推挽输出强拉总线导致短路、恢复后未重新初始化控制器、未检查 SDA… 的触发条件，只按顺利路径测试（D09-new-002）；**纠正：** 为 D09-new-002 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D09-new-002）：** 撰写「工具描述与参数 schema：R03 总线场景实战」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 I2C 文档（D09-new-002）；**纠正：** 回到 D09-new-002 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D09-new-002）：** 推进「工具描述与参数 schema：R03 总线场景实战」时放任范围扩张、密钥进入上下文或无关文件被改写（D09-new-002）；**纠正：** 对 D09-new-002 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D09-new-002）：** 交付「工具描述与参数 schema：R03 总线场景实战」时只记录成功结果，不保存失败尝试、耗时与成本口径（D09-new-002）；**纠正：** 为 D09-new-002 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 检查清单（D09-new-002）

- [ ] 已写明「工具描述与参数 schema：R03 总线场景实战」的范围、禁止项与完成定义（D09-new-002）
- [ ] 已核对 ESP-IDF ESP32-S3 I2C 文档 的版本/章节并记录核验日期 2026-12-16（D09-new-002）
- [ ] 已确认关键参数 SDA/SCL 上拉 4.7 kΩ，注明用于恢复的 GPIO 编号与开漏模式要求；检测… 与 ESP32-S3 / STM32G4 / RP2040（I2C… 实际版本一致（D09-new-002）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D09-new-002）
- [ ] 已为 推挽输出强拉总线导致短路、恢复后未重新初始化控制器、未检查 SDA… 准备失败注入或反例检查（D09-new-002）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D09-new-002）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D09-new-002）
- [ ] 已将本页与相关 R03 页面互链并在团队模板/记录中归档（D09-new-002）

## 延伸阅读（D09-new-002）

- R03 配套深化页：[r03-deepen-002-tool-design-cross-tool.md](r03-deepen-002-tool-design-cross-tool.md)
- 同模块关联：[r03-003-min-auth.md](r03-003-min-auth.md)
- 跨模块阅读 D12：[r03-001-token-budget.md](../d12-cost-quota/r03-001-token-budget.md)（记录 D09-new-002）
- 专栏入口：[index.mdx](../index.mdx)（记录 D09-new-002）

## 资料来源与核验（D09-new-002）

以下来源用于「工具描述与参数 schema：R03 总线场景实战」口径核对（记录 D09-new-002），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 I2C 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-new-002）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-new-002）
- ESP-IDF v5.5 ESP32-S3 gpio_reg.h：[https://github.com/espressif/esp-idf/blob/v5.5/components/soc/esp32s3/register/soc/gpio_reg.h](https://github.com/espressif/esp-idf/blob/v5.5/components/soc/esp32s3/register/soc/gpio_reg.h)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-new-002）
- NXP UM10204 I2C-bus specification：[https://www.nxp.com/docs/en/user-guide/UM10204.pdf](https://www.nxp.com/docs/en/user-guide/UM10204.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-new-002）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-new-002）
- MCP 安全指南：[https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices](https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-new-002）
