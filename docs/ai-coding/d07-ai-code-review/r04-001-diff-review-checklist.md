---
title: "diff 审查清单与风险分级：电源保护 R04 实战"
description: "按正确性、边界、错误码、证据与回滚审查代理生成的 diff；结合 过流/过温保护状态机（STM32G4 COMP+ADC+BKIN / ESP32-S3 MCPWM Fault / nRF52840 COMP）给出可执行步骤、模板、反例与验（第2层 R04，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d07", "round/r04", "AI 辅助代码审查", "新写", "power-protect"]
category: AI 辅助开发
round: R04
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 MCPWM 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OWASP LLM Top 10 · https://genai.owasp.org/llm-top-10/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "SPDX 许可证列表 · https://spdx.org/licenses/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# diff 审查清单与风险分级：电源保护 R04 实战

「diff 审查清单与风险分级：电源保护 R04 实战」面向需要交付结果的读者：读完应能说清对象 STM32G4 COMP+ADC+BKIN / ESP32-S3 MCPWM Fault…、关键参数 分流电阻与比较器输入、NTC 分压、MOSFET 栅极驱动、FAULT 锁存与 MCU 复位…… 与如何证明结果正确。 本页记录 D07-new-001：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「注入过流/短路/过温/堵转，验证封波锁存、故障码上报与恢复条件，示波器记录响应时间…」，核验日期 2026-12-16。

## 输入与约束锚点：diff 审查清单与风险分级…（D07-new-001）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 COMP+ADC+BKIN / ESP32-S3 MCPWM Fault / nRF52840 COMP（过流… · 记录 D07-new-001 |
| 主题焦点 | 按正确性、边界、错误码、证据与回滚审查代理生成的 diff；结合 过流/过温保护状态机（STM32G4 COMP+ADC+BKIN / ESP32-S3 MCPWM Fault / nRF52840 COMP… · 记录 D07-new-001 |
| 关键参数/锚点 | 分流电阻与比较器输入、NTC 分压、MOSFET 栅极驱动、FAULT 锁存与 MCU 复位…；硬件过流封波 <1 µs，软件过温响应 <10 ms，恢复需人工确认或温度低于阈值 5 °C…；记录 D07-new-001 · 记录 D07-new-001 |
| 寄存器/事实/环境 | STM32G4 COMP_CSR 与 TIM1_BKIN/BDTR；ESP32-S3 MCPWM 故障检测与刹车；nRF52840 COMP 阈值配置；手册依据：STM32G4 RM0440 COMP/TIM1 与 ADC 章节；ESP-IDF ESP32-S3 MCPWM 文档；nRF52840 产品规格书 COMP 章节 · 记录 D07-new-001 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D07-new-001 |
| 验收指标 | 注入过流/短路/过温/堵转，验证封波锁存、故障码上报与恢复条件，示波器记录响应时间；证据可追溯到需求编号与官方手册章节（D07-new-001） · 记录 D07-new-001 |
| 适用版本/核验日期 | STM32G4 RM0440 COMP/TIM1 与 ADC 章节；ESP-IDF ESP32-S3 MCPWM 文档；nRF52840 产品规格书 COMP 章节；核验日期 2026-12-16（D07-new-001…；核验日期：2026-12-16 · 记录 D07-new-001 |

## 事实与参数记录（D07-new-001）

