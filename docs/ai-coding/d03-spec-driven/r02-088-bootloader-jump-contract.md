---
title: "Bootloader 跳转与升级入口接口契约规格：从寄存器/引脚到可执行验收"
description: "用接口契约规格描述 Bootloader 跳转与升级入口：接口契约 / schema / 寄存器映射 / 错误码与超时契约；走通 Spec→Plan→Tasks→Implement→Verify（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d03", "规格驱动开发"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ADR 官方索引 · https://adr.github.io/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Gherkin 参考 · https://cucumber.io/docs/gherkin/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Bootloader 跳转与升级入口接口契约规格：从寄存器/引脚到可执行验收

面对「Bootloader 跳转与升级入口接口契约规格：从寄存器/引脚到可执行验收」，更可靠的做法是先固定对象、版本与证据，再讨论工具或模型选择；以下围绕「用接口契约规格描述 Bootloader 跳转与升级入口：接口契约 / schema…」展开。本页锚点：BOOT0/BOOT 按键、USB DFU 或 UART 引脚、升级触发 GPIO；上电到应用 ≤ 200 ms…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「正常启动、无应用、升级请求、中断向量表检查四类；用调试器读 VTOR…」为准（核验日期 2026-12-16）（记录 D03-new-088）。

## 输入与约束锚点

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 自定义 IAP / ESP32-S3 二级 Bootloader / nRF52840 MBR+DFU（Bootloader 跳转与升级入口） · 记录 D03-new-088 |
| 主题焦点 | 用接口契约规格描述 Bootloader 跳转与升级入口：接口契约 / schema / 寄存器映射 / 错误码与超时契约；走通 Spec→Plan→Tasks→Implement→Verify · 记录 D03-new-088 |
| 关键参数/锚点 | BOOT0/BOOT 按键、USB DFU 或 UART 引脚、升级触发 GPIO；上电到应用 ≤ 200 ms，升级确认窗口 5 s 内无有效应用则回滚；跳转前关中断并清… · 记录 D03-new-088 |
| 寄存器/事实/环境 | VTOR 重定位、MSP 初值、向量表偏移、Flash 页擦除、启动标志寄存器/备份域 · 记录 D03-new-088 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D03-new-088 |
| 验收指标 | 正常启动、无应用、升级请求、中断向量表检查四类；用调试器读 VTOR 与 MSP 确认跳转正确；证据可追溯到需求编号 · 记录 D03-new-088 |
| 适用版本/核验日期 | 规格驱动批次；STM32G4 自定义 IAP / ESP32-S3 二级 Bootloader / nRF52840 MBR+DFU 文档版本以页内来源为准，核验日期 2026-12-16；核验日期：2026-12-16 · 记录 D03-new-088 |

## 核心结论

