---
category: reference
description: ESP/RP 模拟寄存器的跨型号兼容矩阵：面向 RF-06 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-06-040）。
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
title: ESP/RP 模拟寄存器：跨型号兼容矩阵
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# ESP/RP 模拟寄存器：跨型号兼容矩阵

> 主题记录 R04-RF-06-040：RF-06 的 ESP/RP 模拟寄存器 在 跨型号兼容矩阵 上涉及 PWM 与定时，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：ESP/RP 模拟寄存器：基础场景下的跨型号兼容矩阵结论

在 R04-RF-06-040 中，ESP/RP 模拟寄存器 的 跨型号兼容矩阵 被量化成可测指标：1.8 V 参考、10 kHz 开关频率与 50 mV 级纹波预算。开始 ESP/RP 模拟寄存器 的 跨型号兼容矩阵 之前，R04-RF-06-040 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-RF-06-040 中，本页对象「ESP/RP 模拟寄存器」在 RF-06 的关键约束为：ESP32 ADC1_CTRL/ONETIME_SAMPLE/READ_DMA_STATUS、LEDC_CH0_CONF0/HPOINT；RP2040 ADC_CS/RESULT/FCS、PWM_CH0_CSR/TOP/CC，见 TRM/数据手册。R04-RF-06-040 将主题 PWM 与定时 与 基础 模式绑定，所有结论都带适用条件。

- 适用对象：ESP/RP 模拟寄存器（RF-06 / PWM 与定时）。
- 目标模式：基础；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO0/MCPWM0A 波形、LEDC_CH0_CONF0 读回与 84.3% 效率/误差目标同时成立（R04-RF-06-040）。

下表把 R04-RF-06-040 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP/RP 模拟寄存器（RF-06）：ESP32 ADC1_CTRL/ONETIME_SAMPLE/READ_DMA_STATUS、LEDC_CH0_CONF0/HPOINT；RP2040 ADC_CS/RESULT/FCS、PWM_CH0_CSR/TOP/CC，见 TRM/数据手册 |
| F2 关键条件 | 10 kHz PWM、占空比 40%、死区 500 ns、定时器时钟 1.8 V 逻辑电平 |
| F3 寄存器/配置 | LEDC_CH0_CONF0 与 LEDC_CH0_HPOINT；接口调用 mcpwm_generator_set_action_on_timer_event / mcpwm_new_operator |
| F4 引脚/通道 | GPIO0/MCPWM0A；中断/事件 TIMG0_INTR |
| F5 异常与边界 | ESP_ERR_TIMEOUT；ESP_ERR_NO_MEM 连续采样缓冲不足 |
| F6 公式/判据 | 周期 T=1/10 kHz=100.0 µs；高电平约 40.0 µs，死区占比 0.5% |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-RF-06-040 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：ESP/RP 模拟寄存器在速率、功耗与成本间的权衡

版本对照提醒（R04-RF-06-040）：ESP/RP 模拟寄存器 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。在 R04-RF-06-040 的 基础 取舍中，优先保证 GPIO0/MCPWM0A 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-RF-06-040 的跨平台与替代方案对照：

| 对照维度（R04-RF-06-040） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + mcpwm_generator_set_action_on_timer_event + GPIO0/MCPWM0A | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | LEDC_CH0_CONF0、TIMG0_INTR 与 mcpwm_new_operator 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-06-040）：本页所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO0/MCPWM0A 后，R04-RF-06-040 要求用同一组 1.8 V / 10 kHz / 50 kSPS 用例重跑，确认 mcpwm_generator_set_action_on_timer_event 行为与 ESP_ERR_TIMEOUT 处理不变。

## 知识点 3：代码路径：ESP/RP 模拟寄存器的跨型号兼容矩阵

在 基础 实现中，R04-RF-06-040 把 ESP/RP 模拟寄存器 的参数写成可配置常量，禁止把 10 kHz、500 ns 等关键值散落在多个文件。为避免把配置错误误判为硬件故障，R04-RF-06-040 先用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 检查时钟、复位与引脚复用，再观察 GPIO0/MCPWM0A 的输出。