- **事实 1：** STM32G4 内置比较器 COMP 可通过 COMP_CSR 配置输入源、阈值与输出极性（D07-new-001）（补充：见「diff 审查清单与风险分级：电源保护 R04 实战」）
- **事实 2：** STM32G4 TIM1_BKIN 可接收比较器/外部故障信号，触发 BDTR 刹车并关闭互补输出（D07-new-001）（补充：见「diff 审查清单与风险分级：电源保护 R04 实战」）
- **事实 3：** ESP32-S3 MCPWM 文档提供 fault 检测与 trip/brake 机制，用于过流封波（D07-new-001）（补充：见「diff 审查清单与风险分级：电源保护 R04 实战」）
- **事实 4：** nRF52840 COMP 比较器可配置参考与迟滞，适合低功耗阈值检测（D07-new-001）（补充：见「diff 审查清单与风险分级：电源保护 R04 实战」）
- **事实 5：** 硬件过流封波目标 <1 µs，软件过温轮询仅作慢速备份且响应目标 <10 ms（D07-new-001）（补充：见「diff 审查清单与风险分级：电源保护 R04 实战」）
- **事实 6：** 过流阈值示例 5 A 对应 10 mΩ 分流电阻压降 50 mV，需按 ADC/比较器量程核算（D07-new-001）（补充：见「diff 审查清单与风险分级：电源保护 R04 实战」）
- **事实 7：** 过温阈值示例 85 °C，并设置 5 °C 迟滞或人工确认后才允许恢复（D07-new-001）（补充：见「diff 审查清单与风险分级：电源保护 R04 实战」）
- **事实 8：** 故障状态机至少包含 NORMAL、FAULT_LATCHED、COOLDOWN、RECOVER 四态（D07-new-001）（补充：见「diff 审查清单与风险分级：电源保护 R04 实战」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 3064/4095、Vref 3300 mV 换算约 2469 mV；PWM 周期 4160 tick、占空比 852‰ 对应比较值 3544（D07-new-001）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D07-new-001）（补充：见「diff 审查清单与风险分级：电源保护 R04 实战」）

## 场景拆解与适用边界：diff 审查清单与风险分级…（D07-new-001）

本页从工程落地角度拆解「diff 审查清单与风险分级：电源保护 R04 实战」，把「按正确性、边界、错误码、证据与回滚审查代理生成的 diff；结合 过流/过温保护状态机…」转成可执行的输入、动作、产物与证据，覆盖 STM32G4 COMP+ADC+BKIN / ESP32-S3 MCPWM…。

本页 diff-review-checklist 强调证据层级：编译通过不等于测试通过，主机模型通过也不等于上板通过；涉及 按正确性、边界、错误码、证据与回滚审查代理生成的 diff；结合 过流/过温保护状态机… 的寄存器、时序或电气参数必须回到 STM32G4 参考手册 RM0440 核对并标注验证方式（D07-new-001）。

若本页 diff-review-checklist 的检查结果与预期不一致，按三步处理：保存失败现场 → 对照 STM32G4 参考手册 RM0440 核对版本/章节 → 用 idf.py set-target esp32s3 && idf.py build 构造最小回归断言。修复后在记录 D07-new-001 中写明旧结论、新结论与复查日期。

## 操作要点（8 条）（D07-new-001）

