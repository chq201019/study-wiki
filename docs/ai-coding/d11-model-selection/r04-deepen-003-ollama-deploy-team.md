---
title: "深化：Ollama 本地模型管理与配置——面向电源保护的操作与验收——团队落地与评审清单"
description: "团队落地与评审清单：围绕「Ollama 本地模型管理与配置——面向电源保护的操作与验收」补充过流/过温保护状态机场景的失败证据、对比维度、团队清单与可复现记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d11", "本地与云端模型选型", "power-protect"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d11-model-selection/r04-003-ollama-deploy.md"
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 MCPWM 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Ollama 文档 · https://docs.ollama.com/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "vLLM 文档 · https://docs.vllm.ai/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Ollama 本地模型管理与配置——面向电源保护的操作与验收——团队落地与评审清单

面对「深化：Ollama 本地模型管理与配置——面向电源保护的操作与验收——团队落地与评审清单」，可靠做法是先固定对象、版本与证据，再讨论工具或模型选择；以下围绕「团队落地与评审清单：围绕「Ollama 本地模型管理与配置——面向电源保护的操作与验收」补充过流…」展开。本页记录 D11-deepen-003：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「注入过流/短路/过温/堵转，验证封波锁存、故障码上报与恢复条件，示波器记录响应时间…」，核验日期 2026-12-16。

## 输入与约束锚点：深化：Ollama 本地模型管理与配…（D11-deepen-003）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 COMP+ADC+BKIN / ESP32-S3 MCPWM Fault / nRF52840 COMP（过流… · 记录 D11-deepen-003 |
| 主题焦点 | 团队落地与评审清单：围绕「Ollama 本地模型管理与配置——面向电源保护的操作与验收」补充过流/过温保护状态机场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D11-deepen-003 |
| 关键参数/锚点 | 分流电阻与比较器输入、NTC 分压、MOSFET 栅极驱动、FAULT 锁存与 MCU 复位…；硬件过流封波 <1 µs，软件过温响应 <10 ms，恢复需人工确认或温度低于阈值 5 °C…；记录 D11-deepen-003 · 记录 D11-deepen-003 |
| 寄存器/事实/环境 | STM32G4 COMP_CSR 与 TIM1_BKIN/BDTR；ESP32-S3 MCPWM 故障检测与刹车；nRF52840 COMP 阈值配置；手册依据：STM32G4 RM0440 COMP/TIM1 与 ADC 章节；ESP-IDF ESP32-S3 MCPWM 文档；nRF52840 产品规格书 COMP 章节 · 记录 D11-deepen-003 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D11-deepen-003 |
| 验收指标 | 注入过流/短路/过温/堵转，验证封波锁存、故障码上报与恢复条件，示波器记录响应时间；证据可追溯到需求编号与官方手册章节（D11-deepen-003） · 记录 D11-deepen-003 |
| 适用版本/核验日期 | STM32G4 RM0440 COMP/TIM1 与 ADC 章节；ESP-IDF ESP32-S3 MCPWM 文档；nRF52840 产品规格书 COMP 章节；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D11-deepen-003 |

## 事实与参数记录（D11-deepen-003）

- **事实 1：** STM32G4 内置比较器 COMP 可通过 COMP_CSR 配置输入源、阈值与输出极性（D11-deepen-003）（补充：见「深化：Ollama 本地模型管理与配置——面向电源保护的操作与验收——团队落地与评审清单」）
- **事实 2：** STM32G4 TIM1_BKIN 可接收比较器/外部故障信号，触发 BDTR 刹车并关闭互补输出（D11-deepen-003）（补充：见「深化：Ollama 本地模型管理与配置——面向电源保护的操作与验收——团队落地与评审清单」）
- **事实 3：** ESP32-S3 MCPWM 文档提供 fault 检测与 trip/brake 机制，用于过流封波（D11-deepen-003）（补充：见「深化：Ollama 本地模型管理与配置——面向电源保护的操作与验收——团队落地与评审清单」）
- **事实 4：** nRF52840 COMP 比较器可配置参考与迟滞，适合低功耗阈值检测（D11-deepen-003）（补充：见「深化：Ollama 本地模型管理与配置——面向电源保护的操作与验收——团队落地与评审清单」）
- **事实 5：** 硬件过流封波目标 <1 µs，软件过温轮询仅作慢速备份且响应目标 <10 ms（D11-deepen-003）（补充：见「深化：Ollama 本地模型管理与配置——面向电源保护的操作与验收——团队落地与评审清单」）
- **事实 6：** 过流阈值示例 5 A 对应 10 mΩ 分流电阻压降 50 mV，需按 ADC/比较器量程核算（D11-deepen-003）（补充：见「深化：Ollama 本地模型管理与配置——面向电源保护的操作与验收——团队落地与评审清单」）
- **事实 7：** 过温阈值示例 85 °C，并设置 5 °C 迟滞或人工确认后才允许恢复（D11-deepen-003）（补充：见「深化：Ollama 本地模型管理与配置——面向电源保护的操作与验收——团队落地与评审清单」）
- **事实 8：** 故障状态机至少包含 NORMAL、FAULT_LATCHED、COOLDOWN、RECOVER 四态（D11-deepen-003）（补充：见「深化：Ollama 本地模型管理与配置——面向电源保护的操作与验收——团队落地与评审清单」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 1430/4095、Vref 3300 mV 换算约 1152 mV；PWM 周期 2430 tick、占空比 729‰ 对应比较值 1771（D11-deepen-003）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D11-deepen-003）（补充：见「深化：Ollama 本地模型管理与配置——面向电源保护的操作与验收——团队落地与评审清单」）

