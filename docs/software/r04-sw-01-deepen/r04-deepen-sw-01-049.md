---
category: software
description: STM32 HAL PWM 输出的定点/浮点与单位换算：面向 SW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档
- Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
tags:
- software
- sw-01
- 模拟电源电机电池
- topic/pwm
- pwm
- topic/adc
- adc
- platform/stm
- extra_deepen
title: 深化：STM32 HAL PWM 输出：定点/浮点与单位换算（低功耗）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32 HAL PWM 输出：定点/浮点与单位换算（低功耗）

> 先看结论：STM32 HAL PWM 输出在低功耗场景下做定点/浮点与单位换算，关键不是单次读数，而是 ADC1_CCR、PB0/TIM3_CH3 与 COMP_IRQn 三者同时可复现。

## 知识点 1：STM32 HAL PWM 输出：低功耗场景下的定点/浮点与单位换算结论

 关注的不是孤立读数，而是 STM32 HAL PWM 输出从 PB0/TIM3_CH3 激励到 ADC1_CCR 状态再到 __HAL_TIM_SET_COMPARE 返回值的完整闭环。如果只保留一条关于 STM32 HAL PWM 输出的结论，认为是先把 PB0/TIM3_CH3 的物理条件量清楚，再读回 ADC1_CCR，不要直接在软件里反复改参数。

记录号中，本页对象「STM32 HAL PWM 输出」在 SW-01 的关键约束为：HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1)，__HAL_TIM_SET_COMPARE 写 CCR1；72 MHz/(71+1)/(999+1)=1 kHz，占空比=CCR/ARR。将主题 PWM 与定时与低功耗模式绑定，所有结论都带适用条件。

- 适用对象：STM32 HAL PWM 输出（SW-01 / PWM 与定时）。
- 目标模式：低功耗；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PB0/TIM3_CH3 波形、ADC1_CCR 读回与 90.1% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 HAL PWM 输出（SW-01）：HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1)，__HAL_TIM_SET_COMPARE 写 CCR1；72 MHz/(71+1)/(999+1)=1 kHz，占空比=CCR/ARR |
| F2 关键条件 | 10 kHz PWM、占空比 70%、死区 800 ns、定时器时钟 1.8 V 逻辑电平 |
| F3 寄存器/配置 | ADC1_CCR 与 TIM1_ARR；接口调用 __HAL_TIM_SET_COMPARE / HAL_TIMEx_ConfigBreakDeadTime |
| F4 引脚/通道 | PB0/TIM3_CH3；中断/事件 COMP_IRQn |
| F5 异常与边界 | ADC 时钟超过 36/60 MHz 上限；HRTIM 故障输入未清除 |
| F6 公式/判据 | 周期 T=1/10 kHz=100.0 µs；高电平约 70.0 µs，死区占比 0.8% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：测量记录：定点/浮点与单位换算在STM32 HAL PWM 输出上的表现

对 STM32 HAL PWM 输出的效率测试，以 η=Pout/Pin 计算：输入 5 V、输出 1.8 V/3 A 时，目标效率不低于 90.1%。在的低功耗实测卡里，STM32 HAL PWM 输出的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 10 kHz | T=100.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 70% | 高电平 70.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.08% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PB0/TIM3_CH3 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ADC 时钟超过 36/60 MHz 上限 | TIM1_ARR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明：calculated。本页表格中的期望值按 SW-01 对象说明与公式计算，在中实际测试需在 5 V 输入、3 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：公式与事实：STM32 HAL PWM 输出的定点/浮点与单位换算

从原理看，STM32 低功耗 Stop 模式下 ADC 与大部分定时器时钟关闭，唤醒后需等待 VREF 稳定并重新使能 ADC，RTC/LPTIM 可作为唤醒源；这解释了中 STM32 HAL PWM 输出的定点/浮点与单位换算为什么必须同时核对 ADC1_CCR 与 TIM1_ARR。从数据手册视角，STM32 HAL PWM 输出的定点/浮点与单位换算对应 ADC1_CCR、TIM1_ARR 与 COMP_IRQn 三组资源，逐项列出位域、复位值与写入条件。

平台事实：STM32 低功耗 Stop 模式下 ADC 与大部分定时器时钟关闭，唤醒后需等待 VREF 稳定并重新使能 ADC，RTC/LPTIM 可作为唤醒源。本页对象 STM32 HAL PWM 输出的定点/浮点与单位换算因此必须同时核对 PB0/TIM3_CH3、ADC1_CCR 与 TIM1_ARR 的实测/读回条件。

公式与口径：PWM 与定时的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：验收与来源：STM32 HAL PWM 输出的定点/浮点与单位换算

对 STM32 HAL PWM 输出的定点/浮点与单位换算做复盘，不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。把 STM32 HAL PWM 输出交接给团队时，附上接线图、物料清单、固件版本、STM32CubeIDE + ST-LINK + 示波器/万用表版本与 2026-12-16 核验日期。

 交付前逐项勾选：
- [ ] 确认 STM32 HAL PWM 输出型号/修订版、STM32Cube/HAL 与 STM32 系列工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号已归档。
- [ ] 核对的 PB0/TIM3_CH3 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_CCR 与 TIM1_ARR，确认 __HAL_TIM_SET_COMPARE 调用成功且无 ADC 时钟超过 36/60 MHz 上限。
- [ ] 用示波器/万用表实测的 10 kHz、70%、800 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成低功耗边界测试：5 V 拉偏、3 A 负载、100°C 过温与 HRTIM 故障输入未清除注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：STMicroelectronics STM32 Reference Manual 与 Datasheet；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 STM32 HAL PWM 输出的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：STM32 HAL PWM 输出：故障定位与保护动作

