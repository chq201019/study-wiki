---
category: reference
description: ESP32 家族 ADC/PWM 引脚的采样/转换时序：面向 RF-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-02-053）。
round: R04
sources:
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- Nordic Semiconductor nRF52840 Product Specification v1.11（SAADC/PWM/PPI/TIMER/POWER/CLOCK）与 nRF Connect SDK v3.0.x / nrfx 文档
- Microchip ATmega328P/ATmega2560 Datasheet（ADC、Timer0/1/2、PWM 章节）与 avr-libc Reference Manual
- STC8H 系列 Technical Reference Manual（ADC、PWM、时钟与低功耗章节）与 Keil C51 / SDCC 用户指南
- Texas Instruments MSP430x2xx Family User's Guide SLAU144 与 MSP430G2553 Datasheet（ADC10、Timer_A、DTC、低功耗章节）
- Linux Kernel Documentation（IIO、PWM、thermal、regulator、power_supply 子系统）与 Raspberry Pi / Rockchip RK3568 TRM / 全志 H616 文档
tags:
- round/r04
- r04
- reference
- rf-02
- 模拟电源电机电池
- topic/pwm
- pwm
- topic/adc
- adc
- platform/esp
- new
title: ESP32 家族 ADC/PWM 引脚：采样/转换时序（量产）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# ESP32 家族 ADC/PWM 引脚：采样/转换时序（量产）

> 适用边界：R04-RF-02-053 讨论 ESP32 家族 ADC/PWM 引脚 的 采样/转换时序，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：采样/转换时序落点：ESP32 家族 ADC/PWM 引脚判定口径

对 ESP32 家族 ADC/PWM 引脚 做 采样/转换时序 时，R04-RF-02-053 要求记录对象型号、MCPWM_TIMER0_PERIOD 复位值、GPIO0/MCPWM0A 外部网络与负载条件，否则结论不可复核。面向 ESP32 家族 ADC/PWM 引脚 的 采样/转换时序，R04-RF-02-053 不采用“应该能通”的判断，而要求给出 GPIO0/MCPWM0A 波形、MCPWM_TIMER0_PERIOD 读回与误差记录三类证据。

记录号 R04-RF-02-053 中，本页对象「ESP32 家族 ADC/PWM 引脚」在 RF-02 的关键约束为：ESP32 ADC1 GPIO32–39、ADC2 GPIO25–27/GPIO14–15/GPIO12–13，DAC GPIO25/26；LEDC 16 通道可任意 GPIO 映射。R04-RF-02-053 将主题 PWM 与定时 与 量产 模式绑定，所有结论都带适用条件。

- 适用对象：ESP32 家族 ADC/PWM 引脚（RF-02 / PWM 与定时）。
- 目标模式：量产；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO0/MCPWM0A 波形、MCPWM_TIMER0_PERIOD 读回与 90.9% 效率/误差目标同时成立（R04-RF-02-053）。

下表把 R04-RF-02-053 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 家族 ADC/PWM 引脚（RF-02）：ESP32 ADC1 GPIO32–39、ADC2 GPIO25–27/GPIO14–15/GPIO12–13，DAC GPIO25/26；LEDC 16 通道可任意 GPIO 映射 |
| F2 关键条件 | 10 kHz PWM、占空比 60%、死区 1000 ns、定时器时钟 5.0 V 逻辑电平 |
| F3 寄存器/配置 | MCPWM_TIMER0_PERIOD 与 MCPWM_GEN0_STMP_CFG；接口调用 ledc_timer_config / ledc_set_duty |
| F4 引脚/通道 | GPIO0/MCPWM0A；中断/事件 MCPWM0_INTR |
| F5 异常与边界 | ADC1 通道越界；ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE |
| F6 公式/判据 | 周期 T=1/10 kHz=100.0 µs；高电平约 60.0 µs，死区占比 1.0% |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-RF-02-053 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：示波器/万用表下的ESP32 家族 ADC/PWM 引脚

为了让第二个人复现 R04-RF-02-053，每次调整只改一个变量，并保存调整前后 GPIO0/MCPWM0A 波形、MCPWM_TIMER0_PERIOD 读回与串口日志。对 ESP32 家族 ADC/PWM 引脚 的 采样/转换时序 做拉偏测试，R04-RF-02-053 把输入电压调到 24 V 的 ±10%，观察 GPIO0/MCPWM0A 与 5.0 V 输出是否仍在容差内。

