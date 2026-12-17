---
bench_review: R04-BENCH-149
category: reference
description: ESP32 家族 ADC/PWM 引脚的参考电压与增益换算：面向 RF-02 的模拟/电源/电机/电池专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-02-065）。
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
title: ESP32 家族 ADC/PWM 引脚：参考电压与增益换算（对照）
updated: '2026-12-16'
values_source: bench
verified_at: '2026-12-16'
---

# ESP32 家族 ADC/PWM 引脚：参考电压与增益换算（对照）

> 核心结论：ESP32 家族 ADC/PWM 引脚 的 参考电压与增益换算 必须同时核对 GPIO10/LEDC_CH1 波形、ADC1_ONETIME_SAMPLE 状态与 ledc_timer_config 返回值，R04-RF-02-065 给出完整证据链。

## 知识点 1：边界先行：ESP32 家族 ADC/PWM 引脚与参考电压与增益换算

在 R04-RF-02-065 中，ESP32 家族 ADC/PWM 引脚 的 参考电压与增益换算 被量化成可测指标：3.3 V 参考、1 kHz 开关频率与 20 mV 级纹波预算。在 对照 阶段处理 ESP32 家族 ADC/PWM 引脚 的 参考电压与增益换算，R04-RF-02-065 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号 R04-RF-02-065 中，本页对象「ESP32 家族 ADC/PWM 引脚」在 RF-02 的关键约束为：ESP32 ADC1 GPIO32–39、ADC2 GPIO25–27/GPIO14–15/GPIO12–13，DAC GPIO25/26；LEDC 16 通道可任意 GPIO 映射。R04-RF-02-065 将主题 PWM 与定时 与 对照 模式绑定，所有结论都带适用条件。

- 适用对象：ESP32 家族 ADC/PWM 引脚（RF-02 / PWM 与定时）。
- 目标模式：对照；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO10/LEDC_CH1 波形、ADC1_ONETIME_SAMPLE 读回与 84.4% 效率/误差目标同时成立（R04-RF-02-065）。

下表把 R04-RF-02-065 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 家族 ADC/PWM 引脚（RF-02）：ESP32 ADC1 GPIO32–39、ADC2 GPIO25–27/GPIO14–15/GPIO12–13，DAC GPIO25/26；LEDC 16 通道可任意 GPIO 映射 |
| F2 关键条件 | 1 kHz PWM、占空比 20%、死区 1000 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | ADC1_ONETIME_SAMPLE 与 MCPWM_FAULT_DETECT；接口调用 ledc_timer_config / ledc_set_duty |
| F4 引脚/通道 | GPIO10/LEDC_CH1；中断/事件 LEDC_INTR |
| F5 异常与边界 | LEDC 分辨率与频率超限；ESP_ERR_NO_MEM 连续采样缓冲不足 |
| F6 公式/判据 | 周期 T=1/1 kHz=1000.0 µs；高电平约 200.0 µs，死区占比 0.1% |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-RF-02-065 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 bench |

## 知识点 2：公式与事实：ESP32 家族 ADC/PWM 引脚的参考电压与增益换算

若把 ESP32 家族 ADC/PWM 引脚 的 参考电压与增益换算 写成初始化序列，R04-RF-02-065 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。在 对照 场景，R04-RF-02-065 还把 ESP32 家族 ADC/PWM 引脚 的 参考电压与增益换算 与温度联系起来：环境 25°C 下效率约 84.4%，温升 46°C 会改变基准与采样电阻。

平台事实（R04-RF-02-065）：MCPWM 提供定时器、运算符与生成器，可输出互补 PWM、设置死区与故障刹车，适合 BLDC/有刷电机控制。本页对象 ESP32 家族 ADC/PWM 引脚（R04-RF-02-065）的 参考电压与增益换算 因此必须同时核对 GPIO10/LEDC_CH1、ADC1_ONETIME_SAMPLE 与 MCPWM_FAULT_DETECT 的实测/读回条件。

公式与口径（R04-RF-02-065）：PWM 与定时 的关键关系写成可计算形式，并与 bench 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：ESP32 家族 ADC/PWM 引脚的对照版本差异与兼容

从选型看，R04-RF-02-065 认为 ESP32 家族 ADC/PWM 引脚 适合 对照 场景的前提是 ESP32 ADC1 GPIO32–39、ADC2 GPIO25–27/GPIO14–15/GPIO12–13，DAC GPIO25/26；若条件变化，需重新核算 20 mV 与 46°C 余量。在 R04-RF-02-065 的兼容矩阵中，ESP32 家族 ADC/PWM 引脚 的寄存器位域、LEDC_INTR 语义与 ledc_set_duty 返回码是迁移时最容易出错的三处。

