---
title: "Skills 与规则文件组织：电量计均衡 R04 实战"
description: "把可复用流程沉淀为技能说明并按需加载；结合 电量计与电池均衡（nRF52840 SAADC / STM32G4 ADC+OPAMP / ESP32-S3 ADC）给出可执行步骤、模板、反例与验收证据（第2层 R04，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d09", "round/r04", "MCP/工具调用/Agent/Skills", "新写", "bms-gauge"]
category: AI 辅助开发
round: R04
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 ADC oneshot 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux Kernel hwmon 子系统文档 · https://docs.kernel.org/hwmon/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Model Context Protocol 规范 · https://modelcontextprotocol.io/specification · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "MCP 安全最佳实践（2025-06-18） · https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Skills 与规则文件组织：电量计均衡 R04 实战

这是一页可以照着执行的「Skills 与规则文件组织：电量计均衡 R04 实战」记录：先看事实锚点与边界，再运行示例，最后用检查清单逐项签字。 本页记录 D09-new-006：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「对比 OCV 查表与库仑积分 SOC 误差，注入单体压差/温度变化，验证均衡开关迟滞与最大同时均衡路数…」，核验日期 2026-12-16。

## 场景锚点与输入事实：Skills 与规则文件组织…（D09-new-006）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | nRF52840 SAADC / STM32G4 ADC+OPAMP / ESP32-S3 ADC（电量计与电池均衡） · 记录 D09-new-006 |
| 主题焦点 | 把可复用流程沉淀为技能说明并按需加载；结合 电量计与电池均衡（nRF52840 SAADC / STM32G4 ADC+OPAMP / ESP32-S3 ADC）给出可执行步骤、模板、反例与验收证据 · 记录 D09-new-006 |
| 关键参数/锚点 | 10 mΩ 检流电阻差分采样、各串电芯采样点、均衡 MOSFET 与限流电阻、NTC 与…；OCV 静置 30 min 后查表，库仑积分周期 1 s，均衡阈值 50 mV、迟滞 20…；记录 D09-new-006 · 记录 D09-new-006 |
| 寄存器/事实/环境 | SAADC 通道与增益配置、ADC 序列、库仑计中断/计数、均衡 GPIO 掩码与温度采样通道；手册依据：nRF52840 产品规格书 SAADC 章节；STM32G4 RM0440 ADC/OPAMP 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；Linux hwmon 文档 · 记录 D09-new-006 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D09-new-006 |
| 验收指标 | 对比 OCV 查表与库仑积分 SOC 误差，注入单体压差/温度变化，验证均衡开关迟滞与最大同时均衡路数；证据可追溯到需求编号与官方手册章节（D09-new-006） · 记录 D09-new-006 |
| 适用版本/核验日期 | nRF52840 产品规格书 SAADC 章节；STM32G4 RM0440 ADC/OPAMP 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；Linux…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D09-new-006 |

## 具体事实（10 项）（D09-new-006）

- **事实 1：** Linux hwmon 子系统可暴露电流、电压、功率与温度传感器节点供监控（D09-new-006）（补充：见「Skills 与规则文件组织：电量计均衡 R04 实战」）
- **事实 2：** 库仑计数以积分电流×时间得到 mAh，再除以标称容量得到 SOC 百分比（D09-new-006）（补充：见「Skills 与规则文件组织：电量计均衡 R04 实战」）
- **事实 3：** OCV 查表建议静置 30 min 以上以减小极化电压影响，并按温度修正（D09-new-006）（补充：见「Skills 与规则文件组织：电量计均衡 R04 实战」）
- **事实 4：** 均衡开启阈值示例 50 mV、迟滞 20 mV，避免临界点反复开关（D09-new-006）（补充：见「Skills 与规则文件组织：电量计均衡 R04 实战」）
- **事实 5：** 单路均衡电流控制在 100 mA 以内并核算 MOSFET/电阻温升（D09-new-006）（补充：见「Skills 与规则文件组织：电量计均衡 R04 实战」）
- **事实 6：** 多串电芯电压范围示例 2.0–4.5 V，超出范围应报错而不是静默截断（D09-new-006）（补充：见「Skills 与规则文件组织：电量计均衡 R04 实战」）
- **事实 7：** 文档核验日期 2026-12-16，适用 nRF52840 PS、STM32G4 RM0440、ESP-IDF v5.x 与 Linux 6.x hwmon 文档（D09-new-006）（补充：见「Skills 与规则文件组织：电量计均衡 R04 实战」）
- **事实 8：** nRF52840 SAADC 支持差分输入，适合跨接在检流电阻两端测充放电电流（D09-new-006）（补充：见「Skills 与规则文件组织：电量计均衡 R04 实战」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 1471/4095、Vref 3300 mV 换算约 1185 mV；PWM 周期 2663 tick、占空比 151‰ 对应比较值 402（D09-new-006）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 nRF52840 产品规格书（https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html），核验日期 2026-12-16（D09-new-006）（补充：见「Skills 与规则文件组织：电量计均衡 R04 实战」）