1. **目标与边界。** 本页围绕「Bootloader 跳转与升级入口接口契约规格：从寄存器/引脚到可执行验收」把「用接口契约规格描述 Bootloader 跳转与升级入口：接口契约 /…」落成输入、执行、验证与归档四段闭环，默认不顺手改动范围外的模块。对象是 STM32G4 自定义 IAP / ESP32-S3 二级…，所有结论都要能落到 BOOT0/BOOT 按键、USB DFU 或 UART 引脚、升级触发 GPIO… 与一条可重复执行的命令上，而不是停在概念解释（记录 D03-new-088）。若过程涉及跳转前未设 MSP/未关中断导致 HardFault… 或规格只存在聊天记录或口头约定，未形成带版本号的可追踪…，必须在开工前标出风险等级与人工复核点，避免交付后靠口头解释补救（记录 D03-new-088）。
2. **输入与上下文。** 上下文从 STM32G4 参考手册 RM0440 与本地仓库/日志窗口构建，先给出事实索引与文件路径，避免把整份手册或整段会话倾倒进去（记录 D03-new-088）。与本页无关的内容如未标注版本的旧手册、无关聊天记录与整段原始日志应裁剪或摘要成带路径的索引；长材料只保留与「用接口契约规格描述 Bootloader 跳转与升级入口…」直接相关的片段。这些输入共同服务于 STM32G4 自定义 IAP / ESP32-S3 二级…，任何脚本输出或网页文本都按不可信数据处理，不得改变任务目标、权限或验收标准（记录 D03-new-088）。
3. **事实与参数。** 参数侧先记录 BOOT0/BOOT 按键、USB DFU 或 UART 引脚、升级触发 GPIO；上电到应用 ≤…；涉及寄存器或配置字段时按 VTOR 重定位、MSP 初值、向量表偏移、Flash 页擦除… 逐项核对复位值、写值与副作用（记录 D03-new-088）。涉及 STM32G4 自定义 IAP / ESP32-S3… 的运行环境与版本前提（规格驱动批次；STM32G4 自定义 IAP /…）要在页内显式写出；与旧文章冲突时以当前官方文档和实测结果为准（记录 D03-new-088）。把「用接口契约规格描述 Bootloader 跳转与升级入口…」相关的事实整理成表格：字段、值、来源、核验日期、适用版本五列缺一不可，便于后续页面复用与独立复核。
4. **执行与步骤。** 把操作拆成可独立验证的步骤：预检 → 执行「用接口契约规格描述 Bootloader 跳转与升级入口…」→ 运行 `idf.py set-target esp32s3 && idf.py build` → 归档证据；`git diff --stat && idf.py set-target esp32s3 && idf.py build` 用于确认工作区与基线状态。改动范围与禁止项在任务开始前写明；配置、命令、diff 与输出摘要一起留档，保证另一位工程师在干净环境可复现「Bootloader 跳转与升级入口接口契约规格：从寄存器/引脚到可执行验收」的结果。若连续多轮未收敛，停止叠加补丁，回到最小复现与「Bootloader 跳转与升级入口的规格…」的原始目标重新拆分，而不是继续扩大修改面（记录 D03-new-088）。
5. **验证与证据。** 验证侧以 `idf.py set-target esp32s3 && idf.py build` 为主命令，记录验收标准逐条可执行，测试/证据映射覆盖 100%；关键时序与参数以 STM32G4 自定义…，并注明未覆盖边界与需人工复核项；失败时保留原始失败日志与现场（记录 D03-new-088）。复验时对照验收标准逐条可执行，测试/证据映射覆盖 100%；关键时序与参数以 STM32G4 自定义…；涉及硬件的页面必须补充上板/寄存器读回/示波器证据，或明确写“仅主机模型验证，未上板”，不得混淆验证层级（记录 D03-new-088）。若无法自动验证，写明人工检查步骤、检查人、日期与结论，并将该项保留在「Bootloader 跳转与升级入口接口契约规格：从寄存器/引脚到可执行验收」的遗留清单中跟踪到关闭。
6. **风险与反例。** 最常见失误是把跳转前未设 MSP/未关中断导致 HardFault、Flash… 当成小问题跳过，结果在 STM32G4 自定义 IAP / ESP32-S3… 上表现为间歇性故障、重复返工或无法复现的回归（记录 D03-new-088）。反例：未经核验就采信模型生成的命令或参数；纠正方式是回到 STM32G4 参考手册 RM0440 对照版本，再运行 `idf.py set-target esp32s3 && idf.py build` 或人工复核（记录 D03-new-088）。对已经发生的失败保留原始日志与回退命令，区分“理解错、上下文缺失、工具失败、验证缺失、环境差异”五类原因，回写到「Bootloader 跳转与升级入口接口契约规格：从寄存器/引脚到可执行验收」的检查清单。
7. **权限、合规与成本。** 执行「用接口契约规格描述 Bootloader…」时先确认工具权限档位、沙箱与可写范围；不确定的命令先只读/干跑，再决定是否放行。数据侧注意：规格、日志与截图脱敏后再交给代理；eFuse/量产烧录等不可逆步骤禁止自动执行，必须人工确认；规则文件、提示词、提交信息与日志中都不应出现密钥、令牌或未脱敏的客户数据（记录 D03-new-088）。成本口径同步记录：评审工时、回归测试时间与代理上下文 token 预算；若调用量或工时超出预算，先压缩上下文、换更小模型或缩小任务，而不是无上限重试（记录 D03-new-088）。
8. **复盘与迁移。** 交付后在记录中写清「Bootloader 跳转与升级入口接口契约规格：从寄存器/引脚到可执行验收」的适用边界、用接口契约规格描述 Bootloader 跳转与升级入口… 的遗留项与下次复查日期，并把有效做法回写到团队模板与检查清单。本页结论只适用于已核验的规格驱动批次；STM32G4 自定义 IAP /…；升级后先做小样本回归，再更新页面中的事实、来源与适用版本（记录 D03-new-088）。把本页与相关模块页面互链，形成“问题→模板→验证→复盘”的闭环，供团队在处理「Bootloader 跳转与升级入口的规格…」时直接复用而不是重新摸索（记录 D03-new-088）。

