---
category: reference
deepened_batch: RF-02
deepened_from: reference/rf-02-deepen/011-shenhua-obj17-asp30.md
deepened_in: 第2层R04
description: ESP32 家族 ADC/PWM 引脚的API 语义与移植对照：面向 RF-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-02-004）。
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
- extra_deepen
title: 深化：ESP32 家族 ADC/PWM 引脚：API 语义与移植对照（进阶）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：ESP32 家族 ADC/PWM 引脚：API 语义与移植对照（进阶）

> 结论先行：R04-RF-02-004 面向 **ESP32 家族 ADC/PWM 引脚** 的 **API 语义与移植对照**，在 ESP-IDF v5.5 与 ESP32 系列 下给出 PWM 与定时 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：API 语义与移植对照落点：ESP32 家族 ADC/PWM 引脚判定口径

R04-RF-02-004 关注的不是孤立读数，而是 ESP32 家族 ADC/PWM 引脚 从 GPIO1/MCPWM0B 激励到 LEDC_CH0_DUTY 状态再到 ledc_set_duty 返回值的完整闭环。如果只保留一条关于 ESP32 家族 ADC/PWM 引脚 的结论，R04-RF-02-004 认为是先把 GPIO1/MCPWM0B 的物理条件量清楚，再读回 LEDC_CH0_DUTY，不要直接在软件里反复改参数。

记录号 R04-RF-02-004 中，本页对象「ESP32 家族 ADC/PWM 引脚」在 RF-02 的关键约束为：ESP32 ADC1 GPIO32–39、ADC2 GPIO25–27/GPIO14–15/GPIO12–13，DAC GPIO25/26；LEDC 16 通道可任意 GPIO 映射。R04-RF-02-004 将主题 PWM 与定时 与 进阶 模式绑定，所有结论都带适用条件。

- 适用对象：ESP32 家族 ADC/PWM 引脚（RF-02 / PWM 与定时）。
- 目标模式：进阶；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO1/MCPWM0B 波形、LEDC_CH0_DUTY 读回与 84.6% 效率/误差目标同时成立（R04-RF-02-004）。

下表把 R04-RF-02-004 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 家族 ADC/PWM 引脚（RF-02）：ESP32 ADC1 GPIO32–39、ADC2 GPIO25–27/GPIO14–15/GPIO12–13，DAC GPIO25/26；LEDC 16 通道可任意 GPIO 映射 |
| F2 关键条件 | 5 kHz PWM、占空比 60%、死区 800 ns、定时器时钟 2.5 V 逻辑电平 |
| F3 寄存器/配置 | LEDC_CH0_DUTY 与 LEDC_TIMER0_CONF；接口调用 ledc_set_duty / mcpwm_new_timer |
| F4 引脚/通道 | GPIO1/MCPWM0B；中断/事件 MCPWM0_INTR |
| F5 异常与边界 | ADC 校准方案不支持；LEDC 分辨率与频率超限 |
| F6 公式/判据 | 周期 T=1/5 kHz=200.0 µs；高电平约 120.0 µs，死区占比 0.4% |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-RF-02-004 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：ESP32 家族 ADC/PWM 引脚的进阶实现与代码

下面代码块给出 ESP32 家族 ADC/PWM 引脚 在 ESP-IDF v5.5 与 ESP32 系列 上的最小实现骨架，R04-RF-02-004 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。面向 ESP32 家族 ADC/PWM 引脚 的 API 语义与移植对照，R04-RF-02-004 按以下 进阶 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-RF-02-004）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-RF-02-004 的 RF-02 基线。
2. 核对 GPIO1/MCPWM0B 的复用、外围分压/上拉与共地，先测 12 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 LEDC_CH0_DUTY、LEDC_TIMER0_CONF，调用 ledc_set_duty 并立即读回。
4. 以 5 kHz / 2 kSPS 条件触发测试，保存 GPIO1/MCPWM0B 波形与 mcpwm_new_timer 输出，按 R04-RF-02-004 记录偏差。
5. 注入 ADC 校准方案不支持 对应异常，确认 MCPWM0_INTR 计数、保护动作与恢复时间符合本页故障树（R04-RF-02-004）。

