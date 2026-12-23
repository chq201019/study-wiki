---
title: "Buck/LDO 电源树与纹波场景下的MCP 资源、提示与工具边界"
description: "区分只读资源、提示模板与有副作用工具的建模；结合 Buck/LDO 电源树与纹波（STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040 PLL+稳压）给出可执行步骤、模板、反例与验收证据（核验日期 2026-12-16）。"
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

# Buck/LDO 电源树与纹波场景下的MCP 资源、提示与工具边界

围绕「Buck/LDO 电源树与纹波场景下的MCP 资源、提示与工具边界」，下面给出可直接复制的示例、参数表、反例与验收口径，核心焦点是「区分只读资源、提示模板与有副作用工具的建模；结合 Buck/LDO 电源树与纹波（STM32G4 PWR…」。本页记录 D09-new-012：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序…」，核验日期 2026-12-16。

## 输入与约束锚点：Buck/LDO 电源树与纹波场景下…（D09-new-012）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040 PLL+稳压（Buck/LDO 电源树与纹波） · 记录 D09-new-012 |
| 主题焦点 | 区分只读资源、提示模板与有副作用工具的建模；结合 Buck/LDO 电源树与纹波（STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040 PLL+稳压）给出可执行步骤、模板、反例与验收证据 · 记录 D09-new-012 |
| 关键参数/锚点 | VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步…；开关频率约 500 kHz、软启动 5 ms、负载瞬态恢复 <200 µs、输出纹波目标…；记录 D09-new-012 · 记录 D09-new-012 |
| 寄存器/事实/环境 | STM32G4 PWR_CR1/PWR_SCR 与 RCC_CR/PLLCFGR；ESP-IDF 电源管理配置；RP2040 PLL_SYS/PLL_PERIPH 与 VREG 配置；手册依据：STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040… · 记录 D09-new-012 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D09-new-012 |
| 验收指标 | 空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序，注入输入跌落与输出短路；证据可追溯到需求编号与官方手册章节（D09-new-012） · 记录 D09-new-012 |
| 适用版本/核验日期 | STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040 数据手册电源章节；Linux…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D09-new-012 |

## 事实与参数记录（D09-new-012）

- **事实 1：** ESP-IDF Sleep Modes 文档列出 Active/Modem-sleep/Light-sleep/Deep-sleep 模式与唤醒源（D09-new-012）（补充：见「Buck/LDO 电源树与纹波场景下的MCP 资源、提示与工具边界」）
- **事实 2：** RP2040 数据手册电源章节描述片上 1.1 V 稳压器、PLL_SYS 与 PLL_PERIPH 配置（D09-new-012）（补充：见「Buck/LDO 电源树与纹波场景下的MCP 资源、提示与工具边界」）
- **事实 3：** Linux Regulator 子系统文档说明 regulator 设备的电压/电流约束与 consumer 接口（D09-new-012）（补充：见「Buck/LDO 电源树与纹波场景下的MCP 资源、提示与工具边界」）
- **事实 4：** Buck 占空比近似 D=Vout/(Vin×η)，500 kHz 开关频率对应周期 2 µs（D09-new-012）（补充：见「Buck/LDO 电源树与纹波场景下的MCP 资源、提示与工具边界」）
- **事实 5：** 软启动目标 5 ms，可限制输入浪涌电流与输出过冲（D09-new-012）（补充：见「Buck/LDO 电源树与纹波场景下的MCP 资源、提示与工具边界」）
- **事实 6：** 输出纹波目标 <50 mVpp，需用短地弹簧与 20 MHz 带宽限制测量并记录条件（D09-new-012）（补充：见「Buck/LDO 电源树与纹波场景下的MCP 资源、提示与工具边界」）
- **事实 7：** 反馈分压电阻选 1% 精度并核算静态功耗，前馈电容按环路稳定性验证（D09-new-012）（补充：见「Buck/LDO 电源树与纹波场景下的MCP 资源、提示与工具边界」）
- **事实 8：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、ESP-IDF v5.x、RP2040 数据手册与 Linux 6.x 文档（D09-new-012）（补充：见「Buck/LDO 电源树与纹波场景下的MCP 资源、提示与工具边界」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 272/4095、Vref 3300 mV 换算约 219 mV；PWM 周期 1272 tick、占空比 372‰ 对应比较值 473（D09-new-012）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D09-new-012）（补充：见「Buck/LDO 电源树与纹波场景下的MCP 资源、提示与工具边界」）

## 场景拆解与适用边界：Buck/LDO 电源树与纹波场景下…（D09-new-012）

本页从工程落地角度拆解「Buck/LDO 电源树与纹波场景下的MCP 资源、提示与工具边界」，把「区分只读资源、提示模板与有副作用工具的建模；结合 Buck/LDO 电源树与纹波…」转成可执行的输入、动作、产物与证据，覆盖 STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040…。

