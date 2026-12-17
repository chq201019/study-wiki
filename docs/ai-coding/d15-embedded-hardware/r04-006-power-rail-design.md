---
title: "Buck/LDO 电源树与上电时序核对：ADC 采样校准 R04 实战"
description: "核对反馈电阻、软启动、纹波测量与 EN/复位时序；结合 ADC 采样与校准（ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040 ADC）给出可执行步骤、模板、反例与验收证据（第2层 R04，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d15", "round/r04", "嵌入式与硬件开发场景", "新写", "adc-sample"]
category: AI 辅助开发
round: R04
updated: 2026-12-16
verified_at: 2026-12-16
manual_ref: "ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节；RP2040 数据手册 ADC 章节"
sources:
  - "ESP-IDF ESP32-S3 ADC oneshot 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Buck/LDO 电源树与上电时序核对：ADC 采样校准 R04 实战

本页从工程落地角度拆解「Buck/LDO 电源树与上电时序核对：ADC 采样校准 R04 实战」，把「核对反馈电阻、软启动、纹波测量与 EN/复位时序；结合 ADC 采样与校准（ESP32-S3 ADC1…」转成可执行的输入、动作、产物与证据，覆盖 ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040…。 本页记录 D15-new-006：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码…」，核验日期 2026-12-16。

## 事实速查表：Buck/LDO 电源树与上电时序核…（D15-new-006）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040 ADC（ADC 采样与校准） · 记录 D15-new-006 |
| 主题焦点 | 核对反馈电阻、软启动、纹波测量与 EN/复位时序；结合 ADC 采样与校准（ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040 ADC）给出可执行步骤、模板、反例与验收证据 · 记录 D15-new-006 |
| 关键参数/锚点 | 模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10 kSPS、采样保持 ≥2 µs、DMA 半缓冲 128 点；输入…；记录 D15-new-006 · 记录 D15-new-006 |
| 寄存器/事实/环境 | STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot 衰减与校准配置；RP2040 ADC_CS/ADC_FIFO（12 位）；手册依据：ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4… · 记录 D15-new-006 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D15-new-006 |
| 验收指标 | 输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码；证据可追溯到需求编号与官方手册章节（D15-new-006） · 记录 D15-new-006 |
| 适用版本/核验日期 | ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节；RP2040 数据手册 ADC 章节；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D15-new-006 |

## 本页事实清单（D15-new-006）

- **事实 1：** VDDA 与 VREF+ 就近放置 100 nF 去耦电容，高阻源源阻抗控制在 10 kΩ 以内（D15-new-006）（补充：见「Buck/LDO 电源树与上电时序核对：ADC 采样校准 R04 实战」）
- **事实 2：** 示例采样率 10 kSPS 对应周期 100 µs，采样保持时间设置 ≥2 µs（D15-new-006）（补充：见「Buck/LDO 电源树与上电时序核对：ADC 采样校准 R04 实战」）
- **事实 3：** DMA 半缓冲 128 点，12 位单通道双缓冲约 256 B 数据（D15-new-006）（补充：见「Buck/LDO 电源树与上电时序核对：ADC 采样校准 R04 实战」）
- **事实 4：** 超量程注入用例：raw=4096（12 位）必须返回参数错误而不是回绕（D15-new-006）（补充：见「Buck/LDO 电源树与上电时序核对：ADC 采样校准 R04 实战」）
- **事实 5：** 文档核验日期 2026-12-16，适用 ESP-IDF v5.x、STM32G4 RM0440 与 RP2040 数据手册（D15-new-006）（补充：见「Buck/LDO 电源树与上电时序核对：ADC 采样校准 R04 实战」）
- **事实 6：** 验收命令输出必须包含转换次数、丢点计数与测试退出码（D15-new-006）（补充：见「Buck/LDO 电源树与上电时序核对：ADC 采样校准 R04 实战」）
- **事实 7：** ESP32-S3 ADC1 通道 CH0–CH9 对应 GPIO1–GPIO10（ESP-IDF esp-adc 文档）（D15-new-006）（补充：见「Buck/LDO 电源树与上电时序核对：ADC 采样校准 R04 实战」）
- **事实 8：** ESP32-S3 ADC oneshot 文档给出衰减、位宽与校准接口，默认 12 位结果 0–4095（D15-new-006）（补充：见「Buck/LDO 电源树与上电时序核对：ADC 采样校准 R04 实战」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 1648/4095、Vref 3300 mV 换算约 1328 mV；PWM 周期 2744 tick、占空比 237‰ 对应比较值 650（D15-new-006）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 ESP-IDF ESP32-S3 ADC oneshot 文档（https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html），核验日期 2026-12-16（D15-new-006）（补充：见「Buck/LDO 电源树与上电时序核对：ADC 采样校准 R04 实战」）

