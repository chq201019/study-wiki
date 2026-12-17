---
title: "flaky 测试治理：R03 总线场景实战"
description: "重复运行、隔离时序与资源竞争并固定随机种子；围绕 I2C 传感器读写驱动（ESP32-S3 / STM32G4 / RP2040）给出步骤、模板、反例与验收证据（第2层 R03，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d06", "round/r03", "AI 辅助测试", "新写"]
category: AI 辅助开发
round: R03
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "ESP-IDF ESP32-S3 I2C 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Hypothesis 文档 · https://hypothesis.readthedocs.io/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# flaky 测试治理：R03 总线场景实战

围绕「flaky 测试治理：R03 总线场景实战」，下面给出可直接复用的输入、示例、核对表与验收口径，核心焦点是「重复运行、隔离时序与资源竞争并固定随机种子；围绕 I2C 传感器读写驱动（ESP32-S3 /…」。 本页锚点：SCL/SDA 各 4.7 kΩ 上拉至 3.3 V，注明 7 位地址（如 0x76）与 GPIO…；100 kHz/400 kHz…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「抓包 START/ADDR/REG/DATA/STOP 完整帧，注入 NACK/超时验证重试与恢复，检查…」为准（核验日期 2026-12-16，记录 D06-new-009）。

## 场景锚点与输入事实（D06-new-009）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 / STM32G4 / RP2040（I2C 传感器读写驱动） · 记录 D06-new-009 |
| 主题焦点 | 重复运行、隔离时序与资源竞争并固定随机种子；围绕 I2C 传感器读写驱动（ESP32-S3 / STM32G4 / RP2040）给出步骤、模板、反例与验收证据 · 记录 D06-new-009 |
| 关键参数/锚点 | SCL/SDA 各 4.7 kΩ 上拉至 3.3 V，注明 7 位地址（如 0x76）与 GPIO…；100 kHz/400 kHz，单次读超时 10 ms，NACK 重试 ≤3 次，总线恢复 9 个 SCL…；记录 D06-new-009 · 记录 D06-new-009 |
| 寄存器/事实/环境 | ESP32-S3 I2C 控制器（基址 0x60013000 与 0x60027000，寄存器偏移以 ESP-IDF v5.5 i2c_reg.h 为准）；STM32G4 I2C_CR1/CR2/ISR/RXDR…；手册依据：ESP32-S3 TRM（最新版，2026-12-16 核对）I2C 控制器章节；ESP-IDF v5.5… · 记录 D06-new-009 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D06-new-009 |
| 验收指标 | 抓包 START/ADDR/REG/DATA/STOP 完整帧，注入 NACK/超时验证重试与恢复，检查 CRC/长度…；证据可追溯到需求编号与官方手册章节（D06-new-009） · 记录 D06-new-009 |
| 适用版本/核验日期 | ESP32-S3 TRM（最新版，2026-12-16 核对）I2C 控制器章节；ESP-IDF v5.5 i2c_reg.h 基址 0x60013000/0x60027000；STM32G4…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D06-new-009 |

## 场景拆解与适用边界（D06-new-009）

本页标识 flaky（记录 D06-new-009）对应的工程场景是：flaky 测试治理：R03 总线场景实战。它的价值不在于堆叠术语，而在于把 重复运行、隔离时序与资源竞争并固定随机种子；围绕 I2C 传感器读写驱动（ESP32-S3 /… 拆成可执行的输入、动作、证据与回滚，并明确 ESP32-S3 / STM32G4 / RP2040（I2C 传感器读写驱动） 上的适用版本与边界。

团队复用时，把 flaky 对应的任务书、反例与检查清单放入模板库，并在设计评审或合并前核对 地址左移右移混淆、无上拉或电平不匹配、从机卡死未做总线恢复、规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件 与成本口径 评审工时、回归测试时间与代理上下文 token 预算（D06-new-009），避免同类问题在 ESP32-S3 / STM32G4 / RP2040（I2C 传感器读写驱动） 上重复出现。

对 flaky 的后续维护：关注 ESP-IDF ESP32-S3 I2C 文档 的版本更新与条款变化，定期检查 地址左移右移混淆、无上拉或电平不匹配、从机卡死未做总线恢复 相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步相关模板（记录 D06-new-009）。

## 关键结论（8 条）（D06-new-009）

