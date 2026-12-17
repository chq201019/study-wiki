---
title: "深化：R04 专题：git bisect 定位电源控制回归提交（电量计均衡）——实测数据与验证记录"
description: "实测数据与验证记录：围绕「R04 专题：git bisect 定位电源控制回归提交（电量计均衡）」补充 电量计与电池均衡 场景的失败证据、对比维度、团队清单与可复现记录（第2层 R04，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d05", "round/r04", "AI 辅助调试", "深化", "bms-gauge"]
category: AI 辅助开发
round: R04
updated: 2026-12-16
verified_at: 2026-12-16
deepened_in: 第2层R04
base_page: "d05-ai-debugging/r04-004-git-bisect-regression.md"
sources:
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 ADC oneshot 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux Kernel hwmon 子系统文档 · https://docs.kernel.org/hwmon/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "GDB 文档 · https://sourceware.org/gdb/documentation/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Git bisect 文档 · https://git-scm.com/docs/git-bisect · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 深化：R04 专题：git bisect 定位电源控制回归提交（电量计均衡）——实测数据与验证记录

「深化：R04 专题：git bisect 定位电源控制回归提交（电量计均衡）——实测数据与验证记录」面向需要交付结果的读者：读完应能说清对象 nRF52840 SAADC / STM32G4 ADC+OPAMP /…、关键参数 10 mΩ 检流电阻差分采样、各串电芯采样点、均衡 MOSFET 与限流电阻、NTC 与…；OCV 静置… 与如何证明结果正确。 本页记录 D05-deepen-004：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「对比 OCV 查表与库仑积分 SOC 误差，注入单体压差/温度变化，验证均衡开关迟滞与最大同时均衡路数…」，核验日期 2026-12-16。

## 输入与约束锚点：深化：R04 专题：git…（D05-deepen-004）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | nRF52840 SAADC / STM32G4 ADC+OPAMP / ESP32-S3 ADC（电量计与电池均衡） · 记录 D05-deepen-004 |
| 主题焦点 | 实测数据与验证记录：围绕「R04 专题：git bisect 定位电源控制回归提交（电量计均衡）」补充 电量计与电池均衡 场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D05-deepen-004 |
| 关键参数/锚点 | 10 mΩ 检流电阻差分采样、各串电芯采样点、均衡 MOSFET 与限流电阻、NTC 与…；OCV 静置 30 min 后查表，库仑积分周期 1 s，均衡阈值 50 mV、迟滞 20…；记录 D05-deepen-004 · 记录 D05-deepen-004 |
| 寄存器/事实/环境 | SAADC 通道与增益配置、ADC 序列、库仑计中断/计数、均衡 GPIO 掩码与温度采样通道；手册依据：nRF52840 产品规格书 SAADC 章节；STM32G4 RM0440 ADC/OPAMP 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；Linux hwmon 文档 · 记录 D05-deepen-004 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D05-deepen-004 |
| 验收指标 | 对比 OCV 查表与库仑积分 SOC 误差，注入单体压差/温度变化，验证均衡开关迟滞与最大同时均衡路数；证据可追溯到需求编号与官方手册章节（D05-deepen-004） · 记录 D05-deepen-004 |
| 适用版本/核验日期 | nRF52840 产品规格书 SAADC 章节；STM32G4 RM0440 ADC/OPAMP 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；Linux…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D05-deepen-004 |

## 事实与参数记录（D05-deepen-004）