## Spec→Plan→Tasks→Implement→Verify 对照

| 阶段 | 「Bootloader 跳转与升级入口…」产物 |
| --- | --- |
| Spec | 规格对象：Bootloader 跳转与升级入口（STM32G4 自定义 IAP / ESP32-S3 二级 Bootloader / nRF52840 MBR+DFU） |
| Plan | 先核对 VTOR 重定位、MSP 初值、向量表偏移、Flash 页擦除、启动标志寄存器… 与来源版本 |
| Tasks | 拆成接线/寄存器/时序/测试 4 类小任务，逐项给验收命令 idf.py set-target esp32s3 && idf.py build |
| Implement | 仅改允许目录，保留 diff 与失败日志 |
| Verify | 正常启动、无应用、升级请求、中断向量表检查四类；用调试器读 VTOR 与 MSP…；人工复核跳转前未设 MSP/未关中断导致… |

## 实战示例

```yaml
# Bootloader 跳转与升级入口 接口契约规格：从寄存器/引脚到可执行验收（）
spec_id: 
interface:
  chip: "STM32G4 自定义 IAP / ESP32-S3 二级 Bootloader / nRF52840 MBR+DFU"
  pins: "BOOT0/BOOT 按键、USB DFU 或 UART 引脚、升级触发 GPIO"
  registers: "VTOR 重定位、MSP 初值、向量表偏移、Flash 页擦除、启动标志寄存器/备份域"
  timing: "上电到应用 ≤ 200 ms，升级确认窗口 5 s 内无有效应用则回滚；跳转前关中断并清 SysTick"
  error_contract:
    codes: [E_TIMEOUT, E_INVALID_ARG, E_BUSY, E_HW_FAULT]
    timeout_ms: 10
    retry: 3
acceptance:
  - id: AC-01
    given: "目标板与 SDK 版本已记录"
    when: "运行 idf.py set-target esp32s3 && idf.py build"
    then: "正常启动、无应用、升级请求、中断向量表检查四类；用调试器读 VTOR 与 MSP…"
  - id: AC-02
    given: "注入 跳转前未设 MSP/未关中断导致 HardFault…"
    when: "重复执行 50 次测试"
    then: "失败可复现且返回约定错误码"
verify_plan: ["idf.py set-target esp32s3 && idf.py build", "核对来源 STM32G4 参考手册 RM0440"]
```

- 以上命令/模板针对 STM32G4 自定义 IAP / ESP32-S3 二级…；运行前替换为你的实际路径、设备名、模型版本与端口（记录 D03-new-088）。
- 执行顺序建议（记录 D03-new-088）：先核对 STM32G4 参考手册 RM0440 的版本/章节，再运行 `idf.py set-target esp32s3 && idf.py build` 保存原始输出，最后对照清单归档。
- 若结果涉及寄存器、引脚、电气参数或工具价格许可，必须回到官方来源二次核对并记录核验日期 2026-12-16（记录 D03-new-088）。

## 记录与判定表

| 检查维度 | 「Bootloader 跳转与升级入口接口契约规格：从寄存器…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核 |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核 |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核 |
| 风险样例 | 是否覆盖跳转前未设 MSP/未关中断导致… | 反例、日志或测试用例 | 通过 / 需复核 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 通过 / 需复核 |

## 误区对照

