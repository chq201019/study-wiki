---
title: "电机编码器与速度环场景的few-shot 与反例对照核对表"
description: "最小正常/边界/错误示例集合与期望输出；以电机编码器与速度环（STM32G4 TIM2 编码器/ADC / ESP32-S3 PCNT / RP2040 PIO）为场景，给出任务书五件套、模板、反例与验收口径（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d02", "上下文与提示工程", "motor-encoder"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 PCNT 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/pcnt.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 提示工程指南 · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Anthropic 上下文工程 · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 电机编码器与速度环场景的few-shot 与反例对照核对表

围绕「电机编码器与速度环场景的few-shot 与反例对照核对表」，下面给出可直接复制的示例、参数表、反例与验收口径，核心焦点是「最小正常/边界/错误示例集合与期望输出；以电机编码器与速度环（STM32G4 TIM2 编码器/ADC…」。本页记录 D02-new-020：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「正反转正交计数与索引脉冲，注入缺相/毛刺/超速溢出，记录阶跃响应超调与稳态误差…」，核验日期 2026-12-16。

## 对象、参数与验收锚点：电机编码器与速度环场景的few-sh…（D02-new-020）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 TIM2 编码器/ADC / ESP32-S3 PCNT / RP2040 PIO（电机编码器与速度环） · 记录 D02-new-020 |
| 主题焦点 | 最小正常/边界/错误示例集合与期望输出；以电机编码器与速度环（STM32G4 TIM2 编码器/ADC / ESP32-S3 PCNT / RP2040 PIO）为场景，给出任务书五件套、模板、反例与验收口径 · 记录 D02-new-020 |
| 关键参数/锚点 | 编码器 A/B/Z 相（3.3 V 推挽或开漏上拉）、H 桥 PWM/方向脚…；控制周期 1 kHz，编码器计数 100 kHz，PID 输出斜率 ≤100/周期…；记录 D02-new-020 · 记录 D02-new-020 |
| 寄存器/事实/环境 | STM32G4 TIM2_CCMR/CCER/CNT/ARR 编码器模式；ESP32-S3 PCNT 计数与限值；RP2040 PIO 状态机；手册依据：STM32G4 RM0440 TIM2 与 ADC 章节；ESP-IDF ESP32-S3 PCNT 文档；RP2040 数据手册 PIO 章节 · 记录 D02-new-020 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D02-new-020 |
| 验收指标 | 正反转正交计数与索引脉冲，注入缺相/毛刺/超速溢出，记录阶跃响应超调与稳态误差；证据可追溯到需求编号与官方手册章节（D02-new-020） · 记录 D02-new-020 |
| 适用版本/核验日期 | STM32G4 RM0440 TIM2 与 ADC 章节；ESP-IDF ESP32-S3 PCNT 文档；RP2040 数据手册 PIO 章节；核验日期 2026-12-16（D02-new-020）；核验日期：2026-12-16 · 记录 D02-new-020 |

## 数据与来源事实（D02-new-020）

- **事实 1：** 索引 Z 相用于零位校准，采样需滤波并结合方向状态判定（D02-new-020）（补充：见「电机编码器与速度环场景的few-shot 与反例对照核对表」）
- **事实 2：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、ESP-IDF v5.x PCNT 文档与 RP2040 数据手册（D02-new-020）（补充：见「电机编码器与速度环场景的few-shot 与反例对照核对表」）
- **事实 3：** STM32G4 TIM2 支持编码器接口模式，CC1/CC2 映射 A/B 相，CNT 随正交边沿计数（D02-new-020）（补充：见「电机编码器与速度环场景的few-shot 与反例对照核对表」）
- **事实 4：** STM32G4 TIM2 计数器为 16 位，需在软件扩展或及时读取避免溢出丢失（D02-new-020）（补充：见「电机编码器与速度环场景的few-shot 与反例对照核对表」）
- **事实 5：** ESP32-S3 PCNT 文档提供脉冲计数、方向控制与限值/毛刺滤波配置（D02-new-020）（补充：见「电机编码器与速度环场景的few-shot 与反例对照核对表」）
- **事实 6：** RP2040 PIO 可编程状态机可采样正交编码器并输出计数或方向（D02-new-020）（补充：见「电机编码器与速度环场景的few-shot 与反例对照核对表」）
- **事实 7：** 正交编码器状态序列 00→01→11→10→00，正转 +1、反转 −1、跳变两位为非法（D02-new-020）（补充：见「电机编码器与速度环场景的few-shot 与反例对照核对表」）
- **事实 8：** 控制周期 1 kHz 即每 1 ms 执行一次速度 PI、电流限幅与 PWM 更新（D02-new-020）（补充：见「电机编码器与速度环场景的few-shot 与反例对照核对表」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 3958/4095、Vref 3300 mV 换算约 3189 mV；PWM 周期 4958 tick、占空比 854‰ 对应比较值 4234（D02-new-020）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D02-new-020）（补充：见「电机编码器与速度环场景的few-shot 与反例对照核对表」）

