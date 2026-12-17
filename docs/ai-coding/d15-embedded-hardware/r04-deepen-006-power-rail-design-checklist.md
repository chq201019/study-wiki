---
title: "深化：Buck/LDO 电源树与上电时序核对：ADC 采样校准 R04 实战——检查清单与验收门禁"
description: "检查清单与验收门禁：围绕「Buck/LDO 电源树与上电时序核对：ADC 采样校准 R04 实战」补充 ADC 采样与校准 场景的失败证据、对比维度、团队清单与可复现记录（第2层 R04，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d15", "round/r04", "嵌入式与硬件开发场景", "深化", "adc-sample"]
category: AI 辅助开发
round: R04
updated: 2026-12-16
verified_at: 2026-12-16
deepened_in: 第2层R04
base_page: "d15-embedded-hardware/r04-006-power-rail-design.md"
manual_ref: "ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节；RP2040 数据手册 ADC 章节"
sources:
  - "ESP-IDF ESP32-S3 ADC oneshot 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 深化：Buck/LDO 电源树与上电时序核对：ADC 采样校准 R04 实战——检查清单与验收门禁

用「深化：Buck/LDO 电源树与上电时序核对：ADC 采样校准 R04 实战——检查清单与验收门禁」完成一次闭环交付，需要同时照顾参数正确、证据可追溯与权限可控；下面按这三点组织内容。 本页记录 D15-deepen-006：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码…」，核验日期 2026-12-16。

## 输入与约束锚点：深化：Buck/LDO 电源树与上电…（D15-deepen-006）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040 ADC（ADC 采样与校准） · 记录 D15-deepen-006 |
| 主题焦点 | 检查清单与验收门禁：围绕「Buck/LDO 电源树与上电时序核对：ADC 采样校准 R04 实战」补充 ADC 采样与校准 场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D15-deepen-006 |
| 关键参数/锚点 | 模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10 kSPS、采样保持 ≥2 µs、DMA 半缓冲 128 点；输入…；记录 D15-deepen-006 · 记录 D15-deepen-006 |
| 寄存器/事实/环境 | STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot 衰减与校准配置；RP2040 ADC_CS/ADC_FIFO（12 位）；手册依据：ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4… · 记录 D15-deepen-006 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D15-deepen-006 |
| 验收指标 | 输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码；证据可追溯到需求编号与官方手册章节（D15-deepen-006） · 记录 D15-deepen-006 |
| 适用版本/核验日期 | ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节；RP2040 数据手册 ADC 章节；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D15-deepen-006 |

## 事实与参数记录（D15-deepen-006）

- **事实 1：** 超量程注入用例：raw=4096（12 位）必须返回参数错误而不是回绕（D15-deepen-006）（补充：见「深化：Buck/LDO 电源树与上电时序核对：ADC 采样校准 R04 实战——检查清单与验收门禁」）
- **事实 2：** 文档核验日期 2026-12-16，适用 ESP-IDF v5.x、STM32G4 RM0440 与 RP2040 数据手册（D15-deepen-006）（补充：见「深化：Buck/LDO 电源树与上电时序核对：ADC 采样校准 R04 实战——检查清单与验收门禁」）
- **事实 3：** 验收命令输出必须包含转换次数、丢点计数与测试退出码（D15-deepen-006）（补充：见「深化：Buck/LDO 电源树与上电时序核对：ADC 采样校准 R04 实战——检查清单与验收门禁」）
- **事实 4：** ESP32-S3 ADC1 通道 CH0–CH9 对应 GPIO1–GPIO10（ESP-IDF esp-adc 文档）（D15-deepen-006）（补充：见「深化：Buck/LDO 电源树与上电时序核对：ADC 采样校准 R04 实战——检查清单与验收门禁」）
- **事实 5：** ESP32-S3 ADC oneshot 文档给出衰减、位宽与校准接口，默认 12 位结果 0–4095（D15-deepen-006）（补充：见「深化：Buck/LDO 电源树与上电时序核对：ADC 采样校准 R04 实战——检查清单与验收门禁」）
- **事实 6：** STM32G4 ADC 转换结果位于 ADC_DR，序列由 SQR1/SQR2 配置，可选 DMA 循环搬运（D15-deepen-006）（补充：见「深化：Buck/LDO 电源树与上电时序核对：ADC 采样校准 R04 实战——检查清单与验收门禁」）
- **事实 7：** RP2040 ADC 为 12 位逐次逼近型，输入引脚为 GPIO26–GPIO29，参考为 ADC_AVDD（D15-deepen-006）（补充：见「深化：Buck/LDO 电源树与上电时序核对：ADC 采样校准 R04 实战——检查清单与验收门禁」）
- **事实 8：** VDDA 与 VREF+ 就近放置 100 nF 去耦电容，高阻源源阻抗控制在 10 kΩ 以内（D15-deepen-006）（补充：见「深化：Buck/LDO 电源树与上电时序核对：ADC 采样校准 R04 实战——检查清单与验收门禁」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 1661/4095、Vref 3300 mV 换算约 1338 mV；PWM 周期 2757 tick、占空比 250‰ 对应比较值 689（D15-deepen-006）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 ESP-IDF ESP32-S3 ADC oneshot 文档（https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html），核验日期 2026-12-16（D15-deepen-006）（补充：见「深化：Buck/LDO 电源树与上电时序核对：ADC 采样校准 R04 实战——检查清单与验收门禁」）

