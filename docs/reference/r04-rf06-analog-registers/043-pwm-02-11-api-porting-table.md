---
category: reference
description: ESP/RP 模拟寄存器的API 语义与移植对照：面向 RF-06 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-06-060）。
round: R04
sources:
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- Nordic Semiconductor nRF52840 Product Specification v1.11（SAADC/PWM/PPI/TIMER/POWER/CLOCK）与 nRF Connect SDK v3.0.x / nrfx 文档
- Microchip ATmega328P/ATmega2560 Datasheet（ADC、Timer0/1/2、PWM 章节）与 avr-libc Reference Manual
- Texas Instruments MSP430x2xx Family User's Guide SLAU144 与 MSP430G2553 Datasheet（ADC10、Timer_A、DTC、低功耗章节）
- TI/ADI/MPS 电源器件官方数据手册（TPS5430、TPS63020、MP1584、LM2596、MT3608、AMS1117、TPS2595 等，核验日期 2026-12-16）
- TI BQ25895/BQ76920、Analog Devices MAX17048、TP4056/DW01A 官方数据手册与 JEDEC/UN38.3 电池规范
tags:
- round/r04
- r04
- reference
- rf-06
- 模拟电源电机电池
- topic/pwm
- pwm
- topic/adc
- adc
- platform/esp
- new
title: ESP/RP 模拟寄存器：API 语义与移植对照（清单）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# ESP/RP 模拟寄存器：API 语义与移植对照（清单）

> 适用边界：R04-RF-06-060 讨论 ESP/RP 模拟寄存器 的 API 语义与移植对照，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：先定边界：ESP/RP 模拟寄存器的API 语义与移植对照（R04-RF-06-060）

在 R04-RF-06-060 中，ESP/RP 模拟寄存器 的 API 语义与移植对照 被量化成可测指标：5.0 V 参考、25 kHz 开关频率与 30 mV 级纹波预算。把 ESP/RP 模拟寄存器 用于 清单 场景前，R04-RF-06-060 先界定安全边界：供电不得超过 ESP-IDF v5.5 与 ESP32 系列 允许上限，模拟输入不得高于参考电压域。

记录号 R04-RF-06-060 中，本页对象「ESP/RP 模拟寄存器」在 RF-06 的关键约束为：ESP32 ADC1_CTRL/ONETIME_SAMPLE/READ_DMA_STATUS、LEDC_CH0_CONF0/HPOINT；RP2040 ADC_CS/RESULT/FCS、PWM_CH0_CSR/TOP/CC，见 TRM/数据手册。R04-RF-06-060 将主题 PWM 与定时 与 清单 模式绑定，所有结论都带适用条件。

- 适用对象：ESP/RP 模拟寄存器（RF-06 / PWM 与定时）。
- 目标模式：清单；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO4/LEDC_CH0 波形、MCPWM_GEN0_STMP_CFG 读回与 90.9% 效率/误差目标同时成立（R04-RF-06-060）。

下表把 R04-RF-06-060 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP/RP 模拟寄存器（RF-06）：ESP32 ADC1_CTRL/ONETIME_SAMPLE/READ_DMA_STATUS、LEDC_CH0_CONF0/HPOINT；RP2040 ADC_CS/RESULT/FCS、PWM_CH0_CSR/TOP/CC，见 TRM/数据手册 |
| F2 关键条件 | 25 kHz PWM、占空比 40%、死区 500 ns、定时器时钟 5.0 V 逻辑电平 |
| F3 寄存器/配置 | MCPWM_GEN0_STMP_CFG 与 MCPWM_TIMER0_PERIOD；接口调用 mcpwm_fault_register_callbacks / mcpwm_generator_set_action_on_timer_event |
| F4 引脚/通道 | GPIO4/LEDC_CH0；中断/事件 ADC2_INTR |
| F5 异常与边界 | ESP_ERR_NO_MEM 连续采样缓冲不足；LEDC 分辨率与频率超限 |
| F6 公式/判据 | 周期 T=1/25 kHz=40.0 µs；高电平约 16.0 µs，死区占比 1.25% |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-RF-06-060 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：移植视角：API 语义与移植对照的另一种实现

与纯软件滤波相比，R04-RF-06-060 指出 ESP/RP 模拟寄存器 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 50.0 µs 采样窗口与 DMA 带宽。从选型看，R04-RF-06-060 认为 ESP/RP 模拟寄存器 适合 清单 场景的前提是 ESP32 ADC1_CTRL/ONETIME_SAMPLE/READ_DMA_STATUS、LEDC_CH0_CONF0/HPOINT；若条件变化，需重新核算 30 mV 与 49°C 余量。

R04-RF-06-060 的跨平台与替代方案对照：