## 场景拆解与适用边界：电机编码器与速度环场景的few-sh…（D02-new-020）

用「电机编码器与速度环场景的few-shot 与反例对照核对表」完成一次闭环交付，需要同时照顾参数正确、证据可追溯与权限可控；下面按这三点组织内容。

本页 few-shot-motor-encoder 强调证据层级：编译通过不等于测试通过，主机模型通过也不等于上板通过；涉及最小正常/边界/错误示例集合与期望输出；以电机编码器与速度环（STM32G4 TIM2… 的寄存器、时序或电气参数必须回到 STM32G4 参考手册 RM0440 核对并标注验证方式（D02-new-020）。

记录 D02-new-020 的复核提示：把 STM32G4 参考手册 RM0440 的章节号、本地命令输出与失败样本放进同一证据目录；涉及最小正常/边界/错误示例集合与期望输出；以电机编码器与速度环（STM32G4 TIM2… 的判断写清输入、预期、实测和差异，便于另一位工程师复现 few-shot-motor-encoder。

## 方法要点（8 条）（D02-new-020）

1. **范围与完成定义。** 在「电机编码器与速度环场景的few-shot 与反例对照核对表」开始前固定范围：对象是 STM32G4 TIM2 编码器/ADC / ESP32-S3 PCNT /…，验收以「正反转正交计数与索引脉冲，注入缺相/毛刺/超速溢出，记录阶跃响应超调与稳态误差；证据可追溯到需求编号与官方手册章节…」为唯一完成定义，超出部分记录到后续清单。记录 D02-new-020 的对象为 STM32G4 TIM2 编码器/ADC / ESP32-S3 PCNT /…，范围为电机编码器与速度环的规格、实现、测试与验收证据（D02-new-020）。
2. **输入证据与上下文。** 整理「电机编码器与速度环场景的few-shot 与反例对照核对表」输入时区分常驻规则、任务输入与按需证据三层：常驻层放 STM32G4 TIM2_CCMR/CCER/CNT/ARR 编码器模式；ESP32-S3 PCNT 计数与限值；RP2040 PIO 状态机；手册依据…，按需层只给与编码器 A/B/Z 相（3.3 V 推挽或开漏上拉）、H 桥 PWM/方向脚…；控制周期 1 kHz，编码器计数 100… 相关的片段，未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据全部排除。本页输入标识 few-shot-motor-encoder，来源锚点 STM32G4 参考手册 RM0440，禁止噪声未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 核对参数时同时记录数值、单位与测试条件：编码器 A/B/Z 相（3.3 V 推挽或开漏上拉）、H 桥 PWM/方向脚…；控制周期 1 kHz，编码器计数 100…；寄存器/配置项按 STM32G4 TIM2_CCMR/CCER/CNT/ARR 编码器模式；ESP32-S3 PCNT 计数与限值；RP2040 PIO 状态机；手册依据… 逐位确认复位值、只读属性与写 1 清除语义（补充：见「电机编码器与速度环场景的few-shot 与反例对照核对表」）。核验口径 D02-new-020：参数编码器 A/B/Z 相（3.3 V 推挽或开漏上拉）、H 桥 PWM/方向脚…；控制周期 1 kHz，编码器计数 100…；手册依据 STM32G4 RM0440 TIM2 与 ADC 章节；ESP-IDF ESP32-S3 PCNT 文档；RP2040 数据手册 PIO 章节…。
4. **执行步骤与复现。** 落地「电机编码器与速度环场景的few-shot 与反例对照核对表」的步骤是预检 → 最小改动 → `idf.py set-target esp32s3 && idf.py build` 验证 → 归档证据；`git diff --stat && git diff --check && idf.py…` 用来确认工作区干净与基线可复现，单步只改一个变量。步骤记录 D02-new-020：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 「电机编码器与速度环场景的few-shot 与反例对照核对表」的通过标准不是“能跑”，而是正反转正交计数与索引脉冲，注入缺相/毛刺/超速溢出，记录阶跃响应超调与稳态误差；证据可追溯到需求编号与官方手册章节… 可重复复现；涉及硬件时明确区分主机模型验证与上板验证，不得混写。通过标准（D02-new-020）：正反转正交计数与索引脉冲，注入缺相/毛刺/超速溢出，记录阶跃响应超调与稳态误差；证据可追溯到需求编号与官方手册章节…；证据形态规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（电机编码器与速度环）（补充：见「电机编码器与速度环场景的few-shot 与反例对照核对表」）。
6. **失败模式与纠偏。** 「电机编码器与速度环场景的few-shot 与反例对照核对表」的风险清单至少包含 AB 相序接反、计数溢出未处理、积分饱和、中断优先级抖动导致控制周期漂移；纠正方式是在最小复现中复现该风险、修复后补回归断言并保留失败日志。反例记录（D02-new-020）：AB 相序接反、计数溢出未处理、积分饱和、中断优先级抖动导致控制周期漂移；次级风险规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「电机编码器与速度环场景的few-shot 与反例对照核对表」）。
7. **权限数据与成本边界。** 数据侧注意：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；规则文件、提示词、提交信息与日志中不得出现密钥、令牌、未脱敏客户资料或整段固件镜像（补充：见「电机编码器与速度环场景的few-shot 与反例对照核对表」）。边界记录（D02-new-020）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径评审工时、回归测试时间与代理上下文 token 预算（D02-new-020）（补充：见「电机编码器与速度环场景的few-shot 与反例对照核对表」）。
8. **归档复查与迁移。** 跨芯片、SDK、模型或工具版本迁移前，重跑 `idf.py set-target esp32s3 && idf.py build` 与关键边界样例，确认验收标准逐条可执行，证据映射覆盖 100%，关键寄存器/时序按 STM32G4 TIM2 编码器/ADC / ESP32-S3… 未退化后再切换并保留回滚路径（补充：见「电机编码器与速度环场景的few-shot 与反例对照核对表」）。复查安排（D02-new-020）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 TIM2 与 ADC 章节；ESP-IDF ESP32-S3 PCNT 文档；RP2040 数据手册 PIO 章节…（补充：见「电机编码器与速度环场景的few-shot 与反例对照核对表」）。

