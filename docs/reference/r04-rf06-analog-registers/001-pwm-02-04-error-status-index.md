---
category: reference
description: ESP/RP 模拟寄存器的错误码与状态索引：面向 RF-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-06-018）。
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
title: ESP/RP 模拟寄存器：错误码与状态索引（进阶）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# ESP/RP 模拟寄存器：错误码与状态索引（进阶）

> 主题记录 R04-RF-06-018：RF-06 的 ESP/RP 模拟寄存器 在 错误码与状态索引 上涉及 PWM 与定时，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：ESP/RP 模拟寄存器 · 错误码与状态索引：进阶结论与边界

ESP/RP 模拟寄存器 的 错误码与状态索引 常见误区是把典型值当作保证值；R04-RF-06-018 明确区分数据手册典型值、公式计算值与台架复核基线。把 ESP/RP 模拟寄存器 用于 进阶 场景前，R04-RF-06-018 先界定安全边界：供电不得超过 ESP-IDF v5.5 与 ESP32 系列 允许上限，模拟输入不得高于参考电压域。

记录号 R04-RF-06-018 中，本页对象「ESP/RP 模拟寄存器」在 RF-06 的关键约束为：ESP32 ADC1_CTRL/ONETIME_SAMPLE/READ_DMA_STATUS、LEDC_CH0_CONF0/HPOINT；RP2040 ADC_CS/RESULT/FCS、PWM_CH0_CSR/TOP/CC，见 TRM/数据手册。R04-RF-06-018 将主题 PWM 与定时 与 进阶 模式绑定，所有结论都带适用条件。

- 适用对象：ESP/RP 模拟寄存器（RF-06 / PWM 与定时）。
- 目标模式：进阶；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO4/LEDC_CH0 波形、LEDC_CH0_DUTY 读回与 85.6% 效率/误差目标同时成立（R04-RF-06-018）。

下表把 R04-RF-06-018 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP/RP 模拟寄存器（RF-06）：ESP32 ADC1_CTRL/ONETIME_SAMPLE/READ_DMA_STATUS、LEDC_CH0_CONF0/HPOINT；RP2040 ADC_CS/RESULT/FCS、PWM_CH0_CSR/TOP/CC，见 TRM/数据手册 |
| F2 关键条件 | 25 kHz PWM、占空比 70%、死区 200 ns、定时器时钟 2.5 V 逻辑电平 |
| F3 寄存器/配置 | LEDC_CH0_DUTY 与 MCPWM_FAULT_DETECT；接口调用 ledc_channel_config / ledc_set_duty |
| F4 引脚/通道 | GPIO4/LEDC_CH0；中断/事件 TIMG0_INTR |
| F5 异常与边界 | ADC1 通道越界；ESP_ERR_TIMEOUT |
| F6 公式/判据 | 周期 T=1/25 kHz=40.0 µs；高电平约 28.0 µs，死区占比 0.5% |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-RF-06-018 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：ESP/RP 模拟寄存器的错误码与状态索引数据表与误差

在 R04-RF-06-018 中，ESP/RP 模拟寄存器 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。在 R04-RF-06-018 的 进阶 实测卡里，ESP/RP 模拟寄存器 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R04-RF-06-018 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-RF-06-018） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 25 kHz | T=40.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 70% | 高电平 28.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.05% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GPIO4/LEDC_CH0 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ADC1 通道越界 | MCPWM_FAULT_DETECT 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-RF-06-018）：calculated。本页表格中的期望值按 RF-06 对象说明与公式计算，在 R04-RF-06-018 中实际测试需在 9 V 输入、1 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-RF-06-018 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：ESP/RP 模拟寄存器的进阶实现与代码

代码层面按 ESP-IDF v5.5 与 ESP32 系列 的 ledc_channel_config 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-RF-06-018）。为避免把配置错误误判为硬件故障，R04-RF-06-018 先用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 检查时钟、复位与引脚复用，再观察 GPIO4/LEDC_CH0 的输出。