## 场景拆解与适用边界：Skills 与规则文件组织…（D09-new-006）

本页从工程落地角度拆解「Skills 与规则文件组织：电量计均衡 R04 实战」，把「把可复用流程沉淀为技能说明并按需加载；结合 电量计与电池均衡（nRF52840 SAADC…」转成可执行的输入、动作、产物与证据，覆盖 nRF52840 SAADC / STM32G4 ADC+OPAMP /…。

交付证据应包括命令、版本、diff、失败日志与复核日期（补充：见「Skills 与规则文件组织：电量计均衡 R04 实战」）。对 nRF52840 SAADC / STM32G4 ADC+OPAMP /… 而言，特别要检查 检流电阻误差与温漂、OCV 表未做温度修正、均衡电流过大发热、单节过放 与 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件 是否已有对应检查项；无法自动验证的部分写明人工步骤与责任人（D09-new-006）（补充：见「Skills 与规则文件组织：电量计均衡 R04 实战」）。

若本页 skills-rules-org 的检查结果与预期不一致，按三步处理：保存失败现场 → 对照 nRF52840 产品规格书 核对版本/章节 → 用 idf.py set-target esp32s3 && idf.py build 构造最小回归断言。修复后在记录 D09-new-006 中写明旧结论、新结论与复查日期。

## 关键要点（8 条）（D09-new-006）