- **事实 1：** 均衡开启阈值示例 50 mV、迟滞 20 mV，避免临界点反复开关（D05-deepen-004）（补充：见「深化：R04 专题：git bisect 定位电源控制回归提交（电量计均衡）——实测数据与验证记录」）
- **事实 2：** 单路均衡电流控制在 100 mA 以内并核算 MOSFET/电阻温升（D05-deepen-004）（补充：见「深化：R04 专题：git bisect 定位电源控制回归提交（电量计均衡）——实测数据与验证记录」）
- **事实 3：** 多串电芯电压范围示例 2.0–4.5 V，超出范围应报错而不是静默截断（D05-deepen-004）（补充：见「深化：R04 专题：git bisect 定位电源控制回归提交（电量计均衡）——实测数据与验证记录」）
- **事实 4：** 文档核验日期 2026-12-16，适用 nRF52840 PS、STM32G4 RM0440、ESP-IDF v5.x 与 Linux 6.x hwmon 文档（D05-deepen-004）（补充：见「深化：R04 专题：git bisect 定位电源控制回归提交（电量计均衡）——实测数据与验证记录」）
- **事实 5：** nRF52840 SAADC 支持差分输入，适合跨接在检流电阻两端测充放电电流（D05-deepen-004）（补充：见「深化：R04 专题：git bisect 定位电源控制回归提交（电量计均衡）——实测数据与验证记录」）
- **事实 6：** STM32G4 OPAMP 可组成差分/跟随放大，ADC 负责采集检流与电芯分压（D05-deepen-004）（补充：见「深化：R04 专题：git bisect 定位电源控制回归提交（电量计均衡）——实测数据与验证记录」）
- **事实 7：** ESP32-S3 ADC1 可周期采样电芯分压与 NTC 电压，需注意输入衰减与校准（D05-deepen-004）（补充：见「深化：R04 专题：git bisect 定位电源控制回归提交（电量计均衡）——实测数据与验证记录」）
- **事实 8：** Linux hwmon 子系统可暴露电流、电压、功率与温度传感器节点供监控（D05-deepen-004）（补充：见「深化：R04 专题：git bisect 定位电源控制回归提交（电量计均衡）——实测数据与验证记录」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 1350/4095、Vref 3300 mV 换算约 1087 mV；PWM 周期 2446 tick、占空比 740‰ 对应比较值 1810（D05-deepen-004）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 nRF52840 产品规格书（https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html），核验日期 2026-12-16（D05-deepen-004）（补充：见「深化：R04 专题：git bisect 定位电源控制回归提交（电量计均衡）——实测数据与验证记录」）

## 场景拆解与适用边界：深化：R04 专题：git…（D05-deepen-004）

本页从工程落地角度拆解「深化：R04 专题：git bisect 定位电源控制回归提交（电量计均衡…」，把「实测数据与验证记录：围绕「R04 专题：git bisect 定位电源控制回归提交…」转成可执行的输入、动作、产物与证据，覆盖 nRF52840 SAADC / STM32G4 ADC+OPAMP /…。

本页 git-bisect-regression-measured-note 强调证据层级：编译通过不等于测试通过，主机模型通过也不等于上板通过；涉及 实测数据与验证记录：围绕「R04 专题：git bisect 定位电源控制回归提交… 的寄存器、时序或电气参数必须回到 nRF52840 产品规格书 核对并标注验证方式（D05-deepen-004）。

页面 D05-deepen-004 的算例只用于说明口径：本页算例（示例条件，非实测）：12 位原始码 1350/4095、Vref 3300 mV → 1087 mV；周期 2446 tick、占空比 740‰ → 比较值 1810；846 mA 经 56 mΩ 检流 → 473 mV；输入 1146 token、输出 246 token 按 0.30/1.20 美元每百万 token 估算 $0.000639。；涉及硬件实测值时需补充仪器型号、量程、环境与原始波形，不得把示例计算冒充台架实测（补充：见「深化：R04 专题：git bisect 定位电源控制回归提交（电量计均衡）——实测数据与验证记录」）。

## 操作要点（8 条）（D05-deepen-004）

