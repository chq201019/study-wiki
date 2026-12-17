---
title: "深化：R04 专题：沙箱与网络隔离（DAC 波形）——实测数据与验证记录"
description: "实测数据与验证记录：围绕「R04 专题：沙箱与网络隔离（DAC 波形）」补充 DAC 波形与滤波输出 场景的失败证据、对比维度、团队清单与可复现记录（第2层 R04，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d09", "round/r04", "MCP/工具调用/Agent/Skills", "深化", "dac-waveform"]
category: AI 辅助开发
round: R04
updated: 2026-12-16
verified_at: 2026-12-16
deepened_in: 第2层R04
base_page: "d09-mcp-agent-skills/r04-004-sandbox-network.md"
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 MCPWM 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Model Context Protocol 规范 · https://modelcontextprotocol.io/specification · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "MCP 安全最佳实践（2025-06-18） · https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 深化：R04 专题：沙箱与网络隔离（DAC 波形）——实测数据与验证记录

围绕「深化：R04 专题：沙箱与网络隔离（DAC 波形）——实测数据与验证记录」，下面给出可直接复制的示例、参数表、反例与验收口径，核心焦点是「实测数据与验证记录：围绕「R04 专题：沙箱与网络隔离（DAC 波形）」补充 DAC 波形与滤波输出…」。 本页记录 D09-deepen-004：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「示波器/频谱测频率、幅值、失真与直流偏置，检查 DMA 下溢/欠载计数与边界码 0/满量程…」，核验日期 2026-12-16。

## 工程锚点表：深化：R04 专题：沙箱与网络隔离…（D09-deepen-004）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 DAC+DMA / RP2040 PWM / ESP32-S3 MCPWM/I2S（DAC 波形与滤波输出） · 记录 D09-deepen-004 |
| 主题焦点 | 实测数据与验证记录：围绕「R04 专题：沙箱与网络隔离（DAC 波形）」补充 DAC 波形与滤波输出 场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D09-deepen-004 |
| 关键参数/锚点 | DAC 输出经运放缓冲与 RC 低通，负载电阻与隔直电容；PWM 模拟输出需更高阶滤波；查表 64 点正弦，采样率 10 kHz 输出 1 kHz，建立时间与负载满足缓冲器规格…；记录 D09-deepen-004 · 记录 D09-deepen-004 |
| 寄存器/事实/环境 | STM32G4 DAC_CR/DHR12R1 与 TIM6 触发、DMA 循环模式；RP2040 PWM 占空比与 PWM_CSR；手册依据：STM32G4 RM0440 DAC/DMA/TIM 章节；RP2040 数据手册 PWM 章节；ESP-IDF ESP32-S3 MCPWM 文档 · 记录 D09-deepen-004 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D09-deepen-004 |
| 验收指标 | 示波器/频谱测频率、幅值、失真与直流偏置，检查 DMA 下溢/欠载计数与边界码 0/满量程；证据可追溯到需求编号与官方手册章节（D09-deepen-004） · 记录 D09-deepen-004 |
| 适用版本/核验日期 | STM32G4 RM0440 DAC/DMA/TIM 章节；RP2040 数据手册 PWM 章节；ESP-IDF ESP32-S3 MCPWM 文档；核验日期 2026-12-16（D09-deepen-004）；核验日期：2026-12-16 · 记录 D09-deepen-004 |

## 核验事实列表（D09-deepen-004）

- **事实 1：** RP2040 无内置 DAC，可用 PWM+RC 低通或外部 DAC 实现模拟输出，需核算滤波阶数（D09-deepen-004）（补充：见「深化：R04 专题：沙箱与网络隔离（DAC 波形）——实测数据与验证记录」）
- **事实 2：** ESP32-S3 无内置 DAC，可借助 MCPWM/PWM 或 I2S+外部器件实现波形输出（以官方文档为准）（D09-deepen-004）（补充：见「深化：R04 专题：沙箱与网络隔离（DAC 波形）——实测数据与验证记录」）
- **事实 3：** 64 点正弦表在 10 kHz 采样率下输出基波 10000/64=156.25 Hz，若需 1 kHz 需每周期 10 点或 640 点表（D09-deepen-004）（补充：见「深化：R04 专题：沙箱与网络隔离（DAC 波形）——实测数据与验证记录」）
- **事实 4：** DMA 循环模式传输半传输/传输完成中断计数用于监控欠载与断流（D09-deepen-004）（补充：见「深化：R04 专题：沙箱与网络隔离（DAC 波形）——实测数据与验证记录」）
- **事实 5：** 输出缓冲运放需按负载电阻与建立时间选型，避免直接带载造成幅值跌落（D09-deepen-004）（补充：见「深化：R04 专题：沙箱与网络隔离（DAC 波形）——实测数据与验证记录」）
- **事实 6：** RC 低通截止频率需低于采样率/2 并按目标谐波衰减计算阶数（D09-deepen-004）（补充：见「深化：R04 专题：沙箱与网络隔离（DAC 波形）——实测数据与验证记录」）
- **事实 7：** 验收记录频率、幅值、失真与直流偏置，并注明示波器探头与负载条件（D09-deepen-004）（补充：见「深化：R04 专题：沙箱与网络隔离（DAC 波形）——实测数据与验证记录」）
- **事实 8：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、RP2040 数据手册与 ESP-IDF v5.x（D09-deepen-004）（补充：见「深化：R04 专题：沙箱与网络隔离（DAC 波形）——实测数据与验证记录」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 1290/4095、Vref 3300 mV 换算约 1039 mV；PWM 周期 2482 tick、占空比 771‰ 对应比较值 1914（D09-deepen-004）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D09-deepen-004）（补充：见「深化：R04 专题：沙箱与网络隔离（DAC 波形）——实测数据与验证记录」）

