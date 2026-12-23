---
title: "深化：Buck/LDO 电源树与纹波场景下的工具描述与参数 schema——跨工具对比"
description: "跨工具对比：围绕「Buck/LDO 电源树与纹波场景下的工具描述与参数 schema」补充 Buck/LDO 电源树与纹波场景的失败证据、对比维度、团队清单与可复现记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d09", "MCP/工具调用/Agent/Skills", "buck-power"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d09-mcp-agent-skills/r04-002-tool-schema-design.md"
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 Sleep Modes 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux Kernel Regulator 子系统文档 · https://docs.kernel.org/power/regulator/overview.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Model Context Protocol 规范 · https://modelcontextprotocol.io/specification · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "MCP 安全最佳实践（2025-06-18） · https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Buck/LDO 电源树与纹波场景下的工具描述与参数 schema——跨工具对比

用「深化：Buck/LDO 电源树与纹波场景下的工具描述与参数 schema——跨工具对比」完成一次闭环交付，需要同时照顾参数正确、证据可追溯与权限可控；下面按这三点组织内容。本页记录 D09-deepen-002：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序…」，核验日期 2026-12-16。

## 场景锚点与输入事实：深化：Buck/LDO 电源树与纹波…（D09-deepen-002）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040 PLL+稳压（Buck/LDO 电源树与纹波） · 记录 D09-deepen-002 |
| 主题焦点 | 跨工具对比：围绕「Buck/LDO 电源树与纹波场景下的工具描述与参数 schema」补充 Buck/LDO 电源树与纹波场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D09-deepen-002 |
| 关键参数/锚点 | VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步…；开关频率约 500 kHz、软启动 5 ms、负载瞬态恢复 <200 µs、输出纹波目标…；记录 D09-deepen-002 · 记录 D09-deepen-002 |
| 寄存器/事实/环境 | STM32G4 PWR_CR1/PWR_SCR 与 RCC_CR/PLLCFGR；ESP-IDF 电源管理配置；RP2040 PLL_SYS/PLL_PERIPH 与 VREG 配置；手册依据：STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040… · 记录 D09-deepen-002 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D09-deepen-002 |
| 验收指标 | 空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序，注入输入跌落与输出短路；证据可追溯到需求编号与官方手册章节（D09-deepen-002） · 记录 D09-deepen-002 |
| 适用版本/核验日期 | STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040 数据手册电源章节；Linux…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D09-deepen-002 |

## 具体事实（10 项）（D09-deepen-002）

- **事实 1：** 反馈分压电阻选 1% 精度并核算静态功耗，前馈电容按环路稳定性验证（D09-deepen-002）（补充：见「深化：Buck/LDO 电源树与纹波场景下的工具描述与参数 schema——跨工具对比」）
- **事实 2：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、ESP-IDF v5.x、RP2040 数据手册与 Linux 6.x 文档（D09-deepen-002）（补充：见「深化：Buck/LDO 电源树与纹波场景下的工具描述与参数 schema——跨工具对比」）
- **事实 3：** STM32G4 PWR_CR1 控制调压器输出档位与低功耗模式，PWR_SCR 提供状态标志（D09-deepen-002）（补充：见「深化：Buck/LDO 电源树与纹波场景下的工具描述与参数 schema——跨工具对比」）
- **事实 4：** STM32G4 RCC_CR/PLLCFGR 配置 HSE/HSI、PLL 倍频与系统时钟源（D09-deepen-002）（补充：见「深化：Buck/LDO 电源树与纹波场景下的工具描述与参数 schema——跨工具对比」）
- **事实 5：** ESP-IDF Sleep Modes 文档列出 Active/Modem-sleep/Light-sleep/Deep-sleep 模式与唤醒源（D09-deepen-002）（补充：见「深化：Buck/LDO 电源树与纹波场景下的工具描述与参数 schema——跨工具对比」）
- **事实 6：** RP2040 数据手册电源章节描述片上 1.1 V 稳压器、PLL_SYS 与 PLL_PERIPH 配置（D09-deepen-002）（补充：见「深化：Buck/LDO 电源树与纹波场景下的工具描述与参数 schema——跨工具对比」）
- **事实 7：** Linux Regulator 子系统文档说明 regulator 设备的电压/电流约束与 consumer 接口（D09-deepen-002）（补充：见「深化：Buck/LDO 电源树与纹波场景下的工具描述与参数 schema——跨工具对比」）
- **事实 8：** Buck 占空比近似 D=Vout/(Vin×η)，500 kHz 开关频率对应周期 2 µs（D09-deepen-002）（补充：见「深化：Buck/LDO 电源树与纹波场景下的工具描述与参数 schema——跨工具对比」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 1096/4095、Vref 3300 mV 换算约 883 mV；PWM 周期 2288 tick、占空比 577‰ 对应比较值 1320（D09-deepen-002）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D09-deepen-002）（补充：见「深化：Buck/LDO 电源树与纹波场景下的工具描述与参数 schema——跨工具对比」）