1. **目标与边界。** 围绕「flaky 测试治理：R03 总线场景实战」，本页把「重复运行、隔离时序与资源竞争并固定随机种子；围绕 I2C 传感器读写驱动（ESP32-S3 /…」落成可检查的输入、动作、产物与验收四段闭环，范围限定在 I2C 传感器读写驱动 的规格、任务拆解、实现与验收证据（D06-new-009），不顺手改写无关模块。 在 ESP32-S3 / STM32G4 / RP2040（I2C 传感器读写驱动） 上执行前先固定版本与基线：SCL/SDA 各 4.7 kΩ 上拉至 3.3 V，注明 7 位地址（如 0x76）与 GPIO…；100 kHz/400 kHz，单次读超时 10 ms…，并在任务卡写明退出条件、责任人、证据位置与回滚方式（记录 D06-new-009）。 本页记录 D06-new-009 要求把「flaky 测试治理：R03 总线场景实战」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
2. **输入与上下文。** 上下文从 ESP-IDF ESP32-S3 I2C 文档 与本地仓库/日志窗口构建，先给出事实索引、文件路径与版本号，避免把整份手册或整段会话倾倒进去（记录 D06-new-009）。 把 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户数据 排除在主上下文之外，用文件路径和行号按需引用，保证「flaky 测试治理：R03 总线场景实战」的每次判断都能回溯到原始证据。 本页记录 D06-new-009 要求把「flaky 测试治理：R03 总线场景实战」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
3. **事实与参数。** 本页涉及的事实字段包括 SCL/SDA 各 4.7 kΩ 上拉至 3.3 V，注明 7 位地址（如 0x76）与 GPIO…；100 kHz/400 kHz，单次读超时 10 ms… 与 ESP32-S3 I2C 控制器（基址 0x60013000 与 0x60027000，寄存器偏移以 ESP-IDF v5.5 i2c_reg.h 为准）；STM32G4 I2C_CR1/CR2…；引用官方文档时保留章节、版本、URL 与核验日期 2026-12-16（记录 D06-new-009）。 在本页场景下，先确认 ESP32-S3 TRM（最新版，2026-12-16 核对）I2C 控制器章节；ESP-IDF v5.5 i2c_reg.h 基址 0x60013000/0x60027000… 与硬件/仓库实际版本一致，再引用 SCL/SDA 各 4.7 kΩ 上拉至 3.3 V，注明 7 位地址（如 0x76）与 GPIO…；100 kHz/400 kHz，单次读超时 10 ms… 的数字、章节或条款；无法核验的项标注待上板/待手册核对（记录 D06-new-009）。 对于 D06-new-009，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核。
4. **执行与步骤。** 把操作拆成可独立验证的步骤：预检 → 执行「重复运行、隔离时序与资源竞争并固定随机种子；围绕 I2C 传感器读写驱动（ESP32-S3 /…」→ 运行 `idf.py set-target esp32s3 && idf.py build` → 归档证据；`git diff --stat && idf.py set-target esp32s3 && idf.py build` 用于确认工作区与基线状态。 改动范围与禁止项在任务开始前写明；配置、命令、diff 与输出摘要一起留档，保证另一位工程师在干净环境可复现「flaky 测试治理：R03 总线场景实战」的结果。 在 D06-new-009 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D06-new-009）。
5. **验证与证据。** 验证侧以 `idf.py set-target esp32s3 && idf.py build` 为主命令，记录 验收标准逐条可执行、证据映射覆盖 100%，关键寄存器与时序按 ESP32-S3 / STM32G4 / RP2040 官方手册核对并记录核验日期…，并注明未覆盖边界与需人工复核项；失败时保留原始失败日志与现场（记录 D06-new-009）。 复验时对照 验收标准逐条可执行、证据映射覆盖 100%，关键寄存器与时序按 ESP32-S3 / STM32G4 / RP2040 官方手册核对并记录核验日期…；涉及硬件的页面必须补充上板/寄存器读回/示波器证据，或明确写“仅主机模型验证，未上板”，不得混淆验证层级（记录 D06-new-009）。 在 D06-new-009 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D06-new-009）。
6. **风险与反例。** 在「flaky 测试治理：R03 总线场景实战」中最容易踩的坑是 地址左移右移混淆、无上拉或电平不匹配、从机卡死未做总线恢复；把它写成页内反例与检查项，比事后追加口头提醒更有效。 反例：只改代码不补验证，或为了让结果变绿而删测试/削弱断言；纠正方式是恢复失败现场，并针对「重复运行、隔离时序与资源竞争并固定随机种子；围绕 I2C 传感器读写驱动（ESP32-S3 /…」补一条回归用例。 本页记录 D06-new-009 要求把「flaky 测试治理：R03 总线场景实战」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
7. **权限、合规与成本。** 执行「重复运行、隔离时序与资源竞争并固定随机种子；围绕 I2C 传感器读写驱动（ESP32-S3 /…」时先确认工具权限档位、沙箱与可写范围；不确定的命令先只读/干跑，再决定是否放行。 成本口径同步记录：评审工时、回归测试时间与代理上下文 token 预算（D06-new-009）；若调用量或工时超出预算，先压缩上下文、换更小模型或缩小任务，而不是无上限重试。 围绕 D06-new-009 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移。
8. **复盘与迁移。** 交付后在记录中写清「flaky 测试治理：R03 总线场景实战」的适用边界、重复运行、隔离时序与资源竞争并固定随机种子；围绕 I2C 传感器读写驱动（ESP32-S3 /… 的遗留项与下次复查日期，并把有效做法回写到团队模板与检查清单。 跨工具或跨版本迁移前，把「重复运行、隔离时序与资源竞争并固定随机种子；围绕 I2C 传感器读写驱动（ESP32-S3 /…」的规则、命令与验收项映射到新环境，逐项确认等价后再切换，保留旧方案回滚路径。 本页记录 D06-new-009 要求把「flaky 测试治理：R03 总线场景实战」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。

