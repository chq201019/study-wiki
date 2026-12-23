---
title: "MCP 故障排查与超时——面向ADC 采样校准的操作与验收"
description: "处理连接失败、schema 不匹配、超时与重试上限；结合 ADC 采样与校准（ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040 ADC）给出可执行步骤、模板、反例与验收证据（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d09", "MCP/工具调用/Agent/Skills", "adc-sample"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "ESP-IDF ESP32-S3 ADC oneshot 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Model Context Protocol 规范 · https://modelcontextprotocol.io/specification · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "MCP 安全最佳实践（2025-06-18） · https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# MCP 故障排查与超时——面向ADC 采样校准的操作与验收

「MCP 故障排查与超时——面向ADC 采样校准的操作与验收」的讨论对象是 ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040…，验收锚点为 `idf.py set-target esp32s3 && idf.py build`；本文把操作顺序、事实来源与反例放在同一页便于复核。本页记录 D09-new-008：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码…」，核验日期 2026-12-16。

## 事实速查表：MCP 故障排查与超时——面向ADC…（D09-new-008）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040 ADC（ADC 采样与校准） · 记录 D09-new-008 |
| 主题焦点 | 处理连接失败、schema 不匹配、超时与重试上限；结合 ADC 采样与校准（ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040 ADC）给出可执行步骤、模板、反例与验收证据 · 记录 D09-new-008 |
| 关键参数/锚点 | 模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10 kSPS、采样保持 ≥2 µs、DMA 半缓冲 128 点；输入…；记录 D09-new-008 · 记录 D09-new-008 |
| 寄存器/事实/环境 | STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot 衰减与校准配置；RP2040 ADC_CS/ADC_FIFO（12 位）；手册依据：ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4… · 记录 D09-new-008 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D09-new-008 |
| 验收指标 | 输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码；证据可追溯到需求编号与官方手册章节（D09-new-008） · 记录 D09-new-008 |
| 适用版本/核验日期 | ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节；RP2040 数据手册 ADC 章节；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D09-new-008 |

## 本页事实清单（D09-new-008）

- **事实 1：** 超量程注入用例：raw=4096（12 位）必须返回参数错误而不是回绕（D09-new-008）（补充：见「MCP 故障排查与超时——面向ADC 采样校准的操作与验收」）
- **事实 2：** 文档核验日期 2026-12-16，适用 ESP-IDF v5.x、STM32G4 RM0440 与 RP2040 数据手册（D09-new-008）（补充：见「MCP 故障排查与超时——面向ADC 采样校准的操作与验收」）
- **事实 3：** 验收命令输出必须包含转换次数、丢点计数与测试退出码（D09-new-008）（补充：见「MCP 故障排查与超时——面向ADC 采样校准的操作与验收」）
- **事实 4：** ESP32-S3 ADC1 通道 CH0–CH9 对应 GPIO1–GPIO10（ESP-IDF esp-adc 文档）（D09-new-008）（补充：见「MCP 故障排查与超时——面向ADC 采样校准的操作与验收」）
- **事实 5：** ESP32-S3 ADC oneshot 文档给出衰减、位宽与校准接口，默认 12 位结果 0–4095（D09-new-008）（补充：见「MCP 故障排查与超时——面向ADC 采样校准的操作与验收」）
- **事实 6：** STM32G4 ADC 转换结果位于 ADC_DR，序列由 SQR1/SQR2 配置，可选 DMA 循环搬运（D09-new-008）（补充：见「MCP 故障排查与超时——面向ADC 采样校准的操作与验收」）
- **事实 7：** RP2040 ADC 为 12 位逐次逼近型，输入引脚为 GPIO26–GPIO29，参考为 ADC_AVDD（D09-new-008）（补充：见「MCP 故障排查与超时——面向ADC 采样校准的操作与验收」）
- **事实 8：** VDDA 与 VREF+ 就近放置 100 nF 去耦电容，高阻源源阻抗控制在 10 kΩ 以内（D09-new-008）（补充：见「MCP 故障排查与超时——面向ADC 采样校准的操作与验收」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 1665/4095、Vref 3300 mV 换算约 1341 mV；PWM 周期 2857 tick、占空比 345‰ 对应比较值 986（D09-new-008）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 ESP-IDF ESP32-S3 ADC oneshot 文档（https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html），核验日期 2026-12-16（D09-new-008）（补充：见「MCP 故障排查与超时——面向ADC 采样校准的操作与验收」）

## 场景拆解与适用边界：MCP 故障排查与超时——面向ADC…（D09-new-008）

本页处理「MCP 故障排查与超时——面向ADC 采样校准的操作与验收」中的具体环节——「处理连接失败、schema 不匹配、超时与重试上限；结合 ADC 采样与校准…」，所有建议都落到命令、表格、代码块或检查项上。