### 任务书五件套与预算测算：电机编码器（D02-new-020）

```markdown
#  任务书模板（D02-new-020）：电机编码器与速度环场景的few-shot 与反例对照核对表
## 1. 目标（单句可验收）
- 场景：最小正常/边界/错误示例集合与期望输出；以 电机编码器与速度环（STM32G4 TIM2 编码器/ADC / ESP32-S3…
- 对象：STM32G4 TIM2 编码器/ADC / ESP32-S3 PCNT / RP2040 PIO / 电机编码器与速度环；仅允许修改驱动、测试与文档目录
## 2. 环境与事实来源
- 引脚与电气：编码器 A/B/Z 相（3.3 V 推挽或开漏上拉）、H 桥 PWM/方向脚、分流电阻电流采样通道
- 寄存器/外设：STM32G4 TIM2_CCMR/CCER/CNT/ARR 编码器模式；ESP32-S3 PCNT 计数与限值；RP2040 PIO 状态机
- 手册依据：STM32G4 RM0440 TIM2 与 ADC 章节；ESP-IDF ESP32-S3 PCNT 文档；RP2040 数据手册 PIO 章节（2026-12-16 核对）
## 3. 约束与禁止项
- 时序：控制周期 1 kHz，编码器计数 100 kHz，PID 输出斜率 ≤100/周期，速度环带宽按机械时间常数整定
- 禁止编造寄存器/API、禁止跳过测试、禁止密钥与未脱敏日志进入上下文
## 4. 验收标准（可执行）
- 运行 `idf.py set-target esp32s3 && idf.py build` 并保存退出码与日志
- 证据：正反转正交计数与索引脉冲，注入缺相/毛刺/超速溢出，记录阶跃响应超调与稳态误差
## 5. 交付物与格式
- unified diff + 命令输出 + 失败/修复记录 + 未验证项清单
```

### 上下文预算与反例对照（D02-new-020）

| 预算项 | 估算方式 | D02-new-020 参考值 |
| --- | --- | --- |
| 常驻规则 | 项目规范与禁止项按需加载 | 378 token |
| 任务书 | 五件套 + 验收命令 | 388 token |
| 证据片段 | 只放 20–40 行错误窗口或手册章节 | 1046 token |
| 输出预算 | diff + 测试摘要 | 470 token |
| 重试余量 | 预留 20% 防返工 | 20% |

| 维度 | 坏提示/反例 | 修复后的好提示 | 本页落点 |
| --- | --- | --- | --- |
| 目标 | “把电机编码器与速度环场景的few-shot… 改好” | 单一目标 + 允许目录 + 禁止项 + 验收命令 | D02-new-020 |
| 事实 | 粘贴整份旧手册或聊天截图 | 给 STM32G4 参考手册 RM0440 章节/版本：STM32G4 TIM2_CCMR/CCER/CNT/ARR… | D02-new-020 |
| 输出 | 只给自然语言描述 | 要求 unified diff 与可执行验收输出 | `idf.py set-target esp32s3 &&…` |
| 验证 | “应该没问题” | 断言：正反转正交计数与索引脉冲，注入缺相/毛刺/超速溢出… | 失败日志原样保留 |

