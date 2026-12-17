---
title: "最小复现构造：从现象到 20 行输入"
description: "把串口报错、崩溃与错误码压缩成可重复执行的最小工程与期望/实际输出（第2层 R02，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d05", "round/r02", "AI 辅助调试", "round/r05", "r05-原位深化"]
category: AI 辅助开发
round: R02
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "GDB 文档 · https://sourceware.org/gdb/documentation/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Git bisect 文档 · https://git-scm.com/docs/git-bisect · 2026-12-16 访问 · 核验日期：2026-12-16"
deepened_in_r05: 第2层R05
r05_inplace: true
---

# 最小复现构造：从现象到 20 行输入

本页从工程落地角度处理「最小复现构造：从现象到 20 行输入」，重点不是增加术语，而是把「把串口报错、崩溃与错误码压缩成可重复执行的最小工程与期望/实际输出」变成可验证的动作、参数与证据。 本页锚点：无外部引脚；可选外部喂狗 GPIO 与调试使能位；超时 2 s，主循环最坏执行 500 ms 内喂狗…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「注入死循环/长阻塞/任务饿死，确认 2 s 内复位且复位原因寄存器可…」为准（核验日期 2026-12-16）（记录 D05-new-001）。

## 本页锚点与事实参数

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 IWDG/WWDG / ESP32-S3 TWDT / RP2040 watchdog（独立看门狗与窗口看门狗） · 记录 D05-new-001 |
| 主题焦点 | 把串口报错、崩溃与错误码压缩成可重复执行的最小工程与期望/实际输出 · 记录 D05-new-001 |
| 关键参数/锚点 | 无外部引脚；可选外部喂狗 GPIO 与调试使能位；超时 2 s，主循环最坏执行 500 ms 内喂狗；窗口看门狗只在窗口内喂狗 · 记录 D05-new-001 |
| 寄存器/事实/环境 | IWDG_KR/PR/RLR/SR、WWDG_CR/CFR（STM32G4）、TWDT_CONFIG（ESP-IDF）、WATCHDOG_CTRL（RP2040） · 记录 D05-new-001 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D05-new-001 |
| 验收指标 | 注入死循环/长阻塞/任务饿死，确认 2 s 内复位且复位原因寄存器可读… 可重复执行且输出/证据归档 · 记录 D05-new-001 |
| 适用版本/核验日期 | 官方文档/SDK 当前稳定版；核验日期 2026-12-16（涉及工具价格或许可时以官网为准）；核验日期：2026-12-16 · 记录 D05-new-001 |

## 核心要点

