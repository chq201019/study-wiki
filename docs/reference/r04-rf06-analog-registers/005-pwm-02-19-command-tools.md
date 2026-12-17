---
category: reference
description: ESP/RP 模拟寄存器的命令与工具参数：面向 RF-06 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-06-022）。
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
title: ESP/RP 模拟寄存器：命令与工具参数（清单）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# ESP/RP 模拟寄存器：命令与工具参数（清单）

> 结论先行：R04-RF-06-022 面向 **ESP/RP 模拟寄存器** 的 **命令与工具参数**，在 ESP-IDF v5.5 与 ESP32 系列 下给出 PWM 与定时 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：ESP/RP 模拟寄存器：清单场景下的命令与工具参数结论

对 ESP/RP 模拟寄存器 做 命令与工具参数 时，R04-RF-06-022 要求记录对象型号、MCPWM_FAULT_DETECT 复位值、GPIO1/MCPWM0B 外部网络与负载条件，否则结论不可复核。R04-RF-06-022 关注的不是孤立读数，而是 ESP/RP 模拟寄存器 从 GPIO1/MCPWM0B 激励到 MCPWM_FAULT_DETECT 状态再到 ledc_timer_config 返回值的完整闭环。

记录号 R04-RF-06-022 中，本页对象「ESP/RP 模拟寄存器」在 RF-06 的关键约束为：ESP32 ADC1_CTRL/ONETIME_SAMPLE/READ_DMA_STATUS、LEDC_CH0_CONF0/HPOINT；RP2040 ADC_CS/RESULT/FCS、PWM_CH0_CSR/TOP/CC，见 TRM/数据手册。R04-RF-06-022 将主题 PWM 与定时 与 清单 模式绑定，所有结论都带适用条件。

- 适用对象：ESP/RP 模拟寄存器（RF-06 / PWM 与定时）。
- 目标模式：清单；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO1/MCPWM0B 波形、MCPWM_FAULT_DETECT 读回与 88.0% 效率/误差目标同时成立（R04-RF-06-022）。

下表把 R04-RF-06-022 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP/RP 模拟寄存器（RF-06）：ESP32 ADC1_CTRL/ONETIME_SAMPLE/READ_DMA_STATUS、LEDC_CH0_CONF0/HPOINT；RP2040 ADC_CS/RESULT/FCS、PWM_CH0_CSR/TOP/CC，见 TRM/数据手册 |
| F2 关键条件 | 25 kHz PWM、占空比 70%、死区 800 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | MCPWM_FAULT_DETECT 与 MCPWM_TIMER0_PERIOD；接口调用 ledc_timer_config / mcpwm_new_operator |
| F4 引脚/通道 | GPIO1/MCPWM0B；中断/事件 ADC2_INTR |
| F5 异常与边界 | ESP_ERR_NO_MEM 连续采样缓冲不足；ESP_ERR_INVALID_ARG |
| F6 公式/判据 | 周期 T=1/25 kHz=40.0 µs；高电平约 28.0 µs，死区占比 2.0% |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-RF-06-022 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：命令与工具参数实操：ESP/RP 模拟寄存器接线与初始化

在 R04-RF-06-022 的复现实验中，先保持负载断开，只接 GPIO1/MCPWM0B 与参考地，确认 MCPWM_FAULT_DETECT 复位值后再接入功率级。在 清单 实现中，R04-RF-06-022 把 ESP/RP 模拟寄存器 的参数写成可配置常量，禁止把 25 kHz、800 ns 等关键值散落在多个文件。

可复现步骤（R04-RF-06-022）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-RF-06-022 的 RF-06 基线。
2. 核对 GPIO1/MCPWM0B 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 MCPWM_FAULT_DETECT、MCPWM_TIMER0_PERIOD，调用 ledc_timer_config 并立即读回。
4. 以 25 kHz / 50 kSPS 条件触发测试，保存 GPIO1/MCPWM0B 波形与 mcpwm_new_operator 输出，按 R04-RF-06-022 记录偏差。
5. 注入 ESP_ERR_NO_MEM 连续采样缓冲不足 对应异常，确认 ADC2_INTR 计数、保护动作与恢复时间符合本页故障树（R04-RF-06-022）。