## 场景拆解与适用边界：深化：Buck/LDO 电源树与上电…（D15-deepen-006）

把「深化：Buck/LDO 电源树与上电时序核对：ADC 采样校准 R04…」当作一个可复跑的小工程来读：先固定版本和来源，再执行示例并用清单验收。

实施时先记录基线：运行 idf.py set-target esp32s3 && idf.py build 保存退出码、输出摘要与时间；再按单变量原则处理 检查清单与验收门禁：围绕「Buck/LDO 电源树与上电时序核对：ADC 采样校准 R04…。若出现 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐，停止叠加补丁，回到最小复现并对照官方来源修正（power-rail-design-checklist）。

若本页 power-rail-design-checklist 的检查结果与预期不一致，按三步处理：保存失败现场 → 对照 ESP-IDF ESP32-S3 ADC oneshot 文档 核对版本/章节 → 用 idf.py set-target esp32s3 && idf.py build 构造最小回归断言。修复后在记录 D15-deepen-006 中写明旧结论、新结论与复查日期。

## 操作要点（8 条）（D15-deepen-006）

1. **范围与完成定义。** 把「深化：Buck/LDO 电源树与上电时序核对：ADC 采样校准 R04…」当作一次可回滚的小工程：目标、禁止项与回滚点先写入任务卡，再启动任何命令或补丁。 记录 D15-deepen-006 的对象为 ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040…，范围为 ADC 采样与校准 的规格、实现、测试与验收证据（D15-deepen-006）。
2. **输入证据与上下文。** 上下文从 ESP-IDF ESP32-S3 ADC oneshot 文档 和当前工作区状态构建：先贴版本输出与文件清单，再按需引用与 检查清单与验收门禁：围绕「Buck/LDO 电源树与上电时序核对：ADC 采样校准 R04… 直接相关的行号窗口。 本页输入标识 power-rail-design-checklist，来源锚点 ESP-IDF ESP32-S3 ADC oneshot 文档，禁止噪声 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 参数与事实以 模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10… 为准，写明单位、位宽与量纲（ms/µs、kHz/MHz、‰/%、十六进制位域）；涉及寄存器时按 STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot 衰减与校准配置；RP2040… 核对复位值与写后读回（补充：见「深化：Buck/LDO 电源树与上电时序核对：ADC 采样校准 R04 实战——检查清单与验收门禁」）。 核验口径 D15-deepen-006：参数 模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10…；手册依据 ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节…。
4. **执行步骤与复现。** 把复现命令写成脚本并固定顺序：`git diff --stat && git diff --check && idf.py…` 采集基线，修改后执行 `idf.py set-target esp32s3 && idf.py build` 比较修复前后输出，失败则回退到上一可复现点（补充：见「深化：Buck/LDO 电源树与上电时序核对：ADC 采样校准 R04 实战——检查清单与验收门禁」）。 步骤记录 D15-deepen-006：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 验证证据必须覆盖 输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码…：保留 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（ADC 采样与校准），口头“应该可以”不算通过；命令输出、测试计数、寄存器读回或波形才是验收依据（补充：见「深化：Buck/LDO 电源树与上电时序核对：ADC 采样校准 R04 实战——检查清单与验收门禁」）。 通过标准（D15-deepen-006）：输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码…；证据形态 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（ADC 采样与校准）（补充：见「深化：Buck/LDO 电源树与上电时序核对：ADC 采样校准 R04 实战——检查清单与验收门禁」）。
6. **失败模式与纠偏。** 最常见失误是把 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐 当成小问题跳过，结果在 ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040… 上表现为间歇性故障、重复返工或无法复现的回归；把它写成反例与失败注入（补充：见「深化：Buck/LDO 电源树与上电时序核对：ADC 采样校准 R04 实战——检查清单与验收门禁」）。 反例记录（D15-deepen-006）：VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐；次级风险 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「深化：Buck/LDO 电源树与上电时序核对：ADC 采样校准 R04 实战——检查清单与验收门禁」）。
7. **权限数据与成本边界。** 数据侧注意：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；规则文件、提示词、提交信息与日志中不得出现密钥、令牌、未脱敏客户资料或整段固件镜像（补充：见「深化：Buck/LDO 电源树与上电时序核对：ADC 采样校准 R04 实战——检查清单与验收门禁」）。 边界记录（D15-deepen-006）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径 评审工时、回归测试时间与代理上下文 token 预算（D15-deepen-006）（补充：见「深化：Buck/LDO 电源树与上电时序核对：ADC 采样校准 R04 实战——检查清单与验收门禁」）。
8. **归档复查与迁移。** 跨芯片、SDK、模型或工具版本迁移前，重跑 `idf.py set-target esp32s3 && idf.py build` 与关键边界样例，确认 验收标准逐条可执行，证据映射覆盖 100%，关键寄存器/时序按 ESP32-S3 ADC1 / STM32G4 ADC1+DMA… 未退化后再切换并保留回滚路径（补充：见「深化：Buck/LDO 电源树与上电时序核对：ADC 采样校准 R04 实战——检查清单与验收门禁」）。 复查安排（D15-deepen-006）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节…（补充：见「深化：Buck/LDO 电源树与上电时序核对：ADC 采样校准 R04 实战——检查清单与验收门禁」）。