1. **范围与完成定义。** 处理「Skills 与规则文件组织：电量计均衡 R04 实战」时先把完成定义落成可执行条件：对比 OCV 查表与库仑积分 SOC 误差，注入单体压差/温度变化，验证均衡开关迟滞与最大同时均衡路数…；改动范围限定在 电量计与电池均衡 的规格、实现、测试与验收证据（D09-new-006），不顺手重构无关模块。 记录 D09-new-006 的对象为 nRF52840 SAADC / STM32G4 ADC+OPAMP /…，范围为 电量计与电池均衡 的规格、实现、测试与验收证据（D09-new-006）。
2. **输入证据与上下文。** 整理「Skills 与规则文件组织：电量计均衡 R04 实战」输入时区分常驻规则、任务输入与按需证据三层：常驻层放 SAADC 通道与增益配置、ADC 序列、库仑计中断/计数、均衡 GPIO 掩码与温度采样通道；手册依据：nRF52840 产品规格书 SAADC 章节…，按需层只给与 10 mΩ 检流电阻差分采样、各串电芯采样点、均衡 MOSFET 与限流电阻、NTC 与…；OCV 静置 30 min… 相关的片段，未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据 全部排除。 本页输入标识 skills-rules-org，来源锚点 nRF52840 产品规格书，禁止噪声 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 核对参数时同时记录数值、单位与测试条件：10 mΩ 检流电阻差分采样、各串电芯采样点、均衡 MOSFET 与限流电阻、NTC 与…；OCV 静置 30 min…；寄存器/配置项按 SAADC 通道与增益配置、ADC 序列、库仑计中断/计数、均衡 GPIO 掩码与温度采样通道；手册依据：nRF52840 产品规格书 SAADC 章节… 逐位确认复位值、只读属性与写 1 清除语义（补充：见「Skills 与规则文件组织：电量计均衡 R04 实战」）。 核验口径 D09-new-006：参数 10 mΩ 检流电阻差分采样、各串电芯采样点、均衡 MOSFET 与限流电阻、NTC 与…；OCV 静置 30 min…；手册依据 nRF52840 产品规格书 SAADC 章节；STM32G4 RM0440 ADC/OPAMP 章节；ESP-IDF ESP32-S3 ADC…。
4. **执行步骤与复现。** 用 `git diff --stat && git diff --check && idf.py…` 确认起始状态后，仅修改允许目录内文件；每次修改立即运行 `idf.py set-target esp32s3 && idf.py build` 并记录耗时与失败原因，连续两轮不收敛就回到最小复现（补充：见「Skills 与规则文件组织：电量计均衡 R04 实战」）。 步骤记录 D09-new-006：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 「Skills 与规则文件组织：电量计均衡 R04 实战」的通过标准不是“能跑”，而是 对比 OCV 查表与库仑积分 SOC 误差，注入单体压差/温度变化，验证均衡开关迟滞与最大同时均衡路数… 可重复复现；涉及硬件时明确区分主机模型验证与上板验证，不得混写。 通过标准（D09-new-006）：对比 OCV 查表与库仑积分 SOC 误差，注入单体压差/温度变化，验证均衡开关迟滞与最大同时均衡路数…；证据形态 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（电量计与电池均衡）（补充：见「Skills 与规则文件组织：电量计均衡 R04 实战」）。
6. **失败模式与纠偏。** 「Skills 与规则文件组织：电量计均衡 R04 实战」的风险清单至少包含 检流电阻误差与温漂、OCV 表未做温度修正、均衡电流过大发热、单节过放；纠正方式是在最小复现中复现该风险、修复后补回归断言并保留失败日志。 反例记录（D09-new-006）：检流电阻误差与温漂、OCV 表未做温度修正、均衡电流过大发热、单节过放；次级风险 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「Skills 与规则文件组织：电量计均衡 R04 实战」）。
7. **权限数据与成本边界。** 成本口径按 评审工时、回归测试时间与代理上下文 token 预算（D09-new-006） 记录；调用量或工时超限时先压缩上下文、缩小任务或切换更小模型，而不是无上限重试（补充：见「Skills 与规则文件组织：电量计均衡 R04 实战」）。 边界记录（D09-new-006）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径 评审工时、回归测试时间与代理上下文 token 预算（D09-new-006）（补充：见「Skills 与规则文件组织：电量计均衡 R04 实战」）。
8. **归档复查与迁移。** 本页结论只适用于已核验的 nRF52840 产品规格书 SAADC 章节；STM32G4 RM0440 ADC/OPAMP 章节；ESP-IDF ESP32-S3 ADC…；升级后先做小样本回归，再更新页面事实、来源日期与相关模板（D09-new-006）（补充：见「Skills 与规则文件组织：电量计均衡 R04 实战」）。 复查安排（D09-new-006）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 nRF52840 产品规格书 SAADC 章节；STM32G4 RM0440 ADC/OPAMP 章节；ESP-IDF ESP32-S3 ADC…（补充：见「Skills 与规则文件组织：电量计均衡 R04 实战」）。

### MCP 配置与最小授权（D09-new-006）

```json
{
  "mcpServers": {
    "r04-bms-gauge-006": {
      "command": "python3",
      "args": ["mcp_hw_server.py", "--read-only", "--domain", "bms-gauge"]
    }
  },
  "toolPolicy": {
    "allow": ["bus.read", "regs.get", "adc.status", "pwm.read"],
    "deny": ["regs.write", "flash.erase", "reset.hard", "motor.enable"],
    "require_approval": ["waveform.capture"]
  },
  "verify": "idf.py set-target esp32s3 && idf.py build",
  "record": "D09-new-006"
}
```

| 工具/资源 | 权限 | 参数 schema 要点 | 审计与拒绝样例（D09-new-006） |
| --- | --- | --- | --- |
| regs.get | 只读 | domain, base, offset, width | 越界地址拒绝并记录 |
| adc.status | 只读 | channel, sample_count | 超量程返回 E_RANGE |
| regs.write | 默认拒绝 | 需人工审批与回滚 | 记录 D09-new-006 |

## 核对矩阵：Skills 与规则文件组织…（D09-new-006）

| 检查维度 | 「Skills 与规则文件组织：电量计均衡 R04 实战」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D09-new-006） |
| 事实来源 | 是否标注 nRF52840 产品规格书 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D09-new-006） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D09-new-006） |
| 风险样例 | 是否覆盖 检流电阻误差与温漂、OCV 表未做温度修正、均衡电流过大发热… | 反例、日志或测试用例 | 记录 D09-new-006 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D09-new-006 |

## 误区与纠正（D09-new-006）

