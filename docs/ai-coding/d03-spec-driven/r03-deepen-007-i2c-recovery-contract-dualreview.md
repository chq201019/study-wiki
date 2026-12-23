---
title: "深化：I2C 总线卡死检测与 9 脉冲恢复接口契约规格——双模型复核与差异记录"
description: "双模型复核与差异记录：围绕「I2C 总线卡死检测与 9 脉冲恢复接口契约规格：总线驱动规格与验收」补规格变更、验收证据、追踪矩阵与反例（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d03", "规格驱动开发"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d03-spec-driven/r03-007-i2c-recovery-contract.md"
manual_ref: "ESP32-S3 TRM 第 4 章 IO MUX and GPIO Matrix 与 I2C 控制器章节；ESP-IDF v5.5 gpio_reg.h（GPIO_IN_REG 偏移 0x3C，GPIO_ENABLE_REG 偏移 0x20）与 i2c_reg.h；STM32G4 RM0440 GPIO/I2C 章节"
sources:
  - "ESP-IDF ESP32-S3 I2C 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF v5.5 ESP32-S3 gpio_reg.h · https://github.com/espressif/esp-idf/blob/v5.5/components/soc/esp32s3/register/soc/gpio_reg.h · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "NXP UM10204 I2C-bus specification · https://www.nxp.com/docs/en/user-guide/UM10204.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ADR 官方索引 · https://adr.github.io/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Gherkin 参考 · https://cucumber.io/docs/gherkin/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# I2C 总线卡死检测与 9 脉冲恢复接口契约规格——双模型复核与差异记录

围绕「深化：I2C 总线卡死检测与 9 脉冲恢复接口契约规格——双模型复核与差异记录」，下面给出可直接复用的输入、示例、核对表与验收口径，核心焦点是「双模型复核与差异记录：围绕「I2C 总线卡死检测与 9 脉冲恢复接口契约规格：…」。本页锚点：SDA/SCL 上拉 4.7 kΩ，注明用于恢复的 GPIO 编号与开漏模式要求；检测 SDA 持续低电平 >5 ms 触发恢复，输出 9…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「模拟从机在 ACK 后拉低 SDA，验证 9 脉冲后总线释放并可重新通信…」为准（核验日期 2026-12-16，记录 D03-deepen-007）。

## 本页事实速查（D03-deepen-007）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 / STM32G4 / RP2040（I2C 总线卡死检测与 9 脉冲恢复） · 记录 D03-deepen-007 |
| 主题焦点 | 双模型复核与差异记录：围绕「I2C 总线卡死检测与 9 脉冲恢复接口契约规格：总线驱动规格与验收」补规格变更、验收证据、追踪矩阵与反例 · 记录 D03-deepen-007 |
| 关键参数/锚点 | SDA/SCL 上拉 4.7 kΩ，注明用于恢复的 GPIO 编号与开漏模式要求；检测 SDA 持续低电平 >5 ms 触发恢复，输出 9 个 ≤100 kHz 的 SCL 脉冲后发…；记录 D03-deepen-007 · 记录 D03-deepen-007 |
| 寄存器/事实/环境 | ESP32-S3 GPIO 矩阵与 I2C 控制器（GPIO_IN_REG 0x6000403C，GPIO_ENABLE_REG 0x60004020）；STM32G4 GPIOx_IDR 与 I2C_CR1…；手册依据：ESP32-S3 TRM 第 4 章 IO MUX and GPIO Matrix 与 I2C 控制器章节… · 记录 D03-deepen-007 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D03-deepen-007 |
| 验收指标 | 模拟从机在 ACK 后拉低 SDA，验证 9 脉冲后总线释放并可重新通信；注入恢复失败返回错误码而非死循环；证据可追溯到需求编号与官方手册章节（D03-deepen-007） · 记录 D03-deepen-007 |
| 适用版本/核验日期 | ESP32-S3 TRM 第 4 章 IO MUX and GPIO Matrix 与 I2C 控制器章节；ESP-IDF v5.5 gpio_reg.h（GPIO_IN_REG 偏移 0x3C…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D03-deepen-007 |

## 场景拆解与适用边界（D03-deepen-007）