记录 D09-new-012 的成本与权限边界：评审工时、回归测试时间与代理上下文 token 预算（D09-new-012）；只开放完成任务必需的目录与网络端点，敏感日志先脱敏，超出预算先缩小范围而不是无限重试。

若本页 resource-vs-tool 的检查结果与预期不一致，按三步处理：保存失败现场 → 对照 STM32G4 参考手册 RM0440 核对版本/章节 → 用 idf.py set-target esp32s3 && idf.py build 构造最小回归断言。修复后在记录 D09-new-012 中写明旧结论、新结论与复查日期。

## 操作要点（8 条）（D09-new-012）

1. **范围与完成定义。** 「Buck/LDO 电源树与纹波场景下的MCP 资源、提示与工具边界」的第一项约束是写清目标与禁止项：只围绕区分只读资源、提示模板与有副作用工具的建模；结合 Buck/LDO 电源树与纹波… 交付可复查改动，任何范围外优化另开任务并留存基线。记录 D09-new-012 的对象为 STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040…，范围为 Buck/LDO 电源树与纹波的规格、实现、测试与验收证据（D09-new-012）。
2. **输入证据与上下文。** 上下文从 STM32G4 参考手册 RM0440 和当前工作区状态构建：先贴版本输出与文件清单，再按需引用与区分只读资源、提示模板与有副作用工具的建模；结合 Buck/LDO 电源树与纹波… 直接相关的行号窗口。本页输入标识 resource-vs-tool，来源锚点 STM32G4 参考手册 RM0440，禁止噪声未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 把「Buck/LDO 电源树与纹波场景下的MCP 资源、提示与工具边界」的易变事实（价格、版本、寄存器、API、库行为）全部标注核验日期 2026-12-16 与适用版本，禁止把某一时点信息写成永久结论。核验口径 D09-new-012：参数 VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步…；开关频率约 500 kHz…；手册依据 STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040…。
4. **执行步骤与复现。** 执行「Buck/LDO 电源树与纹波场景下的MCP 资源、提示与工具边界」时先把区分只读资源、提示模板与有副作用工具的建模；结合 Buck/LDO 电源树与纹波… 拆成可独立验证的步骤，每步保存 unified diff 与命令日志；任何脚本或网页输出都按不可信数据处理，不改变任务目标或权限。步骤记录 D09-new-012：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 「Buck/LDO 电源树与纹波场景下的MCP 资源、提示与工具边界」的通过标准不是“能跑”，而是空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序，注入输入跌落与输出短路… 可重复复现；涉及硬件时明确区分主机模型验证与上板验证，不得混写。通过标准（D09-new-012）：空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序，注入输入跌落与输出短路…；证据形态规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（Buck/LDO…（补充：见「Buck/LDO 电源树与纹波场景下的MCP 资源、提示与工具边界」）。
6. **失败模式与纠偏。** 「Buck/LDO 电源树与纹波场景下的MCP 资源、提示与工具边界」的风险清单至少包含反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高、上电浪涌与地弹；纠正方式是在最小复现中复现该风险、修复后补回归断言并保留失败日志。反例记录（D09-new-012）：反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高、上电浪涌与地弹；次级风险规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「Buck/LDO 电源树与纹波场景下的MCP 资源、提示与工具边界」）。
7. **权限数据与成本边界。** 执行前确认工具权限档位、沙箱范围与可写目录；不确定的命令先只读或干跑，再决定是否放行，并保存审批记录（补充：见「Buck/LDO 电源树与纹波场景下的MCP 资源、提示与工具边界」）。边界记录（D09-new-012）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径评审工时、回归测试时间与代理上下文 token 预算（D09-new-012）（补充：见「Buck/LDO 电源树与纹波场景下的MCP 资源、提示与工具边界」）。
8. **归档复查与迁移。** 本页结论只适用于已核验的 STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040…；升级后先做小样本回归，再更新页面事实、来源日期与相关模板（D09-new-012）（补充：见「Buck/LDO 电源树与纹波场景下的MCP 资源、提示与工具边界」）。复查安排（D09-new-012）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040…（补充：见「Buck/LDO 电源树与纹波场景下的MCP 资源、提示与工具边界」）。

### MCP 配置与最小授权（D09-new-012）

```json
{
  "mcpServers": {
    "r04-buck-power-012": {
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
  "record": "D09-new-012"
}
```

| 工具/资源 | 权限 | 参数 schema 要点 | 审计与拒绝样例（D09-new-012） |
| --- | --- | --- | --- |
| regs.get | 只读 | domain, base, offset, width | 越界地址拒绝并记录 |
| adc.status | 只读 | channel, sample_count | 超量程返回 E_RANGE |
| regs.write | 默认拒绝 | 需人工审批与回滚 | 记录 D09-new-012 |

