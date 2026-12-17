---
title: "R04 专题：沙箱与网络隔离（DAC 波形）"
description: "限制文件、网络与子进程权限并记录审计日志；结合 DAC 波形与滤波输出（STM32G4 DAC+DMA / RP2040 PWM / ESP32-S3 MCPWM/I2S）给出可执行步骤、模板、反例与验收证据（第2层 R04，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d09", "round/r04", "MCP/工具调用/Agent/Skills", "新写", "dac-waveform"]
category: AI 辅助开发
round: R04
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 MCPWM 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Model Context Protocol 规范 · https://modelcontextprotocol.io/specification · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "MCP 安全最佳实践（2025-06-18） · https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# R04 专题：沙箱与网络隔离（DAC 波形）

「R04 专题：沙箱与网络隔离（DAC 波形）」不假设读者已记住手册细节，因此把对象 STM32G4 DAC+DMA / RP2040 PWM / ESP32-S3… 的关键寄存器/命令、来源版本与失败样例都写在本页。 本页记录 D09-new-004：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「示波器/频谱测频率、幅值、失真与直流偏置，检查 DMA 下溢/欠载计数与边界码 0/满量程…」，核验日期 2026-12-16。

## 工程锚点表：R04 专题：沙箱与网络隔离（DAC…（D09-new-004）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 DAC+DMA / RP2040 PWM / ESP32-S3 MCPWM/I2S（DAC 波形与滤波输出） · 记录 D09-new-004 |
| 主题焦点 | 限制文件、网络与子进程权限并记录审计日志；结合 DAC 波形与滤波输出（STM32G4 DAC+DMA / RP2040 PWM / ESP32-S3 MCPWM/I2S）给出可执行步骤、模板、反例与验收证据 · 记录 D09-new-004 |
| 关键参数/锚点 | DAC 输出经运放缓冲与 RC 低通，负载电阻与隔直电容；PWM 模拟输出需更高阶滤波；查表 64 点正弦，采样率 10 kHz 输出 1 kHz，建立时间与负载满足缓冲器规格…；记录 D09-new-004 · 记录 D09-new-004 |
| 寄存器/事实/环境 | STM32G4 DAC_CR/DHR12R1 与 TIM6 触发、DMA 循环模式；RP2040 PWM 占空比与 PWM_CSR；手册依据：STM32G4 RM0440 DAC/DMA/TIM 章节；RP2040 数据手册 PWM 章节；ESP-IDF ESP32-S3 MCPWM 文档 · 记录 D09-new-004 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D09-new-004 |
| 验收指标 | 示波器/频谱测频率、幅值、失真与直流偏置，检查 DMA 下溢/欠载计数与边界码 0/满量程；证据可追溯到需求编号与官方手册章节（D09-new-004） · 记录 D09-new-004 |
| 适用版本/核验日期 | STM32G4 RM0440 DAC/DMA/TIM 章节；RP2040 数据手册 PWM 章节；ESP-IDF ESP32-S3 MCPWM 文档；核验日期 2026-12-16（D09-new-004）；核验日期：2026-12-16 · 记录 D09-new-004 |

## 核验事实列表（D09-new-004）

- **事实 1：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、RP2040 数据手册与 ESP-IDF v5.x（D09-new-004）（补充：见「R04 专题：沙箱与网络隔离（DAC 波形）」）
- **事实 2：** STM32G4 DAC 支持 12 位右对齐/左对齐数据，DHR12R1 写入后由触发更新输出（D09-new-004）（补充：见「R04 专题：沙箱与网络隔离（DAC 波形）」）
- **事实 3：** STM32G4 DAC 可由定时器 TRGO 触发并由 DMA 循环搬运波形表，降低 CPU 抖动（D09-new-004）（补充：见「R04 专题：沙箱与网络隔离（DAC 波形）」）
- **事实 4：** RP2040 无内置 DAC，可用 PWM+RC 低通或外部 DAC 实现模拟输出，需核算滤波阶数（D09-new-004）（补充：见「R04 专题：沙箱与网络隔离（DAC 波形）」）
- **事实 5：** ESP32-S3 无内置 DAC，可借助 MCPWM/PWM 或 I2S+外部器件实现波形输出（以官方文档为准）（D09-new-004）（补充：见「R04 专题：沙箱与网络隔离（DAC 波形）」）
- **事实 6：** 64 点正弦表在 10 kHz 采样率下输出基波 10000/64=156.25 Hz，若需 1 kHz 需每周期 10 点或 640 点表（D09-new-004）（补充：见「R04 专题：沙箱与网络隔离（DAC 波形）」）
- **事实 7：** DMA 循环模式传输半传输/传输完成中断计数用于监控欠载与断流（D09-new-004）（补充：见「R04 专题：沙箱与网络隔离（DAC 波形）」）
- **事实 8：** 输出缓冲运放需按负载电阻与建立时间选型，避免直接带载造成幅值跌落（D09-new-004）（补充：见「R04 专题：沙箱与网络隔离（DAC 波形）」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 1277/4095、Vref 3300 mV 换算约 1029 mV；PWM 周期 2469 tick、占空比 758‰ 对应比较值 1872（D09-new-004）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D09-new-004）（补充：见「R04 专题：沙箱与网络隔离（DAC 波形）」）

