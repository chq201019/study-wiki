---
title: "深化：Skills 与规则文件组织：电量计均衡 R04 实战——检查清单与验收门禁"
description: "检查清单与验收门禁：围绕「Skills 与规则文件组织：电量计均衡 R04 实战」补充 电量计与电池均衡 场景的失败证据、对比维度、团队清单与可复现记录（第2层 R04，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d09", "round/r04", "MCP/工具调用/Agent/Skills", "深化", "bms-gauge"]
category: AI 辅助开发
round: R04
updated: 2026-12-16
verified_at: 2026-12-16
deepened_in: 第2层R04
base_page: "d09-mcp-agent-skills/r04-006-skills-rules-org.md"
sources:
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 ADC oneshot 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux Kernel hwmon 子系统文档 · https://docs.kernel.org/hwmon/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Model Context Protocol 规范 · https://modelcontextprotocol.io/specification · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "MCP 安全最佳实践（2025-06-18） · https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 深化：Skills 与规则文件组织：电量计均衡 R04 实战——检查清单与验收门禁

这是一页可以照着执行的「深化：Skills 与规则文件组织：电量计均衡 R04 实战——检查清单与验收门禁」记录：先看事实锚点与边界，再运行示例，最后用检查清单逐项签字。 本页记录 D09-deepen-006：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「对比 OCV 查表与库仑积分 SOC 误差，注入单体压差/温度变化，验证均衡开关迟滞与最大同时均衡路数…」，核验日期 2026-12-16。

## 场景锚点与输入事实：深化：Skills 与规则文件组织…（D09-deepen-006）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | nRF52840 SAADC / STM32G4 ADC+OPAMP / ESP32-S3 ADC（电量计与电池均衡） · 记录 D09-deepen-006 |
| 主题焦点 | 检查清单与验收门禁：围绕「Skills 与规则文件组织：电量计均衡 R04 实战」补充 电量计与电池均衡 场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D09-deepen-006 |
| 关键参数/锚点 | 10 mΩ 检流电阻差分采样、各串电芯采样点、均衡 MOSFET 与限流电阻、NTC 与…；OCV 静置 30 min 后查表，库仑积分周期 1 s，均衡阈值 50 mV、迟滞 20…；记录 D09-deepen-006 · 记录 D09-deepen-006 |
| 寄存器/事实/环境 | SAADC 通道与增益配置、ADC 序列、库仑计中断/计数、均衡 GPIO 掩码与温度采样通道；手册依据：nRF52840 产品规格书 SAADC 章节；STM32G4 RM0440 ADC/OPAMP 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；Linux hwmon 文档 · 记录 D09-deepen-006 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D09-deepen-006 |
| 验收指标 | 对比 OCV 查表与库仑积分 SOC 误差，注入单体压差/温度变化，验证均衡开关迟滞与最大同时均衡路数；证据可追溯到需求编号与官方手册章节（D09-deepen-006） · 记录 D09-deepen-006 |
| 适用版本/核验日期 | nRF52840 产品规格书 SAADC 章节；STM32G4 RM0440 ADC/OPAMP 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；Linux…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D09-deepen-006 |

## 具体事实（10 项）（D09-deepen-006）

- **事实 1：** 均衡开启阈值示例 50 mV、迟滞 20 mV，避免临界点反复开关（D09-deepen-006）（补充：见「深化：Skills 与规则文件组织：电量计均衡 R04 实战——检查清单与验收门禁」）
- **事实 2：** 单路均衡电流控制在 100 mA 以内并核算 MOSFET/电阻温升（D09-deepen-006）（补充：见「深化：Skills 与规则文件组织：电量计均衡 R04 实战——检查清单与验收门禁」）
- **事实 3：** 多串电芯电压范围示例 2.0–4.5 V，超出范围应报错而不是静默截断（D09-deepen-006）（补充：见「深化：Skills 与规则文件组织：电量计均衡 R04 实战——检查清单与验收门禁」）
- **事实 4：** 文档核验日期 2026-12-16，适用 nRF52840 PS、STM32G4 RM0440、ESP-IDF v5.x 与 Linux 6.x hwmon 文档（D09-deepen-006）（补充：见「深化：Skills 与规则文件组织：电量计均衡 R04 实战——检查清单与验收门禁」）
- **事实 5：** nRF52840 SAADC 支持差分输入，适合跨接在检流电阻两端测充放电电流（D09-deepen-006）（补充：见「深化：Skills 与规则文件组织：电量计均衡 R04 实战——检查清单与验收门禁」）
- **事实 6：** STM32G4 OPAMP 可组成差分/跟随放大，ADC 负责采集检流与电芯分压（D09-deepen-006）（补充：见「深化：Skills 与规则文件组织：电量计均衡 R04 实战——检查清单与验收门禁」）
- **事实 7：** ESP32-S3 ADC1 可周期采样电芯分压与 NTC 电压，需注意输入衰减与校准（D09-deepen-006）（补充：见「深化：Skills 与规则文件组织：电量计均衡 R04 实战——检查清单与验收门禁」）
- **事实 8：** Linux hwmon 子系统可暴露电流、电压、功率与温度传感器节点供监控（D09-deepen-006）（补充：见「深化：Skills 与规则文件组织：电量计均衡 R04 实战——检查清单与验收门禁」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 1484/4095、Vref 3300 mV 换算约 1195 mV；PWM 周期 2676 tick、占空比 164‰ 对应比较值 439（D09-deepen-006）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 nRF52840 产品规格书（https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html），核验日期 2026-12-16（D09-deepen-006）（补充：见「深化：Skills 与规则文件组织：电量计均衡 R04 实战——检查清单与验收门禁」）