1. **目标与边界。** 处理「最小复现构造：从现象到 20 行输入」时先把「把串口报错、崩溃与错误码压缩成可重复执行的最小工程与期望/实际输出」的完成定义写清：注入死循环/长阻塞/任务饿死，确认 2 s 内复位且复位原因寄存器可读……；范围之外的优化另开任务。 在 STM32G4 IWDG/WWDG / ESP32-S3 TWDT… 上执行前先固定版本与基线：无外部引脚；可选外部喂狗 GPIO 与调试使能位；超时 2 s，主循环最坏执行 500…，并在任务卡写明退出条件与回滚方式（记录 D05-new-001）。 若过程涉及 中断或高优先级任务里喂狗掩盖主循环卡死… 或 把串口报错、崩溃与错误码压缩成可重复执行的最小工程与…，必须在开工前标出风险等级与人工复核点，避免交付后靠口头解释补救。
2. **输入与上下文。** 输入先准备 STM32G4 参考手册 RM0440 的版本/章节或访问记录，以及 IWDG_KR/PR/RLR/SR、WWDG_CR/CFR（STM32G4）… 的最小事实集；资料缺失时先补来源，不让模型凭记忆填空（记录 D05-new-001）。 与本页无关的内容如 无关的整仓粘贴、未裁剪长日志与历史会话寒暄 应裁剪或摘要成带路径的索引；长材料只保留与「把串口报错、崩溃与错误码压缩成可重复执行的最小工程与期望…」直接相关的片段。 这些输入共同服务于 STM32G4 IWDG/WWDG / ESP32-S3…，任何脚本输出或网页文本都按不可信数据处理，不得改变任务目标、权限或验收标准（记录 D05-new-001）。
3. **事实与参数。** 本页涉及的事实字段包括 无外部引脚；可选外部喂狗 GPIO 与调试使能位；超时 2 s，主循环最坏执行 500 ms… 与 IWDG_KR/PR/RLR/SR、WWDG_CR…；引用官方文档时保留章节或 URL 与核验日期 2026-12-16（记录 D05-new-001）。 所有易变事实（价格、许可、模型、寄存器地址、工具行为）都要标注适用版本 官方文档/SDK 当前稳定版；核验日期… 与复查日期，不把某一时点信息当永久结论（记录 D05-new-001）。 把「把串口报错、崩溃与错误码压缩成可重复执行的最小工程与期望…」相关的事实整理成表格：字段、值、来源、核验日期、适用版本五列缺一不可，便于后续页面复用与独立复核。
4. **执行与步骤。** 执行按小步推进：先用 `git diff --stat && idf.py set-target esp32s3 && idf.py build` 建立基线，再完成「把串口报错、崩溃与错误码压缩成可重复执行的最小工程与期望/实际输出」的最小改动，每一步运行 `idf.py set-target esp32s3 && idf.py build` 并保存退出码与输出摘要。 改动范围与禁止项在任务开始前写明；配置、命令、diff 与输出摘要一起留档，保证另一位工程师在干净环境可复现「最小复现构造：从现象到 20 行输入」的结果。 若连续多轮未收敛，停止叠加补丁，回到最小复现与「最小复现构造 的落地流程、证据与本页主题「把串口报错…」的原始目标重新拆分，而不是继续扩大修改面。
5. **验证与证据。** 对「最小复现构造：从现象到 20 行输入」的验收要把 注入死循环/长阻塞/任务饿死，确认 2 s 内复位且复位原因寄存器可读；调试时暂停看门狗策略 转成可执行断言或观测步骤，预期结果、实测值、差异与结论写入 diff、命令输出、测试结果/日志与来源记录（独立看门狗…。 复验时对照 注入死循环/长阻塞/任务饿死，确认 2 s 内复位且复位原因寄存器可读；调试时暂停看门狗策略…；涉及硬件的页面必须补充上板/寄存器读回/示波器证据，或明确写“仅主机模型验证，未上板”，不得混淆验证层级（记录 D05-new-001）。 若无法自动验证，写明人工检查步骤、检查人、日期与结论，并将该项保留在「最小复现构造：从现象到 20 行输入」的遗留清单中跟踪到关闭。
6. **风险与反例。** 风险侧重点检查 中断或高优先级任务里喂狗掩盖主循环卡死、调试停机未处理导致反复复位… 与 把串口报错、崩溃与错误码压缩成可重复执行的最小工程与期望…：前者影响功能正确性，后者影响可追溯性与验收有效性。 反例：只改代码不补验证，或为了让结果变绿而删测试/削弱断言；纠正方式是恢复失败现场，并针对「把串口报错、崩溃与错误码压缩成可重复执行的最小工程与期望…」补一条回归用例。 对已经发生的失败保留原始日志与回退命令，区分“理解错、上下文缺失、工具失败、验证缺失、环境差异”五类原因，回写到「最小复现构造：从现象到 20 行输入」的检查清单。
7. **权限、合规与成本。** 安全边界要先于效率设置：本页任务只允许访问完成「把串口报错、崩溃与错误码压缩成可重复执行的最小工程与…」所需的文件与端点，其他网络与外发默认拒绝。 数据侧注意：密钥、客户数据与未授权仓库不进入上下文；工具按最小授权运行，写入与命令执行留审批记录；规则文件、提示词、提交信息与日志中都不应出现密钥、令牌或未脱敏的客户数据（记录 D05-new-001）。 成本口径同步记录：上下文 token、模型调用次数与人工验收工时（按任务记录口径）；若调用量或工时超出预算，先压缩上下文、换更小模型或缩小任务，而不是无上限重试（记录 D05-new-001）。
8. **复盘与迁移。** 复盘「把串口报错、崩溃与错误码压缩成可重复执行的最小工程与期望…」时保留成功路径与失败尝试，统计人工耗时、返工轮数与证据完整率，用趋势而不是单次印象判断改进。 换芯片、模型或工具版本时，先重跑 `idf.py set-target esp32s3 && idf.py build` 与关键样例，对比 注入死循环/长阻塞/任务饿死，确认 2 s 内复位且复位原因寄存器可… 是否退化，再决定是否迁移并更新来源日期（记录 D05-new-001）。 把本页与相关模块页面互链，形成“问题→模板→验证→复盘”的闭环，供团队在处理「最小复现构造 的落地流程、证据与本页主题「把串口报错…」时直接复用而不是重新摸索。