## 场景拆解与适用边界：Buck/LDO 电源树与上电时序核…（D15-new-006）

用「Buck/LDO 电源树与上电时序核对：ADC 采样校准 R04 实战」完成一次闭环交付，需要同时照顾参数正确、证据可追溯与权限可控；下面按这三点组织内容。

团队复用时，把 power-rail-design 对应的任务书、反例与检查清单放入模板库，并在设计评审或合并前核对 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐、规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件 与成本口径 评审工时、回归测试时间与代理上下文 token 预算（D15-new-006），避免同类问题在 ESP32-S3 ADC1 / STM32G4 ADC1+DMA /… 上重复出现。

记录 D15-new-006 的复核提示：把 ESP-IDF ESP32-S3 ADC oneshot 文档 的章节号、本地命令输出与失败样本放进同一证据目录；涉及 核对反馈电阻、软启动、纹波测量与 EN/复位时序；结合 ADC 采样与校准（ESP32-S3… 的判断写清输入、预期、实测和差异，便于另一位工程师复现 power-rail-design。

## 实践要点速览（D15-new-006）

1. **范围与完成定义。** 「Buck/LDO 电源树与上电时序核对：ADC 采样校准 R04 实战」的第一项约束是写清目标与禁止项：只围绕 核对反馈电阻、软启动、纹波测量与 EN/复位时序；结合 ADC 采样与校准（ESP32-S3… 交付可复查改动，任何范围外优化另开任务并留存基线。 记录 D15-new-006 的对象为 ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040…，范围为 ADC 采样与校准 的规格、实现、测试与验收证据（D15-new-006）。
2. **输入证据与上下文。** 整理「Buck/LDO 电源树与上电时序核对：ADC 采样校准 R04 实战」输入时区分常驻规则、任务输入与按需证据三层：常驻层放 STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot 衰减与校准配置；RP2040…，按需层只给与 模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10… 相关的片段，未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据 全部排除。 本页输入标识 power-rail-design，来源锚点 ESP-IDF ESP32-S3 ADC oneshot 文档，禁止噪声 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 「Buck/LDO 电源树与上电时序核对：ADC 采样校准 R04 实战」涉及的核心事实包括 模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10… 与 STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot 衰减与校准配置；RP2040…；引用官方手册时保留版本、章节、URL 与核验日期 2026-12-16，无法核验的标为待上板/待手册核对。 核验口径 D15-new-006：参数 模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10…；手册依据 ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节…。
4. **执行步骤与复现。** 落地「Buck/LDO 电源树与上电时序核对：ADC 采样校准 R04 实战」的步骤是预检 → 最小改动 → `idf.py set-target esp32s3 && idf.py build` 验证 → 归档证据；`git diff --stat && git diff --check && idf.py…` 用来确认工作区干净与基线可复现，单步只改一个变量。 步骤记录 D15-new-006：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 对「Buck/LDO 电源树与上电时序核对：ADC 采样校准 R04 实战」的验收把 输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码 转成可执行断言或观测步骤，预期值、实测值、差异与三态结论（通过/需复核/驳回）写入 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（ADC 采样与校准）。 通过标准（D15-new-006）：输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码…；证据形态 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（ADC 采样与校准）（补充：见「Buck/LDO 电源树与上电时序核对：ADC 采样校准 R04 实战」）。
6. **失败模式与纠偏。** 失败模式按现象、假设、证据、修复、回归五栏记录；针对 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐 做一次故障注入，确认失败可复现且修复真实生效（补充：见「Buck/LDO 电源树与上电时序核对：ADC 采样校准 R04 实战」）。 反例记录（D15-new-006）：VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐；次级风险 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「Buck/LDO 电源树与上电时序核对：ADC 采样校准 R04 实战」）。
7. **权限数据与成本边界。** 成本口径按 评审工时、回归测试时间与代理上下文 token 预算（D15-new-006） 记录；调用量或工时超限时先压缩上下文、缩小任务或切换更小模型，而不是无上限重试（补充：见「Buck/LDO 电源树与上电时序核对：ADC 采样校准 R04 实战」）。 边界记录（D15-new-006）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径 评审工时、回归测试时间与代理上下文 token 预算（D15-new-006）（补充：见「Buck/LDO 电源树与上电时序核对：ADC 采样校准 R04 实战」）。
8. **归档复查与迁移。** 复盘时保留成功路径、失败尝试与返工轮数，统计人工耗时与证据完整率，用趋势而非单次印象判断改进（补充：见「Buck/LDO 电源树与上电时序核对：ADC 采样校准 R04 实战」）。 复查安排（D15-new-006）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节…（补充：见「Buck/LDO 电源树与上电时序核对：ADC 采样校准 R04 实战」）。

