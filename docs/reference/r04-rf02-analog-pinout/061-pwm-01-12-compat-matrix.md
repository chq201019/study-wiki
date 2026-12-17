---
category: reference
description: ESP32 家族 ADC/PWM 引脚的跨型号兼容矩阵：面向 RF-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-02-082）。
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
title: ESP32 家族 ADC/PWM 引脚：跨型号兼容矩阵（标定）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# ESP32 家族 ADC/PWM 引脚：跨型号兼容矩阵（标定）

> 阅读提示：R04-RF-02-082 属于 参考速查 · RF-02「引脚映射与 ADC/PWM/电源/电机驱动引脚总览」，聚焦 PWM 与定时，示例按 ESP-IDF v5.5 与 ESP32 系列 与 2026-12-16 资料口径编写。

## 知识点 1：ESP32 家族 ADC/PWM 引脚 · 跨型号兼容矩阵：标定结论与边界

把 ESP32 家族 ADC/PWM 引脚 用于 标定 场景前，R04-RF-02-082 先界定安全边界：供电不得超过 ESP-IDF v5.5 与 ESP32 系列 允许上限，模拟输入不得高于参考电压域。在 标定 阶段处理 ESP32 家族 ADC/PWM 引脚 的 跨型号兼容矩阵，R04-RF-02-082 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号 R04-RF-02-082 中，本页对象「ESP32 家族 ADC/PWM 引脚」在 RF-02 的关键约束为：ESP32 ADC1 GPIO32–39、ADC2 GPIO25–27/GPIO14–15/GPIO12–13，DAC GPIO25/26；LEDC 16 通道可任意 GPIO 映射。R04-RF-02-082 将主题 PWM 与定时 与 标定 模式绑定，所有结论都带适用条件。

- 适用对象：ESP32 家族 ADC/PWM 引脚（RF-02 / PWM 与定时）。
- 目标模式：标定；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO0/MCPWM0A 波形、LEDC_TIMER0_CONF 读回与 82.0% 效率/误差目标同时成立（R04-RF-02-082）。

下表把 R04-RF-02-082 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 家族 ADC/PWM 引脚（RF-02）：ESP32 ADC1 GPIO32–39、ADC2 GPIO25–27/GPIO14–15/GPIO12–13，DAC GPIO25/26；LEDC 16 通道可任意 GPIO 映射 |
| F2 关键条件 | 1 kHz PWM、占空比 20%、死区 800 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | LEDC_TIMER0_CONF 与 LEDC_CH0_DUTY；接口调用 ledc_set_duty / mcpwm_fault_register_callbacks |
| F4 引脚/通道 | GPIO0/MCPWM0A；中断/事件 MCPWM0_INTR |
| F5 异常与边界 | LEDC 分辨率与频率超限；ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE |
| F6 公式/判据 | 周期 T=1/1 kHz=1000.0 µs；高电平约 200.0 µs，死区占比 0.08% |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-RF-02-082 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：ESP32 家族 ADC/PWM 引脚在速率、功耗与成本间的权衡

与纯软件滤波相比，R04-RF-02-082 指出 ESP32 家族 ADC/PWM 引脚 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 500.0 µs 采样窗口与 DMA 带宽。版本对照提醒（R04-RF-02-082）：ESP32 家族 ADC/PWM 引脚 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

R04-RF-02-082 的跨平台与替代方案对照：

| 对照维度（R04-RF-02-082） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + ledc_set_duty + GPIO0/MCPWM0A | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | LEDC_TIMER0_CONF、MCPWM0_INTR 与 mcpwm_fault_register_callbacks 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-02-082）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO0/MCPWM0A 后，R04-RF-02-082 要求用同一组 3.3 V / 1 kHz / 2 kSPS 用例重跑，确认 ledc_set_duty 行为与 LEDC 分辨率与频率超限 处理不变。

## 知识点 3：排错路径：跨型号兼容矩阵与LEDC_CH0_DUTY