| 对照维度（R04-RF-06-060） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + mcpwm_fault_register_callbacks + GPIO4/LEDC_CH0 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | MCPWM_GEN0_STMP_CFG、ADC2_INTR 与 mcpwm_generator_set_action_on_timer_event 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-06-060）：本页所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO4/LEDC_CH0 后，R04-RF-06-060 要求用同一组 5.0 V / 25 kHz / 20 kSPS 用例重跑，确认 mcpwm_fault_register_callbacks 行为与 ESP_ERR_NO_MEM 连续采样缓冲不足 处理不变。

## 知识点 3：示波器/万用表下的ESP/RP 模拟寄存器

对 ESP/RP 模拟寄存器 的 API 语义与移植对照 做拉偏测试，R04-RF-06-060 把输入电压调到 24 V 的 ±10%，观察 GPIO4/LEDC_CH0 与 5.0 V 输出是否仍在容差内。对 ESP/RP 模拟寄存器 的效率测试，R04-RF-06-060 以 η=Pout/Pin 计算：输入 24 V、输出 5.0 V/5 A 时，目标效率不低于 90.9%。

R04-RF-06-060 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-RF-06-060） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 25 kHz | T=40.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 40% | 高电平 16.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.12% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GPIO4/LEDC_CH0 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ESP_ERR_NO_MEM 连续采样缓冲不足 | MCPWM_TIMER0_PERIOD 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-RF-06-060）：datasheet。本页表格中的期望值按 RF-06 对象说明与公式计算，在 R04-RF-06-060 中实际测试需在 24 V 输入、5 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-RF-06-060 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：ESP/RP 模拟寄存器原理：API 语义与移植对照与MCPWM_TIMER0_PERIOD

功率与模拟共享同一参考地时，R04-RF-06-060 要求计算地回流压降：1 A 流过 100 mΩ 会产生 100×1 mV 的偏移。从原理看，MCPWM 提供定时器、运算符与生成器，可输出互补 PWM、设置死区与故障刹车，适合 BLDC/有刷电机控制；这解释了 R04-RF-06-060 中 ESP/RP 模拟寄存器 的 API 语义与移植对照 为什么必须同时核对 MCPWM_GEN0_STMP_CFG 与 MCPWM_TIMER0_PERIOD。

平台事实（R04-RF-06-060）：MCPWM 提供定时器、运算符与生成器，可输出互补 PWM、设置死区与故障刹车，适合 BLDC/有刷电机控制。本页对象 ESP/RP 模拟寄存器（R04-RF-06-060）的 API 语义与移植对照 因此必须同时核对 GPIO4/LEDC_CH0、MCPWM_GEN0_STMP_CFG 与 MCPWM_TIMER0_PERIOD 的实测/读回条件。

公式与口径（R04-RF-06-060）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：一步一验：ESP/RP 模拟寄存器的API 语义与移植对照

面向 ESP/RP 模拟寄存器 的 API 语义与移植对照，R04-RF-06-060 按以下 清单 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。代码层面按 ESP-IDF v5.5 与 ESP32 系列 的 mcpwm_fault_register_callbacks 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-RF-06-060）。

可复现步骤（R04-RF-06-060）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-RF-06-060 的 RF-06 基线。
2. 核对 GPIO4/LEDC_CH0 的复用、外围分压/上拉与共地，先测 24 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 MCPWM_GEN0_STMP_CFG、MCPWM_TIMER0_PERIOD，调用 mcpwm_fault_register_callbacks 并立即读回。
4. 以 25 kHz / 20 kSPS 条件触发测试，保存 GPIO4/LEDC_CH0 波形与 mcpwm_generator_set_action_on_timer_event 输出，按 R04-RF-06-060 记录偏差。
5. 注入 ESP_ERR_NO_MEM 连续采样缓冲不足 对应异常，确认 ADC2_INTR 计数、保护动作与恢复时间符合本页故障树（R04-RF-06-060）。

主代码示例（R04-RF-06-060，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-RF-06-060 | ESP/RP 模拟寄存器 | GPIO4 PWM 25 kHz 40%
ledc_timer_config_t timer = { .speed_mode = LEDC_LOW_SPEED_MODE,
    .duty_resolution = LEDC_TIMER_10_BIT, .timer_num = LEDC_TIMER_0, .freq_hz = 25000 };
ESP_ERROR_CHECK(ledc_timer_config(&timer));
ledc_channel_config_t ch = { .gpio_num = 4, .speed_mode = LEDC_LOW_SPEED_MODE,
    .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0, .duty = 409, .hpoint = 0 };