在标识 i2c-recovery-contract-dualreview 的记录中，我们围绕「深化：I2C 总线卡死检测与 9 脉冲恢复接口契约规格——双模型复核与差异记录」给出一条可复跑路径：先固定 ESP32-S3 / STM32G4 / RP2040（I2C 总线卡死检测与 9 脉冲恢复… 的版本，再把双模型复核与差异记录：围绕「I2C 总线卡死检测与 9 脉冲恢复接口契约规格：… 拆成最小步骤，最后用证据表判断通过还是驳回。

本页 i2c-recovery-contract-dualreview 强调证据层级：编译通过不等于测试通过，主机模型通过更不等于上板通过；涉及双模型复核与差异记录：围绕「I2C 总线卡死检测与 9 脉冲恢复接口契约规格：… 的寄存器、时序或电气参数必须回到 ESP-IDF ESP32-S3 I2C 文档核对并标注验证方式（记录 D03-deepen-007）。

对 i2c-recovery-contract-dualreview 的后续维护：关注 ESP-IDF ESP32-S3 I2C 文档的版本更新与条款变化，定期检查推挽输出强拉总线导致短路、恢复后未重新初始化控制器、未检查 SDA 是否真正释放相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步相关模板（记录 D03-deepen-007）。

## 关键要点与操作口径（D03-deepen-007）