### 数据手册协作任务书与硬件核对（D15-new-006）

```markdown
# R04 嵌入式任务书（D15-new-006）
- 芯片/封装/版本：ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040 ADC（实际型号、封装与板卡 revision 在任务卡中填写具体值）
- 一手来源：ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节；RP2040 数据手册 ADC 章节
- 引脚与复用：模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10、RP2040 GPIO26–GPIO29）…
- 寄存器/地址/位域：STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot 衰减与校准配置；RP2040…
- 时序/电气约束：12 位转换、目标 10 kSPS、采样保持 ≥2 µs、DMA 半缓冲 128 点；输入 0–VREF 不得超量程
- 任务：核对反馈电阻、软启动、纹波测量与 EN/复位时序；结合 ADC 采样与校准（ESP32-S3 ADC1 /…
- 验收证据：输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码
- 禁止：未标注手册版本的寄存器地址、凭记忆编造 API、跳过上板证据
- 核验命令：idf.py set-target esp32s3 && idf.py build
```

| 核对项 | 官方依据（章节/版本/日期） | 证据形式 | 状态（D15-new-006） |
| --- | --- | --- | --- |
| 引脚/复用 | ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4… | 原理图+寄存器读回 | 记录 D15-new-006 |
| 寄存器/位域 | STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC… | 手册章节+头文件对照 | 待上板核对 |
| 时序/电气 | 12 位转换、目标 10 kSPS、采样保持 ≥2 µs、DMA 半缓冲 128 点；输入… | 示波器/逻辑分析仪 | 主机模型与上板分开标注 |
| 风险与边界 | VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐 | 反例与故障注入 | 记录 D15-new-006 |

## 证据与判定表：Buck/LDO 电源树与上电时序核…（D15-new-006）

| 检查维度 | 「Buck/LDO 电源树与上电时序核对：ADC 采样校准…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D15-new-006） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 ADC oneshot 文档 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D15-new-006） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D15-new-006） |
| 风险样例 | 是否覆盖 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… | 反例、日志或测试用例 | 记录 D15-new-006 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D15-new-006 |

## 失败样例（D15-new-006）