## 场景拆解与适用边界：深化：Ollama 本地模型管理与配…（D11-deepen-003）

「深化：Ollama 本地模型管理与配置——面向电源保护的操作与验收——团队落地与评审清单」的讨论对象是 STM32G4 COMP+ADC+BKIN / ESP32-S3 MCPWM…，验收锚点为 `idf.py set-target esp32s3 && idf.py build`；本文把操作顺序、事实来源与反例放在同一页便于复核。

记录 D11-deepen-003 的成本与权限边界：评审工时、回归测试时间与代理上下文 token 预算（D11-deepen-003）；只开放完成任务必需的目录与网络端点，敏感日志先脱敏，超出预算先缩小范围而不是无限重试。

若本页 ollama-deploy-team 的检查结果与预期不一致，按三步处理：保存失败现场 → 对照 STM32G4 参考手册 RM0440 核对版本/章节 → 用 idf.py set-target esp32s3 && idf.py build 构造最小回归断言。修复后在记录 D11-deepen-003 中写明旧结论、新结论与复查日期。

## 操作要点（8 条）（D11-deepen-003）

1. **范围与完成定义。** 面向「深化：Ollama 本地模型管理与配置——面向电源保护的操作与验收——团队落地与评审清单」，先签任务卡再动手：完成条件为注入过流/短路/过温/堵转，验证封波锁存、故障码上报与恢复条件，示波器记录响应时间…，禁止修改与过流/过温保护状态机的规格、实现、测试与验收证据（D11-deepen-003） 无关的文件、配置与依赖。记录 D11-deepen-003 的对象为 STM32G4 COMP+ADC+BKIN / ESP32-S3 MCPWM…，范围为过流/过温保护状态机的规格、实现、测试与验收证据（D11-deepen-003）。
2. **输入证据与上下文。** 整理「深化：Ollama 本地模型管理与配置——面向电源保护的操作与验收——团队落地与评审清单」输入时区分常驻规则、任务输入与按需证据三层：常驻层放 STM32G4 COMP_CSR 与 TIM1_BKIN/BDTR；ESP32-S3 MCPWM 故障检测与刹车；nRF52840 COMP 阈值配置；手册依据…，按需层只给与分流电阻与比较器输入、NTC 分压、MOSFET 栅极驱动、FAULT 锁存与 MCU 复位…；硬件过流封波 <1 µs… 相关的片段，未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据全部排除。本页输入标识 ollama-deploy-team，来源锚点 STM32G4 参考手册 RM0440，禁止噪声未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 把「深化：Ollama 本地模型管理与配置——面向电源保护的操作与验收——团队落地与评审清单」的易变事实（价格、版本、寄存器、API、库行为）全部标注核验日期 2026-12-16 与适用版本，禁止把某一时点信息写成永久结论。核验口径 D11-deepen-003：参数分流电阻与比较器输入、NTC 分压、MOSFET 栅极驱动、FAULT 锁存与 MCU 复位…；硬件过流封波 <1 µs…；手册依据 STM32G4 RM0440 COMP/TIM1 与 ADC 章节；ESP-IDF ESP32-S3 MCPWM 文档；nRF52840 产品规格书…。
4. **执行步骤与复现。** 执行按小步推进：先运行 `git diff --stat && git diff --check && idf.py…` 记录基线，再实施与团队落地与评审清单：围绕「Ollama 本地模型管理与配置——面向电源保护的操作与验收」补充… 相关的最小改动，每步运行 `idf.py set-target esp32s3 && idf.py build` 并保存退出码、输出摘要与耗时。步骤记录 D11-deepen-003：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 「深化：Ollama 本地模型管理与配置——面向电源保护的操作与验收——团队落地与评审清单」的通过标准不是“能跑”，而是注入过流/短路/过温/堵转，验证封波锁存、故障码上报与恢复条件，示波器记录响应时间… 可重复复现；涉及硬件时明确区分主机模型验证与上板验证，不得混写。通过标准（D11-deepen-003）：注入过流/短路/过温/堵转，验证封波锁存、故障码上报与恢复条件，示波器记录响应时间…；证据形态规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（过流/过温保护状态机）（补充：见「深化：Ollama 本地模型管理与配置——面向电源保护的操作与验收——团队落地与评审清单」）。
6. **失败模式与纠偏。** 重点检查仅靠软件轮询导致延迟过大、故障只清标志不锁存、重启即再次过流、比较器迟滞不足与规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件：前者影响功能正确性，后者影响可追溯性与验收有效性，两者都应有对应检查项或测试用例（补充：见「深化：Ollama 本地模型管理与配置——面向电源保护的操作与验收——团队落地与评审清单」）。反例记录（D11-deepen-003）：仅靠软件轮询导致延迟过大、故障只清标志不锁存、重启即再次过流、比较器迟滞不足；次级风险规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「深化：Ollama 本地模型管理与配置——面向电源保护的操作与验收——团队落地与评审清单」）。
7. **权限数据与成本边界。** 成本口径按评审工时、回归测试时间与代理上下文 token 预算（D11-deepen-003） 记录；调用量或工时超限时先压缩上下文、缩小任务或切换更小模型，而不是无上限重试（补充：见「深化：Ollama 本地模型管理与配置——面向电源保护的操作与验收——团队落地与评审清单」）。边界记录（D11-deepen-003）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径评审工时、回归测试时间与代理上下文 token 预算（D11-deepen-003）（补充：见「深化：Ollama 本地模型管理与配置——面向电源保护的操作与验收——团队落地与评审清单」）。
8. **归档复查与迁移。** 本页结论只适用于已核验的 STM32G4 RM0440 COMP/TIM1 与 ADC 章节；ESP-IDF ESP32-S3 MCPWM 文档；nRF52840 产品规格书…；升级后先做小样本回归，再更新页面事实、来源日期与相关模板（D11-deepen-003）（补充：见「深化：Ollama 本地模型管理与配置——面向电源保护的操作与验收——团队落地与评审清单」）。复查安排（D11-deepen-003）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 COMP/TIM1 与 ADC 章节；ESP-IDF ESP32-S3 MCPWM 文档；nRF52840 产品规格书…（补充：见「深化：Ollama 本地模型管理与配置——面向电源保护的操作与验收——团队落地与评审清单」）。