实施时先记录基线：运行 idf.py set-target esp32s3 && idf.py build 保存退出码、输出摘要与时间；再按单变量原则处理处理连接失败、schema 不匹配、超时与重试上限；结合 ADC 采样与校准…。若出现 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐，停止叠加补丁，回到最小复现并对照官方来源修正（mcp-failure-timeout）。

若本页 mcp-failure-timeout 的检查结果与预期不一致，按三步处理：保存失败现场 → 对照 ESP-IDF ESP32-S3 ADC oneshot 文档核对版本/章节 → 用 idf.py set-target esp32s3 && idf.py build 构造最小回归断言。修复后在记录 D09-new-008 中写明旧结论、新结论与复查日期。

## 实践要点速览（D09-new-008）

1. **范围与完成定义。** 在「MCP 故障排查与超时——面向ADC 采样校准的操作与验收」开始前固定范围：对象是 ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040…，验收以「输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码…」为唯一完成定义，超出部分记录到后续清单。记录 D09-new-008 的对象为 ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040…，范围为 ADC 采样与校准的规格、实现、测试与验收证据（D09-new-008）。
2. **输入证据与上下文。** 上下文从 ESP-IDF ESP32-S3 ADC oneshot 文档和当前工作区状态构建：先贴版本输出与文件清单，再按需引用与处理连接失败、schema 不匹配、超时与重试上限；结合 ADC 采样与校准… 直接相关的行号窗口。本页输入标识 mcp-failure-timeout，来源锚点 ESP-IDF ESP32-S3 ADC oneshot 文档，禁止噪声未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 把「MCP 故障排查与超时——面向ADC 采样校准的操作与验收」的易变事实（价格、版本、寄存器、API、库行为）全部标注核验日期 2026-12-16 与适用版本，禁止把某一时点信息写成永久结论。核验口径 D09-new-008：参数模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10…；手册依据 ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节…。
4. **执行步骤与复现。** 落地「MCP 故障排查与超时——面向ADC 采样校准的操作与验收」的步骤是预检 → 最小改动 → `idf.py set-target esp32s3 && idf.py build` 验证 → 归档证据；`git diff --stat && git diff --check && idf.py…` 用来确认工作区干净与基线可复现，单步只改一个变量。步骤记录 D09-new-008：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 对「MCP 故障排查与超时——面向ADC 采样校准的操作与验收」的验收把输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码转成可执行断言或观测步骤，预期值、实测值、差异与三态结论（通过/需复核/驳回）写入规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（ADC 采样与校准）。通过标准（D09-new-008）：输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码…；证据形态规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（ADC 采样与校准）（补充：见「MCP 故障排查与超时——面向ADC 采样校准的操作与验收」）。
6. **失败模式与纠偏。** 重点检查 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐与规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件：前者影响功能正确性，后者影响可追溯性与验收有效性，两者都应有对应检查项或测试用例（补充：见「MCP 故障排查与超时——面向ADC 采样校准的操作与验收」）。反例记录（D09-new-008）：VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐；次级风险规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「MCP 故障排查与超时——面向ADC 采样校准的操作与验收」）。
7. **权限数据与成本边界。** 数据侧注意：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；规则文件、提示词、提交信息与日志中不得出现密钥、令牌、未脱敏客户资料或整段固件镜像（补充：见「MCP 故障排查与超时——面向ADC 采样校准的操作与验收」）。边界记录（D09-new-008）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径评审工时、回归测试时间与代理上下文 token 预算（D09-new-008）（补充：见「MCP 故障排查与超时——面向ADC 采样校准的操作与验收」）。
8. **归档复查与迁移。** 复盘时保留成功路径、失败尝试与返工轮数，统计人工耗时与证据完整率，用趋势而非单次印象判断改进（补充：见「MCP 故障排查与超时——面向ADC 采样校准的操作与验收」）。复查安排（D09-new-008）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节…（补充：见「MCP 故障排查与超时——面向ADC 采样校准的操作与验收」）。

### MCP 配置与最小授权（D09-new-008）

```json
{
  "mcpServers": {
    "r04-adc-sample-008": {
      "command": "python3",
      "args": ["mcp_hw_server.py", "--read-only", "--domain", "adc-sample"]
    }
  },
  "toolPolicy": {
    "allow": ["bus.read", "regs.get", "adc.status", "pwm.read"],
    "deny": ["regs.write", "flash.erase", "reset.hard", "motor.enable"],
    "require_approval": ["waveform.capture"]
  },
  "verify": "idf.py set-target esp32s3 && idf.py build",
  "record": "D09-new-008"
}
```

| 工具/资源 | 权限 | 参数 schema 要点 | 审计与拒绝样例（D09-new-008） |
| --- | --- | --- | --- |
| regs.get | 只读 | domain, base, offset, width | 越界地址拒绝并记录 |
| adc.status | 只读 | channel, sample_count | 超量程返回 E_RANGE |
| regs.write | 默认拒绝 | 需人工审批与回滚 | 记录 D09-new-008 |