## 场景拆解与适用边界：R04 专题：沙箱与网络隔离（DAC…（D09-new-004）

「R04 专题：沙箱与网络隔离（DAC 波形）」的讨论对象是 STM32G4 DAC+DMA / RP2040 PWM / ESP32-S3…，验收锚点为 `idf.py set-target esp32s3 && idf.py build`；本文把操作顺序、事实来源与反例放在同一页便于复核。

从风险控制看，查表位宽与对齐错误、DMA 循环未配、输出无缓冲带载跌落、RC 截止频率算错 必须前置检查；同时要防止 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「R04 专题：沙箱与网络隔离（DAC 波形）」）。建议把两项写成失败注入或反例，并在 idf.py set-target esp32s3 && idf.py build 的复验记录中附上原始输出与结论（D09-new-004）（补充：见「R04 专题：沙箱与网络隔离（DAC 波形）」）。

页面 D09-new-004 的算例只用于说明口径：本页算例（示例条件，非实测）：12 位原始码 1277/4095、Vref 3300 mV → 1029 mV；周期 2469 tick、占空比 758‰ → 比较值 1872；4869 mA 经 29 mΩ 检流 → 1412 mV；输入 2569 token、输出 669 token 按 0.30/1.20 美元每百万 token 估算 $0.001574。；涉及硬件实测值时需补充仪器型号、量程、环境与原始波形，不得把示例计算冒充台架实测（补充：见「R04 专题：沙箱与网络隔离（DAC 波形）」）。

## 交付要点（8 条）（D09-new-004）