### 模型容量测算与基准脚本（D11-deepen-003）

```bash
#  模型选型核验（D11-deepen-003）
# 1) 查看本机资源与已安装模型
nproc; free -h; nvidia-smi --query-gpu=name,memory.total,memory.used --format=csv 2>/dev/null || true
ollama list 2>/dev/null || true
# 2) 固定任务集与上下文长度，记录 TTFT、tokens/s、峰值内存
idf.py set-target esp32s3 && idf.py build
# 3) 预算口径：评审工时、回归测试时间与代理上下文 token 预算（D11-deepen-003）
# 4) 核对模型 ID、版本日期与官方价格页，避免使用已弃用模型
```

| 选型维度 | 本地/云端核对项 | 估算口径 | 证据（D11-deepen-003） |
| --- | --- | --- | --- |
| 内存/显存 | 权重 + KV cache + 运行时开销 | 参数量×量化位宽/8 + cache | 记录 D11-deepen-003 |
| 延迟 | TTFT 与 tokens/s | 固定 10 个任务重复 3 次 | 均值/最大值 |
| 成本 | GPU 小时或每百万 token | 按任务总输入输出折算 | 记录 D11-deepen-003 |
| 降级 | 云端失败切本地或小模型 | 阈值与回退顺序 | 演练记录 |

## 记录与判定表：深化：Ollama 本地模型管理与配…（D11-deepen-003）

| 检查维度 | 「深化：Ollama 本地模型管理与配置——面向电源保护的…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D11-deepen-003） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D11-deepen-003） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D11-deepen-003） |
| 风险样例 | 是否覆盖仅靠软件轮询导致延迟过大、故障只清标志不锁存、重启即再次过流… | 反例、日志或测试用例 | 记录 D11-deepen-003 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D11-deepen-003 |

## 失败样例（D11-deepen-003）