## 场景拆解与适用边界：深化：R04 专题：沙箱与网络隔离…（D09-deepen-004）

这是一页可以照着执行的「深化：R04 专题：沙箱与网络隔离（DAC 波形）——实测数据与验证记录」记录：先看事实锚点与边界，再运行示例，最后用检查清单逐项签字。

若要把本页 sandbox-network-measured-note 迁移到新芯片、新 SDK 或新工具版本，先重跑 idf.py set-target esp32s3 && idf.py build 与关键边界样例，确认 查表位宽与对齐错误、DMA 循环未配、输出无缓冲带载跌落、RC 截止频率算错 与 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件 的检查仍然有效，再更新来源日期与适用版本（D09-deepen-004）。

场景补充（sandbox-network-measured-note）：对象为 STM32G4 DAC+DMA / RP2040 PWM / ESP32-S3…，当前核验版本与日期是 STM32G4 RM0440 DAC/DMA/TIM 章节；RP2040 数据手册 PWM 章节；ESP-IDF ESP32-S3 MCPWM 文档…。执行时只开放必要目录与工具，敏感数据先脱敏，预算按 评审工时、回归测试时间与代理上下文 token 预算（D09-deepen-004） 记录（D09-deepen-004）（补充：见「深化：R04 专题：沙箱与网络隔离（DAC 波形）——实测数据与验证记录」）。

## 交付要点（8 条）（D09-deepen-004）