1. **范围与完成定义。** 处理「diff 审查清单与风险分级：电源保护 R04 实战」时先把完成定义落成可执行条件：注入过流/短路/过温/堵转，验证封波锁存、故障码上报与恢复条件，示波器记录响应时间…；改动范围限定在 过流/过温保护状态机 的规格、实现、测试与验收证据（D07-new-001），不顺手重构无关模块。 记录 D07-new-001 的对象为 STM32G4 COMP+ADC+BKIN / ESP32-S3 MCPWM…，范围为 过流/过温保护状态机 的规格、实现、测试与验收证据（D07-new-001）。
2. **输入证据与上下文。** 把 STM32G4 参考手册 RM0440 的官方章节与本地命令输出放在同一证据目录，按 STM32G4 COMP+ADC+BKIN / ESP32-S3 MCPWM… 的版本过滤；与 按正确性、边界、错误码、证据与回滚审查代理生成的 diff；结合 过流/过温保护状态机… 无关的长日志先裁剪成带路径的索引。 本页输入标识 diff-review-checklist，来源锚点 STM32G4 参考手册 RM0440，禁止噪声 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 事实层先锁定版本前提（STM32G4 RM0440 COMP/TIM1 与 ADC 章节；ESP-IDF ESP32-S3 MCPWM 文档；nRF52840 产品规格书…），再引用 STM32G4 COMP_CSR 与 TIM1_BKIN/BDTR；ESP32-S3 MCPWM 故障检测与刹车；nRF52840 COMP 阈值配置；手册依据… 与 分流电阻与比较器输入、NTC 分压、MOSFET 栅极驱动、FAULT 锁存与 MCU 复位…；硬件过流封波 <1 µs…；旧文章与当前官方文档冲突时以当前官方文档和可复现实验为准（补充：见「diff 审查清单与风险分级：电源保护 R04 实战」）。 核验口径 D07-new-001：参数 分流电阻与比较器输入、NTC 分压、MOSFET 栅极驱动、FAULT 锁存与 MCU 复位…；硬件过流封波 <1 µs…；手册依据 STM32G4 RM0440 COMP/TIM1 与 ADC 章节；ESP-IDF ESP32-S3 MCPWM 文档；nRF52840 产品规格书…。
4. **执行步骤与复现。** 把复现命令写成脚本并固定顺序：`git diff --stat && git diff --check && idf.py…` 采集基线，修改后执行 `idf.py set-target esp32s3 && idf.py build` 比较修复前后输出，失败则回退到上一可复现点（补充：见「diff 审查清单与风险分级：电源保护 R04 实战」）。 步骤记录 D07-new-001：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 「diff 审查清单与风险分级：电源保护 R04 实战」的通过标准不是“能跑”，而是 注入过流/短路/过温/堵转，验证封波锁存、故障码上报与恢复条件，示波器记录响应时间… 可重复复现；涉及硬件时明确区分主机模型验证与上板验证，不得混写。 通过标准（D07-new-001）：注入过流/短路/过温/堵转，验证封波锁存、故障码上报与恢复条件，示波器记录响应时间…；证据形态 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（过流/过温保护状态机）（补充：见「diff 审查清单与风险分级：电源保护 R04 实战」）。
6. **失败模式与纠偏。** 重点检查 仅靠软件轮询导致延迟过大、故障只清标志不锁存、重启即再次过流、比较器迟滞不足 与 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件：前者影响功能正确性，后者影响可追溯性与验收有效性，两者都应有对应检查项或测试用例（补充：见「diff 审查清单与风险分级：电源保护 R04 实战」）。 反例记录（D07-new-001）：仅靠软件轮询导致延迟过大、故障只清标志不锁存、重启即再次过流、比较器迟滞不足；次级风险 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「diff 审查清单与风险分级：电源保护 R04 实战」）。
7. **权限数据与成本边界。** 权限按最小授权处理：只开放完成「diff 审查清单与风险分级：电源保护 R04 实战」所需的目录、工具与网络端点，写操作与命令执行保留审批，敏感路径与密钥不进入上下文。 边界记录（D07-new-001）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径 评审工时、回归测试时间与代理上下文 token 预算（D07-new-001）（补充：见「diff 审查清单与风险分级：电源保护 R04 实战」）。
8. **归档复查与迁移。** 本页结论只适用于已核验的 STM32G4 RM0440 COMP/TIM1 与 ADC 章节；ESP-IDF ESP32-S3 MCPWM 文档；nRF52840 产品规格书…；升级后先做小样本回归，再更新页面事实、来源日期与相关模板（D07-new-001）（补充：见「diff 审查清单与风险分级：电源保护 R04 实战」）。 复查安排（D07-new-001）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 COMP/TIM1 与 ADC 章节；ESP-IDF ESP32-S3 MCPWM 文档；nRF52840 产品规格书…（补充：见「diff 审查清单与风险分级：电源保护 R04 实战」）。

### 审查证据与严重度判定（D07-new-001）

```diff
# R04 审查关注样例（D07-new-001）
-  return status;  # 反例：忽略错误码、单位与边界
+  if (status != 0) { log_err(status, "D07-new-001"); return status; }
+  if (!buf || len > MAX_LEN) return E_INVALID_ARG;
+  /* 证据：注入过流/短路/过温/堵转，验证封波锁存、故障码上报与恢复条件，示波器记录响应时间；审查员：@firmware-owner */
```

| 严重度 | 判定条件 | 处置 | 证据（D07-new-001） |
| --- | --- | --- | --- |
| 阻断 | 仅靠软件轮询导致延迟过大、故障只清标志不锁存、重启即再次过流… | 修复并补回归用例 | 命令输出+diff |
| 重要 | 边界/错误码/单位不一致 | 复核并记录结论 | 记录 D07-new-001 |
| 建议 | 可读性与命名 | 不阻断合并 | 评审意见 |
| 误报 | 无法复现或无证据 | 标注理由关闭 | 记录 D07-new-001 |

## 记录与判定表：diff 审查清单与风险分级…（D07-new-001）

| 检查维度 | 「diff 审查清单与风险分级：电源保护 R04 实战」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D07-new-001） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D07-new-001） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D07-new-001） |
| 风险样例 | 是否覆盖 仅靠软件轮询导致延迟过大、故障只清标志不锁存、重启即再次过流… | 反例、日志或测试用例 | 记录 D07-new-001 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D07-new-001 |