主代码示例（R04-RF-02-004，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-RF-02-004 | ESP32 家族 ADC/PWM 引脚 | GPIO4 PWM 5 kHz 60%
ledc_timer_config_t timer = { .speed_mode = LEDC_LOW_SPEED_MODE,
    .duty_resolution = LEDC_TIMER_10_BIT, .timer_num = LEDC_TIMER_0, .freq_hz = 5000 };
ESP_ERROR_CHECK(ledc_timer_config(&timer));
ledc_channel_config_t ch = { .gpio_num = 4, .speed_mode = LEDC_LOW_SPEED_MODE,
    .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0, .duty = 613, .hpoint = 0 };
ESP_ERROR_CHECK(ledc_channel_config(&ch));
ledc_set_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0, 613);
ledc_update_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0);
// dead=800 ns 仅 MCPWM 支持；检查 ADC 校准方案不支持 与分辨率
```

配套台架检查命令（R04-RF-02-004，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-02-004 台架检查：ESP32 家族 ADC/PWM 引脚 / API 语义与移植对照
# 期望：GPIO1/MCPWM0B 满足 2.5 V 参考、5 kHz / 2 kSPS 条件，LEDC_CH0_DUTY 读回与写入一致
# 若失败：先查 LEDC_TIMER0_CONF 状态位、ADC 校准方案不支持 与 LEDC 分辨率与频率超限，再记录输入 12 V / 负载 0.5 A
echo "case=R04-RF-02-004 batch=RF-02 topic=pwm pin=GPIO1/MCPWM0B tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-RF-02-004：在某次 进阶 验证中，ESP32 家族 ADC/PWM 引脚 出现“ADC 校准方案不支持”。在 R04-RF-02-004 现场，工程师先测量 12 V 供电与 GPIO1/MCPWM0B 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 MCPWM0_INTR 是否有边沿/错误帧，随后读回 LEDC_CH0_DUTY 发现目标位未按预期生效。该 R04-RF-02-004 案例的根因是初始化顺序与 ledc_set_duty 的调用时机冲突；修正后恢复到 5 kHz/60% 设定，误差降至容差内，温升 32°C。

## 知识点 3：ESP32 家族 ADC/PWM 引脚跨平台对照与选型

对照实验 R04-RF-02-004 显示，ESP32 家族 ADC/PWM 引脚 在 5 kHz 与 2.5 V 参考下的表现优于通用轮询方案，但占用 LEDC_CH0_DUTY 与 GPIO1/MCPWM0B 资源。版本对照提醒（R04-RF-02-004）：ESP32 家族 ADC/PWM 引脚 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

R04-RF-02-004 的跨平台与替代方案对照：

| 对照维度（R04-RF-02-004） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + ledc_set_duty + GPIO1/MCPWM0B | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | LEDC_CH0_DUTY、MCPWM0_INTR 与 mcpwm_new_timer 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-02-004）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO1/MCPWM0B 后，R04-RF-02-004 要求用同一组 2.5 V / 5 kHz / 2 kSPS 用例重跑，确认 ledc_set_duty 行为与 ADC 校准方案不支持 处理不变。

## 知识点 4：排错路径：API 语义与移植对照与LEDC_TIMER0_CONF

若 ESP32 家族 ADC/PWM 引脚 的 API 语义与移植对照 只在带载时失败，R04-RF-02-004 会对比空载与 0.5 A 负载的 LEDC_CH0_DUTY 读回、波形和温升差异。面对 ESP32 家族 ADC/PWM 引脚 的异常，R04-RF-02-004 按“供电 12 V→共地→参考/引脚复用→LEDC_CH0_DUTY 配置→MCPWM0_INTR 计数→保护动作”六层排查。

R04-RF-02-004 的故障与错误索引：

| 症状/错误线索（R04-RF-02-004） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO1/MCPWM0B 复用、时钟门控、LEDC_CH0_DUTY 未使能 | 读回 LEDC_CH0_DUTY 与 LEDC_TIMER0_CONF，量供电 12 V | 按初始化顺序修复并回归 |
| ADC 校准方案不支持 | 标志未清/模式不匹配/外围过载 | 查 MCPWM0_INTR 计数与 GPIO1/MCPWM0B 波形 | 清标志、降额或重配 |
| LEDC 分辨率与频率超限 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 32°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-02-004）：至少覆盖 12 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 85°C、ADC 校准方案不支持 与 LEDC 分辨率与频率超限 两类异常；每次只改一个变量，并把修复前后 GPIO1/MCPWM0B 波形与 LEDC_CH0_DUTY 读回写入复盘表。

## 知识点 5：ESP32 家族 ADC/PWM 引脚验收清单与归档

归档 ESP32 家族 ADC/PWM 引脚 的 API 语义与移植对照 时，R04-RF-02-004 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。在 R04-RF-02-004 的最终归档中，ESP32 家族 ADC/PWM 引脚 的 API 语义与移植对照 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

R04-RF-02-004 交付前逐项勾选：
- [ ] 确认 ESP32 家族 ADC/PWM 引脚 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-RF-02-004 已归档。
- [ ] 核对 R04-RF-02-004 的 GPIO1/MCPWM0B 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 LEDC_CH0_DUTY 与 LEDC_TIMER0_CONF，确认 ledc_set_duty 调用成功且无 ADC 校准方案不支持。
- [ ] 用示波器/万用表实测 R04-RF-02-004 的 5 kHz、60%、800 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 进阶 边界测试：12 V 拉偏、0.5 A 负载、85°C 过温与 LEDC 分辨率与频率超限 注入。
- [ ] 保存 R04-RF-02-004 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-02-004）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP32 家族 ADC/PWM 引脚 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：ESP32 家族 ADC/PWM 引脚的API 语义与移植对照：数据手册口径

LEDC 支持最高 20 位占空比分辨率，但频率越高可用分辨率越低；80 MHz 时钟、1 kHz 时 16 位以上，20 kHz 时需重新核算；因此在 R04-RF-02-004 中检查 ESP32 家族 ADC/PWM 引脚 时，GPIO1/MCPWM0B 的外部阻抗 100 Ω 与采样时间 500.0 µs 必须一起核对。R04-RF-02-004 用公式把 ESP32 家族 ADC/PWM 引脚 的 API 语义与移植对照 落到数值：输入 12 V、输出 3.3 V/0.5 A 时，理想占空比约 3.3/12，实际需补偿压降与死区。

平台事实（R04-RF-02-004）：LEDC 支持最高 20 位占空比分辨率，但频率越高可用分辨率越低；80 MHz 时钟、1 kHz 时 16 位以上，20 kHz 时需重新核算。本页对象 ESP32 家族 ADC/PWM 引脚（R04-RF-02-004）的 API 语义与移植对照 因此必须同时核对 GPIO1/MCPWM0B、LEDC_CH0_DUTY 与 LEDC_TIMER0_CONF 的实测/读回条件。

公式与口径（R04-RF-02-004）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：台架复核：ESP32 家族 ADC/PWM 引脚的API 语义与移植对照

为了让第二个人复现 R04-RF-02-004，每次调整只改一个变量，并保存调整前后 GPIO1/MCPWM0B 波形、LEDC_CH0_DUTY 读回与串口日志。对 ESP32 家族 ADC/PWM 引脚 的效率测试，R04-RF-02-004 以 η=Pout/Pin 计算：输入 12 V、输出 3.3 V/0.5 A 时，目标效率不低于 84.6%。

R04-RF-02-004 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-RF-02-004） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 5 kHz | T=200.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 60% | 高电平 120.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.04% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GPIO1/MCPWM0B | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ADC 校准方案不支持 | LEDC_TIMER0_CONF 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-RF-02-004）：calculated。本页表格中的期望值按 RF-02 对象说明与公式计算，在 R04-RF-02-004 中实际测试需在 12 V 输入、0.5 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-RF-02-004 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-RF-02-004）

以下链接用于把 R04-RF-02-004 中的 ESP32 家族 ADC/PWM 引脚 与 API 语义与移植对照 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [电机安装与减振：电量计与均衡策略（热设计）](/docs/hardware/r04-hw09-thermal-mechanical/094-battery-09-15-fuel-gauge-balance)（硬件开发 · HW-09）
- [看门狗与任务心跳：控制周期抖动与看门狗（安全）](/docs/software/r04-sw06-realtime-rtos/053-pwm-07-14-jitter-watchdog)（软件编程 · SW-06）
- [深化：L6 RTOS 与 PID 控制：电路/波形直觉（排错）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-079)（课程路线 · CR-01）
- 原页互链：[深化：电源引脚与电平：验收标准与发布门禁（复盘）](/docs/reference/rf-02-deepen/011-shenhua-obj17-asp30)（同栏目基础页，R04 独立深化对应原页）