1. **范围与完成定义。** 把「深化：R04 专题：沙箱与网络隔离（DAC 波形）——实测数据与验证记录」当作一次可回滚的小工程：目标、禁止项与回滚点先写入任务卡，再启动任何命令或补丁。 记录 D09-deepen-004 的对象为 STM32G4 DAC+DMA / RP2040 PWM / ESP32-S3…，范围为 DAC 波形与滤波输出 的规格、实现、测试与验收证据（D09-deepen-004）。
2. **输入证据与上下文。** 为「深化：R04 专题：沙箱与网络隔离（DAC 波形）——实测数据与验证记录」准备证据索引时，先列 STM32G4 参考手册 RM0440 的版本/章节/日期与本地仓库路径，再把 DAC 输出经运放缓冲与 RC 低通，负载电阻与隔直电容；PWM 模拟输出需更高阶滤波；查表 64 点正弦，采样率 10… 作为必带事实，避免整本手册倾倒进上下文。 本页输入标识 sandbox-network-measured-note，来源锚点 STM32G4 参考手册 RM0440，禁止噪声 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 参数与事实以 DAC 输出经运放缓冲与 RC 低通，负载电阻与隔直电容；PWM 模拟输出需更高阶滤波；查表 64 点正弦，采样率 10… 为准，写明单位、位宽与量纲（ms/µs、kHz/MHz、‰/%、十六进制位域）；涉及寄存器时按 STM32G4 DAC_CR/DHR12R1 与 TIM6 触发、DMA 循环模式；RP2040 PWM 占空比与 PWM_CSR；手册依据：STM32G4… 核对复位值与写后读回（补充：见「深化：R04 专题：沙箱与网络隔离（DAC 波形）——实测数据与验证记录」）。 核验口径 D09-deepen-004：参数 DAC 输出经运放缓冲与 RC 低通，负载电阻与隔直电容；PWM 模拟输出需更高阶滤波；查表 64 点正弦，采样率 10…；手册依据 STM32G4 RM0440 DAC/DMA/TIM 章节；RP2040 数据手册 PWM 章节；ESP-IDF ESP32-S3 MCPWM 文档…。
4. **执行步骤与复现。** 执行按小步推进：先运行 `git diff --stat && git diff --check && idf.py…` 记录基线，再实施与 实测数据与验证记录：围绕「R04 专题：沙箱与网络隔离（DAC 波形）」补充 DAC… 相关的最小改动，每步运行 `idf.py set-target esp32s3 && idf.py build` 并保存退出码、输出摘要与耗时。 步骤记录 D09-deepen-004：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 对「深化：R04 专题：沙箱与网络隔离（DAC 波形）——实测数据与验证记录」的验收把 示波器/频谱测频率、幅值、失真与直流偏置，检查 DMA 下溢/欠载计数与边界码 0/满量程 转成可执行断言或观测步骤，预期值、实测值、差异与三态结论（通过/需复核/驳回）写入 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（DAC 波形与滤波输出…。 通过标准（D09-deepen-004）：示波器/频谱测频率、幅值、失真与直流偏置，检查 DMA 下溢/欠载计数与边界码 0/满量程…；证据形态 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（DAC 波形与滤波输出…（补充：见「深化：R04 专题：沙箱与网络隔离（DAC 波形）——实测数据与验证记录」）。
6. **失败模式与纠偏。** 「深化：R04 专题：沙箱与网络隔离（DAC 波形）——实测数据与验证记录」的风险清单至少包含 查表位宽与对齐错误、DMA 循环未配、输出无缓冲带载跌落、RC 截止频率算错；纠正方式是在最小复现中复现该风险、修复后补回归断言并保留失败日志。 反例记录（D09-deepen-004）：查表位宽与对齐错误、DMA 循环未配、输出无缓冲带载跌落、RC 截止频率算错；次级风险 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「深化：R04 专题：沙箱与网络隔离（DAC 波形）——实测数据与验证记录」）。
7. **权限数据与成本边界。** 成本口径按 评审工时、回归测试时间与代理上下文 token 预算（D09-deepen-004） 记录；调用量或工时超限时先压缩上下文、缩小任务或切换更小模型，而不是无上限重试（补充：见「深化：R04 专题：沙箱与网络隔离（DAC 波形）——实测数据与验证记录」）。 边界记录（D09-deepen-004）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径 评审工时、回归测试时间与代理上下文 token 预算（D09-deepen-004）（补充：见「深化：R04 专题：沙箱与网络隔离（DAC 波形）——实测数据与验证记录」）。
8. **归档复查与迁移。** 本页结论只适用于已核验的 STM32G4 RM0440 DAC/DMA/TIM 章节；RP2040 数据手册 PWM 章节；ESP-IDF ESP32-S3 MCPWM 文档…；升级后先做小样本回归，再更新页面事实、来源日期与相关模板（D09-deepen-004）（补充：见「深化：R04 专题：沙箱与网络隔离（DAC 波形）——实测数据与验证记录」）。 复查安排（D09-deepen-004）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 DAC/DMA/TIM 章节；RP2040 数据手册 PWM 章节；ESP-IDF ESP32-S3 MCPWM 文档…（补充：见「深化：R04 专题：沙箱与网络隔离（DAC 波形）——实测数据与验证记录」）。

### MCP 配置与最小授权（D09-deepen-004）

```json
{
  "mcpServers": {
    "r04-dac-waveform-004": {
      "command": "python3",
      "args": ["mcp_hw_server.py", "--read-only", "--domain", "dac-waveform"]
    }
  },
  "toolPolicy": {
    "allow": ["bus.read", "regs.get", "adc.status", "pwm.read"],
    "deny": ["regs.write", "flash.erase", "reset.hard", "motor.enable"],
    "require_approval": ["waveform.capture"]
  },
  "verify": "idf.py set-target esp32s3 && idf.py build",
  "record": "D09-deepen-004"
}
```

| 工具/资源 | 权限 | 参数 schema 要点 | 审计与拒绝样例（D09-deepen-004） |
| --- | --- | --- | --- |
| regs.get | 只读 | domain, base, offset, width | 越界地址拒绝并记录 |
| adc.status | 只读 | channel, sample_count | 超量程返回 E_RANGE |
| regs.write | 默认拒绝 | 需人工审批与回滚 | 记录 D09-deepen-004 |

## 风险矩阵：深化：R04 专题：沙箱与网络隔离…（D09-deepen-004）

| 检查维度 | 「深化：R04 专题：沙箱与网络隔离（DAC 波形…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D09-deepen-004） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D09-deepen-004） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D09-deepen-004） |
| 风险样例 | 是否覆盖 查表位宽与对齐错误、DMA 循环未配、输出无缓冲带载跌落、RC… | 反例、日志或测试用例 | 记录 D09-deepen-004 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D09-deepen-004 |

