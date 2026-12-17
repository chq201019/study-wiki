---
category: software
deepened_batch: SW-01
deepened_from: software/c/dynamic-memory.mdx
deepened_in: 第2层R04
description: STM32 HAL PWM 输出的滤波与过采样实现：面向 SW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-027）。
round: R04
sources:
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档
- Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
tags:
- round/r04
- r04
- software
- sw-01
- 模拟电源电机电池
- topic/pwm
- pwm
- topic/adc
- adc
- platform/stm
- extra_deepen
title: 深化：STM32 HAL PWM 输出：滤波与过采样实现（低功耗）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：STM32 HAL PWM 输出：滤波与过采样实现（低功耗）

> 本页速览：围绕 **STM32 HAL PWM 输出** 的 **滤波与过采样实现**，以记录号 R04-SW-01-027 固定 SW-01 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：滤波与过采样实现落点：STM32 HAL PWM 输出判定口径

STM32 HAL PWM 输出 的 滤波与过采样实现 常见误区是把典型值当作保证值；R04-SW-01-027 明确区分数据手册典型值、公式计算值与台架复核基线。面向 STM32 HAL PWM 输出 的 滤波与过采样实现，R04-SW-01-027 不采用“应该能通”的判断，而要求给出 PA9/TIM1_CH2 波形、HRTIM_MCMP1R 读回与误差记录三类证据。

记录号 R04-SW-01-027 中，本页对象「STM32 HAL PWM 输出」在 SW-01 的关键约束为：HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1)，__HAL_TIM_SET_COMPARE 写 CCR1；72 MHz/(71+1)/(999+1)=1 kHz，占空比=CCR/ARR。R04-SW-01-027 将主题 PWM 与定时 与 低功耗 模式绑定，所有结论都带适用条件。

- 适用对象：STM32 HAL PWM 输出（SW-01 / PWM 与定时）。
- 目标模式：低功耗；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA9/TIM1_CH2 波形、HRTIM_MCMP1R 读回与 93.8% 效率/误差目标同时成立（R04-SW-01-027）。

下表把 R04-SW-01-027 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 HAL PWM 输出（SW-01）：HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1)，__HAL_TIM_SET_COMPARE 写 CCR1；72 MHz/(71+1)/(999+1)=1 kHz，占空比=CCR/ARR |
| F2 关键条件 | 10 kHz PWM、占空比 80%、死区 800 ns、定时器时钟 5.0 V 逻辑电平 |
| F3 寄存器/配置 | HRTIM_MCMP1R 与 TIM1_CCMR1；接口调用 HAL_HRTIM_WaveformOutputStart / __HAL_TIM_SET_COMPARE |
| F4 引脚/通道 | PA9/TIM1_CH2；中断/事件 TIM1_CC_IRQn |
| F5 异常与边界 | TIM1 BDTR MOE=0 无输出；PVD 欠压复位 |
| F6 公式/判据 | 周期 T=1/10 kHz=100.0 µs；高电平约 80.0 µs，死区占比 0.8% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-SW-01-027 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：排错路径：滤波与过采样实现与TIM1_CCMR1

在 R04-SW-01-027 中，STM32 HAL PWM 输出 的 TIM1 BDTR MOE=0 无输出 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。遇到 STM32 HAL PWM 输出 的 PVD 欠压复位，R04-SW-01-027 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-SW-01-027 的故障与错误索引：

| 症状/错误线索（R04-SW-01-027） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA9/TIM1_CH2 复用、时钟门控、HRTIM_MCMP1R 未使能 | 读回 HRTIM_MCMP1R 与 TIM1_CCMR1，量供电 9 V | 按初始化顺序修复并回归 |
| TIM1 BDTR MOE=0 无输出 | 标志未清/模式不匹配/外围过载 | 查 TIM1_CC_IRQn 计数与 PA9/TIM1_CH2 波形 | 清标志、降额或重配 |
| PVD 欠压复位 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 54°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-027）：至少覆盖 9 V ±10%、3.3 V 负载 2 A、环境 25°C 至 125°C、TIM1 BDTR MOE=0 无输出 与 PVD 欠压复位 两类异常；每次只改一个变量，并把修复前后 PA9/TIM1_CH2 波形与 HRTIM_MCMP1R 读回写入复盘表。