## 反模式提醒（D07-new-001）

1. **误区（D07-new-001）：** 在「diff 审查清单与风险分级：电源保护 R04 实战」中把「按正确性、边界、错误码、证据与回滚审查代理生成的 diff；结合 过流…」当口号，没有写成可执行验收标准（D07-new-001）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 注入过流/短路/过温/堵转，验证封波锁存、故障码上报与恢复条件，示波器记录响应时间…，留档输出与未覆盖边界。
2. **误区（D07-new-001）：** 处理「diff 审查清单与风险分级：电源保护 R04 实战」时忽略 仅靠软件轮询导致延迟过大、故障只清标志不锁存、重启即再次过流… 的触发条件，只按顺利路径测试（D07-new-001）；**纠正：** 为 D07-new-001 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D07-new-001）：** 撰写「diff 审查清单与风险分级：电源保护 R04 实战」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D07-new-001）；**纠正：** 回到 D07-new-001 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D07-new-001）：** 推进「diff 审查清单与风险分级：电源保护 R04 实战」时放任范围扩张、密钥进入上下文或无关文件被改写（D07-new-001）；**纠正：** 对 D07-new-001 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D07-new-001）：** 交付「diff 审查清单与风险分级：电源保护 R04 实战」时只记录成功结果，不保存失败尝试、耗时与成本口径（D07-new-001）；**纠正：** 为 D07-new-001 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收检查清单（D07-new-001）

- [ ] 已写明「diff 审查清单与风险分级：电源保护 R04 实战」的范围、禁止项与完成定义（D07-new-001）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D07-new-001）（补充：见「diff 审查清单与风险分级：电源保护 R04 实战」）
- [ ] 已确认关键参数 分流电阻与比较器输入、NTC 分压、MOSFET 栅极驱动、FAULT 锁存与… 与 STM32G4 COMP+ADC+BKIN /… 实际版本一致（D07-new-001）（补充：见「diff 审查清单与风险分级：电源保护 R04 实战」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D07-new-001）（补充：见「diff 审查清单与风险分级：电源保护 R04 实战」）
- [ ] 已为 仅靠软件轮询导致延迟过大、故障只清标志不锁存、重启即再次过流… 准备失败注入或反例检查（D07-new-001）（补充：见「diff 审查清单与风险分级：电源保护 R04 实战」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D07-new-001）（补充：见「diff 审查清单与风险分级：电源保护 R04 实战」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D07-new-001）（补充：见「diff 审查清单与风险分级：电源保护 R04 实战」）
- [ ] 已将本页与相关 R04 页面互链并在团队模板/记录中归档（D07-new-001）（补充：见「diff 审查清单与风险分级：电源保护 R04 实战」）

## 相关条目（D07-new-001）

- R04 配套深化页：[r04-deepen-001-diff-review-checklist-failure.md](r04-deepen-001-diff-review-checklist-failure.md)
- R04 原位补强原页：[r01-002-diff.md](r01-002-diff.md)
- 同模块关联：[r04-006-license-supply-review.md](r04-006-license-supply-review.md)（补充：见「diff 审查清单与风险分级：电源保护 R04 实战」）
- 跨模块阅读 D10：[r04-001-chunking-code-fence.md](../d10-knowledge-rag/r04-001-chunking-code-fence.md)（补充：见「diff 审查清单与风险分级：电源保护 R04 实战」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「diff 审查清单与风险分级：电源保护 R04 实战」）

## 来源与核验日期（D07-new-001）

以下来源用于「diff 审查清单与风险分级：电源保护 R04 实战」口径核对（记录 D07-new-001），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-new-001）（补充：见「diff 审查清单与风险分级：电源保护 R04 实战」）
- ESP-IDF ESP32-S3 MCPWM 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-new-001）（补充：见「diff 审查清单与风险分级：电源保护 R04 实战」）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-new-001）（补充：见「diff 审查清单与风险分级：电源保护 R04 实战」）
- OWASP LLM Top 10：[https://genai.owasp.org/llm-top-10/](https://genai.owasp.org/llm-top-10/)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-new-001）
- SPDX 许可证列表：[https://spdx.org/licenses/](https://spdx.org/licenses/)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-new-001）（补充：见「diff 审查清单与风险分级：电源保护 R04 实战」）
