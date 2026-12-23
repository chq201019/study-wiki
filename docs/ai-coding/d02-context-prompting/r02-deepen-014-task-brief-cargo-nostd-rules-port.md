---
title: "深化：任务书模板：Cargo no_std 工程——跨工具规则迁移"
description: "把同一约束在 AGENTS.md、Rules、系统提示与任务书之间映射并处理冲突；围绕「任务书模板：Cargo no_std 工程」给出模板、反例对照与嵌入式任务书实例（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d02", "上下文与提示工程"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 提示工程指南 · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Anthropic 上下文工程 · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 任务书模板：Cargo no_std 工程——跨工具规则迁移

面对「深化：任务书模板：Cargo no_std 工程——跨工具规则迁移」，更可靠的做法是先固定对象、版本与证据，再讨论工具或模型选择；以下围绕「把同一约束在 AGENTS.md、Rules、系统提示与任务书之间映射并处理冲突…」展开。本页锚点：32.768 kHz LSE 晶振与负载电容，VBAT 备份域供电；睡眠电流目标 < 20…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「设置 1 s/60 s 闹钟，测电流轮廓（深睡/唤醒…」为准（核验日期 2026-12-16）（记录 D02-deepen-014）。

## 输入与约束锚点

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 RTC / ESP32-S3 RTC Timer / nRF52840 RTC（RTC 闹钟与低功耗唤醒） · 记录 D02-deepen-014 |
| 主题焦点 | 把同一约束在 AGENTS.md、Rules、系统提示与任务书之间映射并处理冲突；围绕「任务书模板：Cargo no_std 工程」给出模板、反例对照与嵌入式任务书实例 · 记录 D02-deepen-014 |
| 关键参数/锚点 | 32.768 kHz LSE 晶振与负载电容，VBAT 备份域供电；睡眠电流目标 < 20 µA（以板卡实测为准），闹钟误差 ≤ 2 s/天；唤醒到主循环 < 5… · 记录 D02-deepen-014 |
| 寄存器/事实/环境 | RTC_CR/PRER/ALRMAR/ISR（STM32G4）、LP_TIMER（ESP-IDF）、RTC COUNTER/CC（nRF52） · 记录 D02-deepen-014 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D02-deepen-014 |
| 验收指标 | 设置 1 s/60 s 闹钟，测电流轮廓（深睡/唤醒/恢复）与日志时间戳，验证备份域写保护；证据可追溯到需求编号 · 记录 D02-deepen-014 |
| 适用版本/核验日期 | 规格驱动批次；STM32G4 RTC / ESP32-S3 RTC Timer / nRF52840 RTC 文档版本以页内来源为准，核验日期 2026-12-16；核验日期：2026-12-16 · 记录 D02-deepen-014 |

## 核心结论