1. **范围与完成定义。** 「深化：R04 专题：git bisect 定位电源控制回归提交（电量计均衡…」的第一项约束是写清目标与禁止项：只围绕 实测数据与验证记录：围绕「R04 专题：git bisect 定位电源控制回归提交… 交付可复查改动，任何范围外优化另开任务并留存基线。 记录 D05-deepen-004 的对象为 nRF52840 SAADC / STM32G4 ADC+OPAMP /…，范围为 电量计与电池均衡 的规格、实现、测试与验收证据（D05-deepen-004）。
2. **输入证据与上下文。** 输入上下文先给路径、章节与版本：主来源 nRF52840 产品规格书，并附 SAADC 通道与增益配置、ADC 序列、库仑计中断/计数、均衡 GPIO 掩码与温度采样通道；手册依据：nRF52840 产品规格书 SAADC 章节… 的最小事实集；缺失字段先补来源，不让模型凭记忆猜测（补充：见「深化：R04 专题：git bisect 定位电源控制回归提交（电量计均衡）——实测数据与验证记录」）。 本页输入标识 git-bisect-regression-measured-note，来源锚点 nRF52840 产品规格书，禁止噪声 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 「深化：R04 专题：git bisect 定位电源控制回归提交（电量计均衡…」涉及的核心事实包括 10 mΩ 检流电阻差分采样、各串电芯采样点、均衡 MOSFET 与限流电阻、NTC 与…；OCV 静置 30 min… 与 SAADC 通道与增益配置、ADC 序列、库仑计中断/计数、均衡 GPIO 掩码与温度采样通道；手册依据：nRF52840 产品规格书 SAADC 章节…；引用官方手册时保留版本、章节、URL 与核验日期 2026-12-16，无法核验的标为待上板/待手册核对。 核验口径 D05-deepen-004：参数 10 mΩ 检流电阻差分采样、各串电芯采样点、均衡 MOSFET 与限流电阻、NTC 与…；OCV 静置 30 min…；手册依据 nRF52840 产品规格书 SAADC 章节；STM32G4 RM0440 ADC/OPAMP 章节；ESP-IDF ESP32-S3 ADC…。
4. **执行步骤与复现。** 把复现命令写成脚本并固定顺序：`git diff --stat && git diff --check && idf.py…` 采集基线，修改后执行 `idf.py set-target esp32s3 && idf.py build` 比较修复前后输出，失败则回退到上一可复现点（补充：见「深化：R04 专题：git bisect 定位电源控制回归提交（电量计均衡）——实测数据与验证记录」）。 步骤记录 D05-deepen-004：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 验收时先核对版本与基线，再复跑 `idf.py set-target esp32s3 && idf.py build`：证据需包含 验收标准逐条可执行，证据映射覆盖 100%，关键寄存器/时序按 nRF52840 SAADC / STM32G4…、失败日志原文与结论；无法自动验证的部分写明人工步骤、检查人与日期（补充：见「深化：R04 专题：git bisect 定位电源控制回归提交（电量计均衡）——实测数据与验证记录」）。 通过标准（D05-deepen-004）：对比 OCV 查表与库仑积分 SOC 误差，注入单体压差/温度变化，验证均衡开关迟滞与最大同时均衡路数…；证据形态 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（电量计与电池均衡）（补充：见「深化：R04 专题：git bisect 定位电源控制回归提交（电量计均衡）——实测数据与验证记录」）。
6. **失败模式与纠偏。** 重点检查 检流电阻误差与温漂、OCV 表未做温度修正、均衡电流过大发热、单节过放 与 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件：前者影响功能正确性，后者影响可追溯性与验收有效性，两者都应有对应检查项或测试用例（补充：见「深化：R04 专题：git bisect 定位电源控制回归提交（电量计均衡）——实测数据与验证记录」）。 反例记录（D05-deepen-004）：检流电阻误差与温漂、OCV 表未做温度修正、均衡电流过大发热、单节过放；次级风险 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「深化：R04 专题：git bisect 定位电源控制回归提交（电量计均衡）——实测数据与验证记录」）。
7. **权限数据与成本边界。** 执行前确认工具权限档位、沙箱范围与可写目录；不确定的命令先只读或干跑，再决定是否放行，并保存审批记录（补充：见「深化：R04 专题：git bisect 定位电源控制回归提交（电量计均衡）——实测数据与验证记录」）。 边界记录（D05-deepen-004）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径 评审工时、回归测试时间与代理上下文 token 预算（D05-deepen-004）（补充：见「深化：R04 专题：git bisect 定位电源控制回归提交（电量计均衡）——实测数据与验证记录」）。
8. **归档复查与迁移。** 交付后写清「深化：R04 专题：git bisect 定位电源控制回归提交（电量计均衡…」的适用边界、实测数据与验证记录：围绕「R04 专题：git bisect 定位电源控制回归提交… 的遗留项与下次复查日期，把有效做法回写团队模板与检查清单。 复查安排（D05-deepen-004）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 nRF52840 产品规格书 SAADC 章节；STM32G4 RM0440 ADC/OPAMP 章节；ESP-IDF ESP32-S3 ADC…（补充：见「深化：R04 专题：git bisect 定位电源控制回归提交（电量计均衡）——实测数据与验证记录」）。