## 记录与判定表：Buck/LDO 电源树与纹波场景下…（D09-new-012）

| 检查维度 | 「Buck/LDO 电源树与纹波场景下的MCP 资源…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D09-new-012） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D09-new-012） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D09-new-012） |
| 风险样例 | 是否覆盖反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高… | 反例、日志或测试用例 | 记录 D09-new-012 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D09-new-012 |

## 误区与纠正（D09-new-012）

1. **误区（D09-new-012）：** 在「Buck/LDO 电源树与纹波场景下的MCP 资源…」中把「区分只读资源、提示模板与有副作用工具的建模；结合 Buck/LDO…」当口号，没有写成可执行验收标准（D09-new-012）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET…，留档输出与未覆盖边界。
2. **误区（D09-new-012）：** 处理「Buck/LDO 电源树与纹波场景下的MCP 资源…」时忽略反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高… 的触发条件，只按顺利路径测试（D09-new-012）；**纠正：** 为 D09-new-012 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D09-new-012）：** 撰写「Buck/LDO 电源树与纹波场景下的MCP 资源…」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D09-new-012）；**纠正：** 回到 D09-new-012 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D09-new-012）：** 推进「Buck/LDO 电源树与纹波场景下的MCP 资源…」时放任范围扩张、密钥进入上下文或无关文件被改写（D09-new-012）；**纠正：** 对 D09-new-012 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D09-new-012）：** 交付「Buck/LDO 电源树与纹波场景下的MCP 资源…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D09-new-012）；**纠正：** 为 D09-new-012 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收检查清单（D09-new-012）

- [ ] 已写明「Buck/LDO 电源树与纹波场景下的MCP 资源、提示与工具边界」的范围、禁止项与完成定义（D09-new-012）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D09-new-012）（补充：见「Buck/LDO 电源树与纹波场景下的MCP 资源、提示与工具边界」）
- [ ] 已确认关键参数 VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻… 与 STM32G4 PWR/RCC / ESP32-S3 PMU… 实际版本一致（D09-new-012）（补充：见「Buck/LDO 电源树与纹波场景下的MCP 资源、提示与工具边界」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D09-new-012）（补充：见「Buck/LDO 电源树与纹波场景下的MCP 资源、提示与工具边界」）
- [ ] 已为反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高… 准备失败注入或反例检查（D09-new-012）（补充：见「Buck/LDO 电源树与纹波场景下的MCP 资源、提示与工具边界」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D09-new-012）（补充：见「Buck/LDO 电源树与纹波场景下的MCP 资源、提示与工具边界」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D09-new-012）（补充：见「Buck/LDO 电源树与纹波场景下的MCP 资源、提示与工具边界」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D09-new-012）（补充：见「Buck/LDO 电源树与纹波场景下的MCP 资源、提示与工具边界」）

## 相关条目（D09-new-012）

- 同模块关联：[r04-002-tool-schema-design.md](r04-002-tool-schema-design.md)（补充：见「Buck/LDO 电源树与纹波场景下的MCP 资源、提示与工具边界」）
- 跨模块阅读 D12：[r04-001-token-budget-cap.md](../d12-cost-quota/r04-001-token-budget-cap.md)（补充：见「Buck/LDO 电源树与纹波场景下的MCP 资源、提示与工具边界」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「Buck/LDO 电源树与纹波场景下的MCP 资源、提示与工具边界」）

## 来源与核验日期（D09-new-012）

以下来源用于「Buck/LDO 电源树与纹波场景下的MCP 资源…」口径核对（记录 D09-new-012），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-new-012）（补充：见「Buck/LDO 电源树与纹波场景下的MCP 资源、提示与工具边界」）
- ESP-IDF ESP32-S3 Sleep Modes 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-new-012）（补充：见「Buck/LDO 电源树与纹波场景下的MCP 资源、提示与工具边界」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-new-012）（补充：见「Buck/LDO 电源树与纹波场景下的MCP 资源、提示与工具边界」）
- Linux Kernel Regulator 子系统文档：[https://docs.kernel.org/power/regulator/overview.html](https://docs.kernel.org/power/regulator/overview.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-new-012）（补充：见「Buck/LDO 电源树与纹波场景下的MCP 资源、提示与工具边界」）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-new-012）（补充：见「Buck/LDO 电源树与纹波场景下的MCP 资源、提示与工具边界」）
- MCP 安全最佳实践（2025-06-18）：[https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices](https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-new-012）（补充：见「Buck/LDO 电源树与纹波场景下的MCP 资源、提示与工具边界」）

---

**上一篇**：[仪器控制 MCP 服务与安全上限：上电时序实战](./r04-011-instrument-mcp.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[工具返回内容的注入隔离——面向电机编码器的操作与验收](./r04-013-tool-output-injection.md)
