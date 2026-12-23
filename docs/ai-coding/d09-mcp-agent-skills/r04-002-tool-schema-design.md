---
title: "Buck/LDO 电源树与纹波场景下的工具描述与参数 schema"
description: "写出机器可读 schema、错误码、幂等与边界约束；结合 Buck/LDO 电源树与纹波（STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040 PLL+稳压）给出可执行步骤、模板、反例与验收证据（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d09", "MCP/工具调用/Agent/Skills", "buck-power"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 Sleep Modes 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux Kernel Regulator 子系统文档 · https://docs.kernel.org/power/regulator/overview.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Model Context Protocol 规范 · https://modelcontextprotocol.io/specification · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "MCP 安全最佳实践（2025-06-18） · https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Buck/LDO 电源树与纹波场景下的工具描述与参数 schema

「Buck/LDO 电源树与纹波场景下的工具描述与参数 schema」的讨论对象是 STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040…，验收锚点为 `idf.py set-target esp32s3 && idf.py build`；本文把操作顺序、事实来源与反例放在同一页便于复核。本页记录 D09-new-002：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序…」，核验日期 2026-12-16。

## 输入与约束锚点：Buck/LDO 电源树与纹波场景下…（D09-new-002）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040 PLL+稳压（Buck/LDO 电源树与纹波） · 记录 D09-new-002 |
| 主题焦点 | 写出机器可读 schema、错误码、幂等与边界约束；结合 Buck/LDO 电源树与纹波（STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040 PLL+稳压）给出可执行步骤、模板… · 记录 D09-new-002 |
| 关键参数/锚点 | VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步…；开关频率约 500 kHz、软启动 5 ms、负载瞬态恢复 <200 µs、输出纹波目标…；记录 D09-new-002 · 记录 D09-new-002 |
| 寄存器/事实/环境 | STM32G4 PWR_CR1/PWR_SCR 与 RCC_CR/PLLCFGR；ESP-IDF 电源管理配置；RP2040 PLL_SYS/PLL_PERIPH 与 VREG 配置；手册依据：STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040… · 记录 D09-new-002 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D09-new-002 |
| 验收指标 | 空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序，注入输入跌落与输出短路；证据可追溯到需求编号与官方手册章节（D09-new-002） · 记录 D09-new-002 |
| 适用版本/核验日期 | STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040 数据手册电源章节；Linux…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D09-new-002 |

## 事实与参数记录（D09-new-002）

- **事实 1：** Buck 占空比近似 D=Vout/(Vin×η)，500 kHz 开关频率对应周期 2 µs（D09-new-002）（补充：见「Buck/LDO 电源树与纹波场景下的工具描述与参数 schema」）
- **事实 2：** 软启动目标 5 ms，可限制输入浪涌电流与输出过冲（D09-new-002）（补充：见「Buck/LDO 电源树与纹波场景下的工具描述与参数 schema」）
- **事实 3：** 输出纹波目标 <50 mVpp，需用短地弹簧与 20 MHz 带宽限制测量并记录条件（D09-new-002）（补充：见「Buck/LDO 电源树与纹波场景下的工具描述与参数 schema」）
- **事实 4：** 反馈分压电阻选 1% 精度并核算静态功耗，前馈电容按环路稳定性验证（D09-new-002）（补充：见「Buck/LDO 电源树与纹波场景下的工具描述与参数 schema」）
- **事实 5：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、ESP-IDF v5.x、RP2040 数据手册与 Linux 6.x 文档（D09-new-002）（补充：见「Buck/LDO 电源树与纹波场景下的工具描述与参数 schema」）
- **事实 6：** STM32G4 PWR_CR1 控制调压器输出档位与低功耗模式，PWR_SCR 提供状态标志（D09-new-002）（补充：见「Buck/LDO 电源树与纹波场景下的工具描述与参数 schema」）
- **事实 7：** STM32G4 RCC_CR/PLLCFGR 配置 HSE/HSI、PLL 倍频与系统时钟源（D09-new-002）（补充：见「Buck/LDO 电源树与纹波场景下的工具描述与参数 schema」）
- **事实 8：** ESP-IDF Sleep Modes 文档列出 Active/Modem-sleep/Light-sleep/Deep-sleep 模式与唤醒源（D09-new-002）（补充：见「Buck/LDO 电源树与纹波场景下的工具描述与参数 schema」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 1083/4095、Vref 3300 mV 换算约 872 mV；PWM 周期 2275 tick、占空比 564‰ 对应比较值 1283（D09-new-002）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D09-new-002）（补充：见「Buck/LDO 电源树与纹波场景下的工具描述与参数 schema」）

## 场景拆解与适用边界：Buck/LDO 电源树与纹波场景下…（D09-new-002）

本页处理「Buck/LDO 电源树与纹波场景下的工具描述与参数 schema」中的具体环节——「写出机器可读 schema、错误码、幂等与边界约束；结合 Buck/LDO 电源树与纹波…」，所有建议都落到命令、表格、代码块或检查项上。