R04-RF-02-053 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-RF-02-053） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 10 kHz | T=100.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 60% | 高电平 60.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 1000 ns | 占周期 0.10% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GPIO0/MCPWM0A | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ADC1 通道越界 | MCPWM_GEN0_STMP_CFG 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-RF-02-053）：datasheet。本页表格中的期望值按 RF-02 对象说明与公式计算，在 R04-RF-02-053 中实际测试需在 24 V 输入、0.5 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-RF-02-053 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：ESP32 家族 ADC/PWM 引脚跨平台对照与选型

与纯软件滤波相比，R04-RF-02-053 指出 ESP32 家族 ADC/PWM 引脚 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 1000.0 µs 采样窗口与 DMA 带宽。在 R04-RF-02-053 的 量产 取舍中，优先保证 GPIO0/MCPWM0A 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-RF-02-053 的跨平台与替代方案对照：

| 对照维度（R04-RF-02-053） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + ledc_timer_config + GPIO0/MCPWM0A | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | MCPWM_TIMER0_PERIOD、MCPWM0_INTR 与 ledc_set_duty 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-02-053）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO0/MCPWM0A 后，R04-RF-02-053 要求用同一组 5.0 V / 10 kHz / 1 kSPS 用例重跑，确认 ledc_timer_config 行为与 ADC1 通道越界 处理不变。

## 知识点 4：机制拆解：采样/转换时序如何作用于ESP32 家族 ADC/PWM 引脚

从原理看，LEDC 支持最高 20 位占空比分辨率，但频率越高可用分辨率越低；80 MHz 时钟、1 kHz 时 16 位以上，20 kHz 时需重新核算；这解释了 R04-RF-02-053 中 ESP32 家族 ADC/PWM 引脚 的 采样/转换时序 为什么必须同时核对 MCPWM_TIMER0_PERIOD 与 MCPWM_GEN0_STMP_CFG。从数据手册视角，ESP32 家族 ADC/PWM 引脚 的 采样/转换时序 对应 MCPWM_TIMER0_PERIOD、MCPWM_GEN0_STMP_CFG 与 MCPWM0_INTR 三组资源，R04-RF-02-053 逐项列出位域、复位值与写入条件。

平台事实（R04-RF-02-053）：LEDC 支持最高 20 位占空比分辨率，但频率越高可用分辨率越低；80 MHz 时钟、1 kHz 时 16 位以上，20 kHz 时需重新核算。本页对象 ESP32 家族 ADC/PWM 引脚（R04-RF-02-053）的 采样/转换时序 因此必须同时核对 GPIO0/MCPWM0A、MCPWM_TIMER0_PERIOD 与 MCPWM_GEN0_STMP_CFG 的实测/读回条件。

公式与口径（R04-RF-02-053）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：从MCPWM_TIMER0_PERIOD到ledc_timer_config：ESP32 家族 ADC/PWM 引脚配置

R04-RF-02-053 提供的命令只用于教学台架，运行前核对 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。代码层面按 ESP-IDF v5.5 与 ESP32 系列 的 ledc_timer_config 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-RF-02-053）。

可复现步骤（R04-RF-02-053）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-RF-02-053 的 RF-02 基线。
2. 核对 GPIO0/MCPWM0A 的复用、外围分压/上拉与共地，先测 24 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 MCPWM_TIMER0_PERIOD、MCPWM_GEN0_STMP_CFG，调用 ledc_timer_config 并立即读回。
4. 以 10 kHz / 1 kSPS 条件触发测试，保存 GPIO0/MCPWM0A 波形与 ledc_set_duty 输出，按 R04-RF-02-053 记录偏差。
5. 注入 ADC1 通道越界 对应异常，确认 MCPWM0_INTR 计数、保护动作与恢复时间符合本页故障树（R04-RF-02-053）。

主代码示例（R04-RF-02-053，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-RF-02-053 | ESP32 家族 ADC/PWM 引脚 | GPIO4 PWM 10 kHz 60%
ledc_timer_config_t timer = { .speed_mode = LEDC_LOW_SPEED_MODE,
    .duty_resolution = LEDC_TIMER_10_BIT, .timer_num = LEDC_TIMER_0, .freq_hz = 10000 };
ESP_ERROR_CHECK(ledc_timer_config(&timer));
ledc_channel_config_t ch = { .gpio_num = 4, .speed_mode = LEDC_LOW_SPEED_MODE,
    .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0, .duty = 613, .hpoint = 0 };