## 场景拆解与适用边界：深化：Skills 与规则文件组织…（D09-deepen-006）

「深化：Skills 与规则文件组织：电量计均衡 R04 实战——检查清单与验收门禁」面向需要交付结果的读者：读完应能说清对象 nRF52840 SAADC / STM32G4 ADC+OPAMP /…、关键参数 10 mΩ 检流电阻差分采样、各串电芯采样点、均衡 MOSFET 与限流电阻、NTC 与…；OCV 静置 30 min… 与如何证明结果正确。

实施时先记录基线：运行 idf.py set-target esp32s3 && idf.py build 保存退出码、输出摘要与时间；再按单变量原则处理 检查清单与验收门禁：围绕「Skills 与规则文件组织：电量计均衡 R04 实战」补充…。若出现 检流电阻误差与温漂、OCV 表未做温度修正、均衡电流过大发热、单节过放，停止叠加补丁，回到最小复现并对照官方来源修正（skills-rules-org-checklist）。

对 skills-rules-org-checklist 的后续维护：关注 nRF52840 产品规格书 的版本更新与条款变化，定期检查 检流电阻误差与温漂、OCV 表未做温度修正、均衡电流过大发热、单节过放 相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步模板（D09-deepen-006）。

## 关键要点（8 条）（D09-deepen-006）