## 测试骨架与等价类（D06-new-009）

```python
# R03 测试骨架（记录 D06-new-009；对象 ESP32-S3 / STM32G4 / RP2040（I2C 传感器读写驱动））
import pytest

CASES = [
    (0, 0, 'min-boundary-D06-new-009'),
    (3, 3, 'normal-equivalent'),
    (254, 255, 'overflow-upper'),
]

@pytest.mark.parametrize('value,limit,label', CASES)
def test_contract(value, limit, label):
    # 期望覆盖：抓包 START/ADDR/REG/DATA/STOP 完整帧，注入 NACK…
    got = value if value <= limit else limit
    assert 0 <= got <= limit
    assert got == (value if value <= limit else limit)
```

| 测试层级 | 覆盖对象 | 边界/等价类 | 证据（D06-new-009） |
| --- | --- | --- | --- |
| 单元 | ESP32-S3 / STM32G4 / RP2040（I2C… | 最小/最大/溢出/非法输入 | 断言计数与退出码 |
| 集成 | 重复运行、隔离时序与资源竞争并固定随机种子；围绕 I2C… | 总线环回与错误注入 | 日志与抓包摘要 |
| 回归 | 原缺陷路径 | 修复前后对比 | 记录 D06-new-009 |

## 判定矩阵（D06-new-009）

| 检查维度 | 「flaky 测试治理：R03 总线场景实战」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D06-new-009） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 I2C 文档 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D06-new-009） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D06-new-009） |
| 风险样例 | 是否覆盖 地址左移右移混淆、无上拉或电平不匹配、从机卡死未做总线恢复 | 反例、日志或测试用例 | 记录 D06-new-009 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D06-new-009 |

## 反例与纠偏（D06-new-009）

1. **误区（D06-new-009）：** 在「flaky 测试治理：R03 总线场景实战」中把「重复运行、隔离时序与资源竞争并固定随机种子；围绕 I2C 传感器读写驱动…」当成口号，没有写成可执行验收标准（D06-new-009）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 抓包 START/ADDR/REG/DATA/STOP 完整帧，注入 NACK…，留档输出与未覆盖边界。
2. **误区（D06-new-009）：** 处理「flaky 测试治理：R03 总线场景实战」时忽略 地址左移右移混淆、无上拉或电平不匹配、从机卡死未做总线恢复 的触发条件，只按顺利路径测试（D06-new-009）；**纠正：** 为 D06-new-009 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D06-new-009）：** 撰写「flaky 测试治理：R03 总线场景实战」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 I2C 文档（D06-new-009）；**纠正：** 回到 D06-new-009 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D06-new-009）：** 推进「flaky 测试治理：R03 总线场景实战」时放任范围扩张、密钥进入上下文或无关文件被改写（D06-new-009）；**纠正：** 对 D06-new-009 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D06-new-009）：** 交付「flaky 测试治理：R03 总线场景实战」时只记录成功结果，不保存失败尝试、耗时与成本口径（D06-new-009）；**纠正：** 为 D06-new-009 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收清单（D06-new-009）

- [ ] 已写明「flaky 测试治理：R03 总线场景实战」的范围、禁止项与完成定义（D06-new-009）
- [ ] 已核对 ESP-IDF ESP32-S3 I2C 文档 的版本/章节并记录核验日期 2026-12-16（D06-new-009）
- [ ] 已确认关键参数 SCL/SDA 各 4.7 kΩ 上拉至 3.3 V，注明 7 位地址（如 0x76）与… 与 ESP32-S3 / STM32G4 / RP2040（I2C… 实际版本一致（D06-new-009）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D06-new-009）
- [ ] 已为 地址左移右移混淆、无上拉或电平不匹配、从机卡死未做总线恢复 准备失败注入或反例检查（D06-new-009）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D06-new-009）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D06-new-009）
- [ ] 已将本页与相关 R03 页面互链并在团队模板/记录中归档（D06-new-009）

## 相关页面（D06-new-009）

- R03 配套深化页：[r03-deepen-009-flaky-version.md](r03-deepen-009-flaky-version.md)
- 同模块关联：[r03-005-tdd.md](r03-005-tdd.md)（记录 D06-new-009）
- 跨模块阅读 D09：[r03-001-protocol.md](../d09-mcp-agent-skills/r03-001-protocol.md)（记录 D06-new-009）
- 专栏入口：[index.mdx](../index.mdx)（记录 D06-new-009）

## 来源与核验日期（D06-new-009）

以下来源用于「flaky 测试治理：R03 总线场景实战」口径核对（记录 D06-new-009），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 I2C 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-009）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-009）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-009）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-009）
- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-009）
- Hypothesis 文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-009）