1. **误区（D11-deepen-003）：** 在「深化：Ollama 本地模型管理与配置——面向电源保护的操作与验…」中把「团队落地与评审清单：围绕「Ollama 本地模型管理与配置——面向电源保护的…」当口号，没有写成可执行验收标准（D11-deepen-003）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过注入过流/短路/过温/堵转，验证封波锁存、故障码上报与恢复条件，示波器记录响应时间…，留档输出与未覆盖边界。
2. **误区（D11-deepen-003）：** 处理「深化：Ollama 本地模型管理与配置——面向电源保护的操作与验…」时忽略仅靠软件轮询导致延迟过大、故障只清标志不锁存、重启即再次过流… 的触发条件，只按顺利路径测试（D11-deepen-003）；**纠正：** 为 D11-deepen-003 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D11-deepen-003）：** 撰写「深化：Ollama 本地模型管理与配置——面向电源保护的操作与验…」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D11-deepen-003）；**纠正：** 回到 D11-deepen-003 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D11-deepen-003）：** 推进「深化：Ollama 本地模型管理与配置——面向电源保护的操作与验…」时放任范围扩张、密钥进入上下文或无关文件被改写（D11-deepen-003）；**纠正：** 对 D11-deepen-003 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D11-deepen-003）：** 交付「深化：Ollama 本地模型管理与配置——面向电源保护的操作与验…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D11-deepen-003）；**纠正：** 为 D11-deepen-003 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收核对表（D11-deepen-003）

- [ ] 已写明「深化：Ollama 本地模型管理与配置——面向电源保护的操作与验收——团队落…」的范围、禁止项与完成定义（D11-deepen-003）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D11-deepen-003）（补充：见「深化：Ollama 本地模型管理与配置——面向电源保护的操作与验收——团队落地与评审清单」）
- [ ] 已确认关键参数分流电阻与比较器输入、NTC 分压、MOSFET 栅极驱动、FAULT 锁存与… 与 STM32G4 COMP+ADC+BKIN /… 实际版本一致（D11-deepen-003）（补充：见「深化：Ollama 本地模型管理与配置——面向电源保护的操作与验收——团队落地与评审清单」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D11-deepen-003）（补充：见「深化：Ollama 本地模型管理与配置——面向电源保护的操作与验收——团队落地与评审清单」）
- [ ] 已为仅靠软件轮询导致延迟过大、故障只清标志不锁存、重启即再次过流… 准备失败注入或反例检查（D11-deepen-003）（补充：见「深化：Ollama 本地模型管理与配置——面向电源保护的操作与验收——团队落地与评审清单」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D11-deepen-003）（补充：见「深化：Ollama 本地模型管理与配置——面向电源保护的操作与验收——团队落地与评审清单」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D11-deepen-003）（补充：见「深化：Ollama 本地模型管理与配置——面向电源保护的操作与验收——团队落地与评审清单」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D11-deepen-003）（补充：见「深化：Ollama 本地模型管理与配置——面向电源保护的操作与验收——团队落地与评审清单」）

## 相关条目（D11-deepen-003）

- 基础页：[r04-003-ollama-deploy.md](r04-003-ollama-deploy.md)
- 同模块关联：[r04-deepen-002-gguf-quant-loss-cross-tool.md](r04-deepen-002-gguf-quant-loss-cross-tool.md)
- 跨模块阅读 D14：[r04-001-fake-api.md](../d14-hallucination-verification/r04-001-fake-api.md)（补充：见「深化：Ollama 本地模型管理与配置——面向电源保护的操作与验收——团队落地与评审清单」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：Ollama 本地模型管理与配置——面向电源保护的操作与验收——团队落地与评审清单」）

## 来源与核验日期（D11-deepen-003）

以下来源用于「深化：Ollama 本地模型管理与配置——面向电源保护的操作…」口径核对（记录 D11-deepen-003），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-deepen-003）（补充：见「深化：Ollama 本地模型管理与配置——面向电源保护的操作与验收——团队落地与评审清单」）
- ESP-IDF ESP32-S3 MCPWM 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-deepen-003）（补充：见「深化：Ollama 本地模型管理与配置——面向电源保护的操作与验收——团队落地与评审清单」）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-deepen-003）（补充：见「深化：Ollama 本地模型管理与配置——面向电源保护的操作与验收——团队落地与评审清单」）
- Ollama 文档：[https://docs.ollama.com/](https://docs.ollama.com/)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-deepen-003）（补充：见「深化：Ollama 本地模型管理与配置——面向电源保护的操作与验收——团队落地与评审清单」）
- vLLM 文档：[https://docs.vllm.ai/](https://docs.vllm.ai/)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-deepen-003）（补充：见「深化：Ollama 本地模型管理与配置——面向电源保护的操作与验收——团队落地与评审清单」）

---

**上一篇**：[电量计与电池均衡场景下的GGUF 量化与精度损失实测——跨工具对比](./r04-deepen-002-gguf-quant-loss-cross-tool.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[专题：llama.cpp 参数与离线推理（ADC 采样校准）——实测数据与验证记录](./r04-deepen-004-llamacpp-offline-measured-note.md)
