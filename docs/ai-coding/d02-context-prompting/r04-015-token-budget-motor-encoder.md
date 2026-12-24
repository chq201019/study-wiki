---
title: "token 预算测算：电机编码器与速度环场景实战"
description: "按输入输出与工具返回估算 token 并预留重试余量；以电机编码器与速度环（STM32G4 TIM2 编码器/ADC / ESP32-S3 PCNT / RP2040 PIO）为场景，给出任务书五件套、模板、反例与验收口径（核验日期 2026-12-16）。"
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

# token 预算测算：电机编码器与速度环场景实战

把「token 预算测算：电机编码器与速度环场景实战」当作一个可复跑的小工程来读：先固定版本和来源，再执行示例并用清单验收。本页记录 D02-new-015：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「正反转正交计数与索引脉冲，注入缺相/毛刺/超速溢出，记录阶跃响应超调与稳态误差…」，核验日期 2026-12-16。

## 本页事实锚点：token 预算测算：电机编码器与速…（D02-new-015）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 TIM2 编码器/ADC / ESP32-S3 PCNT / RP2040 PIO（电机编码器与速度环） · 记录 D02-new-015 |
| 主题焦点 | 按输入输出与工具返回估算 token 并预留重试余量；以电机编码器与速度环（STM32G4 TIM2 编码器/ADC / ESP32-S3 PCNT / RP2040 PIO）为场景，给出任务书五件套、模板… · 记录 D02-new-015 |
| 关键参数/锚点 | 编码器 A/B/Z 相（3.3 V 推挽或开漏上拉）、H 桥 PWM/方向脚…；控制周期 1 kHz，编码器计数 100 kHz，PID 输出斜率 ≤100/周期…；记录 D02-new-015 · 记录 D02-new-015 |
| 寄存器/事实/环境 | STM32G4 TIM2_CCMR/CCER/CNT/ARR 编码器模式；ESP32-S3 PCNT 计数与限值；RP2040 PIO 状态机；手册依据：STM32G4 RM0440 TIM2 与 ADC 章节；ESP-IDF ESP32-S3 PCNT 文档；RP2040 数据手册 PIO 章节 · 记录 D02-new-015 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D02-new-015 |
| 验收指标 | 正反转正交计数与索引脉冲，注入缺相/毛刺/超速溢出，记录阶跃响应超调与稳态误差；证据可追溯到需求编号与官方手册章节（D02-new-015） · 记录 D02-new-015 |
| 适用版本/核验日期 | STM32G4 RM0440 TIM2 与 ADC 章节；ESP-IDF ESP32-S3 PCNT 文档；RP2040 数据手册 PIO 章节；核验日期 2026-12-16（D02-new-015）；核验日期：2026-12-16 · 记录 D02-new-015 |

## 可核验事实清单（D02-new-015）

- **事实 1：** RP2040 PIO 可编程状态机可采样正交编码器并输出计数或方向（D02-new-015）（补充：见「token 预算测算：电机编码器与速度环场景实战」）
- **事实 2：** 正交编码器状态序列 00→01→11→10→00，正转 +1、反转 −1、跳变两位为非法（D02-new-015）（补充：见「token 预算测算：电机编码器与速度环场景实战」）
- **事实 3：** 控制周期 1 kHz 即每 1 ms 执行一次速度 PI、电流限幅与 PWM 更新（D02-new-015）（补充：见「token 预算测算：电机编码器与速度环场景实战」）
- **事实 4：** 编码器计数示例 100 kHz 对应 1 ms 内最多 100 个边沿，可用于测速分辨率估算（D02-new-015）（补充：见「token 预算测算：电机编码器与速度环场景实战」）
- **事实 5：** PID 输出斜率限制示例每周期 ≤100‰，抑制电机冲击电流与机械振动（D02-new-015）（补充：见「token 预算测算：电机编码器与速度环场景实战」）
- **事实 6：** 索引 Z 相用于零位校准，采样需滤波并结合方向状态判定（D02-new-015）（补充：见「token 预算测算：电机编码器与速度环场景实战」）
- **事实 7：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、ESP-IDF v5.x PCNT 文档与 RP2040 数据手册（D02-new-015）（补充：见「token 预算测算：电机编码器与速度环场景实战」）
- **事实 8：** STM32G4 TIM2 支持编码器接口模式，CC1/CC2 映射 A/B 相，CNT 随正交边沿计数（D02-new-015）（补充：见「token 预算测算：电机编码器与速度环场景实战」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 3473/4095、Vref 3300 mV 换算约 2798 mV；PWM 周期 4473 tick、占空比 369‰ 对应比较值 1651（D02-new-015）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D02-new-015）（补充：见「token 预算测算：电机编码器与速度环场景实战」）