### 调试最小闭环与假设记录（D05-deepen-004）

```bash
# R04 调试最小闭环（D05-deepen-004）
# 1) 固定环境、版本与基线
uname -a; git rev-parse --short HEAD; git diff --stat && git diff --check && idf.py set-target esp32s3 && idf.py build
# 2) 运行失败用例并保存原始日志（不要只贴最后一行）
idf.py set-target esp32s3 && idf.py build > /tmp/r04_D05-deepen-004.before.log 2>&1; echo before_rc=$?
# 3) 只提取首个错误、时间戳窗口与相关寄存器/波形解码
grep -n -m 20 -E 'ERROR|FAIL|panic|timeout|NACK|OVER|FAULT|OVF' /tmp/r04_D05-deepen-004.before.log || true
# 4) 单变量修复后复验并对比 diff 与耗时
idf.py set-target esp32s3 && idf.py build > /tmp/r04_D05-deepen-004.after.log 2>&1; echo after_rc=$?
git diff --stat && git diff --check
```

| 假设编号 | 预测 | 验证命令 | 实测结论 |
| --- | --- | --- | --- |
| H1-04 | 最可能是 检流电阻误差与温漂、OCV 表未做温度修正、均衡电流过大发热… | `idf.py set-target esp32s3 &&…` | 失败可复现（D05-deepen-004） |
| H2-04 | 边界输入触发错误路径 | 注入边界与超时 | 记录 D05-deepen-004 |
| H3-04 | 电量计与电池均衡 供电或时序偏差 | 对照手册与示波器/日志 | 待复核时保留证据 |

## 记录与判定表：深化：R04 专题：git…（D05-deepen-004）

| 检查维度 | 「深化：R04 专题：git bisect…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D05-deepen-004） |
| 事实来源 | 是否标注 nRF52840 产品规格书 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D05-deepen-004） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D05-deepen-004） |
| 风险样例 | 是否覆盖 检流电阻误差与温漂、OCV 表未做温度修正、均衡电流过大发热… | 反例、日志或测试用例 | 记录 D05-deepen-004 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D05-deepen-004 |

## 误区与纠正（D05-deepen-004）

1. **误区（D05-deepen-004）：** 在「深化：R04 专题：git bisect 定位电源控制回归提交…」中把「实测数据与验证记录：围绕「R04 专题：git bisect…」当口号，没有写成可执行验收标准（D05-deepen-004）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 对比 OCV 查表与库仑积分 SOC 误差，注入单体压差/温度变化…，留档输出与未覆盖边界。
2. **误区（D05-deepen-004）：** 处理「深化：R04 专题：git bisect 定位电源控制回归提交…」时忽略 检流电阻误差与温漂、OCV 表未做温度修正、均衡电流过大发热… 的触发条件，只按顺利路径测试（D05-deepen-004）；**纠正：** 为 D05-deepen-004 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D05-deepen-004）：** 撰写「深化：R04 专题：git bisect 定位电源控制回归提交…」时引用未标版本的二手资料或模型自造参数，替代 nRF52840 产品规格书（D05-deepen-004）；**纠正：** 回到 D05-deepen-004 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D05-deepen-004）：** 推进「深化：R04 专题：git bisect 定位电源控制回归提交…」时放任范围扩张、密钥进入上下文或无关文件被改写（D05-deepen-004）；**纠正：** 对 D05-deepen-004 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D05-deepen-004）：** 交付「深化：R04 专题：git bisect 定位电源控制回归提交…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D05-deepen-004）；**纠正：** 为 D05-deepen-004 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 签字清单（D05-deepen-004）