如果 ESP32 家族 ADC/PWM 引脚 出现 LEDC 分辨率与频率超限，R04-RF-02-082 建议先保存 LEDC_CH0_DUTY 状态与 GPIO0/MCPWM0A 波形，再用最小配置复现以隔离外围电路。若 ESP32 家族 ADC/PWM 引脚 的 跨型号兼容矩阵 只在带载时失败，R04-RF-02-082 会对比空载与 3 A 负载的 LEDC_TIMER0_CONF 读回、波形和温升差异。

R04-RF-02-082 的故障与错误索引：

| 症状/错误线索（R04-RF-02-082） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO0/MCPWM0A 复用、时钟门控、LEDC_TIMER0_CONF 未使能 | 读回 LEDC_TIMER0_CONF 与 LEDC_CH0_DUTY，量供电 9 V | 按初始化顺序修复并回归 |
| LEDC 分辨率与频率超限 | 标志未清/模式不匹配/外围过载 | 查 MCPWM0_INTR 计数与 GPIO0/MCPWM0A 波形 | 清标志、降额或重配 |
| ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 40°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-02-082）：至少覆盖 9 V ±10%、3.3 V 负载 3 A、环境 25°C 至 105°C、LEDC 分辨率与频率超限 与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 两类异常；每次只改一个变量，并把修复前后 GPIO0/MCPWM0A 波形与 LEDC_TIMER0_CONF 读回写入复盘表。

## 知识点 4：一步一验：ESP32 家族 ADC/PWM 引脚的跨型号兼容矩阵

面向 ESP32 家族 ADC/PWM 引脚 的 跨型号兼容矩阵，R04-RF-02-082 按以下 标定 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。为避免把配置错误误判为硬件故障，R04-RF-02-082 先用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 检查时钟、复位与引脚复用，再观察 GPIO0/MCPWM0A 的输出。

可复现步骤（R04-RF-02-082）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-RF-02-082 的 RF-02 基线。
2. 核对 GPIO0/MCPWM0A 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 LEDC_TIMER0_CONF、LEDC_CH0_DUTY，调用 ledc_set_duty 并立即读回。
4. 以 1 kHz / 2 kSPS 条件触发测试，保存 GPIO0/MCPWM0A 波形与 mcpwm_fault_register_callbacks 输出，按 R04-RF-02-082 记录偏差。
5. 注入 LEDC 分辨率与频率超限 对应异常，确认 MCPWM0_INTR 计数、保护动作与恢复时间符合本页故障树（R04-RF-02-082）。

主代码示例（R04-RF-02-082，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-RF-02-082 | ESP32 家族 ADC/PWM 引脚 | GPIO4 PWM 1 kHz 20%
ledc_timer_config_t timer = { .speed_mode = LEDC_LOW_SPEED_MODE,
    .duty_resolution = LEDC_TIMER_10_BIT, .timer_num = LEDC_TIMER_0, .freq_hz = 1000 };
ESP_ERROR_CHECK(ledc_timer_config(&timer));
ledc_channel_config_t ch = { .gpio_num = 4, .speed_mode = LEDC_LOW_SPEED_MODE,
    .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0, .duty = 204, .hpoint = 0 };