主代码示例（R04-RF-06-022，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-RF-06-022 | ESP/RP 模拟寄存器 | GPIO4 PWM 25 kHz 70%
ledc_timer_config_t timer = { .speed_mode = LEDC_LOW_SPEED_MODE,
    .duty_resolution = LEDC_TIMER_10_BIT, .timer_num = LEDC_TIMER_0, .freq_hz = 25000 };
ESP_ERROR_CHECK(ledc_timer_config(&timer));
ledc_channel_config_t ch = { .gpio_num = 4, .speed_mode = LEDC_LOW_SPEED_MODE,
    .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0, .duty = 716, .hpoint = 0 };
ESP_ERROR_CHECK(ledc_channel_config(&ch));
ledc_set_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0, 716);
ledc_update_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0);
// dead=800 ns 仅 MCPWM 支持；检查 ESP_ERR_NO_MEM 连续采样缓冲不足 与分辨率
```

配套台架检查命令（R04-RF-06-022，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-06-022 台架检查：ESP/RP 模拟寄存器 / 命令与工具参数
# 期望：GPIO1/MCPWM0B 满足 3.3 V 参考、25 kHz / 50 kSPS 条件，MCPWM_FAULT_DETECT 读回与写入一致
# 若失败：先查 MCPWM_TIMER0_PERIOD 状态位、ESP_ERR_NO_MEM 连续采样缓冲不足 与 ESP_ERR_INVALID_ARG，再记录输入 9 V / 负载 1 A
echo "case=R04-RF-06-022 batch=RF-06 topic=pwm pin=GPIO1/MCPWM0B tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-RF-06-022：在某次 清单 验证中，ESP/RP 模拟寄存器 出现“ESP_ERR_NO_MEM 连续采样缓冲不足”。在 R04-RF-06-022 现场，工程师先测量 9 V 供电与 GPIO1/MCPWM0B 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 ADC2_INTR 是否有边沿/错误帧，随后读回 MCPWM_FAULT_DETECT 发现目标位未按预期生效。该 R04-RF-06-022 案例的根因是初始化顺序与 ledc_timer_config 的调用时机冲突；修正后恢复到 25 kHz/70% 设定，误差降至容差内，温升 18°C。

## 知识点 3：命令与工具参数最终检查：ESP/RP 模拟寄存器

完成 ESP/RP 模拟寄存器 的 命令与工具参数 后，R04-RF-06-022 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。面向后续维护，R04-RF-06-022 在文档中写明 MCPWM_FAULT_DETECT 的敏感位、GPIO1/MCPWM0B 的复用冲突与 ESP_ERR_NO_MEM 连续采样缓冲不足 的恢复步骤，避免误改。

R04-RF-06-022 交付前逐项勾选：
- [ ] 确认 ESP/RP 模拟寄存器 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-RF-06-022 已归档。
- [ ] 核对 R04-RF-06-022 的 GPIO1/MCPWM0B 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MCPWM_FAULT_DETECT 与 MCPWM_TIMER0_PERIOD，确认 ledc_timer_config 调用成功且无 ESP_ERR_NO_MEM 连续采样缓冲不足。
- [ ] 用示波器/万用表实测 R04-RF-06-022 的 25 kHz、70%、800 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 清单 边界测试：9 V 拉偏、1 A 负载、105°C 过温与 ESP_ERR_INVALID_ARG 注入。
- [ ] 保存 R04-RF-06-022 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-06-022）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 ESP/RP 模拟寄存器 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 4：ESP/RP 模拟寄存器原理：命令与工具参数与MCPWM_TIMER0_PERIOD

若把 ESP/RP 模拟寄存器 的 命令与工具参数 写成初始化序列，R04-RF-06-022 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。对于 ESP/RP 模拟寄存器，R04-RF-06-022 提醒模式与量程是两件事：ledc_timer_config 的配置参数需与 GPIO1/MCPWM0B 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-RF-06-022）：MCPWM 提供定时器、运算符与生成器，可输出互补 PWM、设置死区与故障刹车，适合 BLDC/有刷电机控制。本页对象 ESP/RP 模拟寄存器（R04-RF-06-022）的 命令与工具参数 因此必须同时核对 GPIO1/MCPWM0B、MCPWM_FAULT_DETECT 与 MCPWM_TIMER0_PERIOD 的实测/读回条件。

公式与口径（R04-RF-06-022）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：ESP/RP 模拟寄存器的命令与工具参数实测与复核

在 R04-RF-06-022 的 清单 实测卡里，ESP/RP 模拟寄存器 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。验收 ESP/RP 模拟寄存器 的 命令与工具参数 时，R04-RF-06-022 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-RF-06-022 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-RF-06-022） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 25 kHz | T=40.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 70% | 高电平 28.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.20% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GPIO1/MCPWM0B | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ESP_ERR_NO_MEM 连续采样缓冲不足 | MCPWM_TIMER0_PERIOD 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-RF-06-022）：datasheet。本页表格中的期望值按 RF-06 对象说明与公式计算，在 R04-RF-06-022 中实际测试需在 9 V 输入、1 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-RF-06-022 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：ESP/RP 模拟寄存器跨平台对照与选型

把 ESP/RP 模拟寄存器 的 命令与工具参数 与其他方案对照时，R04-RF-06-022 比较 MCPWM_FAULT_DETECT、ledc_timer_config、精度、功耗与物料成本，而不是只比较引脚数量。版本对照提醒（R04-RF-06-022）：ESP/RP 模拟寄存器 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

R04-RF-06-022 的跨平台与替代方案对照：

| 对照维度（R04-RF-06-022） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + ledc_timer_config + GPIO1/MCPWM0B | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | MCPWM_FAULT_DETECT、ADC2_INTR 与 mcpwm_new_operator 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-06-022）：本页所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO1/MCPWM0B 后，R04-RF-06-022 要求用同一组 3.3 V / 25 kHz / 50 kSPS 用例重跑，确认 ledc_timer_config 行为与 ESP_ERR_NO_MEM 连续采样缓冲不足 处理不变。

## 知识点 7：ESP/RP 模拟寄存器故障树与命令与工具参数错误码

如果 ESP/RP 模拟寄存器 出现 ESP_ERR_NO_MEM 连续采样缓冲不足，R04-RF-06-022 建议先保存 MCPWM_TIMER0_PERIOD 状态与 GPIO1/MCPWM0B 波形，再用最小配置复现以隔离外围电路。对 ESP/RP 模拟寄存器 做边界注入，R04-RF-06-022 覆盖断线、短路、过压、欠压、过温与 ADC2_INTR 抢占，记录检测时间与恢复动作。

R04-RF-06-022 的故障与错误索引：

| 症状/错误线索（R04-RF-06-022） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO1/MCPWM0B 复用、时钟门控、MCPWM_FAULT_DETECT 未使能 | 读回 MCPWM_FAULT_DETECT 与 MCPWM_TIMER0_PERIOD，量供电 9 V | 按初始化顺序修复并回归 |
| ESP_ERR_NO_MEM 连续采样缓冲不足 | 标志未清/模式不匹配/外围过载 | 查 ADC2_INTR 计数与 GPIO1/MCPWM0B 波形 | 清标志、降额或重配 |
| ESP_ERR_INVALID_ARG | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 18°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-06-022）：至少覆盖 9 V ±10%、3.3 V 负载 1 A、环境 25°C 至 105°C、ESP_ERR_NO_MEM 连续采样缓冲不足 与 ESP_ERR_INVALID_ARG 两类异常；每次只改一个变量，并把修复前后 GPIO1/MCPWM0B 波形与 MCPWM_FAULT_DETECT 读回写入复盘表。

## 交叉链接（R04-RF-06-022）

以下链接用于把 R04-RF-06-022 中的 ESP/RP 模拟寄存器 与 命令与工具参数 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ESP32-S3-DevKitC-1 ADC/PWM 排针：运放缓冲与共模范围（面试）](/docs/hardware/r04-hw01-analog-pinouts/016-motor-01-07-opamp-buffer)（硬件开发 · HW-01）
- [电机保护状态机：编码器测速与位置解算（低功耗）](/docs/software/r04-sw04-pwm-motor-control/049-motor-12-08-encoder-speed)（软件编程 · SW-04）
- [AI 能力](/docs/course/l6-system/ai)（课程路线 · CR-01）