### 数据手册协作任务书与硬件核对（D15-deepen-006）

```markdown
# R04 嵌入式任务书（D15-deepen-006）
- 芯片/封装/版本：ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040 ADC（实际型号、封装与板卡 revision 在任务卡中填写具体值）
- 一手来源：ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节；RP2040 数据手册 ADC 章节
- 引脚与复用：模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10、RP2040 GPIO26–GPIO29）…
- 寄存器/地址/位域：STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot 衰减与校准配置；RP2040…
- 时序/电气约束：12 位转换、目标 10 kSPS、采样保持 ≥2 µs、DMA 半缓冲 128 点；输入 0–VREF 不得超量程
- 任务：检查清单与验收门禁：围绕「Buck/LDO 电源树与上电时序核对：ADC 采样校准 R04 实战」补充 ADC…
- 验收证据：输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码
- 禁止：未标注手册版本的寄存器地址、凭记忆编造 API、跳过上板证据
- 核验命令：idf.py set-target esp32s3 && idf.py build
```

| 核对项 | 官方依据（章节/版本/日期） | 证据形式 | 状态（D15-deepen-006） |
| --- | --- | --- | --- |
| 引脚/复用 | ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4… | 原理图+寄存器读回 | 记录 D15-deepen-006 |
| 寄存器/位域 | STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC… | 手册章节+头文件对照 | 待上板核对 |
| 时序/电气 | 12 位转换、目标 10 kSPS、采样保持 ≥2 µs、DMA 半缓冲 128 点；输入… | 示波器/逻辑分析仪 | 主机模型与上板分开标注 |
| 风险与边界 | VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐 | 反例与故障注入 | 记录 D15-deepen-006 |

## 记录与判定表：深化：Buck/LDO 电源树与上电…（D15-deepen-006）

| 检查维度 | 「深化：Buck/LDO 电源树与上电时序核对：ADC…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D15-deepen-006） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 ADC oneshot 文档 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D15-deepen-006） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D15-deepen-006） |
| 风险样例 | 是否覆盖 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… | 反例、日志或测试用例 | 记录 D15-deepen-006 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D15-deepen-006 |

## 失败样例（D15-deepen-006）