可复现步骤（R04-RF-06-040）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-RF-06-040 的 RF-06 基线。
2. 核对 GPIO0/MCPWM0A 的复用、外围分压/上拉与共地，先测 24 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 LEDC_CH0_CONF0、LEDC_CH0_HPOINT，调用 mcpwm_generator_set_action_on_timer_event 并立即读回。
4. 以 10 kHz / 50 kSPS 条件触发测试，保存 GPIO0/MCPWM0A 波形与 mcpwm_new_operator 输出，按 R04-RF-06-040 记录偏差。
5. 注入 ESP_ERR_TIMEOUT 对应异常，确认 TIMG0_INTR 计数、保护动作与恢复时间符合本页故障树（R04-RF-06-040）。

主代码示例（R04-RF-06-040，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-RF-06-040 | ESP/RP 模拟寄存器 | GPIO4 PWM 10 kHz 40%
ledc_timer_config_t timer = { .speed_mode = LEDC_LOW_SPEED_MODE,
    .duty_resolution = LEDC_TIMER_10_BIT, .timer_num = LEDC_TIMER_0, .freq_hz = 10000 };
ESP_ERROR_CHECK(ledc_timer_config(&timer));
ledc_channel_config_t ch = { .gpio_num = 4, .speed_mode = LEDC_LOW_SPEED_MODE,
    .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0, .duty = 409, .hpoint = 0 };