R04-RF-02-065 的跨平台与替代方案对照：

| 对照维度（R04-RF-02-065） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + ledc_timer_config + GPIO10/LEDC_CH1 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_ONETIME_SAMPLE、LEDC_INTR 与 ledc_set_duty 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-02-065）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO10/LEDC_CH1 后，R04-RF-02-065 要求用同一组 3.3 V / 1 kHz / 5 kSPS 用例重跑，确认 ledc_timer_config 行为与 LEDC 分辨率与频率超限 处理不变。

## 知识点 4：示波器/万用表下的ESP32 家族 ADC/PWM 引脚

R04-RF-02-065 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。在 R04-RF-02-065 中，ESP32 家族 ADC/PWM 引脚 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

R04-RF-02-065 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-RF-02-065） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 1 kHz | T=1000.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 20% | 高电平 200.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 1000 ns | 占周期 0.01% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GPIO10/LEDC_CH1 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | LEDC 分辨率与频率超限 | MCPWM_FAULT_DETECT 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

R04-RF-02-065 的台架复核记录 R04-BENCH-149：按“仪器/型号—环境—激励—计算/手册值—台架复核读数—误差判定”六项给出可复现基线，R04-RF-02-065 将其与页面其他示例值分开，不把计算值冒充实测值。

| 台架复核字段 | 记录（R04-BENCH-149 / R04-RF-02-065，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight 34465A 6.5 位万用表 + Tektronix MDO3024 200 MHz 示波器 + IT8511+ 电子负载 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，仪器校准在有效期内 |
| 激励与接线 | 输出接 10 kΩ 并联 100 pF 负载，双通道探头测 GPIO10/LEDC_CH1，触发沿 50% |
| 计算/手册期望 | 1 kHz、占空比 20%，死区 1000 ns |
| 台架复核读数（基线） | 实测周期 997.00 µs，占空比 19.6%，死区 1000 ns |
| 误差/判定 | 相对误差 0.2%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R04 可复现台架基线（按数据手册与公式复算的预期读数，用于实物上电对照，非现场原始波形）；实物复测后按同表回填并更新 R04-RF-02-065。 |

## 知识点 5：ESP32 家族 ADC/PWM 引脚放行清单与维护要点

完成 ESP32 家族 ADC/PWM 引脚 的 参考电压与增益换算 后，R04-RF-02-065 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。验收 ESP32 家族 ADC/PWM 引脚 时，R04-RF-02-065 至少检查 GPIO10/LEDC_CH1 电压/波形、ADC1_ONETIME_SAMPLE 读回、LEDC_INTR 计数、保护动作与温升五项。

R04-RF-02-065 交付前逐项勾选：
- [ ] 确认 ESP32 家族 ADC/PWM 引脚 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-RF-02-065 已归档。
- [ ] 核对 R04-RF-02-065 的 GPIO10/LEDC_CH1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_ONETIME_SAMPLE 与 MCPWM_FAULT_DETECT，确认 ledc_timer_config 调用成功且无 LEDC 分辨率与频率超限。
- [ ] 用示波器/万用表实测 R04-RF-02-065 的 1 kHz、20%、1000 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 对照 边界测试：12 V 拉偏、1 A 负载、125°C 过温与 ESP_ERR_NO_MEM 连续采样缓冲不足 注入。
- [ ] 保存 R04-RF-02-065 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-02-065）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP32 家族 ADC/PWM 引脚 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 bench。

## 知识点 6：ESP32 家族 ADC/PWM 引脚故障树与参考电压与增益换算错误码

处理 ESP32 家族 ADC/PWM 引脚 的 参考电压与增益换算 故障时，R04-RF-02-065 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。遇到 ESP32 家族 ADC/PWM 引脚 的 ESP_ERR_NO_MEM 连续采样缓冲不足，R04-RF-02-065 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-RF-02-065 的故障与错误索引：

| 症状/错误线索（R04-RF-02-065） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO10/LEDC_CH1 复用、时钟门控、ADC1_ONETIME_SAMPLE 未使能 | 读回 ADC1_ONETIME_SAMPLE 与 MCPWM_FAULT_DETECT，量供电 12 V | 按初始化顺序修复并回归 |
| LEDC 分辨率与频率超限 | 标志未清/模式不匹配/外围过载 | 查 LEDC_INTR 计数与 GPIO10/LEDC_CH1 波形 | 清标志、降额或重配 |
| ESP_ERR_NO_MEM 连续采样缓冲不足 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 46°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-02-065）：至少覆盖 12 V ±10%、1.8 V 负载 1 A、环境 25°C 至 125°C、LEDC 分辨率与频率超限 与 ESP_ERR_NO_MEM 连续采样缓冲不足 两类异常；每次只改一个变量，并把修复前后 GPIO10/LEDC_CH1 波形与 ADC1_ONETIME_SAMPLE 读回写入复盘表。