1. **范围与完成定义。** 在「R04 专题：沙箱与网络隔离（DAC 波形）」开始前固定范围：对象是 STM32G4 DAC+DMA / RP2040 PWM / ESP32-S3…，验收以「示波器/频谱测频率、幅值、失真与直流偏置，检查 DMA 下溢/欠载计数与边界码 0/满量程…」为唯一完成定义，超出部分记录到后续清单。 记录 D09-new-004 的对象为 STM32G4 DAC+DMA / RP2040 PWM / ESP32-S3…，范围为 DAC 波形与滤波输出 的规格、实现、测试与验收证据（D09-new-004）。
2. **输入证据与上下文。** 上下文从 STM32G4 参考手册 RM0440 和当前工作区状态构建：先贴版本输出与文件清单，再按需引用与 限制文件、网络与子进程权限并记录审计日志；结合 DAC 波形与滤波输出（STM32G4… 直接相关的行号窗口。 本页输入标识 sandbox-network，来源锚点 STM32G4 参考手册 RM0440，禁止噪声 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 核对参数时同时记录数值、单位与测试条件：DAC 输出经运放缓冲与 RC 低通，负载电阻与隔直电容；PWM 模拟输出需更高阶滤波；查表 64 点正弦，采样率 10…；寄存器/配置项按 STM32G4 DAC_CR/DHR12R1 与 TIM6 触发、DMA 循环模式；RP2040 PWM 占空比与 PWM_CSR；手册依据：STM32G4… 逐位确认复位值、只读属性与写 1 清除语义（补充：见「R04 专题：沙箱与网络隔离（DAC 波形）」）。 核验口径 D09-new-004：参数 DAC 输出经运放缓冲与 RC 低通，负载电阻与隔直电容；PWM 模拟输出需更高阶滤波；查表 64 点正弦，采样率 10…；手册依据 STM32G4 RM0440 DAC/DMA/TIM 章节；RP2040 数据手册 PWM 章节；ESP-IDF ESP32-S3 MCPWM 文档…。
4. **执行步骤与复现。** 用 `git diff --stat && git diff --check && idf.py…` 确认起始状态后，仅修改允许目录内文件；每次修改立即运行 `idf.py set-target esp32s3 && idf.py build` 并记录耗时与失败原因，连续两轮不收敛就回到最小复现（补充：见「R04 专题：沙箱与网络隔离（DAC 波形）」）。 步骤记录 D09-new-004：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 验收时先核对版本与基线，再复跑 `idf.py set-target esp32s3 && idf.py build`：证据需包含 验收标准逐条可执行，证据映射覆盖 100%，关键寄存器/时序按 STM32G4 DAC+DMA / RP2040 PWM /…、失败日志原文与结论；无法自动验证的部分写明人工步骤、检查人与日期（补充：见「R04 专题：沙箱与网络隔离（DAC 波形）」）。 通过标准（D09-new-004）：示波器/频谱测频率、幅值、失真与直流偏置，检查 DMA 下溢/欠载计数与边界码 0/满量程…；证据形态 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（DAC 波形与滤波输出…（补充：见「R04 专题：沙箱与网络隔离（DAC 波形）」）。
6. **失败模式与纠偏。** 最常见失误是把 查表位宽与对齐错误、DMA 循环未配、输出无缓冲带载跌落、RC 截止频率算错 当成小问题跳过，结果在 STM32G4 DAC+DMA / RP2040 PWM / ESP32-S3… 上表现为间歇性故障、重复返工或无法复现的回归；把它写成反例与失败注入（补充：见「R04 专题：沙箱与网络隔离（DAC 波形）」）。 反例记录（D09-new-004）：查表位宽与对齐错误、DMA 循环未配、输出无缓冲带载跌落、RC 截止频率算错；次级风险 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「R04 专题：沙箱与网络隔离（DAC 波形）」）。
7. **权限数据与成本边界。** 权限按最小授权处理：只开放完成「R04 专题：沙箱与网络隔离（DAC 波形）」所需的目录、工具与网络端点，写操作与命令执行保留审批，敏感路径与密钥不进入上下文。 边界记录（D09-new-004）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径 评审工时、回归测试时间与代理上下文 token 预算（D09-new-004）（补充：见「R04 专题：沙箱与网络隔离（DAC 波形）」）。
8. **归档复查与迁移。** 本页结论只适用于已核验的 STM32G4 RM0440 DAC/DMA/TIM 章节；RP2040 数据手册 PWM 章节；ESP-IDF ESP32-S3 MCPWM 文档…；升级后先做小样本回归，再更新页面事实、来源日期与相关模板（D09-new-004）（补充：见「R04 专题：沙箱与网络隔离（DAC 波形）」）。 复查安排（D09-new-004）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 DAC/DMA/TIM 章节；RP2040 数据手册 PWM 章节；ESP-IDF ESP32-S3 MCPWM 文档…（补充：见「R04 专题：沙箱与网络隔离（DAC 波形）」）。