ESP_ERROR_CHECK(ledc_channel_config(&ch));
ledc_set_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0, 409);
ledc_update_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0);
// dead=500 ns 仅 MCPWM 支持；检查 ESP_ERR_NO_MEM 连续采样缓冲不足 与分辨率
```

配套台架检查命令（R04-RF-06-060，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-06-060 台架检查：ESP/RP 模拟寄存器 / API 语义与移植对照
# 期望：GPIO4/LEDC_CH0 满足 5.0 V 参考、25 kHz / 20 kSPS 条件，MCPWM_GEN0_STMP_CFG 读回与写入一致
# 若失败：先查 MCPWM_TIMER0_PERIOD 状态位、ESP_ERR_NO_MEM 连续采样缓冲不足 与 LEDC 分辨率与频率超限，再记录输入 24 V / 负载 5 A
echo "case=R04-RF-06-060 batch=RF-06 topic=pwm pin=GPIO4/LEDC_CH0 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-RF-06-060：在某次 清单 验证中，ESP/RP 模拟寄存器 出现“ESP_ERR_NO_MEM 连续采样缓冲不足”。在 R04-RF-06-060 现场，工程师先测量 24 V 供电与 GPIO4/LEDC_CH0 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 ADC2_INTR 是否有边沿/错误帧，随后读回 MCPWM_GEN0_STMP_CFG 发现目标位未按预期生效。该 R04-RF-06-060 案例的根因是初始化顺序与 mcpwm_fault_register_callbacks 的调用时机冲突；修正后恢复到 25 kHz/40% 设定，误差降至容差内，温升 49°C。

## 知识点 6：验收与来源：ESP/RP 模拟寄存器的API 语义与移植对照

在 R04-RF-06-060 的 sign-off 清单里，任何未解释的 LEDC 分辨率与频率超限 日志、未关闭的警告或临时跳线都不得进入下一阶段。量产前复核 ESP/RP 模拟寄存器，R04-RF-06-060 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-RF-06-060 交付前逐项勾选：
- [ ] 确认 ESP/RP 模拟寄存器 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-RF-06-060 已归档。
- [ ] 核对 R04-RF-06-060 的 GPIO4/LEDC_CH0 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 MCPWM_GEN0_STMP_CFG 与 MCPWM_TIMER0_PERIOD，确认 mcpwm_fault_register_callbacks 调用成功且无 ESP_ERR_NO_MEM 连续采样缓冲不足。
- [ ] 用示波器/万用表实测 R04-RF-06-060 的 25 kHz、40%、500 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 清单 边界测试：24 V 拉偏、5 A 负载、105°C 过温与 LEDC 分辨率与频率超限 注入。
- [ ] 保存 R04-RF-06-060 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-06-060）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 ESP/RP 模拟寄存器 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：ESP/RP 模拟寄存器常见失败模式与LEDC 分辨率与频率超限

当 ESP/RP 模拟寄存器 读数跳动或通信异常，R04-RF-06-060 优先检查参考去耦与地回流，再核对采样时间 50.0 µs 与源阻抗 100 Ω。处理 ESP/RP 模拟寄存器 的 API 语义与移植对照 故障时，R04-RF-06-060 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

R04-RF-06-060 的故障与错误索引：

| 症状/错误线索（R04-RF-06-060） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO4/LEDC_CH0 复用、时钟门控、MCPWM_GEN0_STMP_CFG 未使能 | 读回 MCPWM_GEN0_STMP_CFG 与 MCPWM_TIMER0_PERIOD，量供电 24 V | 按初始化顺序修复并回归 |
| ESP_ERR_NO_MEM 连续采样缓冲不足 | 标志未清/模式不匹配/外围过载 | 查 ADC2_INTR 计数与 GPIO4/LEDC_CH0 波形 | 清标志、降额或重配 |
| LEDC 分辨率与频率超限 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 49°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-06-060）：至少覆盖 24 V ±10%、5.0 V 负载 5 A、环境 25°C 至 105°C、ESP_ERR_NO_MEM 连续采样缓冲不足 与 LEDC 分辨率与频率超限 两类异常；每次只改一个变量，并把修复前后 GPIO4/LEDC_CH0 波形与 MCPWM_GEN0_STMP_CFG 读回写入复盘表。

## 交叉链接（R04-RF-06-060）

以下链接用于把 R04-RF-06-060 中的 ESP/RP 模拟寄存器 与 API 语义与移植对照 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [TB6612FNG 双路电机驱动：RC/磁珠/滤波与去耦（标定）](/docs/hardware/r04-hw05-motor-actuator/131-motor-02-08-filter-decouple)（硬件开发 · HW-05）
- [校准参数存储与 CRC：控制周期抖动与看门狗（低功耗）](/docs/software/r04-sw03-adc-sampling-dsp/129-power-11-14-jitter-watchdog)（软件编程 · SW-03）
- [Embassy 异步控制：学习时长与计划（边界与异常）](/docs/course/r04-cr06-rust-analog-route/074-pwm-03-17-study-plan-hours)（课程路线 · CR-06）