本页 tool-schema-design 强调证据层级：编译通过不等于测试通过，主机模型通过也不等于上板通过；涉及写出机器可读 schema、错误码、幂等与边界约束；结合 Buck/LDO 电源树与纹波… 的寄存器、时序或电气参数必须回到 STM32G4 参考手册 RM0440 核对并标注验证方式（D09-new-002）。

对 tool-schema-design 的后续维护：关注 STM32G4 参考手册 RM0440 的版本更新与条款变化，定期检查反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高、上电浪涌与地弹相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步模板（D09-new-002）。

## 操作要点（8 条）（D09-new-002）

1. **范围与完成定义。** 「Buck/LDO 电源树与纹波场景下的工具描述与参数 schema」的第一项约束是写清目标与禁止项：只围绕写出机器可读 schema、错误码、幂等与边界约束；结合 Buck/LDO 电源树与纹波… 交付可复查改动，任何范围外优化另开任务并留存基线。记录 D09-new-002 的对象为 STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040…，范围为 Buck/LDO 电源树与纹波的规格、实现、测试与验收证据（D09-new-002）。
2. **输入证据与上下文。** 为「Buck/LDO 电源树与纹波场景下的工具描述与参数 schema」准备证据索引时，先列 STM32G4 参考手册 RM0440 的版本/章节/日期与本地仓库路径，再把 VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步…；开关频率约 500 kHz… 作为必带事实，避免整本手册倾倒进上下文。本页输入标识 tool-schema-design，来源锚点 STM32G4 参考手册 RM0440，禁止噪声未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 「Buck/LDO 电源树与纹波场景下的工具描述与参数 schema」涉及的核心事实包括 VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步…；开关频率约 500 kHz… 与 STM32G4 PWR_CR1/PWR_SCR 与 RCC_CR/PLLCFGR；ESP-IDF 电源管理配置；RP2040 PLL_SYS/PLL_PERIPH…；引用官方手册时保留版本、章节、URL 与核验日期 2026-12-16，无法核验的标为待上板/待手册核对。核验口径 D09-new-002：参数 VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步…；开关频率约 500 kHz…；手册依据 STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040…。
4. **执行步骤与复现。** 把复现命令写成脚本并固定顺序：`git diff --stat && git diff --check && idf.py…` 采集基线，修改后执行 `idf.py set-target esp32s3 && idf.py build` 比较修复前后输出，失败则回退到上一可复现点（补充：见「Buck/LDO 电源树与纹波场景下的工具描述与参数 schema」）。步骤记录 D09-new-002：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 以 `idf.py set-target esp32s3 && idf.py build` 为主验证命令，记录验收标准逐条可执行，证据映射覆盖 100%，关键寄存器/时序按 STM32G4 PWR/RCC / ESP32-S3 PMU /…，并把未覆盖边界、人工复核项与原始日志一并归档（补充：见「Buck/LDO 电源树与纹波场景下的工具描述与参数 schema」）。通过标准（D09-new-002）：空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序，注入输入跌落与输出短路…；证据形态规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（Buck/LDO…（补充：见「Buck/LDO 电源树与纹波场景下的工具描述与参数 schema」）。
6. **失败模式与纠偏。** 「Buck/LDO 电源树与纹波场景下的工具描述与参数 schema」的风险清单至少包含反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高、上电浪涌与地弹；纠正方式是在最小复现中复现该风险、修复后补回归断言并保留失败日志。反例记录（D09-new-002）：反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高、上电浪涌与地弹；次级风险规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「Buck/LDO 电源树与纹波场景下的工具描述与参数 schema」）。
7. **权限数据与成本边界。** 执行前确认工具权限档位、沙箱范围与可写目录；不确定的命令先只读或干跑，再决定是否放行，并保存审批记录（补充：见「Buck/LDO 电源树与纹波场景下的工具描述与参数 schema」）。边界记录（D09-new-002）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径评审工时、回归测试时间与代理上下文 token 预算（D09-new-002）（补充：见「Buck/LDO 电源树与纹波场景下的工具描述与参数 schema」）。
8. **归档复查与迁移。** 跨芯片、SDK、模型或工具版本迁移前，重跑 `idf.py set-target esp32s3 && idf.py build` 与关键边界样例，确认验收标准逐条可执行，证据映射覆盖 100%，关键寄存器/时序按 STM32G4 PWR/RCC / ESP32-S3 PMU /… 未退化后再切换并保留回滚路径（补充：见「Buck/LDO 电源树与纹波场景下的工具描述与参数 schema」）。复查安排（D09-new-002）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040…（补充：见「Buck/LDO 电源树与纹波场景下的工具描述与参数 schema」）。