## 场景拆解与适用边界：token 预算测算：电机编码器与速…（D02-new-015）

「token 预算测算：电机编码器与速度环场景实战」面向需要交付结果的读者：读完应能说清对象 STM32G4 TIM2 编码器/ADC / ESP32-S3 PCNT /…、关键参数编码器 A/B/Z 相（3.3 V 推挽或开漏上拉）、H 桥 PWM/方向脚…；控制周期 1 kHz，编码器计数 100… 与如何证明结果正确。

从风险控制看，AB 相序接反、计数溢出未处理、积分饱和、中断优先级抖动导致控制周期漂移必须前置检查；同时要防止规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「token 预算测算：电机编码器与速度环场景实战」）。建议把两项写成失败注入或反例，并在 idf.py set-target esp32s3 && idf.py build 的复验记录中附上原始输出与结论（D02-new-015）（补充：见「token 预算测算：电机编码器与速度环场景实战」）。

页面 D02-new-015 的算例只用于说明口径：本页算例（示例条件，非实测）：12 位原始码 3473/4095、Vref 3300 mV → 2798 mV；周期 4473 tick、占空比 369‰ → 比较值 1651；3673 mA 经 33 mΩ 检流 → 1212 mV；输入 1773 token、输出 973 token 按 0.30/1.20 美元每百万 token 估算 \$0.0017。；涉及硬件实测值时需补充仪器型号、量程、环境与原始波形，不得把示例计算冒充台架实测（补充：见「token 预算测算：电机编码器与速度环场景实战」）。

## 核心操作要点（D02-new-015）