1. **误区（D09-new-006）：** 在「Skills 与规则文件组织：电量计均衡 R04 实战」中把「把可复用流程沉淀为技能说明并按需加载；结合 电量计与电池均衡…」当口号，没有写成可执行验收标准（D09-new-006）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 对比 OCV 查表与库仑积分 SOC 误差，注入单体压差/温度变化…，留档输出与未覆盖边界。
2. **误区（D09-new-006）：** 处理「Skills 与规则文件组织：电量计均衡 R04 实战」时忽略 检流电阻误差与温漂、OCV 表未做温度修正、均衡电流过大发热… 的触发条件，只按顺利路径测试（D09-new-006）；**纠正：** 为 D09-new-006 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D09-new-006）：** 撰写「Skills 与规则文件组织：电量计均衡 R04 实战」时引用未标版本的二手资料或模型自造参数，替代 nRF52840 产品规格书（D09-new-006）；**纠正：** 回到 D09-new-006 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D09-new-006）：** 推进「Skills 与规则文件组织：电量计均衡 R04 实战」时放任范围扩张、密钥进入上下文或无关文件被改写（D09-new-006）；**纠正：** 对 D09-new-006 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D09-new-006）：** 交付「Skills 与规则文件组织：电量计均衡 R04 实战」时只记录成功结果，不保存失败尝试、耗时与成本口径（D09-new-006）；**纠正：** 为 D09-new-006 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收检查清单（D09-new-006）

- [ ] 已写明「Skills 与规则文件组织：电量计均衡 R04 实战」的范围、禁止项与完成定义（D09-new-006）
- [ ] 已核对 nRF52840 产品规格书 的版本/章节并记录核验日期 2026-12-16（D09-new-006）（补充：见「Skills 与规则文件组织：电量计均衡 R04 实战」）
- [ ] 已确认关键参数 10 mΩ 检流电阻差分采样、各串电芯采样点、均衡 MOSFET 与限流电阻、NTC… 与 nRF52840 SAADC / STM32G4… 实际版本一致（D09-new-006）（补充：见「Skills 与规则文件组织：电量计均衡 R04 实战」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D09-new-006）（补充：见「Skills 与规则文件组织：电量计均衡 R04 实战」）
- [ ] 已为 检流电阻误差与温漂、OCV 表未做温度修正、均衡电流过大发热… 准备失败注入或反例检查（D09-new-006）（补充：见「Skills 与规则文件组织：电量计均衡 R04 实战」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D09-new-006）（补充：见「Skills 与规则文件组织：电量计均衡 R04 实战」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D09-new-006）（补充：见「Skills 与规则文件组织：电量计均衡 R04 实战」）
- [ ] 已将本页与相关 R04 页面互链并在团队模板/记录中归档（D09-new-006）（补充：见「Skills 与规则文件组织：电量计均衡 R04 实战」）

## 延伸阅读（D09-new-006）

- R04 配套深化页：[r04-deepen-006-skills-rules-org-checklist.md](r04-deepen-006-skills-rules-org-checklist.md)
- 同模块关联：[r04-009-jsonrpc-errors.md](r04-009-jsonrpc-errors.md)（补充：见「Skills 与规则文件组织：电量计均衡 R04 实战」）
- 跨模块阅读 D12：[r04-001-token-budget-cap.md](../d12-cost-quota/r04-001-token-budget-cap.md)（补充：见「Skills 与规则文件组织：电量计均衡 R04 实战」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「Skills 与规则文件组织：电量计均衡 R04 实战」）

## 来源与核验日期（D09-new-006）

以下来源用于「Skills 与规则文件组织：电量计均衡 R04 实战」口径核对（记录 D09-new-006），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-new-006）（补充：见「Skills 与规则文件组织：电量计均衡 R04 实战」）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-new-006）（补充：见「Skills 与规则文件组织：电量计均衡 R04 实战」）
- ESP-IDF ESP32-S3 ADC oneshot 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-new-006）（补充：见「Skills 与规则文件组织：电量计均衡 R04 实战」）
- Linux Kernel hwmon 子系统文档：[https://docs.kernel.org/hwmon/index.html](https://docs.kernel.org/hwmon/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-new-006）（补充：见「Skills 与规则文件组织：电量计均衡 R04 实战」）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-new-006）（补充：见「Skills 与规则文件组织：电量计均衡 R04 实战」）
- MCP 安全最佳实践（2025-06-18）：[https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices](https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-new-006）（补充：见「Skills 与规则文件组织：电量计均衡 R04 实战」）