## 风险与证据矩阵：电机编码器与速度环场景的few-sh…（D02-new-020）

| 检查维度 | 「电机编码器与速度环场景的few-shot…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D02-new-020） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D02-new-020） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D02-new-020） |
| 风险样例 | 是否覆盖 AB 相序接反、计数溢出未处理、积分饱和、中断优先级抖动导致控制周期… | 反例、日志或测试用例 | 记录 D02-new-020 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D02-new-020 |

## 反模式提醒（D02-new-020）

1. **误区（D02-new-020）：** 在「电机编码器与速度环场景的few-shot 与反例对照核对表」中把「最小正常/边界/错误示例集合与期望输出；以电机编码器与速度环…」当口号，没有写成可执行验收标准（D02-new-020）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过正反转正交计数与索引脉冲，注入缺相/毛刺/超速溢出，记录阶跃响应超调与稳态误差…，留档输出与未覆盖边界。
2. **误区（D02-new-020）：** 处理「电机编码器与速度环场景的few-shot 与反例对照核对表」时忽略 AB 相序接反、计数溢出未处理、积分饱和… 的触发条件，只按顺利路径测试（D02-new-020）；**纠正：** 为 D02-new-020 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D02-new-020）：** 撰写「电机编码器与速度环场景的few-shot 与反例对照核对表」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D02-new-020）；**纠正：** 回到 D02-new-020 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D02-new-020）：** 推进「电机编码器与速度环场景的few-shot 与反例对照核对表」时放任范围扩张、密钥进入上下文或无关文件被改写（D02-new-020）；**纠正：** 对 D02-new-020 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D02-new-020）：** 交付「电机编码器与速度环场景的few-shot 与反例对照核对表」时只记录成功结果，不保存失败尝试、耗时与成本口径（D02-new-020）；**纠正：** 为 D02-new-020 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 交付前自查（D02-new-020）

- [ ] 已写明「电机编码器与速度环场景的few-shot 与反例对照核对表」的范围、禁止项与完成定义（D02-new-020）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D02-new-020）（补充：见「电机编码器与速度环场景的few-shot 与反例对照核对表」）
- [ ] 已确认关键参数编码器 A/B/Z 相（3.3 V 推挽或开漏上拉）、H 桥 PWM/方向脚…… 与 STM32G4 TIM2 编码器/ADC /… 实际版本一致（D02-new-020）（补充：见「电机编码器与速度环场景的few-shot 与反例对照核对表」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D02-new-020）（补充：见「电机编码器与速度环场景的few-shot 与反例对照核对表」）
- [ ] 已为 AB 相序接反、计数溢出未处理、积分饱和… 准备失败注入或反例检查（D02-new-020）（补充：见「电机编码器与速度环场景的few-shot 与反例对照核对表」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D02-new-020）（补充：见「电机编码器与速度环场景的few-shot 与反例对照核对表」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D02-new-020）（补充：见「电机编码器与速度环场景的few-shot 与反例对照核对表」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D02-new-020）（补充：见「电机编码器与速度环场景的few-shot 与反例对照核对表」）

## 关联阅读（D02-new-020）

- 配套深化页：[r04-deepen-020-few-shot-motor-encoder-log-trim.md](r04-deepen-020-few-shot-motor-encoder-log-trim.md)
- 同模块关联：[r04-007-context-budget-pwm-deadtime.md](r04-007-context-budget-pwm-deadtime.md)
- 跨模块阅读 D05：[r04-001-adc-noise-repro.md](../d05-ai-debugging/r04-001-adc-noise-repro.md)（补充：见「电机编码器与速度环场景的few-shot 与反例对照核对表」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「电机编码器与速度环场景的few-shot 与反例对照核对表」）

## 来源与核验日期（D02-new-020）

以下来源用于「电机编码器与速度环场景的few-shot 与反例对照核对表」口径核对（记录 D02-new-020），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-020）（补充：见「电机编码器与速度环场景的few-shot 与反例对照核对表」）
- ESP-IDF ESP32-S3 PCNT 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/pcnt.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/pcnt.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-020）（补充：见「电机编码器与速度环场景的few-shot 与反例对照核对表」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-020）（补充：见「电机编码器与速度环场景的few-shot 与反例对照核对表」）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-020）（补充：见「电机编码器与速度环场景的few-shot 与反例对照核对表」）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-020）（补充：见「电机编码器与速度环场景的few-shot 与反例对照核对表」）

---

**上一篇**：[few-shot 与反例对照——面向锂电池充电与保护的可验收写法](./r04-019-few-shot-battery-charge.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[从结构化输出 schema到ADC 采样校准验收：ADC 采样与校准示例](./r04-021-structured-output-adc-sample.md)