## 证据与判定表：MCP 故障排查与超时——面向ADC…（D09-new-008）

| 检查维度 | 「MCP 故障排查与超时——面向ADC…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D09-new-008） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 ADC oneshot 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D09-new-008） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D09-new-008） |
| 风险样例 | 是否覆盖 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… | 反例、日志或测试用例 | 记录 D09-new-008 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D09-new-008 |

## 易错点对照（D09-new-008）

1. **误区（D09-new-008）：** 在「MCP 故障排查与超时——面向ADC 采样校准的操作与验收」中把「处理连接失败、schema 不匹配、超时与重试上限；结合 ADC 采样与校准…」当口号，没有写成可执行验收标准（D09-new-008）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA…，留档输出与未覆盖边界。
2. **误区（D09-new-008）：** 处理「MCP 故障排查与超时——面向ADC 采样校准的操作与验收」时忽略 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… 的触发条件，只按顺利路径测试（D09-new-008）；**纠正：** 为 D09-new-008 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D09-new-008）：** 撰写「MCP 故障排查与超时——面向ADC 采样校准的操作与验收」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 ADC oneshot 文档（D09-new-008）；**纠正：** 回到 D09-new-008 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D09-new-008）：** 推进「MCP 故障排查与超时——面向ADC 采样校准的操作与验收」时放任范围扩张、密钥进入上下文或无关文件被改写（D09-new-008）；**纠正：** 对 D09-new-008 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D09-new-008）：** 交付「MCP 故障排查与超时——面向ADC 采样校准的操作与验收」时只记录成功结果，不保存失败尝试、耗时与成本口径（D09-new-008）；**纠正：** 为 D09-new-008 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 签字清单（D09-new-008）

- [ ] 已写明「MCP 故障排查与超时——面向ADC 采样校准的操作与验收」的范围、禁止项与完成定义（D09-new-008）
- [ ] 已核对 ESP-IDF ESP32-S3 ADC oneshot 文档的版本/章节并记录核验日期 2026-12-16（D09-new-008）（补充：见「MCP 故障排查与超时——面向ADC 采样校准的操作与验收」）
- [ ] 已确认关键参数模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应… 与 ESP32-S3 ADC1 / STM32G4… 实际版本一致（D09-new-008）（补充：见「MCP 故障排查与超时——面向ADC 采样校准的操作与验收」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D09-new-008）（补充：见「MCP 故障排查与超时——面向ADC 采样校准的操作与验收」）
- [ ] 已为 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… 准备失败注入或反例检查（D09-new-008）（补充：见「MCP 故障排查与超时——面向ADC 采样校准的操作与验收」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D09-new-008）（补充：见「MCP 故障排查与超时——面向ADC 采样校准的操作与验收」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D09-new-008）（补充：见「MCP 故障排查与超时——面向ADC 采样校准的操作与验收」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D09-new-008）（补充：见「MCP 故障排查与超时——面向ADC 采样校准的操作与验收」）

## 相关页面（D09-new-008）

- 配套深化页：[r04-deepen-008-mcp-failure-timeout-security.md](r04-deepen-008-mcp-failure-timeout-security.md)
- 同模块关联：[r04-002-tool-schema-design.md](r04-002-tool-schema-design.md)（补充：见「MCP 故障排查与超时——面向ADC 采样校准的操作与验收」）
- 跨模块阅读 D12：[r04-001-token-budget-cap.md](../d12-cost-quota/r04-001-token-budget-cap.md)（补充：见「MCP 故障排查与超时——面向ADC 采样校准的操作与验收」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「MCP 故障排查与超时——面向ADC 采样校准的操作与验收」）

## 来源与核验日期（D09-new-008）

以下来源用于「MCP 故障排查与超时——面向ADC 采样校准的操作与验收」口径核对（记录 D09-new-008），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 ADC oneshot 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-new-008）（补充：见「MCP 故障排查与超时——面向ADC 采样校准的操作与验收」）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-new-008）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-new-008）（补充：见「MCP 故障排查与超时——面向ADC 采样校准的操作与验收」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-new-008）（补充：见「MCP 故障排查与超时——面向ADC 采样校准的操作与验收」）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-new-008）（补充：见「MCP 故障排查与超时——面向ADC 采样校准的操作与验收」）
- MCP 安全最佳实践（2025-06-18）：[https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices](https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-new-008）（补充：见「MCP 故障排查与超时——面向ADC 采样校准的操作与验收」）

---

**上一篇**：[过流/过温保护状态机场景下的工具调用评测与回归](./r04-007-tool-call-eval.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[专题：JSON-RPC 消息与错误码（电池充电）](./r04-009-jsonrpc-errors.md)