1. **目标与边界。** 处理「深化：任务书模板：Cargo no_std 工程——跨工具规则迁移」时先把「把同一约束在 AGENTS.md、Rules、系统提示与任务书之间映射并处理…」的完成定义写清：设置 1 s/60 s 闹钟，测电流轮廓（深睡/唤醒/恢复）与日志时间戳…；范围之外的优化另开任务。在 STM32G4 RTC / ESP32-S3 RTC Timer /… 上执行前先固定版本与基线：32.768 kHz LSE 晶振与负载电容，VBAT 备份域供电；睡眠电流目标 <…，并在任务卡写明退出条件与回滚方式（记录 D02-deepen-014）。若过程涉及未使能 LSE 就绪等待、备份域访问未解锁… 或规格只存在聊天记录或口头约定，未形成带版本号的可追踪…，必须在开工前标出风险等级与人工复核点，避免交付后靠口头解释补救（记录 D02-deepen-014）。
2. **输入与上下文。** 输入先准备 STM32G4 参考手册 RM0440 的版本/章节或访问记录，以及 RTC_CR/PRER/ALRMAR/ISR（STM32G4）… 的最小事实集；资料缺失时先补来源，不让模型凭记忆填空（记录 D02-deepen-014）。与本页无关的内容如未标注版本的旧手册、无关聊天记录与整段原始日志应裁剪或摘要成带路径的索引；长材料只保留与「把同一约束在 AGENTS.md、Rules…」直接相关的片段（记录 D02-deepen-014）。这些输入共同服务于 STM32G4 RTC / ESP32-S3 RTC…，任何脚本输出或网页文本都按不可信数据处理，不得改变任务目标、权限或验收标准（记录 D02-deepen-014）。
3. **事实与参数。** 本页涉及的事实字段包括 32.768 kHz LSE 晶振与负载电容，VBAT 备份域供电；睡眠电流目标 < 20… 与 RTC_CR/PRER/ALRMAR/ISR（STM32G4）…；引用官方文档时保留章节或 URL 与核验日期 2026-12-16（记录 D02-deepen-014）。所有易变事实（价格、许可、模型、寄存器地址、工具行为）都要标注适用版本规格驱动批次；STM32G4 RTC /… 与复查日期，不把某一时点信息当永久结论（记录 D02-deepen-014）。把「把同一约束在 AGENTS.md、Rules…」相关的事实整理成表格：字段、值、来源、核验日期、适用版本五列缺一不可，便于后续页面复用与独立复核（记录 D02-deepen-014）。
4. **执行与步骤。** 执行按小步推进：先用 `git diff --stat && idf.py set-target esp32s3 && idf.py build` 建立基线，再完成「把同一约束在 AGENTS.md、Rules…」的最小改动，每一步运行 `idf.py set-target esp32s3 && idf.py build` 并保存退出码与输出摘要（记录 D02-deepen-014）。改动范围与禁止项在任务开始前写明；配置、命令、diff 与输出摘要一起留档，保证另一位工程师在干净环境可复现「深化：任务书模板：Cargo no_std 工程——跨工具规则迁移」的结果。若连续多轮未收敛，停止叠加补丁，回到最小复现与「RTC 闹钟与低功耗唤醒的规格、任务拆解…」的原始目标重新拆分，而不是继续扩大修改面（记录 D02-deepen-014）。
5. **验证与证据。** 对「深化：任务书模板：Cargo no_std 工程——跨工具规则迁移」的验收要把设置 1 s/60 s 闹钟，测电流轮廓（深睡/唤醒/恢复）与日志时间戳，验证备份域写保护转成可执行断言或观测步骤，预期结果、实测值、差异与结论写入规格 YAML/Markdown、测试输出…。复验时对照验收标准逐条可执行，测试/证据映射覆盖 100%；关键时序与参数以 STM32G4 RTC…；涉及硬件的页面必须补充上板/寄存器读回/示波器证据，或明确写“仅主机模型验证，未上板”，不得混淆验证层级（记录 D02-deepen-014）。若无法自动验证，写明人工检查步骤、检查人、日期与结论，并将该项保留在「深化：任务书模板：Cargo no_std 工程——跨工具规则迁移」的遗留清单中跟踪到关闭。
6. **风险与反例。** 风险侧重点检查未使能 LSE 就绪等待、备份域访问未解锁、唤醒后时钟未恢复导致串口… 与规格只存在聊天记录或口头约定，未形成带版本号的可追踪文件与验…：前者影响功能正确性，后者影响可追溯性与验收有效性（记录 D02-deepen-014）。反例：只改代码不补验证，或为了让结果变绿而删测试/削弱断言；纠正方式是恢复失败现场，并针对「把同一约束在 AGENTS.md、Rules…」补一条回归用例（记录 D02-deepen-014）。对已经发生的失败保留原始日志与回退命令，区分“理解错、上下文缺失、工具失败、验证缺失、环境差异”五类原因，回写到「深化：任务书模板：Cargo no_std 工程——跨工具规则迁移」的检查清单。
7. **权限、合规与成本。** 安全边界要先于效率设置：本页任务只允许访问完成「把同一约束在 AGENTS.md、Rules…」所需的文件与端点，其他网络与外发默认拒绝（记录 D02-deepen-014）。数据侧注意：规格、日志与截图脱敏后再交给代理；eFuse/量产烧录等不可逆步骤禁止自动执行，必须人工确认；规则文件、提示词、提交信息与日志中都不应出现密钥、令牌或未脱敏的客户数据（记录 D02-deepen-014）。成本口径同步记录：评审工时、回归测试时间与代理上下文 token 预算；若调用量或工时超出预算，先压缩上下文、换更小模型或缩小任务，而不是无上限重试（记录 D02-deepen-014）。
8. **复盘与迁移。** 复盘「把同一约束在 AGENTS.md、Rules…」时保留成功路径与失败尝试，统计人工耗时、返工轮数与证据完整率，用趋势而不是单次印象判断改进（记录 D02-deepen-014）。换芯片、模型或工具版本时，先重跑 `idf.py set-target esp32s3 && idf.py build` 与关键样例，对比验收标准逐条可执行，测试/证据映射覆盖 100%；关键时序与参数以… 是否退化，再决定是否迁移并更新来源日期（记录 D02-deepen-014）。把本页与相关模块页面互链，形成“问题→模板→验证→复盘”的闭环，供团队在处理「RTC 闹钟与低功耗唤醒的规格、任务拆解…」时直接复用而不是重新摸索（记录 D02-deepen-014）。