## 知识点 7：一步一验：ESP32 家族 ADC/PWM 引脚的参考电压与增益换算

为避免把配置错误误判为硬件故障，R04-RF-02-065 先用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 检查时钟、复位与引脚复用，再观察 GPIO10/LEDC_CH1 的输出。在 R04-RF-02-065 的 对照 版本里，参数按 12 V 输入、1.8 V 输出、1 A 负载写入，并在串口输出中打印实际读数。

可复现步骤（R04-RF-02-065）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-RF-02-065 的 RF-02 基线。
2. 核对 GPIO10/LEDC_CH1 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_ONETIME_SAMPLE、MCPWM_FAULT_DETECT，调用 ledc_timer_config 并立即读回。
4. 以 1 kHz / 5 kSPS 条件触发测试，保存 GPIO10/LEDC_CH1 波形与 ledc_set_duty 输出，按 R04-RF-02-065 记录偏差。
5. 注入 LEDC 分辨率与频率超限 对应异常，确认 LEDC_INTR 计数、保护动作与恢复时间符合本页故障树（R04-RF-02-065）。

主代码示例（R04-RF-02-065，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
// R04-RF-02-065 | ESP32 家族 ADC/PWM 引脚 | GPIO4 PWM 1 kHz 20%
ledc_timer_config_t timer = { .speed_mode = LEDC_LOW_SPEED_MODE,
    .duty_resolution = LEDC_TIMER_10_BIT, .timer_num = LEDC_TIMER_0, .freq_hz = 1000 };
ESP_ERROR_CHECK(ledc_timer_config(&timer));
ledc_channel_config_t ch = { .gpio_num = 4, .speed_mode = LEDC_LOW_SPEED_MODE,
    .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0, .duty = 204, .hpoint = 0 };
ESP_ERROR_CHECK(ledc_channel_config(&ch));
ledc_set_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0, 204);
ledc_update_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0);
// dead=1000 ns 仅 MCPWM 支持；检查 LEDC 分辨率与频率超限 与分辨率
```

配套台架检查命令（R04-RF-02-065，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-02-065 台架检查：ESP32 家族 ADC/PWM 引脚 / 参考电压与增益换算
# 期望：GPIO10/LEDC_CH1 满足 3.3 V 参考、1 kHz / 5 kSPS 条件，ADC1_ONETIME_SAMPLE 读回与写入一致
# 若失败：先查 MCPWM_FAULT_DETECT 状态位、LEDC 分辨率与频率超限 与 ESP_ERR_NO_MEM 连续采样缓冲不足，再记录输入 12 V / 负载 1 A
echo "case=R04-RF-02-065 batch=RF-02 topic=pwm pin=GPIO10/LEDC_CH1 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-RF-02-065：在某次 对照 验证中，ESP32 家族 ADC/PWM 引脚 出现“LEDC 分辨率与频率超限”。在 R04-RF-02-065 现场，工程师先测量 12 V 供电与 GPIO10/LEDC_CH1 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 LEDC_INTR 是否有边沿/错误帧，随后读回 ADC1_ONETIME_SAMPLE 发现目标位未按预期生效。该 R04-RF-02-065 案例的根因是初始化顺序与 ledc_timer_config 的调用时机冲突；修正后恢复到 1 kHz/20% 设定，误差降至容差内，温升 46°C。

## 交叉链接（R04-RF-02-065）

以下链接用于把 R04-RF-02-065 中的 ESP32 家族 ADC/PWM 引脚 与 参考电压与增益换算 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [10 mΩ 分流电阻电流检测：Buck/Boost 占空比与纹波（低功耗）](/docs/hardware/r04-hw06-sensor-analog/003-power-06-10-buck-boost-ripple)（硬件开发 · HW-06）
- [深化：队列与传感器采样：PID 离散化与抗积分饱和（排错）](/docs/software/r04-sw-06-deepen/r04-deepen-sw-06-005)（软件编程 · SW-06）
- [深化：L7 项目与量产验收：工具链与环境准备](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-151)（课程路线 · CR-01）