ESP_ERROR_CHECK(ledc_channel_config(&ch));
ledc_set_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0, 409);
ledc_update_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0);
// dead=500 ns 仅 MCPWM 支持；检查 ESP_ERR_TIMEOUT 与分辨率
```

配套台架检查命令（R04-RF-06-040，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-06-040 台架检查：ESP/RP 模拟寄存器 / 跨型号兼容矩阵
# 期望：GPIO0/MCPWM0A 满足 1.8 V 参考、10 kHz / 50 kSPS 条件，LEDC_CH0_CONF0 读回与写入一致
# 若失败：先查 LEDC_CH0_HPOINT 状态位、ESP_ERR_TIMEOUT 与 ESP_ERR_NO_MEM 连续采样缓冲不足，再记录输入 24 V / 负载 5 A
echo "case=R04-RF-06-040 batch=RF-06 topic=pwm pin=GPIO0/MCPWM0A tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-RF-06-040：在某次 基础 验证中，ESP/RP 模拟寄存器 出现“ESP_ERR_TIMEOUT”。在 R04-RF-06-040 现场，工程师先测量 24 V 供电与 GPIO0/MCPWM0A 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 TIMG0_INTR 是否有边沿/错误帧，随后读回 LEDC_CH0_CONF0 发现目标位未按预期生效。该 R04-RF-06-040 案例的根因是初始化顺序与 mcpwm_generator_set_action_on_timer_event 的调用时机冲突；修正后恢复到 10 kHz/40% 设定，误差降至容差内，温升 50°C。

## 知识点 4：交付前检查：ESP/RP 模拟寄存器的跨型号兼容矩阵

在 R04-RF-06-040 的最终归档中，ESP/RP 模拟寄存器 的 跨型号兼容矩阵 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。量产前复核 ESP/RP 模拟寄存器，R04-RF-06-040 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-RF-06-040 交付前逐项勾选：
- [ ] 确认 ESP/RP 模拟寄存器 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-RF-06-040 已归档。
- [ ] 核对 R04-RF-06-040 的 GPIO0/MCPWM0A 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 LEDC_CH0_CONF0 与 LEDC_CH0_HPOINT，确认 mcpwm_generator_set_action_on_timer_event 调用成功且无 ESP_ERR_TIMEOUT。
- [ ] 用示波器/万用表实测 R04-RF-06-040 的 10 kHz、40%、500 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 基础 边界测试：24 V 拉偏、5 A 负载、105°C 过温与 ESP_ERR_NO_MEM 连续采样缓冲不足 注入。
- [ ] 保存 R04-RF-06-040 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-06-040）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 ESP/RP 模拟寄存器 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：台架复核：ESP/RP 模拟寄存器的跨型号兼容矩阵

在 R04-RF-06-040 的 基础 实测卡里，ESP/RP 模拟寄存器 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。对 ESP/RP 模拟寄存器 的 跨型号兼容矩阵 做温升测试，R04-RF-06-040 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-RF-06-040 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-RF-06-040） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 10 kHz | T=100.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 40% | 高电平 40.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.05% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GPIO0/MCPWM0A | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ESP_ERR_TIMEOUT | LEDC_CH0_HPOINT 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-RF-06-040）：datasheet。本页表格中的期望值按 RF-06 对象说明与公式计算，在 R04-RF-06-040 中实际测试需在 24 V 输入、5 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-RF-06-040 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：ESP/RP 模拟寄存器常见失败模式与ESP_ERR_NO_MEM 连续采样缓冲不足

在 R04-RF-06-040 的故障树中，ESP/RP 模拟寄存器 的 跨型号兼容矩阵 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。如果 ESP/RP 模拟寄存器 在低功耗唤醒后失效，R04-RF-06-040 检查 LEDC_CH0_CONF0 是否掉电复位、时钟是否稳定以及 GPIO0/MCPWM0A 是否保持模拟高阻。

R04-RF-06-040 的故障与错误索引：

| 症状/错误线索（R04-RF-06-040） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO0/MCPWM0A 复用、时钟门控、LEDC_CH0_CONF0 未使能 | 读回 LEDC_CH0_CONF0 与 LEDC_CH0_HPOINT，量供电 24 V | 按初始化顺序修复并回归 |
| ESP_ERR_TIMEOUT | 标志未清/模式不匹配/外围过载 | 查 TIMG0_INTR 计数与 GPIO0/MCPWM0A 波形 | 清标志、降额或重配 |
| ESP_ERR_NO_MEM 连续采样缓冲不足 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 50°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-06-040）：至少覆盖 24 V ±10%、12.0 V 负载 5 A、环境 25°C 至 105°C、ESP_ERR_TIMEOUT 与 ESP_ERR_NO_MEM 连续采样缓冲不足 两类异常；每次只改一个变量，并把修复前后 GPIO0/MCPWM0A 波形与 LEDC_CH0_CONF0 读回写入复盘表。

## 知识点 7：从LEDC_CH0_CONF0看ESP/RP 模拟寄存器的跨型号兼容矩阵

功率与模拟共享同一参考地时，R04-RF-06-040 要求计算地回流压降：1 A 流过 100 mΩ 会产生 100×1 mV 的偏移。从误差预算看，R04-RF-06-040 将 ESP/RP 模拟寄存器 的 跨型号兼容矩阵 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-RF-06-040）：MCPWM 提供定时器、运算符与生成器，可输出互补 PWM、设置死区与故障刹车，适合 BLDC/有刷电机控制。本页对象 ESP/RP 模拟寄存器（R04-RF-06-040）的 跨型号兼容矩阵 因此必须同时核对 GPIO0/MCPWM0A、LEDC_CH0_CONF0 与 LEDC_CH0_HPOINT 的实测/读回条件。

公式与口径（R04-RF-06-040）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-RF-06-040）

以下链接用于把 R04-RF-06-040 中的 ESP/RP 模拟寄存器 与 跨型号兼容矩阵 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Buck 上电无输出排查：功率环路布局与 EMC（低功耗）](/docs/hardware/r04-hw10-power-motor-debug/022-power-01-19-power-loop-emc)（硬件开发 · HW-10）
- [电机空载/负载台架：充电状态机与 CC/CV（复盘）](/docs/software/r04-sw07-test-calibration/065-battery-05-10-charge-state-machine)（软件编程 · SW-07）
- [LDO 与热设计：学习时长与计划（安全）](/docs/course/r04-cr05-hardware-power-route/078-power-01-17-study-plan-hours)（课程路线 · CR-05）