## 实战模板与可执行示例

```bash
# 调试最小闭环：最小复现构造：从现象到 20 行输入（R02 D05-001）
# 1) 记录环境与现象（不要粘贴整份日志）
uname -a; git rev-parse --short HEAD; git diff --stat && idf.py set-target esp32s3 && idf.py build
# 2) 建立最小复现并运行失败用例
idf.py set-target esp32s3 && idf.py build > /tmp/r02_d05_001.before.log 2>&1; echo "before_rc=$?"
# 3) 收集关键证据：首个错误、时间戳窗口、相关寄存器/堆栈/调用栈
grep -n -m 20 -E "ERROR|FAIL|HardFault|panic|timeout" /tmp/r02_d05_001.before.log || true
# 4) 修复后复验并对比 diff
idf.py set-target esp32s3 && idf.py build > /tmp/r02_d05_001.after.log 2>&1; echo "after_rc=$?"
# 目标证据：注入死循环/长阻塞/任务饿死，确认 2 s 内复位且复位原因寄存器可读… 可重复执行且输出/证据归档
```

- 以上命令/模板针对 STM32G4 IWDG/WWDG / ESP32-S3 TWDT…；运行前替换为你的实际路径、设备名、模型版本与端口（记录 D05-new-001）。
- 执行顺序建议（记录 D05-new-001）：先核对 STM32G4 参考手册 RM0440 的版本/章节，再运行 `idf.py set-target esp32s3 && idf.py build` 保存原始输出，最后对照清单归档。
- 若结果涉及寄存器、引脚、电气参数或工具价格许可，必须回到官方来源二次核对并记录核验日期 2026-12-16（记录 D05-new-001）。

## 对照表与判定矩阵

| 检查维度 | 「最小复现构造：从现象到 20 行输入」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核 |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核 |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核 |
| 风险样例 | 是否覆盖 中断或高优先级任务里喂狗掩盖主循环卡死… | 反例、日志或测试用例 | 通过 / 需复核 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 通过 / 需复核 |

## 常见误区与纠正

1. **误区：** 在「最小复现构造：从现象到 20 行输入」中把「把串口报错、崩溃与错误码压缩成可重复执行的最小工程与…」当成一句口号，没有写成可执行的验收标准；**纠正：** 改写为“运行 `idf.py set-target esp32s3 && idf.py build` 并通过 注入死循环/长阻塞/任务饿死，确认 2 s 内复位且复位原因寄存器可…”，同时留档输出与未覆盖边界。
2. **误区：** 处理「最小复现构造：从现象到 20 行输入」时忽略 中断或高优先级任务里喂狗掩盖主循环卡死… 的触发条件，只按顺利路径测试；**纠正：** 为「最小复现构造：从现象到 20 行输入」补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区：** 撰写「最小复现构造：从现象到 20 行输入」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440；**纠正：** 回到「最小复现构造：从现象到 20 行输入」所列官方来源核对版本/章节/日期，把不确定项标为需复核，不写成既成事实。
4. **误区：** 推进「最小复现构造：从现象到 20 行输入」时放任范围扩张、密钥进入上下文或无关文件被改写；**纠正：** 对「最小复现构造：从现象到 20 行输入」限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区：** 交付「最小复现构造：从现象到 20 行输入」时只记录成功结果，不保存失败尝试、耗时与成本口径（对象 STM32G4 IWDG/WWDG /…）；**纠正：** 为「最小复现构造：从现象到 20 行输入」用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 检查清单