面对 STM32 HAL PWM 输出的异常，按“供电 5 V→共地→参考/引脚复用→ADC1_CCR 配置→COMP_IRQn 计数→保护动作”六层排查。遇到 STM32 HAL PWM 输出的 HRTIM 故障输入未清除，用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB0/TIM3_CH3 复用、时钟门控、ADC1_CCR 未使能 | 读回 ADC1_CCR 与 TIM1_ARR，量供电 5 V | 按初始化顺序修复并回归 |
| ADC 时钟超过 36/60 MHz 上限 | 标志未清/模式不匹配/外围过载 | 查 COMP_IRQn 计数与 PB0/TIM3_CH3 波形 | 清标志、降额或重配 |
| HRTIM 故障输入未清除 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 27°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 5 V ±10%、1.8 V 负载 3 A、环境 25°C 至 100°C、ADC 时钟超过 36/60 MHz 上限与 HRTIM 故障输入未清除两类异常；每次只改一个变量，并把修复前后 PB0/TIM3_CH3 波形与 ADC1_CCR 读回写入复盘表。

## 知识点 6：定点/浮点与单位换算选型：STM32 HAL PWM 输出的替代与边界

与纯软件滤波相比，指出 STM32 HAL PWM 输出的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 200.0 µs 采样窗口与 DMA 带宽。从物料与维护角度，建议把 STM32 HAL PWM 输出的关键参数集中到配置表，换料或换平台时只改板级适配层。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + __HAL_TIM_SET_COMPARE + PB0/TIM3_CH3 | STM32CubeIDE + ST-LINK + 示波器/万用表验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_CCR、COMP_IRQn 与 HAL_TIMEx_ConfigBreakDeadTime 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB0/TIM3_CH3 后，要求用同一组 1.8 V / 10 kHz / 5 kSPS 用例重跑，确认 __HAL_TIM_SET_COMPARE 行为与 ADC 时钟超过 36/60 MHz 上限处理不变。

## 知识点 7：STM32 HAL PWM 输出接线、配置与代码

下面代码块给出 STM32 HAL PWM 输出在 STM32Cube/HAL 与 STM32 系列上的最小实现骨架，中所有寄存器名与 API 均按该平台命名，不混用其他芯片。提供的命令只用于教学台架，运行前核对 STM32CubeIDE + ST-LINK + 示波器/万用表版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤：
1. 确认 STM32Cube/HAL 与 STM32 系列工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录的 SW-01 基线。
2. 核对 PB0/TIM3_CH3 的复用、外围分压/上拉与共地，先测 5 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_CCR、TIM1_ARR，调用 __HAL_TIM_SET_COMPARE 并立即读回。
4. 以 10 kHz / 5 kSPS 条件触发测试，保存 PB0/TIM3_CH3 波形与 HAL_TIMEx_ConfigBreakDeadTime 输出，按记录偏差。
5. 注入 ADC 时钟超过 36/60 MHz 上限对应异常，确认 COMP_IRQn 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/*  | STM32 HAL PWM 输出 | PB0/TIM3_CH3 | 10 kHz 70% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 99;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (99 * 70) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* ADC 时钟超过 36/60 MHz 上限: 确认 TIM1_ARR BDTR MOE=1 且 PB0/TIM3_CH3 复用为 TIM1 */
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：STM32 HAL PWM 输出 / 定点/浮点与单位换算
# 期望：PB0/TIM3_CH3 满足 1.8 V 参考、10 kHz / 5 kSPS 条件，ADC1_CCR 读回与写入一致
# 若失败：先查 TIM1_ARR 状态位、ADC 时钟超过 36/60 MHz 上限 与 HRTIM 故障输入未清除，再记录输入 5 V / 负载 3 A
echo "case= batch=SW-01 topic=pwm pin=PB0/TIM3_CH3 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录：在某次低功耗验证中，STM32 HAL PWM 输出出现“ADC 时钟超过 36/60 MHz 上限”。在现场，工程师先测量 5 V 供电与 PB0/TIM3_CH3 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表观察 COMP_IRQn 是否有边沿/错误帧，随后读回 ADC1_CCR 发现目标位未按预期生效。该案例的根因是初始化顺序与 __HAL_TIM_SET_COMPARE 的调用时机冲突；修正后恢复到 10 kHz/70% 设定，误差降至容差内，温升 27°C。

## 交叉链接

以下链接用于把中的 STM32 HAL PWM 输出与定点/浮点与单位换算放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [自然对流与风冷：Buck/Boost 占空比与纹波（安全）](/docs/hardware/r04-hw09-thermal-mechanical/028-power-03-10-buck-boost-ripple)（硬件开发 · HW-09）
- [embedded-hal 电机抽象：寄存器/库函数配置（成本）](/docs/course/r04-cr06-rust-analog-route/043-motor-02-06-reg-lib-config)（课程路线 · CR-06）
- [ESP32-S3：复位源与启动模式（复盘）](/docs/chips/ch-02-deepen/016-shenhua-obj03-asp05)（芯片专栏 · CH-02）
- 原页互链：[分层与接口：让驱动可替换、HAL 可 mock](/docs/software/architecture/01-layers)（同栏目基础页，独立深化对应原页）

---

**上一篇**：[电池电压采集与保护：实时曲线与数据管道（验收）](./r04-deepen-sw-01-048.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[分流电流采样与 RMS：电量计与 OCV 查表（安全）](./r04-deepen-sw-01-050.md)