1. **目标与边界。** 围绕「深化：I2C 总线卡死检测与 9 脉冲恢复接口契约规格——双模型复核与差异记录」，本页把「双模型复核与差异记录：围绕「I2C 总线卡死检测与 9 脉冲恢复接口契约规格：…」落成可检查的输入、动作、产物与验收四段闭环，范围限定在 I2C 总线卡死检测与 9 脉冲恢复的规格、任务拆解、实现与验收证据（D03-deepen-007），不顺手改写无关模块。在 ESP32-S3 / STM32G4 / RP2040（I2C 总线卡死检测与 9 脉冲恢复） 上执行前先固定版本与基线：SDA/SCL 上拉 4.7 kΩ，注明用于恢复的 GPIO 编号与开漏模式要求；检测 SDA 持续低电平 >5 ms 触发恢复，输出 9 个 ≤100…，并在任务卡写明退出条件、责任人、证据位置与回滚方式（记录 D03-deepen-007）。本页记录 D03-deepen-007 要求把「深化：I2C 总线卡死检测与 9 脉冲恢复接口契约规格——双模型复核与差异记录」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
2. **输入与上下文。** 上下文从 ESP-IDF ESP32-S3 I2C 文档与本地仓库/日志窗口构建，先给出事实索引、文件路径与版本号，避免把整份手册或整段会话倾倒进去（记录 D03-deepen-007）。与本页无关的内容如未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户数据应裁剪或摘要成带路径的索引；长材料只保留与「双模型复核与差异记录：围绕「I2C 总线卡死检测与 9 脉冲恢复接口契约规格：…」直接相关的片段。对于 D03-deepen-007，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核。
3. **事实与参数。** 本页涉及的事实字段包括 SDA/SCL 上拉 4.7 kΩ，注明用于恢复的 GPIO 编号与开漏模式要求；检测 SDA 持续低电平 >5 ms 触发恢复，输出 9 个 ≤100… 与 ESP32-S3 GPIO 矩阵与 I2C 控制器（GPIO_IN_REG 0x6000403C，GPIO_ENABLE_REG 0x60004020）；STM32G4 GPIOx_IDR 与…；引用官方文档时保留章节、版本、URL 与核验日期 2026-12-16（记录 D03-deepen-007）。在本页场景下，先确认 ESP32-S3 TRM 第 4 章 IO MUX and GPIO Matrix 与 I2C 控制器章节；ESP-IDF v5.5 gpio_reg.h（GPIO_IN_REG 偏移… 与硬件/仓库实际版本一致，再引用 SDA/SCL 上拉 4.7 kΩ，注明用于恢复的 GPIO 编号与开漏模式要求；检测 SDA 持续低电平 >5 ms 触发恢复，输出 9 个 ≤100… 的数字、章节或条款；无法核验的项标注待上板/待手册核对（记录 D03-deepen-007）。围绕 D03-deepen-007 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D03-deepen-007）。
4. **执行与步骤。** 落地「深化：I2C 总线卡死检测与 9 脉冲恢复接口契约规格——双模型复核与差异记录」时先运行 `git diff --stat && idf.py set-target esp32s3 && idf.py build` 记录当前状态，再按单变量原则修改；每次修改后用 `idf.py set-target esp32s3 && idf.py build` 验证，失败则回到上一个可复现点。每个小步只改一个变量，提交信息写清目的、范围与验证命令；若连续多轮未收敛，停止叠加补丁，回到最小复现与「I2C 总线卡死检测与 9 脉冲恢复的规格、任务拆解、实现与验收证据（D03-deepen-007）」的原始目标重新拆分。本页记录 D03-deepen-007 要求把「深化：I2C 总线卡死检测与 9 脉冲恢复接口契约规格——双模型复核与差异记录」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
5. **验证与证据。** 验证侧以 `idf.py set-target esp32s3 && idf.py build` 为主命令，记录验收标准逐条可执行、证据映射覆盖 100%，关键寄存器与时序按 ESP32-S3 / STM32G4 / RP2040 官方手册核对并记录核验日期…，并注明未覆盖边界与需人工复核项；失败时保留原始失败日志与现场（记录 D03-deepen-007）。若无法自动验证，写明人工检查步骤、检查人、日期与结论，并将该项保留在「深化：I2C 总线卡死检测与 9 脉冲恢复接口契约规格——双模型复核与差异记录」的遗留清单中跟踪到关闭；证据存放位置统一。围绕 D03-deepen-007 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D03-deepen-007）。
6. **风险与反例。** 最常见失误是把推挽输出强拉总线导致短路、恢复后未重新初始化控制器、未检查 SDA 是否真正释放当成小问题跳过，结果在 ESP32-S3 / STM32G4 / RP2040（I2C 总线卡死检测与 9 脉冲恢复） 上表现为间歇性故障、重复返工或无法复现的回归（记录 D03-deepen-007）。反例：只改代码不补验证，或为了让结果变绿而删测试/削弱断言；纠正方式是恢复失败现场，并针对「双模型复核与差异记录：围绕「I2C 总线卡死检测与 9 脉冲恢复接口契约规格：…」补一条回归用例。在 D03-deepen-007 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实。
7. **权限、合规与成本。** 安全边界要先于效率设置：本页任务只允许访问完成「双模型复核与差异记录：围绕「I2C 总线卡死检测与 9 脉冲恢复接口契约规格：…」所需的文件与端点，其他网络与外发默认拒绝，并留下审批记录。数据侧注意：规格、日志与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；规则文件、提示词、提交信息与日志中都不应出现密钥、令牌或未脱敏的客户数据（记录 D03-deepen-007）。本页记录 D03-deepen-007 要求把「深化：I2C 总线卡死检测与 9 脉冲恢复接口契约规格——双模型复核与差异记录」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
8. **复盘与迁移。** 将本页的规格 YAML/Markdown、命令输出、测试计数、上板日志或波形（I2C 总线卡死检测与 9 脉冲恢复） 归档到约定位置，字段包含命令、版本、日期、结论与遗留项，供下次任务开始前先读（记录 D03-deepen-007）。跨工具或跨版本迁移前，把「双模型复核与差异记录：围绕「I2C 总线卡死检测与 9 脉冲恢复接口契约规格：…」的规则、命令与验收项映射到新环境，逐项确认等价后再切换，保留旧方案回滚路径。本页记录 D03-deepen-007 要求把「深化：I2C 总线卡死检测与 9 脉冲恢复接口契约规格——双模型复核与差异记录」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。

## 规格模板（D03-deepen-007）