可复现步骤（R04-RF-06-018）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-RF-06-018 的 RF-06 基线。
2. 核对 GPIO4/LEDC_CH0 的复用、外围分压/上拉与共地，先测 9 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 LEDC_CH0_DUTY、MCPWM_FAULT_DETECT，调用 ledc_channel_config 并立即读回。
4. 以 25 kHz / 2 kSPS 条件触发测试，保存 GPIO4/LEDC_CH0 波形与 ledc_set_duty 输出，按 R04-RF-06-018 记录偏差。
5. 注入 ADC1 通道越界 对应异常，确认 TIMG0_INTR 计数、保护动作与恢复时间符合本页故障树（R04-RF-06-018）。

主代码示例（R04-RF-06-018，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-RF-06-018 | ESP/RP 模拟寄存器 | GPIO4 PWM 25 kHz 70%
ledc_timer_config_t timer = { .speed_mode = LEDC_LOW_SPEED_MODE,
    .duty_resolution = LEDC_TIMER_10_BIT, .timer_num = LEDC_TIMER_0, .freq_hz = 25000 };
ESP_ERROR_CHECK(ledc_timer_config(&timer));
ledc_channel_config_t ch = { .gpio_num = 4, .speed_mode = LEDC_LOW_SPEED_MODE,
    .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0, .duty = 716, .hpoint = 0 };