1. **误区（D15-new-006）：** 在「Buck/LDO 电源树与上电时序核对：ADC 采样校准 R04…」中把「核对反馈电阻、软启动、纹波测量与 EN/复位时序；结合 ADC 采样与校准…」当口号，没有写成可执行验收标准（D15-new-006）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA…，留档输出与未覆盖边界。
2. **误区（D15-new-006）：** 处理「Buck/LDO 电源树与上电时序核对：ADC 采样校准 R04…」时忽略 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… 的触发条件，只按顺利路径测试（D15-new-006）；**纠正：** 为 D15-new-006 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D15-new-006）：** 撰写「Buck/LDO 电源树与上电时序核对：ADC 采样校准 R04…」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 ADC oneshot 文档（D15-new-006）；**纠正：** 回到 D15-new-006 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D15-new-006）：** 推进「Buck/LDO 电源树与上电时序核对：ADC 采样校准 R04…」时放任范围扩张、密钥进入上下文或无关文件被改写（D15-new-006）；**纠正：** 对 D15-new-006 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D15-new-006）：** 交付「Buck/LDO 电源树与上电时序核对：ADC 采样校准 R04…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D15-new-006）；**纠正：** 为 D15-new-006 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 交付前自查（D15-new-006）

- [ ] 已写明「Buck/LDO 电源树与上电时序核对：ADC 采样校准 R04 实战」的范围、禁止项与完成定义（D15-new-006）
- [ ] 已核对 ESP-IDF ESP32-S3 ADC oneshot 文档 的版本/章节并记录核验日期 2026-12-16（D15-new-006）（补充：见「Buck/LDO 电源树与上电时序核对：ADC 采样校准 R04 实战」）
- [ ] 已确认关键参数 模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应… 与 ESP32-S3 ADC1 / STM32G4… 实际版本一致（D15-new-006）（补充：见「Buck/LDO 电源树与上电时序核对：ADC 采样校准 R04 实战」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D15-new-006）（补充：见「Buck/LDO 电源树与上电时序核对：ADC 采样校准 R04 实战」）
- [ ] 已为 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… 准备失败注入或反例检查（D15-new-006）（补充：见「Buck/LDO 电源树与上电时序核对：ADC 采样校准 R04 实战」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D15-new-006）（补充：见「Buck/LDO 电源树与上电时序核对：ADC 采样校准 R04 实战」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D15-new-006）（补充：见「Buck/LDO 电源树与上电时序核对：ADC 采样校准 R04 实战」）
- [ ] 已将本页与相关 R04 页面互链并在团队模板/记录中归档（D15-new-006）（补充：见「Buck/LDO 电源树与上电时序核对：ADC 采样校准 R04 实战」）

## 相关页面（D15-new-006）

- R04 配套深化页：[r04-deepen-006-power-rail-design-checklist.md](r04-deepen-006-power-rail-design-checklist.md)
- 同模块关联：[r04-012-production-test.md](r04-012-production-test.md)（补充：见「Buck/LDO 电源树与上电时序核对：ADC 采样校准 R04 实战」）
- 跨模块阅读 D18：[r04-001-task-brief-tpl.md](../d18-checklists-templates/r04-001-task-brief-tpl.md)（补充：见「Buck/LDO 电源树与上电时序核对：ADC 采样校准 R04 实战」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「Buck/LDO 电源树与上电时序核对：ADC 采样校准 R04 实战」）

## 来源与核验日期（D15-new-006）

以下来源用于「Buck/LDO 电源树与上电时序核对：ADC 采样校准…」口径核对（记录 D15-new-006），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 ADC oneshot 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-new-006）（补充：见「Buck/LDO 电源树与上电时序核对：ADC 采样校准 R04 实战」）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-new-006）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-new-006）（补充：见「Buck/LDO 电源树与上电时序核对：ADC 采样校准 R04 实战」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-new-006）（补充：见「Buck/LDO 电源树与上电时序核对：ADC 采样校准 R04 实战」）