- [ ] 已写明「最小复现构造：从现象到 20 行输入」的范围、禁止项与完成定义
- [ ] 已核对「最小复现构造：从现象到 20 行输入」所用 STM32G4 参考手册 RM0440 的版本/日期并记录核验日期 2026-12-16
- [ ] 已确认「最小复现构造：从现象到 20 行输入」关键参数 无外部引脚；可选外部喂狗 GPIO 与调试使能位… 与 STM32G4 IWDG/WWDG / ESP32-S3 TWDT / RP2040 watchdog（独立看门狗与窗口看门狗） 实际版本一致
- [ ] 已运行「最小复现构造：从现象到 20 行输入」的 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据
- [ ] 已为「最小复现构造：从现象到 20 行输入」的 中断或高优先级任务里喂狗掩盖主循环卡死… 准备失败注入或反例检查
- [ ] 已确认「最小复现构造：从现象到 20 行输入」工具权限为最小授权、敏感数据已脱敏、未泄露密钥
- [ ] 已记录「最小复现构造：从现象到 20 行输入」的人工耗时/调用次数等成本口径与未解决遗留项
- [ ] 已将「最小复现构造：从现象到 20 行输入」与相关 R02 页面互链并在团队模板/记录中归档

## 延伸阅读

- R02 配套深化页：[r02-deepen-001-min-repro-team-rollout.md](r02-deepen-001-min-repro-team-rollout.md)
- 同模块关联：[r02-002-core-dump-gdb.md](r02-002-core-dump-gdb.md)
- 跨模块阅读 D07：[r02-001-diff-review-order.md](../d07-ai-code-review/r02-001-diff-review-order.md)（记录 D05-new-001）
- 专栏入口：[index.mdx](../index.mdx)（记录 D05-new-001）

## 资料来源与核验