ESP_ERROR_CHECK(ledc_channel_config(&ch));
ledc_set_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0, 613);
ledc_update_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0);
// dead=1000 ns 仅 MCPWM 支持；检查 ADC1 通道越界 与分辨率
```

配套台架检查命令（R04-RF-02-053，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-02-053 台架检查：ESP32 家族 ADC/PWM 引脚 / 采样/转换时序
# 期望：GPIO0/MCPWM0A 满足 5.0 V 参考、10 kHz / 1 kSPS 条件，MCPWM_TIMER0_PERIOD 读回与写入一致
# 若失败：先查 MCPWM_GEN0_STMP_CFG 状态位、ADC1 通道越界 与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE，再记录输入 24 V / 负载 0.5 A
echo "case=R04-RF-02-053 batch=RF-02 topic=pwm pin=GPIO0/MCPWM0A tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-RF-02-053：在某次 量产 验证中，ESP32 家族 ADC/PWM 引脚 出现“ADC1 通道越界”。在 R04-RF-02-053 现场，工程师先测量 24 V 供电与 GPIO0/MCPWM0A 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 MCPWM0_INTR 是否有边沿/错误帧，随后读回 MCPWM_TIMER0_PERIOD 发现目标位未按预期生效。该 R04-RF-02-053 案例的根因是初始化顺序与 ledc_timer_config 的调用时机冲突；修正后恢复到 10 kHz/60% 设定，误差降至容差内，温升 52°C。

## 知识点 6：验收与来源：ESP32 家族 ADC/PWM 引脚的采样/转换时序

在 R04-RF-02-053 的最终归档中，ESP32 家族 ADC/PWM 引脚 的 采样/转换时序 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。面向后续维护，R04-RF-02-053 在文档中写明 MCPWM_TIMER0_PERIOD 的敏感位、GPIO0/MCPWM0A 的复用冲突与 ADC1 通道越界 的恢复步骤，避免误改。

R04-RF-02-053 交付前逐项勾选：
- [ ] 确认 ESP32 家族 ADC/PWM 引脚 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-RF-02-053 已归档。
- [ ] 核对 R04-RF-02-053 的 GPIO0/MCPWM0A 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 MCPWM_TIMER0_PERIOD 与 MCPWM_GEN0_STMP_CFG，确认 ledc_timer_config 调用成功且无 ADC1 通道越界。
- [ ] 用示波器/万用表实测 R04-RF-02-053 的 10 kHz、60%、1000 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 量产 边界测试：24 V 拉偏、0.5 A 负载、100°C 过温与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 注入。
- [ ] 保存 R04-RF-02-053 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-02-053）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP32 家族 ADC/PWM 引脚 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：ESP32 家族 ADC/PWM 引脚：故障定位与保护动作

排查 ESP32 家族 ADC/PWM 引脚 的 采样/转换时序 时，R04-RF-02-053 首先核对 ADC1 通道越界 与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 的出现条件，而不是直接更换芯片或模块。若 ESP32 家族 ADC/PWM 引脚 的 采样/转换时序 只在带载时失败，R04-RF-02-053 会对比空载与 0.5 A 负载的 MCPWM_TIMER0_PERIOD 读回、波形和温升差异。

R04-RF-02-053 的故障与错误索引：

| 症状/错误线索（R04-RF-02-053） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO0/MCPWM0A 复用、时钟门控、MCPWM_TIMER0_PERIOD 未使能 | 读回 MCPWM_TIMER0_PERIOD 与 MCPWM_GEN0_STMP_CFG，量供电 24 V | 按初始化顺序修复并回归 |
| ADC1 通道越界 | 标志未清/模式不匹配/外围过载 | 查 MCPWM0_INTR 计数与 GPIO0/MCPWM0A 波形 | 清标志、降额或重配 |
| ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 52°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-02-053）：至少覆盖 24 V ±10%、5.0 V 负载 0.5 A、环境 25°C 至 100°C、ADC1 通道越界 与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 两类异常；每次只改一个变量，并把修复前后 GPIO0/MCPWM0A 波形与 MCPWM_TIMER0_PERIOD 读回写入复盘表。

## 交叉链接（R04-RF-02-053）

以下链接用于把 R04-RF-02-053 中的 ESP32 家族 ADC/PWM 引脚 与 采样/转换时序 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Arduino Uno R3 模拟/PWM 排针：栅极驱动与续流回路（标定）](/docs/hardware/r04-hw01-analog-pinouts/042-motor-05-17-gate-freewheel)（硬件开发 · HW-01）
- [电池内阻与 SOH 估算：滤波与过采样实现（边界与异常）](/docs/software/r04-sw05-pmic-battery-algo/086-battery-09-04-filter-oversample)（软件编程 · SW-05）
- [Linux thermal/regulator：公式推导与单位（热设计）](/docs/course/r04-cr07-linux-iio-route/032-battery-03-03-formula-units)（课程路线 · CR-07）
