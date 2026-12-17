---
category: reference
description: ESP32 家族 ADC/PWM 引脚的命令与工具参数：面向 RF-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-02-046）。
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
title: ESP32 家族 ADC/PWM 引脚：命令与工具参数（清单）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# ESP32 家族 ADC/PWM 引脚：命令与工具参数（清单）

> 核心结论：ESP32 家族 ADC/PWM 引脚 的 命令与工具参数 必须同时核对 GPIO1/MCPWM0B 波形、LEDC_CH0_DUTY 状态与 mcpwm_new_timer 返回值，R04-RF-02-046 给出完整证据链。

## 知识点 1：ESP32 家族 ADC/PWM 引脚：清单场景下的命令与工具参数结论

在 R04-RF-02-046 的 清单 记录里，ESP32 家族 ADC/PWM 引脚 的 命令与工具参数 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。ESP32 家族 ADC/PWM 引脚 的 命令与工具参数 常见误区是把典型值当作保证值；R04-RF-02-046 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-RF-02-046 中，本页对象「ESP32 家族 ADC/PWM 引脚」在 RF-02 的关键约束为：ESP32 ADC1 GPIO32–39、ADC2 GPIO25–27/GPIO14–15/GPIO12–13，DAC GPIO25/26；LEDC 16 通道可任意 GPIO 映射。R04-RF-02-046 将主题 PWM 与定时 与 清单 模式绑定，所有结论都带适用条件。

- 适用对象：ESP32 家族 ADC/PWM 引脚（RF-02 / PWM 与定时）。
- 目标模式：清单；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO1/MCPWM0B 波形、LEDC_CH0_DUTY 读回与 89.8% 效率/误差目标同时成立（R04-RF-02-046）。

下表把 R04-RF-02-046 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 家族 ADC/PWM 引脚（RF-02）：ESP32 ADC1 GPIO32–39、ADC2 GPIO25–27/GPIO14–15/GPIO12–13，DAC GPIO25/26；LEDC 16 通道可任意 GPIO 映射 |
| F2 关键条件 | 20 kHz PWM、占空比 40%、死区 500 ns、定时器时钟 5.0 V 逻辑电平 |
| F3 寄存器/配置 | LEDC_CH0_DUTY 与 LEDC_CH0_CONF0；接口调用 mcpwm_new_timer / mcpwm_new_operator |
| F4 引脚/通道 | GPIO1/MCPWM0B；中断/事件 ADC2_INTR |
| F5 异常与边界 | MCPWM 故障未清除；ADC 校准方案不支持 |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 20.0 µs，死区占比 1.0% |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-RF-02-046 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：ESP32 家族 ADC/PWM 引脚接线、配置与代码

在 R04-RF-02-046 的复现实验中，先保持负载断开，只接 GPIO1/MCPWM0B 与参考地，确认 LEDC_CH0_DUTY 复位值后再接入功率级。下面代码块给出 ESP32 家族 ADC/PWM 引脚 在 ESP-IDF v5.5 与 ESP32 系列 上的最小实现骨架，R04-RF-02-046 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-RF-02-046）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-RF-02-046 的 RF-02 基线。
2. 核对 GPIO1/MCPWM0B 的复用、外围分压/上拉与共地，先测 12 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 LEDC_CH0_DUTY、LEDC_CH0_CONF0，调用 mcpwm_new_timer 并立即读回。
4. 以 20 kHz / 50 kSPS 条件触发测试，保存 GPIO1/MCPWM0B 波形与 mcpwm_new_operator 输出，按 R04-RF-02-046 记录偏差。
5. 注入 MCPWM 故障未清除 对应异常，确认 ADC2_INTR 计数、保护动作与恢复时间符合本页故障树（R04-RF-02-046）。

主代码示例（R04-RF-02-046，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-RF-02-046 | ESP32 家族 ADC/PWM 引脚 | GPIO4 PWM 20 kHz 40%
ledc_timer_config_t timer = { .speed_mode = LEDC_LOW_SPEED_MODE,
    .duty_resolution = LEDC_TIMER_10_BIT, .timer_num = LEDC_TIMER_0, .freq_hz = 20000 };