### MCP 配置与最小授权（D09-new-002）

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
  "record": "D09-new-002"
}
```

| 工具/资源 | 权限 | 参数 schema 要点 | 审计与拒绝样例（D09-new-002） |
| --- | --- | --- | --- |
| regs.get | 只读 | domain, base, offset, width | 越界地址拒绝并记录 |
| adc.status | 只读 | channel, sample_count | 超量程返回 E_RANGE |
| regs.write | 默认拒绝 | 需人工审批与回滚 | 记录 D09-new-002 |

## 记录与判定表：Buck/LDO 电源树与纹波场景下…（D09-new-002）

| 检查维度 | 「Buck/LDO 电源树与纹波场景下的工具描述与参数…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D09-new-002） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D09-new-002） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D09-new-002） |
| 风险样例 | 是否覆盖反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高… | 反例、日志或测试用例 | 记录 D09-new-002 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D09-new-002 |

## 反例与修正（D09-new-002）

1. **误区（D09-new-002）：** 在「Buck/LDO 电源树与纹波场景下的工具描述与参数…」中把「写出机器可读 schema、错误码、幂等与边界约束；结合 Buck/LDO…」当口号，没有写成可执行验收标准（D09-new-002）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET…，留档输出与未覆盖边界。
2. **误区（D09-new-002）：** 处理「Buck/LDO 电源树与纹波场景下的工具描述与参数…」时忽略反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高… 的触发条件，只按顺利路径测试（D09-new-002）；**纠正：** 为 D09-new-002 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D09-new-002）：** 撰写「Buck/LDO 电源树与纹波场景下的工具描述与参数…」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D09-new-002）；**纠正：** 回到 D09-new-002 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D09-new-002）：** 推进「Buck/LDO 电源树与纹波场景下的工具描述与参数…」时放任范围扩张、密钥进入上下文或无关文件被改写（D09-new-002）；**纠正：** 对 D09-new-002 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D09-new-002）：** 交付「Buck/LDO 电源树与纹波场景下的工具描述与参数…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D09-new-002）；**纠正：** 为 D09-new-002 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 交付前自查（D09-new-002）

- [ ] 已写明「Buck/LDO 电源树与纹波场景下的工具描述与参数 schema」的范围、禁止项与完成定义（D09-new-002）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D09-new-002）（补充：见「Buck/LDO 电源树与纹波场景下的工具描述与参数 schema」）
- [ ] 已确认关键参数 VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻… 与 STM32G4 PWR/RCC / ESP32-S3 PMU… 实际版本一致（D09-new-002）（补充：见「Buck/LDO 电源树与纹波场景下的工具描述与参数 schema」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D09-new-002）（补充：见「Buck/LDO 电源树与纹波场景下的工具描述与参数 schema」）
- [ ] 已为反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高… 准备失败注入或反例检查（D09-new-002）（补充：见「Buck/LDO 电源树与纹波场景下的工具描述与参数 schema」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D09-new-002）（补充：见「Buck/LDO 电源树与纹波场景下的工具描述与参数 schema」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D09-new-002）（补充：见「Buck/LDO 电源树与纹波场景下的工具描述与参数 schema」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D09-new-002）（补充：见「Buck/LDO 电源树与纹波场景下的工具描述与参数 schema」）

## 相关条目（D09-new-002）

- 配套深化页：[r04-deepen-002-tool-schema-design-cross-tool.md](r04-deepen-002-tool-schema-design-cross-tool.md)
- 同模块关联：[r04-009-jsonrpc-errors.md](r04-009-jsonrpc-errors.md)（补充：见「Buck/LDO 电源树与纹波场景下的工具描述与参数 schema」）
- 跨模块阅读 D12：[r04-001-token-budget-cap.md](../d12-cost-quota/r04-001-token-budget-cap.md)（补充：见「Buck/LDO 电源树与纹波场景下的工具描述与参数 schema」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「Buck/LDO 电源树与纹波场景下的工具描述与参数 schema」）

## 来源与核验日期（D09-new-002）

以下来源用于「Buck/LDO 电源树与纹波场景下的工具描述与参数…」口径核对（记录 D09-new-002），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-new-002）（补充：见「Buck/LDO 电源树与纹波场景下的工具描述与参数 schema」）
- ESP-IDF ESP32-S3 Sleep Modes 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-new-002）（补充：见「Buck/LDO 电源树与纹波场景下的工具描述与参数 schema」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-new-002）（补充：见「Buck/LDO 电源树与纹波场景下的工具描述与参数 schema」）
- Linux Kernel Regulator 子系统文档：[https://docs.kernel.org/power/regulator/overview.html](https://docs.kernel.org/power/regulator/overview.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-new-002）（补充：见「Buck/LDO 电源树与纹波场景下的工具描述与参数 schema」）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-new-002）（补充：见「Buck/LDO 电源树与纹波场景下的工具描述与参数 schema」）
- MCP 安全最佳实践（2025-06-18）：[https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices](https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-new-002）（补充：见「Buck/LDO 电源树与纹波场景下的工具描述与参数 schema」）

---

**上一篇**：[MCP 协议与传输层：上电时序实战](./r04-001-mcp-protocol-transport.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[最小授权与工具白名单——面向电机编码器的操作与验收](./r04-003-min-auth-policy.md)