```yaml
#  接口契约（记录 D03-deepen-007）：深化：I2C 总线卡死检测与 9 脉冲恢复 接口契约规格——双模型复核与差异记录
spec_id: 
interface:
  chip: "ESP32-S3 / STM32G4 / RP2040"
  pins: "SDA/SCL 上拉 4.7 kΩ，注明用于恢复的 GPIO 编号与开漏模式要求"
  registers: "ESP32-S3 GPIO 矩阵与 I2C 控制器（GPIO_IN_REG 0x6000403C，GPIO_ENABLE_REG…"
  manual_ref: "ESP32-S3 TRM 第 4 章 IO MUX and GPIO Matrix 与 I2C 控制器章节；ESP-IDF v5.5 gpio_reg.h（GPIO_IN_REG…"
  timing: "检测 SDA 持续低电平 >5 ms 触发恢复，输出 9 个 ≤100 kHz 的 SCL 脉冲后发 STOP，恢复超时…"
  error_contract:
    codes: [E_TIMEOUT, E_INVALID_ARG, E_BUSY, E_NACK, E_HW_FAULT]
    timeout_ms: 10
    retry: 3
acceptance:
  - id: AC-366
    given: "目标板、SDK 与手册版本已记录在 D03-deepen-007"
    when: "运行 idf.py set-target esp32s3 && idf.py build"
    then: "模拟从机在 ACK 后拉低 SDA，验证 9 脉冲后总线释放并可重新通信；注入恢复失败返回错误码而非死循环"
  - id: AC-367
    given: "注入 推挽输出强拉总线导致短路、恢复后未重新初始化控制器、未检查 SDA…"
    when: "重复执行 50 次并保存日志/波形"
    then: "失败可复现、返回约定错误码且修复后回归通过"
verify_plan: ["idf.py set-target esp32s3 && idf.py build", "对照 ESP32-S3 TRM 第 4 章 IO MUX and GPIO Matrix 与 I2C 控制器章节…"]
```

## Spec→Plan→Tasks→Implement→Verify 与手册核对（D03-deepen-007）

| 阶段 | 「深化：I2C 总线卡死检测与 9 脉冲恢复…」产物 | 记录 |
| --- | --- | --- |
| Spec | 规格对象：I2C 总线卡死检测与 9 脉冲恢复（ESP32-S3 / STM32G4 / RP2040），手册：ESP32-S3 TRM 第 4 章 IO MUX and GPIO Matrix 与 I2C 控制器章节；ESP-IDF… | 记录 D03-deepen-007 |
| Plan | 先核对 ESP32-S3 GPIO 矩阵与 I2C 控制器（GPIO_IN_REG 0x6000403C，GPIO_ENABLE_REG… 与官方章节/版本，无法核验标待上板/待手册核对 | 记录 D03-deepen-007 |
| Tasks | 拆成接线/寄存器/时序/测试 4 类小任务，验收命令 `idf.py set-target esp32s3 && idf.py build` | 记录 D03-deepen-007 |
| Implement | 仅改允许目录，保留 diff、失败日志与版本说明 | 记录 D03-deepen-007 |
| Verify | 模拟从机在 ACK 后拉低 SDA，验证 9 脉冲后总线释放并可重新通信…；人工复核推挽输出强拉总线导致短路、恢复后未重新初始化控制器… | 记录 D03-deepen-007 |

| 寄存器/引脚/时序项 | 官方手册章节与版本（2026-12-16 核对） |
| --- | --- |
| 引脚与复用 | SDA/SCL 上拉 4.7 kΩ，注明用于恢复的 GPIO 编号与开漏模式要求（D03-deepen-007） |
| 寄存器/地址/位域 | ESP32-S3 GPIO 矩阵与 I2C 控制器（GPIO_IN_REG 0x6000403C，GPIO_ENABLE_REG 0x60004020）；STM32G4 GPIOx_IDR 与 I2C_CR1；RP2040 IO_BANK0…（D03-deepen-007） |
| 时序约束 | 检测 SDA 持续低电平 >5 ms 触发恢复，输出 9 个 ≤100 kHz 的 SCL 脉冲后发 STOP，恢复超时 50 ms（D03-deepen-007） |
| 手册依据与版本 | ESP32-S3 TRM 第 4 章 IO MUX and GPIO Matrix 与 I2C 控制器章节；ESP-IDF v5.5 gpio_reg.h（GPIO_IN_REG 偏移 0x3C，GPIO_ENABLE_REG 偏移 0x20）与 i2c_reg.h；STM32G4 RM0440…（D03-deepen-007） |
| 上板验证状态 | 主机模型/静态核对不等于上板；上板波形、寄存器读回与电气参数需在目标板复核并归档（D03-deepen-007） |

## 检查维度对照表（D03-deepen-007）

| 检查维度 | 「深化：I2C 总线卡死检测与 9 脉冲恢复…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D03-deepen-007） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 I2C 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D03-deepen-007） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D03-deepen-007） |
| 风险样例 | 是否覆盖推挽输出强拉总线导致短路、恢复后未重新初始化控制器、未检查 SDA… | 反例、日志或测试用例 | 记录 D03-deepen-007 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D03-deepen-007 |