## 实战示例

```markdown
# 嵌入式任务书 / 提示模板（ D02-014）
角色：你是嵌入式工程师，只修改允许目录，先读来源再动手。
环境：STM32G4 RTC / ESP32-S3 RTC Timer / nRF52840 RTC；32.768 kHz LSE 晶振与负载电容，VBAT 备份域供电；引脚/寄存器：RTC_CR/PRER/ALRMAR/ISR（STM32G4）…
目标：把同一约束在 AGENTS.md、Rules、系统提示与任务书之间映射并处理冲突；围绕「任务书模板…
约束：
- 必须引用 STM32G4 参考手册 RM0440（标注章节/版本）；禁止编造寄存器或 API。
- 时序：睡眠电流目标 < 20 µA（以板卡实测为准），闹钟误差 ≤ 2 s/天…；禁止在 ISR 中阻塞。
验收命令：idf.py set-target esp32s3 && idf.py build
验收证据：设置 1 s/60 s 闹钟，测电流轮廓（深睡/唤醒/恢复）与日志时间戳…
交付物：diff + 命令输出 + 失败/修复记录 + 未验证项清单。
禁止项：不得改无关文件；不得跳过测试；不得写入密钥；不得自动执行烧录/eFuse 操作。
```

- 以上命令/模板针对 STM32G4 RTC / ESP32-S3 RTC Timer /…；运行前替换为你的实际路径、设备名、模型版本与端口（记录 D02-deepen-014）。
- 执行顺序建议（记录 D02-deepen-014）：先核对 STM32G4 参考手册 RM0440 的版本/章节，再运行 `idf.py set-target esp32s3 && idf.py build` 保存原始输出，最后对照清单归档。
- 若结果涉及寄存器、引脚、电气参数或工具价格许可，必须回到官方来源二次核对并记录核验日期 2026-12-16（记录 D02-deepen-014）。

## 反例对照（坏提示 → 好提示）

| 维度 | 坏提示/常见反例 | 好提示/修复方式 | 在本页「深化：任务书模板：Cargo…」的落点 |
| --- | --- | --- | --- |
| 目标 | “把同一约束在 AGENTS.md…，帮我改好” | 写清单一目标、允许目录与禁止项 | 对象=RTC 闹钟与低功耗唤醒，范围=仅驱动文件 |
| 上下文 | 粘贴整份日志与无关手册截图 | 给路径+章节+版本：RTC_CR/PRER/ALRMAR… | 只保留 20 行错误窗口与手册页码 |
| 输出 | 自然语言说“输出代码” | 要求 unified diff + 验收命令输出 | 命令 `idf.py set-target esp32s3 && idf.py build` |
| 验收 | “应该可以了” | 可执行断言：设置 1 s/60 s 闹钟，测电流轮廓（深睡/唤醒… | 失败日志必须原样保留 |

## 嵌入式任务书实例（可直接复制）

```markdown
# 任务书示例：深化：任务书模板：Cargo no_std…
- 硬件：STM32G4 RTC / ESP32-S3 RTC Timer / nRF52840 RTC；引脚与复用：32.768 kHz LSE 晶振与负载电容，VBAT 备份域供电
- 寄存器/外设：RTC_CR/PRER/ALRMAR/ISR（STM32G4）…
- 时序约束：睡眠电流目标 < 20 µA（以板卡实测为准），闹钟误差 ≤ 2 s/天…
- 上下文材料：STM32G4 参考手册 RM0440 指定章节；只读参考文件路径 ./docs/
- 目标：把同一约束在 AGENTS.md、Rules、系统提示与任务书之间映射并处理冲突…
- 验收：运行 idf.py set-target esp32s3 && idf.py build；设置 1 s/60 s 闹钟，测电流轮廓（深睡/唤醒/恢复）与日志时间戳…
- 证据：diff、命令输出、失败/修复记录、未验证项
- 禁止：改写无关目录、跳过测试、编造寄存器、把密钥放提示词
```

## 记录与判定表