## 场景拆解与适用边界：深化：Buck/LDO 电源树与纹波…（D09-deepen-002）

把「深化：Buck/LDO 电源树与纹波场景下的工具描述与参数 schema——跨工具对比」当作一个可复跑的小工程来读：先固定版本和来源，再执行示例并用清单验收。

团队复用时，把 tool-schema-design-cross-tool 对应的任务书、反例与检查清单放入模板库，并在设计评审或合并前核对反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高、上电浪涌与地弹、规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件与成本口径评审工时、回归测试时间与代理上下文 token 预算（D09-deepen-002），避免同类问题在 STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040… 上重复出现。

若本页 tool-schema-design-cross-tool 的检查结果与预期不一致，按三步处理：保存失败现场 → 对照 STM32G4 参考手册 RM0440 核对版本/章节 → 用 idf.py set-target esp32s3 && idf.py build 构造最小回归断言。修复后在记录 D09-deepen-002 中写明旧结论、新结论与复查日期。

## 关键要点（8 条）（D09-deepen-002）

1. **范围与完成定义。** 「深化：Buck/LDO 电源树与纹波场景下的工具描述与参数 schema——跨工具对比」的第一项约束是写清目标与禁止项：只围绕跨工具对比：围绕「Buck/LDO 电源树与纹波场景下的工具描述与参数 schema」补充… 交付可复查改动，任何范围外优化另开任务并留存基线。记录 D09-deepen-002 的对象为 STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040…，范围为 Buck/LDO 电源树与纹波的规格、实现、测试与验收证据（D09-deepen-002）。
2. **输入证据与上下文。** 整理「深化：Buck/LDO 电源树与纹波场景下的工具描述与参数 schema——跨工具对比」输入时区分常驻规则、任务输入与按需证据三层：常驻层放 STM32G4 PWR_CR1/PWR_SCR 与 RCC_CR/PLLCFGR；ESP-IDF 电源管理配置；RP2040 PLL_SYS/PLL_PERIPH…，按需层只给与 VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步…；开关频率约 500 kHz… 相关的片段，未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据全部排除。本页输入标识 tool-schema-design-cross-tool，来源锚点 STM32G4 参考手册 RM0440，禁止噪声未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 「深化：Buck/LDO 电源树与纹波场景下的工具描述与参数 schema——跨工具对比」涉及的核心事实包括 VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步…；开关频率约 500 kHz… 与 STM32G4 PWR_CR1/PWR_SCR 与 RCC_CR/PLLCFGR；ESP-IDF 电源管理配置；RP2040 PLL_SYS/PLL_PERIPH…；引用官方手册时保留版本、章节、URL 与核验日期 2026-12-16，无法核验的标为待上板/待手册核对。核验口径 D09-deepen-002：参数 VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步…；开关频率约 500 kHz…；手册依据 STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040…。
4. **执行步骤与复现。** 执行按小步推进：先运行 `git diff --stat && git diff --check && idf.py…` 记录基线，再实施与跨工具对比：围绕「Buck/LDO 电源树与纹波场景下的工具描述与参数 schema」补充… 相关的最小改动，每步运行 `idf.py set-target esp32s3 && idf.py build` 并保存退出码、输出摘要与耗时。步骤记录 D09-deepen-002：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 验证证据必须覆盖空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序，注入输入跌落与输出短路…：保留规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（Buck/LDO…，口头“应该可以”不算通过；命令输出、测试计数、寄存器读回或波形才是验收依据（补充：见「深化：Buck/LDO 电源树与纹波场景下的工具描述与参数 schema——跨工具对比」）。通过标准（D09-deepen-002）：空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序，注入输入跌落与输出短路…；证据形态规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（Buck/LDO…（补充：见「深化：Buck/LDO 电源树与纹波场景下的工具描述与参数 schema——跨工具对比」）。
6. **失败模式与纠偏。** 反例排查从规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件开始：若只保留成功日志、删测试或关闭警告换取“变绿”，立即恢复现场并回到 STM32G4 参考手册 RM0440 核对版本（补充：见「深化：Buck/LDO 电源树与纹波场景下的工具描述与参数 schema——跨工具对比」）。反例记录（D09-deepen-002）：反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高、上电浪涌与地弹；次级风险规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「深化：Buck/LDO 电源树与纹波场景下的工具描述与参数 schema——跨工具对比」）。
7. **权限数据与成本边界。** 数据侧注意：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；规则文件、提示词、提交信息与日志中不得出现密钥、令牌、未脱敏客户资料或整段固件镜像（补充：见「深化：Buck/LDO 电源树与纹波场景下的工具描述与参数 schema——跨工具对比」）。边界记录（D09-deepen-002）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径评审工时、回归测试时间与代理上下文 token 预算（D09-deepen-002）（补充：见「深化：Buck/LDO 电源树与纹波场景下的工具描述与参数 schema——跨工具对比」）。
8. **归档复查与迁移。** 本页结论只适用于已核验的 STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040…；升级后先做小样本回归，再更新页面事实、来源日期与相关模板（D09-deepen-002）（补充：见「深化：Buck/LDO 电源树与纹波场景下的工具描述与参数 schema——跨工具对比」）。复查安排（D09-deepen-002）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040…（补充：见「深化：Buck/LDO 电源树与纹波场景下的工具描述与参数 schema——跨工具对比」）。