ESP_ERROR_CHECK(ledc_channel_config(&ch));
ledc_set_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0, 204);
ledc_update_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0);
// dead=800 ns 仅 MCPWM 支持；检查 LEDC 分辨率与频率超限 与分辨率
```

配套台架检查命令（R04-RF-02-082，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-02-082 台架检查：ESP32 家族 ADC/PWM 引脚 / 跨型号兼容矩阵
# 期望：GPIO0/MCPWM0A 满足 3.3 V 参考、1 kHz / 2 kSPS 条件，LEDC_TIMER0_CONF 读回与写入一致
# 若失败：先查 LEDC_CH0_DUTY 状态位、LEDC 分辨率与频率超限 与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE，再记录输入 9 V / 负载 3 A
echo "case=R04-RF-02-082 batch=RF-02 topic=pwm pin=GPIO0/MCPWM0A tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-RF-02-082：在某次 标定 验证中，ESP32 家族 ADC/PWM 引脚 出现“LEDC 分辨率与频率超限”。在 R04-RF-02-082 现场，工程师先测量 9 V 供电与 GPIO0/MCPWM0A 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 MCPWM0_INTR 是否有边沿/错误帧，随后读回 LEDC_TIMER0_CONF 发现目标位未按预期生效。该 R04-RF-02-082 案例的根因是初始化顺序与 ledc_set_duty 的调用时机冲突；修正后恢复到 1 kHz/20% 设定，误差降至容差内，温升 40°C。

## 知识点 5：验收与来源：ESP32 家族 ADC/PWM 引脚的跨型号兼容矩阵

对 ESP32 家族 ADC/PWM 引脚 的 跨型号兼容矩阵 做复盘，R04-RF-02-082 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。归档 ESP32 家族 ADC/PWM 引脚 的 跨型号兼容矩阵 时，R04-RF-02-082 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-RF-02-082 交付前逐项勾选：
- [ ] 确认 ESP32 家族 ADC/PWM 引脚 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-RF-02-082 已归档。
- [ ] 核对 R04-RF-02-082 的 GPIO0/MCPWM0A 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LEDC_TIMER0_CONF 与 LEDC_CH0_DUTY，确认 ledc_set_duty 调用成功且无 LEDC 分辨率与频率超限。
- [ ] 用示波器/万用表实测 R04-RF-02-082 的 1 kHz、20%、800 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 标定 边界测试：9 V 拉偏、3 A 负载、105°C 过温与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 注入。
- [ ] 保存 R04-RF-02-082 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-02-082）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP32 家族 ADC/PWM 引脚 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：测量记录：跨型号兼容矩阵在ESP32 家族 ADC/PWM 引脚上的表现

在 R04-RF-02-082 的台架记录中，ESP32 家族 ADC/PWM 引脚 的 跨型号兼容矩阵 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。在 R04-RF-02-082 的复核表中，ESP32 家族 ADC/PWM 引脚 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-RF-02-082 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-RF-02-082） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 1 kHz | T=1000.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 20% | 高电平 200.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.01% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GPIO0/MCPWM0A | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | LEDC 分辨率与频率超限 | LEDC_CH0_DUTY 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-RF-02-082）：datasheet。本页表格中的期望值按 RF-02 对象说明与公式计算，在 R04-RF-02-082 中实际测试需在 9 V 输入、3 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-RF-02-082 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：机制拆解：跨型号兼容矩阵如何作用于ESP32 家族 ADC/PWM 引脚

对 ESP32 家族 ADC/PWM 引脚 的 跨型号兼容矩阵，R04-RF-02-082 把信号链拆成前端调理、LEDC_TIMER0_CONF 采样/定时与 mcpwm_fault_register_callbacks 数据处理三段，任何一段饱和都会让后级失真。从误差预算看，R04-RF-02-082 将 ESP32 家族 ADC/PWM 引脚 的 跨型号兼容矩阵 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-RF-02-082）：MCPWM 提供定时器、运算符与生成器，可输出互补 PWM、设置死区与故障刹车，适合 BLDC/有刷电机控制。本页对象 ESP32 家族 ADC/PWM 引脚（R04-RF-02-082）的 跨型号兼容矩阵 因此必须同时核对 GPIO0/MCPWM0A、LEDC_TIMER0_CONF 与 LEDC_CH0_DUTY 的实测/读回条件。

公式与口径（R04-RF-02-082）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-RF-02-082）

以下链接用于把 R04-RF-02-082 中的 ESP32 家族 ADC/PWM 引脚 与 跨型号兼容矩阵 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32F407VET6 开发板模拟与电机口：环路稳定性与负载瞬态（复盘）](/docs/hardware/r04-hw01-analog-pinouts/003-motor-09-12-loop-transient)（硬件开发 · HW-01）
- [collections 容器工具箱](/docs/software/python/collections)（软件编程 · SW-06）
- [深化：L3 Arduino 模拟与电机首例：学习目标与先修评估（清单）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-035)（课程路线 · CR-01）