### MCP 配置与最小授权（D09-new-004）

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
  "record": "D09-new-004"
}
```

| 工具/资源 | 权限 | 参数 schema 要点 | 审计与拒绝样例（D09-new-004） |
| --- | --- | --- | --- |
| regs.get | 只读 | domain, base, offset, width | 越界地址拒绝并记录 |
| adc.status | 只读 | channel, sample_count | 超量程返回 E_RANGE |
| regs.write | 默认拒绝 | 需人工审批与回滚 | 记录 D09-new-004 |

## 风险矩阵：R04 专题：沙箱与网络隔离（DAC…（D09-new-004）

| 检查维度 | 「R04 专题：沙箱与网络隔离（DAC 波形）」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D09-new-004） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D09-new-004） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D09-new-004） |
| 风险样例 | 是否覆盖 查表位宽与对齐错误、DMA 循环未配、输出无缓冲带载跌落、RC… | 反例、日志或测试用例 | 记录 D09-new-004 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D09-new-004 |

## 易错点对照（D09-new-004）

1. **误区（D09-new-004）：** 在「R04 专题：沙箱与网络隔离（DAC 波形）」中把「限制文件、网络与子进程权限并记录审计日志；结合 DAC 波形与滤波输出…」当口号，没有写成可执行验收标准（D09-new-004）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 示波器/频谱测频率、幅值、失真与直流偏置，检查 DMA 下溢/欠载计数与边界码 0…，留档输出与未覆盖边界。
2. **误区（D09-new-004）：** 处理「R04 专题：沙箱与网络隔离（DAC 波形）」时忽略 查表位宽与对齐错误、DMA 循环未配、输出无缓冲带载跌落、RC… 的触发条件，只按顺利路径测试（D09-new-004）；**纠正：** 为 D09-new-004 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D09-new-004）：** 撰写「R04 专题：沙箱与网络隔离（DAC 波形）」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D09-new-004）；**纠正：** 回到 D09-new-004 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D09-new-004）：** 推进「R04 专题：沙箱与网络隔离（DAC 波形）」时放任范围扩张、密钥进入上下文或无关文件被改写（D09-new-004）；**纠正：** 对 D09-new-004 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D09-new-004）：** 交付「R04 专题：沙箱与网络隔离（DAC 波形）」时只记录成功结果，不保存失败尝试、耗时与成本口径（D09-new-004）；**纠正：** 为 D09-new-004 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 放行检查（D09-new-004）

- [ ] 已写明「R04 专题：沙箱与网络隔离（DAC 波形）」的范围、禁止项与完成定义（D09-new-004）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D09-new-004）（补充：见「R04 专题：沙箱与网络隔离（DAC 波形）」）
- [ ] 已确认关键参数 DAC 输出经运放缓冲与 RC 低通，负载电阻与隔直电容；PWM… 与 STM32G4 DAC+DMA / RP2040 PWM /… 实际版本一致（D09-new-004）（补充：见「R04 专题：沙箱与网络隔离（DAC 波形）」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D09-new-004）（补充：见「R04 专题：沙箱与网络隔离（DAC 波形）」）
- [ ] 已为 查表位宽与对齐错误、DMA 循环未配、输出无缓冲带载跌落、RC… 准备失败注入或反例检查（D09-new-004）（补充：见「R04 专题：沙箱与网络隔离（DAC 波形）」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D09-new-004）（补充：见「R04 专题：沙箱与网络隔离（DAC 波形）」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D09-new-004）（补充：见「R04 专题：沙箱与网络隔离（DAC 波形）」）
- [ ] 已将本页与相关 R04 页面互链并在团队模板/记录中归档（D09-new-004）（补充：见「R04 专题：沙箱与网络隔离（DAC 波形）」）

## 参考与互链（D09-new-004）

- R04 配套深化页：[r04-deepen-004-sandbox-network-measured-note.md](r04-deepen-004-sandbox-network-measured-note.md)
- 同模块关联：[r04-002-tool-schema-design.md](r04-002-tool-schema-design.md)（补充：见「R04 专题：沙箱与网络隔离（DAC 波形）」）
- 跨模块阅读 D12：[r04-001-token-budget-cap.md](../d12-cost-quota/r04-001-token-budget-cap.md)（补充：见「R04 专题：沙箱与网络隔离（DAC 波形）」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「R04 专题：沙箱与网络隔离（DAC 波形）」）

## 来源与核验日期（D09-new-004）

以下来源用于「R04 专题：沙箱与网络隔离（DAC 波形）」口径核对（记录 D09-new-004），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-new-004）（补充：见「R04 专题：沙箱与网络隔离（DAC 波形）」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-new-004）（补充：见「R04 专题：沙箱与网络隔离（DAC 波形）」）
- ESP-IDF ESP32-S3 MCPWM 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-new-004）（补充：见「R04 专题：沙箱与网络隔离（DAC 波形）」）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-new-004）（补充：见「R04 专题：沙箱与网络隔离（DAC 波形）」）
- MCP 安全最佳实践（2025-06-18）：[https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices](https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-new-004）（补充：见「R04 专题：沙箱与网络隔离（DAC 波形）」）