1. **误区（D15-deepen-006）：** 在「深化：Buck/LDO 电源树与上电时序核对：ADC 采样校准…」中把「检查清单与验收门禁：围绕「Buck/LDO 电源树与上电时序核对：ADC…」当口号，没有写成可执行验收标准（D15-deepen-006）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA…，留档输出与未覆盖边界。
2. **误区（D15-deepen-006）：** 处理「深化：Buck/LDO 电源树与上电时序核对：ADC 采样校准…」时忽略 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… 的触发条件，只按顺利路径测试（D15-deepen-006）；**纠正：** 为 D15-deepen-006 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D15-deepen-006）：** 撰写「深化：Buck/LDO 电源树与上电时序核对：ADC 采样校准…」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 ADC oneshot 文档（D15-deepen-006）；**纠正：** 回到 D15-deepen-006 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D15-deepen-006）：** 推进「深化：Buck/LDO 电源树与上电时序核对：ADC 采样校准…」时放任范围扩张、密钥进入上下文或无关文件被改写（D15-deepen-006）；**纠正：** 对 D15-deepen-006 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D15-deepen-006）：** 交付「深化：Buck/LDO 电源树与上电时序核对：ADC 采样校准…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D15-deepen-006）；**纠正：** 为 D15-deepen-006 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 签字清单（D15-deepen-006）

- [ ] 已写明「深化：Buck/LDO 电源树与上电时序核对：ADC 采样校准 R04…」的范围、禁止项与完成定义（D15-deepen-006）
- [ ] 已核对 ESP-IDF ESP32-S3 ADC oneshot 文档 的版本/章节并记录核验日期 2026-12-16（D15-deepen-006）（补充：见「深化：Buck/LDO 电源树与上电时序核对：ADC 采样校准 R04 实战——检查清单与验收门禁」）
- [ ] 已确认关键参数 模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应… 与 ESP32-S3 ADC1 / STM32G4… 实际版本一致（D15-deepen-006）（补充：见「深化：Buck/LDO 电源树与上电时序核对：ADC 采样校准 R04 实战——检查清单与验收门禁」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D15-deepen-006）（补充：见「深化：Buck/LDO 电源树与上电时序核对：ADC 采样校准 R04 实战——检查清单与验收门禁」）
- [ ] 已为 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… 准备失败注入或反例检查（D15-deepen-006）（补充：见「深化：Buck/LDO 电源树与上电时序核对：ADC 采样校准 R04 实战——检查清单与验收门禁」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D15-deepen-006）（补充：见「深化：Buck/LDO 电源树与上电时序核对：ADC 采样校准 R04 实战——检查清单与验收门禁」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D15-deepen-006）（补充：见「深化：Buck/LDO 电源树与上电时序核对：ADC 采样校准 R04 实战——检查清单与验收门禁」）
- [ ] 已将本页与相关 R04 页面互链并在团队模板/记录中归档（D15-deepen-006）（补充：见「深化：Buck/LDO 电源树与上电时序核对：ADC 采样校准 R04 实战——检查清单与验收门禁」）

## 相关条目（D15-deepen-006）

- R04 基础页：[r04-006-power-rail-design.md](r04-006-power-rail-design.md)
- 同模块关联：[r04-deepen-009-rtos-interrupt-version.md](r04-deepen-009-rtos-interrupt-version.md)（补充：见「深化：Buck/LDO 电源树与上电时序核对：ADC 采样校准 R04 实战——检查清单与验收门禁」）
- 跨模块阅读 D18：[r04-001-task-brief-tpl.md](../d18-checklists-templates/r04-001-task-brief-tpl.md)（补充：见「深化：Buck/LDO 电源树与上电时序核对：ADC 采样校准 R04 实战——检查清单与验收门禁」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：Buck/LDO 电源树与上电时序核对：ADC 采样校准 R04 实战——检查清单与验收门禁」）

## 来源与核验日期（D15-deepen-006）

以下来源用于「深化：Buck/LDO 电源树与上电时序核对：ADC…」口径核对（记录 D15-deepen-006），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 ADC oneshot 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-deepen-006）（补充：见「深化：Buck/LDO 电源树与上电时序核对：ADC 采样校准 R04 实战——检查清单与验收门禁」）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-deepen-006）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-deepen-006）（补充：见「深化：Buck/LDO 电源树与上电时序核对：ADC 采样校准 R04 实战——检查清单与验收门禁」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-deepen-006）（补充：见「深化：Buck/LDO 电源树与上电时序核对：ADC 采样校准 R04 实战——检查清单与验收门禁」）