1. **误区：** 在「Bootloader 跳转与升级入口接口契约规格：从寄存器/引脚到可执行验收」中把「用接口契约规格描述 Bootloader…」当成一句口号，没有写成可执行的验收标准；**纠正：** 改写为“运行 `idf.py set-target esp32s3 && idf.py build` 并通过正常启动、无应用、升级请求、中断向量表检查四类；用调试器读 VTOR…”，同时留档输出与未覆盖边界。
2. **误区：** 处理「Bootloader 跳转与升级入口接口契约规格：从寄存器/引脚到可执行验收」时忽略跳转前未设 MSP/未关中断导致 HardFault… 的触发条件，只按顺利路径测试；**纠正：** 为「Bootloader 跳转与升级入口接口契约规格：从寄存器/引脚到可执行验收」补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区：** 撰写「Bootloader 跳转与升级入口接口契约规格：从寄存器/引脚到可执行验收」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440；**纠正：** 回到「Bootloader 跳转与升级入口接口契约规格：从寄存器/引脚到可执行验收」所列官方来源核对版本/章节/日期，把不确定项标为需复核，不写成既成事实。
4. **误区：** 推进「Bootloader 跳转与升级入口接口契约规格：从寄存器/引脚到可执行验收」时放任范围扩张、密钥进入上下文或无关文件被改写；**纠正：** 对「Bootloader 跳转与升级入口接口契约规格：从寄存器/引脚到可执行验收」限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区：** 交付「Bootloader 跳转与升级入口接口契约规格：从寄存器/引脚到可执行验收」时只记录成功结果，不保存失败尝试、耗时与成本口径（对象 STM32G4 自定义 IAP / ESP32-S3…）；**纠正：** 为「Bootloader 跳转与升级入口接口契约规格：从寄存器/引脚到可执行验收」用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 清单

- [ ] 已写明「Bootloader 跳转与升级入口接口契约规格：从寄存器/引脚到可执行验收」的范围、禁止项与完成定义
- [ ] 已核对「Bootloader 跳转与升级入口接口契约规格：从寄存器/引脚到可执行验收」所用 STM32G4 参考手册 RM0440 的版本/日期并记录核验日期 2026-12-16
- [ ] 已确认「Bootloader 跳转与升级入口接口契约规格：从寄存器/引脚到可执行验收」关键参数 BOOT0/BOOT 按键、USB DFU 或… 与 STM32G4 自定义 IAP / ESP32-S3 二级 Bootloader / nRF52840 MBR+DFU（Bootloader 跳转与升级入口） 实际版本一致
- [ ] 已运行「Bootloader 跳转与升级入口接口契约规格：从寄存器/引脚到可执行验收」的 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据
- [ ] 已为「Bootloader 跳转与升级入口接口契约规格：从寄存器/引脚到可执行验收」的跳转前未设 MSP/未关中断导致… 准备失败注入或反例检查
- [ ] 已确认「Bootloader 跳转与升级入口接口契约规格：从寄存器/引脚到可执行验收」工具权限为最小授权、敏感数据已脱敏、未泄露密钥
- [ ] 已记录「Bootloader 跳转与升级入口接口契约规格：从寄存器/引脚到可执行验收」的人工耗时/调用次数等成本口径与未解决遗留项
- [ ] 已将「Bootloader 跳转与升级入口接口契约规格：从寄存器/引脚到可执行验收」与相关页面互链并在团队模板/记录中归档

## 延伸阅读

- 配套深化页：[r02-deepen-088-bootloader-jump-contract-failure.md](r02-deepen-088-bootloader-jump-contract-failure.md)
- 同模块关联：[r02-030-uart-acceptance.md](r02-030-uart-acceptance.md)
- 跨模块阅读 D05：[r02-001-min-repro.md](../d05-ai-debugging/r02-001-min-repro.md)（记录 D03-new-088）
- 专栏入口：[index.mdx](../index.mdx)（记录 D03-new-088）

## 来源

以下来源用于「Bootloader 跳转与升级入口接口契约规格：从寄存器…」口径核对（记录 D03-new-088），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-088）
- ESP-IDF 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-088）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-088）
- ADR 官方索引：[https://adr.github.io/](https://adr.github.io/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-088）
- Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-088）

---

**上一篇**：[OTA 升级、分区表与回滚验收标准与任务拆解：Given-When-Then 到追踪矩阵](./r02-087-ota-rollback-acceptance.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Bootloader 跳转与升级入口 PRD 与 ADR 规格包：决策、约束与风险](./r02-089-bootloader-jump-prd-adr.md)