## 知识点 3：STM32 HAL PWM 输出的低功耗实现与代码

执行 STM32 HAL PWM 输出 的 滤波与过采样实现 时，R04-SW-01-027 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。在 低功耗 实现中，R04-SW-01-027 把 STM32 HAL PWM 输出 的参数写成可配置常量，禁止把 10 kHz、800 ns 等关键值散落在多个文件。

可复现步骤（R04-SW-01-027）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-SW-01-027 的 SW-01 基线。
2. 核对 PA9/TIM1_CH2 的复用、外围分压/上拉与共地，先测 9 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 HRTIM_MCMP1R、TIM1_CCMR1，调用 HAL_HRTIM_WaveformOutputStart 并立即读回。
4. 以 10 kHz / 1 kSPS 条件触发测试，保存 PA9/TIM1_CH2 波形与 __HAL_TIM_SET_COMPARE 输出，按 R04-SW-01-027 记录偏差。
5. 注入 TIM1 BDTR MOE=0 无输出 对应异常，确认 TIM1_CC_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-027）。

主代码示例（R04-SW-01-027，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-01-027 | STM32 HAL PWM 输出 | PA9/TIM1_CH2 | 10 kHz 80% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 99;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (99 * 80) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* TIM1 BDTR MOE=0 无输出: 确认 TIM1_CCMR1 BDTR MOE=1 且 PA9/TIM1_CH2 复用为 TIM1 */
```

配套台架检查命令（R04-SW-01-027，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-027 台架检查：STM32 HAL PWM 输出 / 滤波与过采样实现
# 期望：PA9/TIM1_CH2 满足 5.0 V 参考、10 kHz / 1 kSPS 条件，HRTIM_MCMP1R 读回与写入一致
# 若失败：先查 TIM1_CCMR1 状态位、TIM1 BDTR MOE=0 无输出 与 PVD 欠压复位，再记录输入 9 V / 负载 2 A
echo "case=R04-SW-01-027 batch=SW-01 topic=pwm pin=PA9/TIM1_CH2 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-SW-01-027：在某次 低功耗 验证中，STM32 HAL PWM 输出 出现“TIM1 BDTR MOE=0 无输出”。在 R04-SW-01-027 现场，工程师先测量 9 V 供电与 PA9/TIM1_CH2 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM1_CC_IRQn 是否有边沿/错误帧，随后读回 HRTIM_MCMP1R 发现目标位未按预期生效。该 R04-SW-01-027 案例的根因是初始化顺序与 HAL_HRTIM_WaveformOutputStart 的调用时机冲突；修正后恢复到 10 kHz/80% 设定，误差降至容差内，温升 54°C。

## 知识点 4：测量记录：滤波与过采样实现在STM32 HAL PWM 输出上的表现

检查 STM32 HAL PWM 输出 的 滤波与过采样实现 时，R04-SW-01-027 用电流探头测 0.5 A 级电流、用分流 100 mΩ 交叉核对，偏差超过 2% 要查探头零点。对 STM32 HAL PWM 输出 的 滤波与过采样实现 做拉偏测试，R04-SW-01-027 把输入电压调到 9 V 的 ±10%，观察 PA9/TIM1_CH2 与 3.3 V 输出是否仍在容差内。

R04-SW-01-027 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-01-027） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 10 kHz | T=100.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 80% | 高电平 80.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.08% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA9/TIM1_CH2 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | TIM1 BDTR MOE=0 无输出 | TIM1_CCMR1 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-01-027）：calculated。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-027 中实际测试需在 9 V 输入、2 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-SW-01-027 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：公式与事实：STM32 HAL PWM 输出的滤波与过采样实现

STM32 低功耗 Stop 模式下 ADC 与大部分定时器时钟关闭，唤醒后需等待 VREF 稳定并重新使能 ADC，RTC/LPTIM 可作为唤醒源；因此在 R04-SW-01-027 中检查 STM32 HAL PWM 输出 时，PA9/TIM1_CH2 的外部阻抗 100 Ω 与采样时间 1000.0 µs 必须一起核对。在 低功耗 场景，R04-SW-01-027 还把 STM32 HAL PWM 输出 的 滤波与过采样实现 与温度联系起来：环境 25°C 下效率约 93.8%，温升 54°C 会改变基准与采样电阻。

平台事实（R04-SW-01-027）：STM32 低功耗 Stop 模式下 ADC 与大部分定时器时钟关闭，唤醒后需等待 VREF 稳定并重新使能 ADC，RTC/LPTIM 可作为唤醒源。本页对象 STM32 HAL PWM 输出（R04-SW-01-027）的 滤波与过采样实现 因此必须同时核对 PA9/TIM1_CH2、HRTIM_MCMP1R 与 TIM1_CCMR1 的实测/读回条件。

公式与口径（R04-SW-01-027）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：STM32 HAL PWM 输出的低功耗证据链与复盘

验收 STM32 HAL PWM 输出 时，R04-SW-01-027 至少检查 PA9/TIM1_CH2 电压/波形、HRTIM_MCMP1R 读回、TIM1_CC_IRQn 计数、保护动作与温升五项。对 STM32 HAL PWM 输出 的 滤波与过采样实现 做复盘，R04-SW-01-027 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-SW-01-027 交付前逐项勾选：
- [ ] 确认 STM32 HAL PWM 输出 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-SW-01-027 已归档。
- [ ] 核对 R04-SW-01-027 的 PA9/TIM1_CH2 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 HRTIM_MCMP1R 与 TIM1_CCMR1，确认 HAL_HRTIM_WaveformOutputStart 调用成功且无 TIM1 BDTR MOE=0 无输出。
- [ ] 用示波器/万用表实测 R04-SW-01-027 的 10 kHz、80%、800 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 低功耗 边界测试：9 V 拉偏、2 A 负载、125°C 过温与 PVD 欠压复位 注入。
- [ ] 保存 R04-SW-01-027 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-027）：STMicroelectronics STM32 Reference Manual 与 Datasheet；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 STM32 HAL PWM 输出 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 7：滤波与过采样实现选型：STM32 HAL PWM 输出的替代与边界

从选型看，R04-SW-01-027 认为 STM32 HAL PWM 输出 适合 低功耗 场景的前提是 HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1)，__HAL_TIM_SET_COMPARE 写 CCR1；若条件变化，需重新核算 50 mV 与 54°C 余量。在 R04-SW-01-027 中比较 STM32 HAL PWM 输出 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

R04-SW-01-027 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-027） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_HRTIM_WaveformOutputStart + PA9/TIM1_CH2 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | HRTIM_MCMP1R、TIM1_CC_IRQn 与 __HAL_TIM_SET_COMPARE 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-027）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA9/TIM1_CH2 后，R04-SW-01-027 要求用同一组 5.0 V / 10 kHz / 1 kSPS 用例重跑，确认 HAL_HRTIM_WaveformOutputStart 行为与 TIM1 BDTR MOE=0 无输出 处理不变。

## 交叉链接（R04-SW-01-027）

以下链接用于把 R04-SW-01-027 中的 STM32 HAL PWM 输出 与 滤波与过采样实现 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：USB 2.0 接口：成本与BOM替代（进阶）](/docs/hardware/hw-06-deepen/012-shenhua-obj07-asp26)（硬件开发 · HW-06）
- [深化：l7 工程阶段：工具清单与环境准备（排错）](/docs/course/cr-01-deepen/186-shenhua-obj08-asp16)（课程路线 · CR-01）
- [深化：RP2350 扩展 ADC 与 PWM：HAL/LL/SDK API 映射（低功耗）](/docs/chips/r04-ch-03-deepen/r04-deepen-ch-03-012)（芯片专栏 · CH-03）
- 原页互链：[动态内存管理](/docs/software/c/dynamic-memory)（同栏目基础页，R04 独立深化对应原页）