1. **范围与完成定义。** 把「深化：Skills 与规则文件组织：电量计均衡 R04 实战——检查清单与验收门禁」当作一次可回滚的小工程：目标、禁止项与回滚点先写入任务卡，再启动任何命令或补丁。 记录 D09-deepen-006 的对象为 nRF52840 SAADC / STM32G4 ADC+OPAMP /…，范围为 电量计与电池均衡 的规格、实现、测试与验收证据（D09-deepen-006）。
2. **输入证据与上下文。** 把 nRF52840 产品规格书 的官方章节与本地命令输出放在同一证据目录，按 nRF52840 SAADC / STM32G4 ADC+OPAMP /… 的版本过滤；与 检查清单与验收门禁：围绕「Skills 与规则文件组织：电量计均衡 R04 实战」补充… 无关的长日志先裁剪成带路径的索引。 本页输入标识 skills-rules-org-checklist，来源锚点 nRF52840 产品规格书，禁止噪声 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 「深化：Skills 与规则文件组织：电量计均衡 R04 实战——检查清单与验收门禁」涉及的核心事实包括 10 mΩ 检流电阻差分采样、各串电芯采样点、均衡 MOSFET 与限流电阻、NTC 与…；OCV 静置 30 min… 与 SAADC 通道与增益配置、ADC 序列、库仑计中断/计数、均衡 GPIO 掩码与温度采样通道；手册依据：nRF52840 产品规格书 SAADC 章节…；引用官方手册时保留版本、章节、URL 与核验日期 2026-12-16，无法核验的标为待上板/待手册核对。 核验口径 D09-deepen-006：参数 10 mΩ 检流电阻差分采样、各串电芯采样点、均衡 MOSFET 与限流电阻、NTC 与…；OCV 静置 30 min…；手册依据 nRF52840 产品规格书 SAADC 章节；STM32G4 RM0440 ADC/OPAMP 章节；ESP-IDF ESP32-S3 ADC…。
4. **执行步骤与复现。** 用 `git diff --stat && git diff --check && idf.py…` 确认起始状态后，仅修改允许目录内文件；每次修改立即运行 `idf.py set-target esp32s3 && idf.py build` 并记录耗时与失败原因，连续两轮不收敛就回到最小复现（补充：见「深化：Skills 与规则文件组织：电量计均衡 R04 实战——检查清单与验收门禁」）。 步骤记录 D09-deepen-006：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 「深化：Skills 与规则文件组织：电量计均衡 R04 实战——检查清单与验收门禁」的通过标准不是“能跑”，而是 对比 OCV 查表与库仑积分 SOC 误差，注入单体压差/温度变化，验证均衡开关迟滞与最大同时均衡路数… 可重复复现；涉及硬件时明确区分主机模型验证与上板验证，不得混写。 通过标准（D09-deepen-006）：对比 OCV 查表与库仑积分 SOC 误差，注入单体压差/温度变化，验证均衡开关迟滞与最大同时均衡路数…；证据形态 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（电量计与电池均衡）（补充：见「深化：Skills 与规则文件组织：电量计均衡 R04 实战——检查清单与验收门禁」）。
6. **失败模式与纠偏。** 「深化：Skills 与规则文件组织：电量计均衡 R04 实战——检查清单与验收门禁」的风险清单至少包含 检流电阻误差与温漂、OCV 表未做温度修正、均衡电流过大发热、单节过放；纠正方式是在最小复现中复现该风险、修复后补回归断言并保留失败日志。 反例记录（D09-deepen-006）：检流电阻误差与温漂、OCV 表未做温度修正、均衡电流过大发热、单节过放；次级风险 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「深化：Skills 与规则文件组织：电量计均衡 R04 实战——检查清单与验收门禁」）。
7. **权限数据与成本边界。** 执行前确认工具权限档位、沙箱范围与可写目录；不确定的命令先只读或干跑，再决定是否放行，并保存审批记录（补充：见「深化：Skills 与规则文件组织：电量计均衡 R04 实战——检查清单与验收门禁」）。 边界记录（D09-deepen-006）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径 评审工时、回归测试时间与代理上下文 token 预算（D09-deepen-006）（补充：见「深化：Skills 与规则文件组织：电量计均衡 R04 实战——检查清单与验收门禁」）。
8. **归档复查与迁移。** 交付后写清「深化：Skills 与规则文件组织：电量计均衡 R04 实战——检查清单与验收门禁」的适用边界、检查清单与验收门禁：围绕「Skills 与规则文件组织：电量计均衡 R04 实战」补充… 的遗留项与下次复查日期，把有效做法回写团队模板与检查清单。 复查安排（D09-deepen-006）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 nRF52840 产品规格书 SAADC 章节；STM32G4 RM0440 ADC/OPAMP 章节；ESP-IDF ESP32-S3 ADC…（补充：见「深化：Skills 与规则文件组织：电量计均衡 R04 实战——检查清单与验收门禁」）。