## 反模式与修正（D03-deepen-007）

1. **误区（D03-deepen-007）：** 在「深化：I2C 总线卡死检测与 9 脉冲恢复接口契约规格——双模型复…」中把「双模型复核与差异记录：围绕「I2C 总线卡死检测与 9 脉冲恢复接口契约规格…」当成口号，没有写成可执行验收标准（D03-deepen-007）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过模拟从机在 ACK 后拉低 SDA，验证 9 脉冲后总线释放并可重新通信…，留档输出与未覆盖边界。
2. **误区（D03-deepen-007）：** 处理「深化：I2C 总线卡死检测与 9 脉冲恢复接口契约规格——双模型复…」时忽略推挽输出强拉总线导致短路、恢复后未重新初始化控制器、未检查 SDA… 的触发条件，只按顺利路径测试（D03-deepen-007）；**纠正：** 为 D03-deepen-007 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D03-deepen-007）：** 撰写「深化：I2C 总线卡死检测与 9 脉冲恢复接口契约规格——双模型复…」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 I2C 文档（D03-deepen-007）；**纠正：** 回到 D03-deepen-007 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D03-deepen-007）：** 推进「深化：I2C 总线卡死检测与 9 脉冲恢复接口契约规格——双模型复…」时放任范围扩张、密钥进入上下文或无关文件被改写（D03-deepen-007）；**纠正：** 对 D03-deepen-007 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D03-deepen-007）：** 交付「深化：I2C 总线卡死检测与 9 脉冲恢复接口契约规格——双模型复…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D03-deepen-007）；**纠正：** 为 D03-deepen-007 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收核对清单（D03-deepen-007）

- [ ] 已写明「深化：I2C 总线卡死检测与 9 脉冲恢复接口契约规格——双模型复核与差异记录」的范围、禁止项与完成定义（D03-deepen-007）
- [ ] 已核对 ESP-IDF ESP32-S3 I2C 文档的版本/章节并记录核验日期 2026-12-16（D03-deepen-007）
- [ ] 已确认关键参数 SDA/SCL 上拉 4.7 kΩ，注明用于恢复的 GPIO 编号与开漏模式要求；检测… 与 ESP32-S3 / STM32G4 / RP2040（I2C… 实际版本一致（D03-deepen-007）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D03-deepen-007）
- [ ] 已为推挽输出强拉总线导致短路、恢复后未重新初始化控制器、未检查 SDA… 准备失败注入或反例检查（D03-deepen-007）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D03-deepen-007）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D03-deepen-007）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D03-deepen-007）

## 相关页面与深化（D03-deepen-007）

- 基础页：[r03-007-i2c-recovery-contract.md](r03-007-i2c-recovery-contract.md)
- 同模块关联：[r03-deepen-019-uart-dma-ring-contract-testfirst.md](r03-deepen-019-uart-dma-ring-contract-testfirst.md)
- 跨模块阅读 D06：[r03-001-unit-gen.md](../d06-ai-testing/r03-001-unit-gen.md)（记录 D03-deepen-007）
- 专栏入口：[index.mdx](../index.mdx)（记录 D03-deepen-007）

## 来源核验（D03-deepen-007）

以下来源用于「深化：I2C 总线卡死检测与 9 脉冲恢复…」口径核对（记录 D03-deepen-007），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 I2C 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-007）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-007）
- ESP-IDF v5.5 ESP32-S3 gpio_reg.h：[https://github.com/espressif/esp-idf/blob/v5.5/components/soc/esp32s3/register/soc/gpio_reg.h](https://github.com/espressif/esp-idf/blob/v5.5/components/soc/esp32s3/register/soc/gpio_reg.h)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-007）
- NXP UM10204 I2C-bus specification：[https://www.nxp.com/docs/en/user-guide/UM10204.pdf](https://www.nxp.com/docs/en/user-guide/UM10204.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-007）
- ADR 官方索引：[https://adr.github.io/](https://adr.github.io/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-007）
- Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-007）

---

**上一篇**：[I2C 多路复用器通道切换验收标准与任务拆解——规格评审清单与反例](./r03-deepen-006-i2c-mux-acceptance-review.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[I2C 总线卡死检测与 9 脉冲恢复 PRD 与 ADR 规格包——失败回退与规格修订](./r03-deepen-008-i2c-recovery-prd-adr-rollback.md)