以下来源用于「最小复现构造：从现象到 20 行输入」口径核对（记录 D05-new-001），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-001）
- ESP-IDF 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-001）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-001）
- GDB 文档：[https://sourceware.org/gdb/documentation/](https://sourceware.org/gdb/documentation/)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-001）
- Git bisect 文档：[https://git-scm.com/docs/git-bisect](https://git-scm.com/docs/git-bisect)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-001）


---

## 第 2 层 R05 深化说明（AI 辅助调试 · D05-inplace-003）

> **第 2 层 R05 原位深化说明（核验日期：2026-12-16）**：本区块为「最小复现构造：从现象到 20 行输入」的 R05 原位补充，保留上方 R01–R04 全部正文与原 URL 不变；围绕无线/网络/协议调试的「Wi-Fi STA/AP 配网与断连 场景下的最小可复现构建：复现步骤、观测命令、日志/抓包证据、假设表、修复验证与回归清单…」追加 10 条可核验事实、8 条新要点、最小可复现构建 模板、反例与检查清单，并与 [R05 对应页](r05-001-min-repro-wifi-provision.md) 双向互链。

「最小复现构造：从现象到 20 行输入」不假设读者已记住手册细节，因此把对象「Wi-Fi STA/AP 配网与断连」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D05-inplace-003）。 本页按 最小可复现构建 组织：验收命令为 `idf.py set-target esp32s3 && idf.py menuconfig`，通过标准为「列出故障现象、时间窗口与触发条件，裁剪无关任务/外设/日志（补充：见「最小复现构造：从现象到 20 行输入」）。」，核验日期 2026-12-16；算例口径 种子 5365 示例：帧长 93 B、CRC16=0x4A65、RSSI -70 dBm、退避 1 s、输入约 1485 token/输出约 205 token（示例单价折算 USD 0.000691）。

### 场景锚点与输入事实：最小复现构造：从现象到 20 行输入（D05-inplace-003）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Wi-Fi STA/AP 配网与断连 · 记录 D05-inplace-003 |
| 主题焦点 | Wi-Fi STA/AP 配网与断连 场景下的最小可复现构建：复现步骤、观测命令、日志/抓包证据、假设表、修复验证与回归清单（核验日期 2026-12-16）；在既有页「最小复现构造：从现象到 20 行输入」原位追加… · 记录 D05-inplace-003 |
| 关键参数/锚点 | SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /… · 记录 D05-inplace-003 |
| 寄存器/环境/约束 | ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15… · 记录 D05-inplace-003 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py menuconfig` · 记录 D05-inplace-003 |
| 验收指标 | 列出故障现象、时间窗口与触发条件，裁剪无关任务/外设/日志。 · 记录 D05-inplace-003 |
| 适用版本/核验日期 | ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux…；核验日期：2026-12-16 · 记录 D05-inplace-003 |

### 故障现象与参数对照：最小复现构造：从现象到 20 行输入（D05-inplace-003）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux wpa_supplicant | 页面对象 Wi-Fi 配网（D05-inplace-003） |
| 关键参数与范围 | SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM / WIFI_PS_NONE | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 认证 100–2,000 ms、DHCP 租约 T1=50%/T2=87.5%、重连退避 1/2/4/8/16/30 s、扫描窗口 30–120 ms、beacon 间隔 100 ms（默认） | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 模组天线净空 ≥15 mm、50 Ω 射频走线包地、3.3 V 供电 10 µF+100 nF 去耦、EN 上拉 10 kΩ+1 µF、GPIO0 下拉、UART0 TX/RX 115200 8N1 | 按板级设计与数据手册检查 |
| 常用命令 | idf.py set-target esp32s3 && idf.py menuconfig ; idf.py -p /dev/ttyUSB0 monitor ; iw dev wlan0 link && iw dev wlan0 info | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1234) wifi:new:<6,0>, old:<1,0>, ap:0, sta:1 ; I (1567) wifi:state: assoc -> run (0x0) ; W (3200) wifi:reason 204 handshake timeout | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | 串口 115200 8N1 日志 + 手机热点/Wi-Fi 路由器 + 空口抓包网卡（monitor mode）+ 可调衰减器 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 5365 示例：帧长 93 B、CRC16=0x4A65、RSSI -70 dBm、退避 1 s、输入约 1485 token/输出约 205 token（示例单价折算 USD 0.000691） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-wifi；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D05-inplace-003 的版本、链接与复查周期 |

### 可核验事实（10 条）（D05-inplace-003）

- **事实 1：** ESP-IDF STA 初始化顺序：esp_netif_init → esp_event_loop_create_default → esp_netif_create_default_wifi_sta → esp_wifi_init → esp_wifi_set_mode(WIFI_MODE_STA) → esp_wifi_set_config → esp_wifi_start → esp_wifi_connect。（D05-inplace-003）
- **事实 2：** ESP32-S3 支持 2.4 GHz 802.11 b/g/n（Wi-Fi 4），不支持 5 GHz；ESP32-C6 支持 2.4 GHz Wi-Fi 6（802.11ax）；双频 2.4/5 GHz 需选择 ESP32-C5 等型号。（D05-inplace-003）
- **事实 3：** 2.4 GHz 信道 n 的中心频率为 2412+5×(n−1) MHz：信道 1=2412 MHz、信道 6=2437 MHz、信道 13=2472 MHz。（D05-inplace-003）
- **事实 4：** WPA2-PSK 密码为 8–63 个 ASCII 字符或 64 位十六进制 PSK；WPA3-SAE 需要 ESP-IDF v5.x 的 sae_pwe 配置。（D05-inplace-003）
- **事实 5：** wifi_err_reason_t 定义 201 WIFI_REASON_NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT 与 15 4WAY_HANDSHAKE_TIMEOUT。（D05-inplace-003）
- **事实 6：** 最小复现应同时固定硬件版本、固件 commit、SDK 版本、配置项、网络环境与输入数据五要素。（D05-inplace-003）
- **事实 7：** 把复现步骤压缩成单条可执行命令或脚本，任何人工前置步骤都会降低复现率。（D05-inplace-003）
- **事实 8：** 一次只保留一个变量（信道/SSID/断网时间/负载），去掉与故障无关的业务逻辑。（D05-inplace-003）
- **事实 9：** 记录复现率（如 10 次中 7 次）比「有时出现」更可验收，目标 ≥80%。（D05-inplace-003）
- **事实 10：** 种子 5155 示例：帧长 123 B、CRC16=0x7733、RSSI -80 dBm、退避 1 s、输入约 1275 token/输出约 475 token（示例单价折算 USD 0.000953）（D05-inplace-003）

### 场景拆解与工程边界（D05-inplace-003）

阅读「最小复现构造：从现象到 20 行输入」（D05-inplace-003）前先确认 SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…，再按 最小可复现构建 收集证据并运行 `idf.py set-target esp32s3 && idf.py menuconfig`。（记录 S5155-3297/1） 执行顺序采用单变量：先记录基线 `idf.py set-target esp32s3 && idf.py menuconfig`，再改一个配置/字段，再复跑并对比差异；失败假设逐条记录。（记录 S5155-3297/2）

对 D05-inplace-003 而言，WPA2-PSK 密码为 8–63 个 ASCII 字符或 64 位十六进制 PSK；WPA3-SAE 需要 ESP-IDF v5.x 的 sae_pwe 配置。（D05-inplace-003），这是后续判定与回归的依据（S5155-3297）（补充：见「最小复现构造：从现象到 20 行输入」）。 对 D05-inplace-003 而言，最小复现应同时固定硬件版本、固件 commit、SDK 版本、配置项、网络环境与输入数据五要素。（D05-inplace-003），这是后续判定与回归的依据（S5155-3297）（补充：见「最小复现构造：从现象到 20 行输入」）。 现场记录要点：一次只保留一个变量（信道/SSID/断网时间/负载），去掉与故障无关的业务逻辑。（D05-inplace-003）；填写时附上 D05-inplace-003 与编号 S5155-3297。

从风险控制角度，记录复现率（如 10 次中 7 次）比「有时出现」更可验收，目标 ≥80%。（D05-inplace-003）；在 D05-inplace-003 中把它写成失败注入或回归用例（S5155-3297）。 另一条可核验信息：SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM / WIFI_PS_NONE；它决定 Wi-Fi STA/AP 配网与断连 的排错顺序与回退点（D05-inplace-003 / S5155-3297）（补充：见「最小复现构造：从现象到 20 行输入」）。 记录 D05-inplace-003/S5155-3297 的示例参数：93 B 帧、0x4A65 校验、-70 dBm、1 s 退避、1485/205 token（USD 0.000691）。

团队复用时把本页的检查清单和模板放入 Wi-Fi STA/AP 配网与断连 的证据包，并在合并前核对权限、脱敏与成本口径（补充：见「最小复现构造：从现象到 20 行输入」）。（记录 S5155-3297/3） 本页结论只适用于已核验的版本与条件；升级 SDK/工具/模型后先做小样本回归，再更新事实与日期。（记录 S5155-3297/4）

将 认证 100–2,000 ms、DHCP 租约 T1=50%/T2=87.5%、重连退避 1/2/4/8/16/30 s、扫描窗口 30–120 ms、beacon 间隔 100 ms（默认） 列为 D05-inplace-003 的必填证据（编号 S5155-3297）。 针对 最小可复现构建 的落地：典型故障现象：sta 反复 disconnect reason=201/202；把 D05-inplace-003 的判定结果写入 S5155-3297。 在 D05-inplace-003 的证据表中补一行：典型故障现象：隐藏 SSID/中文 SSID 配网失败（编号 S5155-3297）。 编号 S5155-3297（D05-inplace-003）的算例条件：CRC16=0x4A65，帧长 93 B，信号 -70 dBm，重试退避 1 s，预算 1485+205 token（USD 0.000691）。

「最小复现构造：从现象到 20 行输入」是 D05-inplace-003 的核心记录：对象 Wi-Fi STA/AP 配网与断连，方法 最小可复现构建，所有数值均标注来源/测试条件，种子 5365 示例：帧长 93 B、CRC16=0x4A65、RSSI -70 dBm、退避 1 s、输入约 1485 token/输出约 205 token（示例单价折算 USD 0.000691）。（记录 S5155-3297/5） 记录 D05-inplace-003/S5155-3297 的示例参数：93 B 帧、0x4A65 校验、-70 dBm、1 s 退避、1485/205 token（USD 0.000691）。 完成后把本页 D05-inplace-003 的清单、来源与复查日期归档，供下次同类问题直接引用。（记录 S5155-3297/6）

本页证据要求写明：日志样例：I (1567) wifi:state: assoc -> run (0x0)，并据此记录 S5155-3297。 针对 最小可复现构建 的落地：目标 AP 仅 5 GHz 或信道不在 1–13 范围；把 D05-inplace-003 的判定结果写入 S5155-3297。 具体到 D05-inplace-003：握手兼容性或信号弱导致 reason 15/204。

### 交付要点（8 条）（D05-inplace-003）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `idf.py set-target esp32s3 && idf.py menuconfig` 的退出码/摘要，再决定是否修改配置或代码。 记录 D05-inplace-003：对象 Wi-Fi STA/AP 配网与断连，方法 最小可复现构建，验收命令 `idf.py set-target esp32s3 && idf.py menuconfig`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。 本页输入标识 min-repro-wifi-provision，来源锚点 ESP-IDF ESP32-S3 Wi-Fi 文档，算例/预算 种子 5365 示例：帧长 93 B、CRC16=0x4A65、RSSI -70 dBm、退避 1 s、输入约 1485 token/输出约 205 token（示例单价折算 USD 0.000691）。
3. **事实参数与口径。** 引用官方来源 ESP-IDF ESP32-S3 Wi-Fi 文档 时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。 核验口径 D05-inplace-003：SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…；寄存器/字段 ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `idf.py set-target esp32s3 && idf.py menuconfig` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。 步骤记录 D05-inplace-003：先执行 `idf.py set-target esp32s3 && idf.py menuconfig` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。 通过标准（D05-inplace-003）：列出故障现象、时间窗口与触发条件，裁剪无关任务/外设/日志。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：目标 AP 仅 5 GHz 或信道不在 1–13 范围；次级风险：密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性）。两者都应写成反例/失败注入并加入回归集。 反例记录（D05-inplace-003）：目标 AP 仅 5 GHz 或信道不在 1–13 范围；次级风险 密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性）。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按 种子 5365 示例：帧长 93 B、CRC16=0x4A65、RSSI -70 dBm、退避 1 s、输入约 1485 token/输出约 205 token（示例单价折算 USD 0.000691） 记录。 边界记录（D05-inplace-003）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。 复查安排（D05-inplace-003）：下次重跑 `idf.py set-target esp32s3 && idf.py menuconfig`，更新来源日期与遗留项清单。

## 命令片段与模板实操（D05-inplace-003）

以下命令按 Wi-Fi STA/AP 配网与断连 与 最小可复现构建 的路径改写后执行，输出与版本需保存到证据目录（记录 D05-inplace-003）（补充：见「最小复现构造：从现象到 20 行输入」）。

```bash
idf.py set-target esp32s3 && idf.py menuconfig
idf.py -p /dev/ttyUSB0 monitor
iw dev wlan0 link && iw dev wlan0 info
nmcli -f SSID,CH,SIGNAL,SECURITY dev wifi list
wpa_supplicant -Dnl80211 -iwlan0 -c /etc/wpa_supplicant.conf -d
# 最小可复现构建 记录：列出故障现象、时间窗口与触发条件，裁剪无关任务/外设/日志。
git diff --stat && git rev-parse --short HEAD
# 证据保存与校验：种子 5365 示例：帧长 93 B、CRC16=0x4A65、RSSI -70 dBm、退避 1 s、输入约 1485 token/输出约 205 token（示例单价折算 USD 0.000691）
sha256sum evidence_D05-inplace-003.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 现场证据采集骨架（D05-inplace-003）

```text
# 观测点：串口 115200 8N1 日志 + 手机热点/Wi-Fi 路由器 + 空口抓包网卡（monitor mode）+ 可调衰减器
# 假设 1：目标 AP 仅 5 GHz 或信道不在 1–13 范围
# 假设 2：密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性）
# 预期日志样例：I (1234) wifi:new:<6,0>, old:<1,0>, ap:0, sta:1
# 注入/回退：关闭 AP 电源 → 采集证据 → 恢复环境
# 判定：10 次上电自动重连 ≥9 次成功且 <15 s
# 方法要点：列出故障现象、时间窗口与触发条件，裁剪无关任务/外设/日志。；写 run.sh：烧录指定 commit → 按固定顺序上电 → 等待固定秒数 → 采集日志/抓包。
```

## 判定矩阵与证据（D05-inplace-003）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「最小复现构造：从现象到 20 行输入」核对：STA 反复断连 reason=201 | 扫描列表为空或目标 BSSID 不在信道内 | esp_wifi_scan_start + 空口抓包 beacon | 确认 AP 2.4 GHz 开启、信道一致、RSSI≥−80 dBm |
| 检查维度 2 | 「最小复现构造：从现象到 20 行输入」核对：认证失败 reason=202 | 密码/安全模式错误或 AP 开了 MAC 过滤 | 串口日志 + AP 侧关联日志 | 同 SSID 用手机连接成功并核对安全模式 WPA2/WPA3 |
| 检查维度 3 | 「最小复现构造：从现象到 20 行输入」核对：握手超时 reason=15/204 | PMF/加密套件兼容性或信号过弱 | 空口抓 EAPOL 四步握手 | 四步握手完整且重试 <3 次 |
| 检查维度 4 | 「最小复现构造：从现象到 20 行输入」核对：列出故障现象、时间窗口与触发条件，裁剪无关任务/外设/日志。 | 是否满足「列出故障现象、时间窗口与触发条件，裁剪无关任务/外设/日志。」 | 命令 `idf.py set-target esp32s3 && idf.py… | 通过 / 需复核（D05-inplace-003） |
| 检查维度 5 | 「最小复现构造：从现象到 20 行输入」核对：写 run.sh：烧录指定 commit → 按固定顺序上电 →… | 是否满足「写 run.sh：烧录指定 commit → 按固定顺序上电 → 等待固定秒数 →… | 命令 `idf.py set-target esp32s3 && idf.py… | 通过 / 需复核（D05-inplace-003） |

## 预算与权限边界表（D05-inplace-003）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1485 token / 输出约 205 token | 按示例单价折算 USD 0.000691；种子 5365 示例：帧长 93 B、CRC16=0x4A65、RSSI -70 dBm、退避 1 s、输入约 1485 token/输出约 205 token（示例单价折算 USD 0.000691） |
| 重试/退避 | 指数退避示例 1 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -70 dBm，帧长 93 B，CRC16=0x4A65 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D05-inplace-003 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

### 常见误区（D05-inplace-003）

- **误区 1：** 把「目标 AP 仅 5 GHz 或信道不在 1–13 范围」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D05-inplace-003）。 纠正：密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性）（记录 D05-inplace-003）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF ESP32-S3 Wi-Fi 文档 的适用版本/章节需与 Wi-Fi STA/AP 配网与断连 匹配（D05-inplace-003）。 纠正：握手兼容性或信号弱导致 reason 15/204（记录 D05-inplace-003）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性），必须保留失败输出与 diff（D05-inplace-003）。 纠正：复现依赖手工步骤或特定手机/路由器环境，换人即失效（记录 D05-inplace-003）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 5365 示例：帧长 93 B、CRC16=0x4A65、RSSI -70 dBm、退避 1 s、输入约 1485 token/输出约 205 token（示例单价折算 USD 0.000691） 仅作口径说明，上板需仪器与环境记录（D05-inplace-003）。 纠正：目标 AP 仅 5 GHz 或信道不在 1–13 范围（记录 D05-inplace-003）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D05-inplace-003）。 纠正：密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性）（记录 D05-inplace-003）。

### 验收检查清单（D05-inplace-003）

- [ ] 列出故障现象、时间窗口与触发条件，裁剪无关任务/外设/日志。（D05-inplace-003）
- [ ] 写 run.sh：烧录指定 commit → 按固定顺序上电 → 等待固定秒数 → 采集日志/抓包。（D05-inplace-003）
- [ ] 连续运行 ≥10 次统计复现率，低于 80% 时继续收敛变量。（D05-inplace-003）
- [ ] 把最小复现目录、hex/elf 校验和与网络拓扑图归档到证据目录。（D05-inplace-003）
- [ ] 10 次上电自动重连 ≥9 次成功且 <15 s（D05-inplace-003）
- [ ] 日志无 reason 201/202 连续刷屏（D05-inplace-003）
- [ ] 已保存 `idf.py set-target esp32s3 && idf.py menuconfig` 的原始输出、退出码与版本/日期（2026-12-16）（D05-inplace-003）
- [ ] 已核对 ESP-IDF ESP32-S3 Wi-Fi 文档 的适用版本/章节并标注来源（D05-inplace-003）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D05-inplace-003）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D05-inplace-003）

### 关联页面（D05-inplace-003）

- R05 对应新增页：[r05-001-min-repro-wifi-provision.md](r05-001-min-repro-wifi-provision.md)
- 同模块关联：[r03-005-hypothesis-loop.md](r03-005-hypothesis-loop.md)
- 跨模块阅读 D08：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 跨模块入口（D10）：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)

### 来源与访问日期（D05-inplace-003）

以下来源用于「最小复现构造：从现象到 20 行输入」R05 原位补充的口径核对（记录 D05-inplace-003），核验日期统一为 2026-12-16；价格、许可、版本与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 Wi-Fi 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-inplace-003）
- ESP-IDF 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-inplace-003）
- wpa_supplicant.conf 参考：[https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf](https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-inplace-003）
- Linux 内核网络文档：[https://docs.kernel.org/networking/index.html](https://docs.kernel.org/networking/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-inplace-003）
- RFC 2131 DHCP：[https://www.rfc-editor.org/rfc/rfc2131.html](https://www.rfc-editor.org/rfc/rfc2131.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-inplace-003）