### MCP 配置与最小授权（D09-deepen-002）

```json
{
  "mcpServers": {
    "r04-buck-power-002": {
      "command": "python3",
      "args": ["mcp_hw_server.py", "--read-only", "--domain", "buck-power"]
    }
  },
  "toolPolicy": {
    "allow": ["bus.read", "regs.get", "adc.status", "pwm.read"],
    "deny": ["regs.write", "flash.erase", "reset.hard", "motor.enable"],
    "require_approval": ["waveform.capture"]
  },
  "verify": "idf.py set-target esp32s3 && idf.py build",
  "record": "D09-deepen-002"
}
```

| 工具/资源 | 权限 | 参数 schema 要点 | 审计与拒绝样例（D09-deepen-002） |
| --- | --- | --- | --- |
| regs.get | 只读 | domain, base, offset, width | 越界地址拒绝并记录 |
| adc.status | 只读 | channel, sample_count | 超量程返回 E_RANGE |
| regs.write | 默认拒绝 | 需人工审批与回滚 | 记录 D09-deepen-002 |

## 核对矩阵：深化：Buck/LDO 电源树与纹波…（D09-deepen-002）

| 检查维度 | 「深化：Buck/LDO 电源树与纹波场景下的工具描述与参…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D09-deepen-002） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D09-deepen-002） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D09-deepen-002） |
| 风险样例 | 是否覆盖反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高… | 反例、日志或测试用例 | 记录 D09-deepen-002 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D09-deepen-002 |

## 反例与修正（D09-deepen-002）

1. **误区（D09-deepen-002）：** 在「深化：Buck/LDO 电源树与纹波场景下的工具描述与参数…」中把「跨工具对比：围绕「Buck/LDO 电源树与纹波场景下的工具描述与参数…」当口号，没有写成可执行验收标准（D09-deepen-002）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET…，留档输出与未覆盖边界。
2. **误区（D09-deepen-002）：** 处理「深化：Buck/LDO 电源树与纹波场景下的工具描述与参数…」时忽略反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高… 的触发条件，只按顺利路径测试（D09-deepen-002）；**纠正：** 为 D09-deepen-002 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D09-deepen-002）：** 撰写「深化：Buck/LDO 电源树与纹波场景下的工具描述与参数…」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D09-deepen-002）；**纠正：** 回到 D09-deepen-002 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D09-deepen-002）：** 推进「深化：Buck/LDO 电源树与纹波场景下的工具描述与参数…」时放任范围扩张、密钥进入上下文或无关文件被改写（D09-deepen-002）；**纠正：** 对 D09-deepen-002 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D09-deepen-002）：** 交付「深化：Buck/LDO 电源树与纹波场景下的工具描述与参数…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D09-deepen-002）；**纠正：** 为 D09-deepen-002 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 交付前自查（D09-deepen-002）