1. **范围与完成定义。** 「token 预算测算：电机编码器与速度环场景实战」的第一项约束是写清目标与禁止项：只围绕按输入输出与工具返回估算 token 并预留重试余量；以电机编码器与速度环（STM32G4… 交付可复查改动，任何范围外优化另开任务并留存基线。记录 D02-new-015 的对象为 STM32G4 TIM2 编码器/ADC / ESP32-S3 PCNT /…，范围为电机编码器与速度环的规格、实现、测试与验收证据（D02-new-015）。
2. **输入证据与上下文。** 把 STM32G4 参考手册 RM0440 的官方章节与本地命令输出放在同一证据目录，按 STM32G4 TIM2 编码器/ADC / ESP32-S3 PCNT /… 的版本过滤；与按输入输出与工具返回估算 token 并预留重试余量；以电机编码器与速度环（STM32G4… 无关的长日志先裁剪成带路径的索引。本页输入标识 token-budget-motor-encoder，来源锚点 STM32G4 参考手册 RM0440，禁止噪声未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 把「token 预算测算：电机编码器与速度环场景实战」的易变事实（价格、版本、寄存器、API、库行为）全部标注核验日期 2026-12-16 与适用版本，禁止把某一时点信息写成永久结论。核验口径 D02-new-015：参数编码器 A/B/Z 相（3.3 V 推挽或开漏上拉）、H 桥 PWM/方向脚…；控制周期 1 kHz，编码器计数 100…；手册依据 STM32G4 RM0440 TIM2 与 ADC 章节；ESP-IDF ESP32-S3 PCNT 文档；RP2040 数据手册 PIO 章节…。
4. **执行步骤与复现。** 把复现命令写成脚本并固定顺序：`git diff --stat && git diff --check && idf.py…` 采集基线，修改后执行 `idf.py set-target esp32s3 && idf.py build` 比较修复前后输出，失败则回退到上一可复现点（补充：见「token 预算测算：电机编码器与速度环场景实战」）。步骤记录 D02-new-015：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 「token 预算测算：电机编码器与速度环场景实战」的通过标准不是“能跑”，而是正反转正交计数与索引脉冲，注入缺相/毛刺/超速溢出，记录阶跃响应超调与稳态误差；证据可追溯到需求编号与官方手册章节… 可重复复现；涉及硬件时明确区分主机模型验证与上板验证，不得混写。通过标准（D02-new-015）：正反转正交计数与索引脉冲，注入缺相/毛刺/超速溢出，记录阶跃响应超调与稳态误差；证据可追溯到需求编号与官方手册章节…；证据形态规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（电机编码器与速度环）（补充：见「token 预算测算：电机编码器与速度环场景实战」）。
6. **失败模式与纠偏。** 反例排查从规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件开始：若只保留成功日志、删测试或关闭警告换取“变绿”，立即恢复现场并回到 STM32G4 参考手册 RM0440 核对版本（补充：见「token 预算测算：电机编码器与速度环场景实战」）。反例记录（D02-new-015）：AB 相序接反、计数溢出未处理、积分饱和、中断优先级抖动导致控制周期漂移；次级风险规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「token 预算测算：电机编码器与速度环场景实战」）。
7. **权限数据与成本边界。** 成本口径按评审工时、回归测试时间与代理上下文 token 预算（D02-new-015） 记录；调用量或工时超限时先压缩上下文、缩小任务或切换更小模型，而不是无上限重试（补充：见「token 预算测算：电机编码器与速度环场景实战」）。边界记录（D02-new-015）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径评审工时、回归测试时间与代理上下文 token 预算（D02-new-015）（补充：见「token 预算测算：电机编码器与速度环场景实战」）。
8. **归档复查与迁移。** 交付后写清「token 预算测算：电机编码器与速度环场景实战」的适用边界、按输入输出与工具返回估算 token 并预留重试余量；以电机编码器与速度环（STM32G4… 的遗留项与下次复查日期，把有效做法回写团队模板与检查清单。复查安排（D02-new-015）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 TIM2 与 ADC 章节；ESP-IDF ESP32-S3 PCNT 文档；RP2040 数据手册 PIO 章节…（补充：见「token 预算测算：电机编码器与速度环场景实战」）。

### 任务书五件套与预算测算：电机编码器（D02-new-015）