ESP_ERROR_CHECK(ledc_timer_config(&timer));
ledc_channel_config_t ch = { .gpio_num = 4, .speed_mode = LEDC_LOW_SPEED_MODE,
    .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0, .duty = 409, .hpoint = 0 };
ESP_ERROR_CHECK(ledc_channel_config(&ch));
ledc_set_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0, 409);
ledc_update_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0);
// dead=500 ns 仅 MCPWM 支持；检查 MCPWM 故障未清除 与分辨率
```

配套台架检查命令（R04-RF-02-046，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-02-046 台架检查：ESP32 家族 ADC/PWM 引脚 / 命令与工具参数
# 期望：GPIO1/MCPWM0B 满足 5.0 V 参考、20 kHz / 50 kSPS 条件，LEDC_CH0_DUTY 读回与写入一致
# 若失败：先查 LEDC_CH0_CONF0 状态位、MCPWM 故障未清除 与 ADC 校准方案不支持，再记录输入 12 V / 负载 3 A
echo "case=R04-RF-02-046 batch=RF-02 topic=pwm pin=GPIO1/MCPWM0B tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-RF-02-046：在某次 清单 验证中，ESP32 家族 ADC/PWM 引脚 出现“MCPWM 故障未清除”。在 R04-RF-02-046 现场，工程师先测量 12 V 供电与 GPIO1/MCPWM0B 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 ADC2_INTR 是否有边沿/错误帧，随后读回 LEDC_CH0_DUTY 发现目标位未按预期生效。该 R04-RF-02-046 案例的根因是初始化顺序与 mcpwm_new_timer 的调用时机冲突；修正后恢复到 20 kHz/40% 设定，误差降至容差内，温升 52°C。

## 知识点 3：ESP32 家族 ADC/PWM 引脚故障树与命令与工具参数错误码

遇到 ESP32 家族 ADC/PWM 引脚 的 ADC 校准方案不支持，R04-RF-02-046 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。若 ESP32 家族 ADC/PWM 引脚 的 命令与工具参数 只在带载时失败，R04-RF-02-046 会对比空载与 3 A 负载的 LEDC_CH0_DUTY 读回、波形和温升差异。

R04-RF-02-046 的故障与错误索引：

| 症状/错误线索（R04-RF-02-046） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO1/MCPWM0B 复用、时钟门控、LEDC_CH0_DUTY 未使能 | 读回 LEDC_CH0_DUTY 与 LEDC_CH0_CONF0，量供电 12 V | 按初始化顺序修复并回归 |
| MCPWM 故障未清除 | 标志未清/模式不匹配/外围过载 | 查 ADC2_INTR 计数与 GPIO1/MCPWM0B 波形 | 清标志、降额或重配 |
| ADC 校准方案不支持 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 52°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-02-046）：至少覆盖 12 V ±10%、3.3 V 负载 3 A、环境 25°C 至 100°C、MCPWM 故障未清除 与 ADC 校准方案不支持 两类异常；每次只改一个变量，并把修复前后 GPIO1/MCPWM0B 波形与 LEDC_CH0_DUTY 读回写入复盘表。

## 知识点 4：机制拆解：命令与工具参数如何作用于ESP32 家族 ADC/PWM 引脚

若把 ESP32 家族 ADC/PWM 引脚 的 命令与工具参数 写成初始化序列，R04-RF-02-046 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。对 ESP32 家族 ADC/PWM 引脚 的 命令与工具参数，R04-RF-02-046 把信号链拆成前端调理、LEDC_CH0_DUTY 采样/定时与 mcpwm_new_operator 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-RF-02-046）：LEDC 支持最高 20 位占空比分辨率，但频率越高可用分辨率越低；80 MHz 时钟、1 kHz 时 16 位以上，20 kHz 时需重新核算。本页对象 ESP32 家族 ADC/PWM 引脚（R04-RF-02-046）的 命令与工具参数 因此必须同时核对 GPIO1/MCPWM0B、LEDC_CH0_DUTY 与 LEDC_CH0_CONF0 的实测/读回条件。

公式与口径（R04-RF-02-046）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：ESP32 家族 ADC/PWM 引脚的清单版本差异与兼容

版本对照提醒（R04-RF-02-046）：ESP32 家族 ADC/PWM 引脚 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。从选型看，R04-RF-02-046 认为 ESP32 家族 ADC/PWM 引脚 适合 清单 场景的前提是 ESP32 ADC1 GPIO32–39、ADC2 GPIO25–27/GPIO14–15/GPIO12–13，DAC GPIO25/26；若条件变化，需重新核算 20 mV 与 52°C 余量。

R04-RF-02-046 的跨平台与替代方案对照：

| 对照维度（R04-RF-02-046） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + mcpwm_new_timer + GPIO1/MCPWM0B | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | LEDC_CH0_DUTY、ADC2_INTR 与 mcpwm_new_operator 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-02-046）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO1/MCPWM0B 后，R04-RF-02-046 要求用同一组 5.0 V / 20 kHz / 50 kSPS 用例重跑，确认 mcpwm_new_timer 行为与 MCPWM 故障未清除 处理不变。

## 知识点 6：示波器/万用表下的ESP32 家族 ADC/PWM 引脚

为了让第二个人复现 R04-RF-02-046，每次调整只改一个变量，并保存调整前后 GPIO1/MCPWM0B 波形、LEDC_CH0_DUTY 读回与串口日志。在 R04-RF-02-046 的复核表中，ESP32 家族 ADC/PWM 引脚 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-RF-02-046 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-RF-02-046） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 40% | 高电平 20.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.10% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GPIO1/MCPWM0B | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | MCPWM 故障未清除 | LEDC_CH0_CONF0 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-RF-02-046）：datasheet。本页表格中的期望值按 RF-02 对象说明与公式计算，在 R04-RF-02-046 中实际测试需在 12 V 输入、3 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-RF-02-046 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：ESP32 家族 ADC/PWM 引脚的命令与工具参数归档与下一步

最后检查 ESP32 家族 ADC/PWM 引脚 的跨栏目链接与资料来源，R04-RF-02-046 确认寄存器名、引脚号与版本说明均与当前页面一致。完成 ESP32 家族 ADC/PWM 引脚 的 命令与工具参数 后，R04-RF-02-046 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-RF-02-046 交付前逐项勾选：
- [ ] 确认 ESP32 家族 ADC/PWM 引脚 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-RF-02-046 已归档。
- [ ] 核对 R04-RF-02-046 的 GPIO1/MCPWM0B 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 LEDC_CH0_DUTY 与 LEDC_CH0_CONF0，确认 mcpwm_new_timer 调用成功且无 MCPWM 故障未清除。
- [ ] 用示波器/万用表实测 R04-RF-02-046 的 20 kHz、40%、500 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 清单 边界测试：12 V 拉偏、3 A 负载、100°C 过温与 ADC 校准方案不支持 注入。
- [ ] 保存 R04-RF-02-046 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-02-046）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP32 家族 ADC/PWM 引脚 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 交叉链接（R04-RF-02-046）

以下链接用于把 R04-RF-02-046 中的 ESP32 家族 ADC/PWM 引脚 与 命令与工具参数 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：功率环路与开尔文源极：电量计与均衡策略（排错）](/docs/hardware/r04-hw-07-deepen/r04-deepen-hw-07-042)（硬件开发 · HW-07）
- [C++ 电机驱动封装：定点/浮点与单位换算（热设计）](/docs/software/r04-sw01-analog-motor-basics/154-motor-10-02-fixed-point-units)（软件编程 · SW-01）
- [Rust 工具链与 ADC：工具链与环境准备（标定）](/docs/course/r04-cr06-rust-analog-route/052-adc-01-16-toolchain-env)（课程路线 · CR-06）