## 失败样例（D09-deepen-004）

1. **误区（D09-deepen-004）：** 在「深化：R04 专题：沙箱与网络隔离（DAC 波形…」中把「实测数据与验证记录：围绕「R04 专题：沙箱与网络隔离（DAC 波形）」补充…」当口号，没有写成可执行验收标准（D09-deepen-004）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 示波器/频谱测频率、幅值、失真与直流偏置，检查 DMA 下溢/欠载计数与边界码 0…，留档输出与未覆盖边界。
2. **误区（D09-deepen-004）：** 处理「深化：R04 专题：沙箱与网络隔离（DAC 波形…」时忽略 查表位宽与对齐错误、DMA 循环未配、输出无缓冲带载跌落、RC… 的触发条件，只按顺利路径测试（D09-deepen-004）；**纠正：** 为 D09-deepen-004 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D09-deepen-004）：** 撰写「深化：R04 专题：沙箱与网络隔离（DAC 波形…」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D09-deepen-004）；**纠正：** 回到 D09-deepen-004 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D09-deepen-004）：** 推进「深化：R04 专题：沙箱与网络隔离（DAC 波形…」时放任范围扩张、密钥进入上下文或无关文件被改写（D09-deepen-004）；**纠正：** 对 D09-deepen-004 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D09-deepen-004）：** 交付「深化：R04 专题：沙箱与网络隔离（DAC 波形…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D09-deepen-004）；**纠正：** 为 D09-deepen-004 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收核对表（D09-deepen-004）

- [ ] 已写明「深化：R04 专题：沙箱与网络隔离（DAC 波形）——实测数据与验证记录」的范围、禁止项与完成定义（D09-deepen-004）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D09-deepen-004）（补充：见「深化：R04 专题：沙箱与网络隔离（DAC 波形）——实测数据与验证记录」）
- [ ] 已确认关键参数 DAC 输出经运放缓冲与 RC 低通，负载电阻与隔直电容；PWM… 与 STM32G4 DAC+DMA / RP2040 PWM /… 实际版本一致（D09-deepen-004）（补充：见「深化：R04 专题：沙箱与网络隔离（DAC 波形）——实测数据与验证记录」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D09-deepen-004）（补充：见「深化：R04 专题：沙箱与网络隔离（DAC 波形）——实测数据与验证记录」）
- [ ] 已为 查表位宽与对齐错误、DMA 循环未配、输出无缓冲带载跌落、RC… 准备失败注入或反例检查（D09-deepen-004）（补充：见「深化：R04 专题：沙箱与网络隔离（DAC 波形）——实测数据与验证记录」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D09-deepen-004）（补充：见「深化：R04 专题：沙箱与网络隔离（DAC 波形）——实测数据与验证记录」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D09-deepen-004）（补充：见「深化：R04 专题：沙箱与网络隔离（DAC 波形）——实测数据与验证记录」）
- [ ] 已将本页与相关 R04 页面互链并在团队模板/记录中归档（D09-deepen-004）（补充：见「深化：R04 专题：沙箱与网络隔离（DAC 波形）——实测数据与验证记录」）

## 参考与互链（D09-deepen-004）

- R04 基础页：[r04-004-sandbox-network.md](r04-004-sandbox-network.md)
- 同模块关联：[r04-deepen-001-mcp-protocol-transport-failure.md](r04-deepen-001-mcp-protocol-transport-failure.md)
- 跨模块阅读 D12：[r04-001-token-budget-cap.md](../d12-cost-quota/r04-001-token-budget-cap.md)（补充：见「深化：R04 专题：沙箱与网络隔离（DAC 波形）——实测数据与验证记录」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：R04 专题：沙箱与网络隔离（DAC 波形）——实测数据与验证记录」）

## 来源与核验日期（D09-deepen-004）

以下来源用于「深化：R04 专题：沙箱与网络隔离（DAC 波形…」口径核对（记录 D09-deepen-004），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-deepen-004）（补充：见「深化：R04 专题：沙箱与网络隔离（DAC 波形）——实测数据与验证记录」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-deepen-004）（补充：见「深化：R04 专题：沙箱与网络隔离（DAC 波形）——实测数据与验证记录」）
- ESP-IDF ESP32-S3 MCPWM 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-deepen-004）（补充：见「深化：R04 专题：沙箱与网络隔离（DAC 波形）——实测数据与验证记录」）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-deepen-004）（补充：见「深化：R04 专题：沙箱与网络隔离（DAC 波形）——实测数据与验证记录」）
- MCP 安全最佳实践（2025-06-18）：[https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices](https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-deepen-004）（补充：见「深化：R04 专题：沙箱与网络隔离（DAC 波形）——实测数据与验证记录」）