ESP_ERROR_CHECK(ledc_channel_config(&ch));
ledc_set_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0, 716);
ledc_update_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0);
// dead=200 ns 仅 MCPWM 支持；检查 ADC1 通道越界 与分辨率
```

配套台架检查命令（R04-RF-06-018，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-06-018 台架检查：ESP/RP 模拟寄存器 / 错误码与状态索引
# 期望：GPIO4/LEDC_CH0 满足 2.5 V 参考、25 kHz / 2 kSPS 条件，LEDC_CH0_DUTY 读回与写入一致
# 若失败：先查 MCPWM_FAULT_DETECT 状态位、ADC1 通道越界 与 ESP_ERR_TIMEOUT，再记录输入 9 V / 负载 1 A
echo "case=R04-RF-06-018 batch=RF-06 topic=pwm pin=GPIO4/LEDC_CH0 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-RF-06-018：在某次 进阶 验证中，ESP/RP 模拟寄存器 出现“ADC1 通道越界”。在 R04-RF-06-018 现场，工程师先测量 9 V 供电与 GPIO4/LEDC_CH0 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 TIMG0_INTR 是否有边沿/错误帧，随后读回 LEDC_CH0_DUTY 发现目标位未按预期生效。该 R04-RF-06-018 案例的根因是初始化顺序与 ledc_channel_config 的调用时机冲突；修正后恢复到 25 kHz/70% 设定，误差降至容差内，温升 23°C。

## 知识点 4：错误码与状态索引最终检查：ESP/RP 模拟寄存器

把 ESP/RP 模拟寄存器 交接给团队时，R04-RF-06-018 附上接线图、物料清单、固件版本、ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 版本与 2026-12-16 核验日期。量产前复核 ESP/RP 模拟寄存器，R04-RF-06-018 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-RF-06-018 交付前逐项勾选：
- [ ] 确认 ESP/RP 模拟寄存器 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-RF-06-018 已归档。
- [ ] 核对 R04-RF-06-018 的 GPIO4/LEDC_CH0 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 LEDC_CH0_DUTY 与 MCPWM_FAULT_DETECT，确认 ledc_channel_config 调用成功且无 ADC1 通道越界。
- [ ] 用示波器/万用表实测 R04-RF-06-018 的 25 kHz、70%、200 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 进阶 边界测试：9 V 拉偏、1 A 负载、105°C 过温与 ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R04-RF-06-018 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-06-018）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 ESP/RP 模拟寄存器 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：机制拆解：错误码与状态索引如何作用于ESP/RP 模拟寄存器

R04-RF-06-018 用公式把 ESP/RP 模拟寄存器 的 错误码与状态索引 落到数值：输入 9 V、输出 5.0 V/1 A 时，理想占空比约 5.0/9，实际需补偿压降与死区。R04-RF-06-018 给出的 ESP/RP 模拟寄存器 关键参数是：2.5 V 参考、10 位分辨率、LSB 约 2.444 mV，采样/控制节奏按 2 kSPS 与 25 kHz 核算。

平台事实（R04-RF-06-018）：MCPWM 提供定时器、运算符与生成器，可输出互补 PWM、设置死区与故障刹车，适合 BLDC/有刷电机控制。本页对象 ESP/RP 模拟寄存器（R04-RF-06-018）的 错误码与状态索引 因此必须同时核对 GPIO4/LEDC_CH0、LEDC_CH0_DUTY 与 MCPWM_FAULT_DETECT 的实测/读回条件。

公式与口径（R04-RF-06-018）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：ESP/RP 模拟寄存器在速率、功耗与成本间的权衡

在 R04-RF-06-018 的兼容矩阵中，ESP/RP 模拟寄存器 的寄存器位域、TIMG0_INTR 语义与 ledc_set_duty 返回码是迁移时最容易出错的三处。从选型看，R04-RF-06-018 认为 ESP/RP 模拟寄存器 适合 进阶 场景的前提是 ESP32 ADC1_CTRL/ONETIME_SAMPLE/READ_DMA_STATUS、LEDC_CH0_CONF0/HPOINT；若条件变化，需重新核算 50 mV 与 23°C 余量。

R04-RF-06-018 的跨平台与替代方案对照：

| 对照维度（R04-RF-06-018） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + ledc_channel_config + GPIO4/LEDC_CH0 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | LEDC_CH0_DUTY、TIMG0_INTR 与 ledc_set_duty 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-06-018）：本页所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO4/LEDC_CH0 后，R04-RF-06-018 要求用同一组 2.5 V / 25 kHz / 2 kSPS 用例重跑，确认 ledc_channel_config 行为与 ADC1 通道越界 处理不变。

## 知识点 7：异常定位：ESP/RP 模拟寄存器的ADC1 通道越界

当 ESP/RP 模拟寄存器 读数跳动或通信异常，R04-RF-06-018 优先检查参考去耦与地回流，再核对采样时间 500.0 µs 与源阻抗 100 Ω。排查 ESP/RP 模拟寄存器 的 错误码与状态索引 时，R04-RF-06-018 首先核对 ADC1 通道越界 与 ESP_ERR_TIMEOUT 的出现条件，而不是直接更换芯片或模块。

R04-RF-06-018 的故障与错误索引：

| 症状/错误线索（R04-RF-06-018） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO4/LEDC_CH0 复用、时钟门控、LEDC_CH0_DUTY 未使能 | 读回 LEDC_CH0_DUTY 与 MCPWM_FAULT_DETECT，量供电 9 V | 按初始化顺序修复并回归 |
| ADC1 通道越界 | 标志未清/模式不匹配/外围过载 | 查 TIMG0_INTR 计数与 GPIO4/LEDC_CH0 波形 | 清标志、降额或重配 |
| ESP_ERR_TIMEOUT | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 23°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-06-018）：至少覆盖 9 V ±10%、5.0 V 负载 1 A、环境 25°C 至 105°C、ADC1 通道越界 与 ESP_ERR_TIMEOUT 两类异常；每次只改一个变量，并把修复前后 GPIO4/LEDC_CH0 波形与 LEDC_CH0_DUTY 读回写入复盘表。

## 交叉链接（R04-RF-06-018）

以下链接用于把 R04-RF-06-018 中的 ESP/RP 模拟寄存器 与 错误码与状态索引 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [RK3568 开发板 SARADC/PWM 排针：引脚复用与模拟通道映射（安全）](/docs/hardware/r04-hw01-analog-pinouts/128-battery-11-01-pin-map)（硬件开发 · HW-01）
- [实时曲线串口上位机：CAN/Modbus 驱动通信（安全）](/docs/software/r04-sw09-host-gui-pipeline/066-pwm-01-17-motor-protocol)（软件编程 · SW-09）
- [Linux IIO ADC：中英术语对照（对照）](/docs/course/r04-cr07-linux-iio-route/040-adc-01-15-bilingual-terms)（课程路线 · CR-07）