| 检查维度 | 「深化：任务书模板：Cargo no_std…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核 |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核 |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核 |
| 风险样例 | 是否覆盖未使能 LSE 就绪等待、备份域访问未解锁… | 反例、日志或测试用例 | 通过 / 需复核 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 通过 / 需复核 |

## 误区对照

1. **误区：** 在「深化：任务书模板：Cargo no_std 工程——跨工具规则迁移」中把「把同一约束在 AGENTS.md、Rules…」当成一句口号，没有写成可执行的验收标准；**纠正：** 改写为“运行 `idf.py set-target esp32s3 && idf.py build` 并通过设置 1 s/60 s 闹钟，测电流轮廓（深睡/唤醒…”，同时留档输出与未覆盖边界。
2. **误区：** 处理「深化：任务书模板：Cargo no_std 工程——跨工具规则迁移」时忽略未使能 LSE 就绪等待、备份域访问未解锁… 的触发条件，只按顺利路径测试；**纠正：** 为「深化：任务书模板：Cargo no_std 工程——跨工具规则迁移」补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区：** 撰写「深化：任务书模板：Cargo no_std 工程——跨工具规则迁移」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440；**纠正：** 回到「深化：任务书模板：Cargo no_std 工程——跨工具规则迁移」所列官方来源核对版本/章节/日期，把不确定项标为需复核，不写成既成事实。
4. **误区：** 推进「深化：任务书模板：Cargo no_std 工程——跨工具规则迁移」时放任范围扩张、密钥进入上下文或无关文件被改写；**纠正：** 对「深化：任务书模板：Cargo no_std 工程——跨工具规则迁移」限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区：** 交付「深化：任务书模板：Cargo no_std 工程——跨工具规则迁移」时只记录成功结果，不保存失败尝试、耗时与成本口径（对象 STM32G4 RTC / ESP32-S3 RTC…）；**纠正：** 为「深化：任务书模板：Cargo no_std 工程——跨工具规则迁移」用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 清单

- [ ] 已写明「深化：任务书模板：Cargo no_std 工程——跨工具规则迁移」的范围、禁止项与完成定义
- [ ] 已核对「深化：任务书模板：Cargo no_std 工程——跨工具规则迁移」所用 STM32G4 参考手册 RM0440 的版本/日期并记录核验日期 2026-12-16
- [ ] 已确认「深化：任务书模板：Cargo no_std 工程——跨工具规则迁移」关键参数 32.768 kHz LSE 晶振与负载电容… 与 STM32G4 RTC / ESP32-S3 RTC Timer / nRF52840 RTC（RTC 闹钟与低功耗唤醒） 实际版本一致
- [ ] 已运行「深化：任务书模板：Cargo no_std 工程——跨工具规则迁移」的 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据
- [ ] 已为「深化：任务书模板：Cargo no_std 工程——跨工具规则迁移」的未使能 LSE 就绪等待、备份域访问未解锁… 准备失败注入或反例检查
- [ ] 已确认「深化：任务书模板：Cargo no_std 工程——跨工具规则迁移」工具权限为最小授权、敏感数据已脱敏、未泄露密钥
- [ ] 已记录「深化：任务书模板：Cargo no_std 工程——跨工具规则迁移」的人工耗时/调用次数等成本口径与未解决遗留项
- [ ] 已将「深化：任务书模板：Cargo no_std 工程——跨工具规则迁移」与相关页面互链并在团队模板/记录中归档

## 延伸阅读

- 基础页：[r02-014-task-brief-cargo-nostd.md](r02-014-task-brief-cargo-nostd.md)
- 同模块关联：[r02-deepen-013-task-brief-cmake-template-ab.md](r02-deepen-013-task-brief-cmake-template-ab.md)（记录 D02-deepen-014）
- 跨模块阅读 D04：[r02-001-claude-settings-permissions.md](../d04-editor-cli-agents/r02-001-claude-settings-permissions.md)（记录 D02-deepen-014）
- 专栏入口：[index.mdx](../index.mdx)（记录 D02-deepen-014）

## 来源

以下来源用于「深化：任务书模板：Cargo no_std…」口径核对（记录 D02-deepen-014），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-014）
- ESP-IDF 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-014）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-014）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-014）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-014）

---

**上一篇**：[任务书模板：CMake 交叉编译工程——模板 A/B 对比与评测](./r02-deepen-013-task-brief-cmake-template-ab.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[任务书模板：单元测试与硬件在环 HIL——长上下文压缩演练](./r02-deepen-015-task-brief-test-hil-long-context.md)