```markdown
#  任务书模板（D02-new-015）：token 预算测算：电机编码器与速度环场景实战
## 1. 目标（单句可验收）
- 场景：按输入输出与工具返回估算 token 并预留重试余量；以 电机编码器与速度环（STM32G4 TIM2 编码器/ADC /…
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

### 上下文预算与反例对照（D02-new-015）

| 预算项 | 估算方式 | D02-new-015 参考值 |
| --- | --- | --- |
| 常驻规则 | 项目规范与禁止项按需加载 | 373 token |
| 任务书 | 五件套 + 验收命令 | 353 token |
| 证据片段 | 只放 20–40 行错误窗口或手册章节 | 1011 token |
| 输出预算 | diff + 测试摘要 | 445 token |
| 重试余量 | 预留 20% 防返工 | 20% |

| 维度 | 坏提示/反例 | 修复后的好提示 | 本页落点 |
| --- | --- | --- | --- |
| 目标 | “把 token 预算测算：电机编码器与速度环场景实战改好” | 单一目标 + 允许目录 + 禁止项 + 验收命令 | D02-new-015 |
| 事实 | 粘贴整份旧手册或聊天截图 | 给 STM32G4 参考手册 RM0440 章节/版本：STM32G4 TIM2_CCMR/CCER/CNT/ARR… | D02-new-015 |
| 输出 | 只给自然语言描述 | 要求 unified diff 与可执行验收输出 | `idf.py set-target esp32s3 &&…` |
| 验证 | “应该没问题” | 断言：正反转正交计数与索引脉冲，注入缺相/毛刺/超速溢出… | 失败日志原样保留 |

## 判定矩阵与证据：token 预算测算：电机编码器与速…（D02-new-015）

| 检查维度 | 「token 预算测算：电机编码器与速度环场景实战」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D02-new-015） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D02-new-015） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D02-new-015） |
| 风险样例 | 是否覆盖 AB 相序接反、计数溢出未处理、积分饱和、中断优先级抖动导致控制周期… | 反例、日志或测试用例 | 记录 D02-new-015 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D02-new-015 |

## 反模式提醒（D02-new-015）

1. **误区（D02-new-015）：** 在「token 预算测算：电机编码器与速度环场景实战」中把「按输入输出与工具返回估算 token 并预留重试余量；以电机编码器与速度环…」当口号，没有写成可执行验收标准（D02-new-015）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过正反转正交计数与索引脉冲，注入缺相/毛刺/超速溢出，记录阶跃响应超调与稳态误差…，留档输出与未覆盖边界。
2. **误区（D02-new-015）：** 处理「token 预算测算：电机编码器与速度环场景实战」时忽略 AB 相序接反、计数溢出未处理、积分饱和… 的触发条件，只按顺利路径测试（D02-new-015）；**纠正：** 为 D02-new-015 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D02-new-015）：** 撰写「token 预算测算：电机编码器与速度环场景实战」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D02-new-015）；**纠正：** 回到 D02-new-015 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D02-new-015）：** 推进「token 预算测算：电机编码器与速度环场景实战」时放任范围扩张、密钥进入上下文或无关文件被改写（D02-new-015）；**纠正：** 对 D02-new-015 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D02-new-015）：** 交付「token 预算测算：电机编码器与速度环场景实战」时只记录成功结果，不保存失败尝试、耗时与成本口径（D02-new-015）；**纠正：** 为 D02-new-015 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 自查清单（D02-new-015）

- [ ] 已写明「token 预算测算：电机编码器与速度环场景实战」的范围、禁止项与完成定义（D02-new-015）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D02-new-015）（补充：见「token 预算测算：电机编码器与速度环场景实战」）
- [ ] 已确认关键参数编码器 A/B/Z 相（3.3 V 推挽或开漏上拉）、H 桥 PWM/方向脚…… 与 STM32G4 TIM2 编码器/ADC /… 实际版本一致（D02-new-015）（补充：见「token 预算测算：电机编码器与速度环场景实战」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D02-new-015）（补充：见「token 预算测算：电机编码器与速度环场景实战」）
- [ ] 已为 AB 相序接反、计数溢出未处理、积分饱和… 准备失败注入或反例检查（D02-new-015）（补充：见「token 预算测算：电机编码器与速度环场景实战」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D02-new-015）（补充：见「token 预算测算：电机编码器与速度环场景实战」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D02-new-015）（补充：见「token 预算测算：电机编码器与速度环场景实战」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D02-new-015）（补充：见「token 预算测算：电机编码器与速度环场景实战」）

## 关联页面（D02-new-015）

- 配套深化页：[r04-deepen-015-token-budget-motor-encoder-clarify-coldstart.md](r04-deepen-015-token-budget-motor-encoder-clarify-coldstart.md)
- 同模块关联：[r04-027-injection-accept-pwm-deadtime.md](r04-027-injection-accept-pwm-deadtime.md)
- 跨模块阅读 D05：[r04-001-adc-noise-repro.md](../d05-ai-debugging/r04-001-adc-noise-repro.md)（补充：见「token 预算测算：电机编码器与速度环场景实战」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「token 预算测算：电机编码器与速度环场景实战」）

## 来源与核验日期（D02-new-015）

以下来源用于「token 预算测算：电机编码器与速度环场景实战」口径核对（记录 D02-new-015），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-015）（补充：见「token 预算测算：电机编码器与速度环场景实战」）
- ESP-IDF ESP32-S3 PCNT 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/pcnt.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/pcnt.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-015）（补充：见「token 预算测算：电机编码器与速度环场景实战」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-015）（补充：见「token 预算测算：电机编码器与速度环场景实战」）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-015）（补充：见「token 预算测算：电机编码器与速度环场景实战」）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-015）（补充：见「token 预算测算：电机编码器与速度环场景实战」）

---

**上一篇**：[从token 预算测算到电池充电验收：锂电池充电与保护示例](./r04-014-token-budget-battery-charge.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[围绕ADC 采样与校准的few-shot 与反例对照写法](./r04-016-few-shot-adc-sample.md)