- [ ] 已写明「深化：R04 专题：git bisect 定位电源控制回归提交（电量计均衡…」的范围、禁止项与完成定义（D05-deepen-004）
- [ ] 已核对 nRF52840 产品规格书 的版本/章节并记录核验日期 2026-12-16（D05-deepen-004）（补充：见「深化：R04 专题：git bisect 定位电源控制回归提交（电量计均衡）——实测数据与验证记录」）
- [ ] 已确认关键参数 10 mΩ 检流电阻差分采样、各串电芯采样点、均衡 MOSFET 与限流电阻、NTC… 与 nRF52840 SAADC / STM32G4… 实际版本一致（D05-deepen-004）（补充：见「深化：R04 专题：git bisect 定位电源控制回归提交（电量计均衡）——实测数据与验证记录」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D05-deepen-004）（补充：见「深化：R04 专题：git bisect 定位电源控制回归提交（电量计均衡）——实测数据与验证记录」）
- [ ] 已为 检流电阻误差与温漂、OCV 表未做温度修正、均衡电流过大发热… 准备失败注入或反例检查（D05-deepen-004）（补充：见「深化：R04 专题：git bisect 定位电源控制回归提交（电量计均衡）——实测数据与验证记录」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D05-deepen-004）（补充：见「深化：R04 专题：git bisect 定位电源控制回归提交（电量计均衡）——实测数据与验证记录」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D05-deepen-004）（补充：见「深化：R04 专题：git bisect 定位电源控制回归提交（电量计均衡）——实测数据与验证记录」）
- [ ] 已将本页与相关 R04 页面互链并在团队模板/记录中归档（D05-deepen-004）（补充：见「深化：R04 专题：git bisect 定位电源控制回归提交（电量计均衡）——实测数据与验证记录」）

## 相关条目（D05-deepen-004）

- R04 基础页：[r04-004-git-bisect-regression.md](r04-004-git-bisect-regression.md)
- 同模块关联：[r04-deepen-009-debug-pack-redact-version.md](r04-deepen-009-debug-pack-redact-version.md)（补充：见「深化：R04 专题：git bisect 定位电源控制回归提交（电量计均衡）——实测数据与验证记录」）
- 跨模块阅读 D08：[r04-001-large-refactor-split.md](../d08-ai-refactoring/r04-001-large-refactor-split.md)（补充：见「深化：R04 专题：git bisect 定位电源控制回归提交（电量计均衡）——实测数据与验证记录」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：R04 专题：git bisect 定位电源控制回归提交（电量计均衡）——实测数据与验证记录」）

## 来源与核验日期（D05-deepen-004）

以下来源用于「深化：R04 专题：git bisect…」口径核对（记录 D05-deepen-004），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-004）（补充：见「深化：R04 专题：git bisect 定位电源控制回归提交（电量计均衡）——实测数据与验证记录」）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-004）（补充：见「深化：R04 专题：git bisect 定位电源控制回归提交（电量计均衡）——实测数据与验证记录」）
- ESP-IDF ESP32-S3 ADC oneshot 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-004）（补充：见「深化：R04 专题：git bisect 定位电源控制回归提交（电量计均衡）——实测数据与验证记录」）
- Linux Kernel hwmon 子系统文档：[https://docs.kernel.org/hwmon/index.html](https://docs.kernel.org/hwmon/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-004）（补充：见「深化：R04 专题：git bisect 定位电源控制回归提交（电量计均衡）——实测数据与验证记录」）
- GDB 文档：[https://sourceware.org/gdb/documentation/](https://sourceware.org/gdb/documentation/)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-004）（补充：见「深化：R04 专题：git bisect 定位电源控制回归提交（电量计均衡）——实测数据与验证记录」）
- Git bisect 文档：[https://git-scm.com/docs/git-bisect](https://git-scm.com/docs/git-bisect)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-004）（补充：见「深化：R04 专题：git bisect 定位电源控制回归提交（电量计均衡）——实测数据与验证记录」）