### MCP 配置与最小授权（D09-deepen-006）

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
  "record": "D09-deepen-006"
}
```

| 工具/资源 | 权限 | 参数 schema 要点 | 审计与拒绝样例（D09-deepen-006） |
| --- | --- | --- | --- |
| regs.get | 只读 | domain, base, offset, width | 越界地址拒绝并记录 |
| adc.status | 只读 | channel, sample_count | 超量程返回 E_RANGE |
| regs.write | 默认拒绝 | 需人工审批与回滚 | 记录 D09-deepen-006 |

## 核对矩阵：深化：Skills 与规则文件组织…（D09-deepen-006）

| 检查维度 | 「深化：Skills 与规则文件组织：电量计均衡 R04…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D09-deepen-006） |
| 事实来源 | 是否标注 nRF52840 产品规格书 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D09-deepen-006） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D09-deepen-006） |
| 风险样例 | 是否覆盖 检流电阻误差与温漂、OCV 表未做温度修正、均衡电流过大发热… | 反例、日志或测试用例 | 记录 D09-deepen-006 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D09-deepen-006 |

## 反模式提醒（D09-deepen-006）

1. **误区（D09-deepen-006）：** 在「深化：Skills 与规则文件组织：电量计均衡 R04…」中把「检查清单与验收门禁：围绕「Skills 与规则文件组织：电量计均衡 R04…」当口号，没有写成可执行验收标准（D09-deepen-006）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 对比 OCV 查表与库仑积分 SOC 误差，注入单体压差/温度变化…，留档输出与未覆盖边界。
2. **误区（D09-deepen-006）：** 处理「深化：Skills 与规则文件组织：电量计均衡 R04…」时忽略 检流电阻误差与温漂、OCV 表未做温度修正、均衡电流过大发热… 的触发条件，只按顺利路径测试（D09-deepen-006）；**纠正：** 为 D09-deepen-006 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D09-deepen-006）：** 撰写「深化：Skills 与规则文件组织：电量计均衡 R04…」时引用未标版本的二手资料或模型自造参数，替代 nRF52840 产品规格书（D09-deepen-006）；**纠正：** 回到 D09-deepen-006 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D09-deepen-006）：** 推进「深化：Skills 与规则文件组织：电量计均衡 R04…」时放任范围扩张、密钥进入上下文或无关文件被改写（D09-deepen-006）；**纠正：** 对 D09-deepen-006 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D09-deepen-006）：** 交付「深化：Skills 与规则文件组织：电量计均衡 R04…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D09-deepen-006）；**纠正：** 为 D09-deepen-006 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收检查清单（D09-deepen-006）

- [ ] 已写明「深化：Skills 与规则文件组织：电量计均衡 R04…」的范围、禁止项与完成定义（D09-deepen-006）
- [ ] 已核对 nRF52840 产品规格书 的版本/章节并记录核验日期 2026-12-16（D09-deepen-006）（补充：见「深化：Skills 与规则文件组织：电量计均衡 R04 实战——检查清单与验收门禁」）
- [ ] 已确认关键参数 10 mΩ 检流电阻差分采样、各串电芯采样点、均衡 MOSFET 与限流电阻、NTC… 与 nRF52840 SAADC / STM32G4… 实际版本一致（D09-deepen-006）（补充：见「深化：Skills 与规则文件组织：电量计均衡 R04 实战——检查清单与验收门禁」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D09-deepen-006）（补充：见「深化：Skills 与规则文件组织：电量计均衡 R04 实战——检查清单与验收门禁」）
- [ ] 已为 检流电阻误差与温漂、OCV 表未做温度修正、均衡电流过大发热… 准备失败注入或反例检查（D09-deepen-006）（补充：见「深化：Skills 与规则文件组织：电量计均衡 R04 实战——检查清单与验收门禁」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D09-deepen-006）（补充：见「深化：Skills 与规则文件组织：电量计均衡 R04 实战——检查清单与验收门禁」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D09-deepen-006）（补充：见「深化：Skills 与规则文件组织：电量计均衡 R04 实战——检查清单与验收门禁」）
- [ ] 已将本页与相关 R04 页面互链并在团队模板/记录中归档（D09-deepen-006）（补充：见「深化：Skills 与规则文件组织：电量计均衡 R04 实战——检查清单与验收门禁」）

## 延伸阅读（D09-deepen-006）

- R04 基础页：[r04-006-skills-rules-org.md](r04-006-skills-rules-org.md)
- 同模块关联：[r04-deepen-008-mcp-failure-timeout-security.md](r04-deepen-008-mcp-failure-timeout-security.md)
- 跨模块阅读 D12：[r04-001-token-budget-cap.md](../d12-cost-quota/r04-001-token-budget-cap.md)（补充：见「深化：Skills 与规则文件组织：电量计均衡 R04 实战——检查清单与验收门禁」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：Skills 与规则文件组织：电量计均衡 R04 实战——检查清单与验收门禁」）

## 来源与核验日期（D09-deepen-006）

以下来源用于「深化：Skills 与规则文件组织：电量计均衡 R04…」口径核对（记录 D09-deepen-006），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-deepen-006）（补充：见「深化：Skills 与规则文件组织：电量计均衡 R04 实战——检查清单与验收门禁」）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-deepen-006）（补充：见「深化：Skills 与规则文件组织：电量计均衡 R04 实战——检查清单与验收门禁」）
- ESP-IDF ESP32-S3 ADC oneshot 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-deepen-006）（补充：见「深化：Skills 与规则文件组织：电量计均衡 R04 实战——检查清单与验收门禁」）
- Linux Kernel hwmon 子系统文档：[https://docs.kernel.org/hwmon/index.html](https://docs.kernel.org/hwmon/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-deepen-006）（补充：见「深化：Skills 与规则文件组织：电量计均衡 R04 实战——检查清单与验收门禁」）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-deepen-006）（补充：见「深化：Skills 与规则文件组织：电量计均衡 R04 实战——检查清单与验收门禁」）
- MCP 安全最佳实践（2025-06-18）：[https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices](https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-deepen-006）（补充：见「深化：Skills 与规则文件组织：电量计均衡 R04 实战——检查清单与验收门禁」）