- [ ] 已写明「深化：Buck/LDO 电源树与纹波场景下的工具描述与参数…」的范围、禁止项与完成定义（D09-deepen-002）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D09-deepen-002）（补充：见「深化：Buck/LDO 电源树与纹波场景下的工具描述与参数 schema——跨工具对比」）
- [ ] 已确认关键参数 VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻… 与 STM32G4 PWR/RCC / ESP32-S3 PMU… 实际版本一致（D09-deepen-002）（补充：见「深化：Buck/LDO 电源树与纹波场景下的工具描述与参数 schema——跨工具对比」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D09-deepen-002）（补充：见「深化：Buck/LDO 电源树与纹波场景下的工具描述与参数 schema——跨工具对比」）
- [ ] 已为反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高… 准备失败注入或反例检查（D09-deepen-002）（补充：见「深化：Buck/LDO 电源树与纹波场景下的工具描述与参数 schema——跨工具对比」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D09-deepen-002）（补充：见「深化：Buck/LDO 电源树与纹波场景下的工具描述与参数 schema——跨工具对比」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D09-deepen-002）（补充：见「深化：Buck/LDO 电源树与纹波场景下的工具描述与参数 schema——跨工具对比」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D09-deepen-002）（补充：见「深化：Buck/LDO 电源树与纹波场景下的工具描述与参数 schema——跨工具对比」）

## 延伸阅读（D09-deepen-002）

- 基础页：[r04-002-tool-schema-design.md](r04-002-tool-schema-design.md)
- 同模块关联：[r04-deepen-006-skills-rules-org-checklist.md](r04-deepen-006-skills-rules-org-checklist.md)（补充：见「深化：Buck/LDO 电源树与纹波场景下的工具描述与参数 schema——跨工具对比」）
- 跨模块阅读 D12：[r04-001-token-budget-cap.md](../d12-cost-quota/r04-001-token-budget-cap.md)（补充：见「深化：Buck/LDO 电源树与纹波场景下的工具描述与参数 schema——跨工具对比」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：Buck/LDO 电源树与纹波场景下的工具描述与参数 schema——跨工具对比」）

## 来源与核验日期（D09-deepen-002）

以下来源用于「深化：Buck/LDO 电源树与纹波场景下的工具描述与参数…」口径核对（记录 D09-deepen-002），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-deepen-002）（补充：见「深化：Buck/LDO 电源树与纹波场景下的工具描述与参数 schema——跨工具对比」）
- ESP-IDF ESP32-S3 Sleep Modes 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-deepen-002）（补充：见「深化：Buck/LDO 电源树与纹波场景下的工具描述与参数 schema——跨工具对比」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-deepen-002）（补充：见「深化：Buck/LDO 电源树与纹波场景下的工具描述与参数 schema——跨工具对比」）
- Linux Kernel Regulator 子系统文档：[https://docs.kernel.org/power/regulator/overview.html](https://docs.kernel.org/power/regulator/overview.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-deepen-002）（补充：见「深化：Buck/LDO 电源树与纹波场景下的工具描述与参数 schema——跨工具对比」）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-deepen-002）（补充：见「深化：Buck/LDO 电源树与纹波场景下的工具描述与参数 schema——跨工具对比」）
- MCP 安全最佳实践（2025-06-18）：[https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices](https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-deepen-002）（补充：见「深化：Buck/LDO 电源树与纹波场景下的工具描述与参数 schema——跨工具对比」）

---

**上一篇**：[MCP 协议与传输层：上电时序实战——失败案例与反例复盘](./r04-deepen-001-mcp-protocol-transport-failure.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[最小授权与工具白名单——面向电机编码器的操作与验收——团队落地与评审清单](./r04-deepen-003-min-auth-policy-team.md)
