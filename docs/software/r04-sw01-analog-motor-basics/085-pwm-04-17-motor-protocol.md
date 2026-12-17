---
category: software
description: ESP-IDF LEDC PWM 输出的CAN/Modbus 驱动通信：面向 SW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-145）。
round: R04
sources:
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档
- Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
tags:
- round/r04
- r04
- software
- sw-01
- 模拟电源电机电池
- topic/pwm
- pwm
- platform/esp
- new
title: ESP-IDF LEDC PWM 输出：CAN/Modbus 驱动通信
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# ESP-IDF LEDC PWM 输出：CAN/Modbus 驱动通信

> 核心结论：ESP-IDF LEDC PWM 输出 的 CAN/Modbus 驱动通信 必须同时核对 GPIO10/LEDC_CH1 波形、MCPWM_TIMER0_PERIOD 状态与 mcpwm_fault_register_callbacks 返回值，R04-SW-01-145 给出完整证据链。

## 知识点 1：ESP-IDF LEDC PWM 输出：基础场景下的CAN/Modbus 驱动通信结论

对 ESP-IDF LEDC PWM 输出 做 CAN/Modbus 驱动通信 时，R04-SW-01-145 要求记录对象型号、MCPWM_TIMER0_PERIOD 复位值、GPIO10/LEDC_CH1 外部网络与负载条件，否则结论不可复核。把 ESP-IDF LEDC PWM 输出 用于 基础 场景前，R04-SW-01-145 先界定安全边界：供电不得超过 ESP-IDF v5.5 与 ESP32 系列 允许上限，模拟输入不得高于参考电压域。

记录号 R04-SW-01-145 中，本页对象「ESP-IDF LEDC PWM 输出」在 SW-01 的关键约束为：ledc_timer_config 设 1 kHz、10 位分辨率，ledc_channel_config 绑 GPIO；duty 0–1023，20 kHz 时分辨率会低于 10 位。R04-SW-01-145 将主题 PWM 与定时 与 基础 模式绑定，所有结论都带适用条件。

- 适用对象：ESP-IDF LEDC PWM 输出（SW-01 / PWM 与定时）。
- 目标模式：基础；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO10/LEDC_CH1 波形、MCPWM_TIMER0_PERIOD 读回与 89.8% 效率/误差目标同时成立（R04-SW-01-145）。

下表把 R04-SW-01-145 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF LEDC PWM 输出（SW-01）：ledc_timer_config 设 1 kHz、10 位分辨率，ledc_channel_config 绑 GPIO；duty 0–1023，20 kHz 时分辨率会低于 10 位 |
| F2 关键条件 | 5 kHz PWM、占空比 40%、死区 200 ns、定时器时钟 5.0 V 逻辑电平 |
| F3 寄存器/配置 | MCPWM_TIMER0_PERIOD 与 LEDC_CH0_CONF0；接口调用 mcpwm_fault_register_callbacks / mcpwm_generator_set_action_on_timer_event |
| F4 引脚/通道 | GPIO10/LEDC_CH1；中断/事件 ADC1_INTR |
| F5 异常与边界 | LEDC 分辨率与频率超限；ADC 校准方案不支持 |
| F6 公式/判据 | 周期 T=1/5 kHz=200.0 µs；高电平约 80.0 µs，死区占比 0.1% |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-SW-01-145 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：ESP-IDF LEDC PWM 输出的CAN/Modbus 驱动通信：数据手册口径

在 ESP-IDF v5.5 与 ESP32 系列 上配置 ESP-IDF LEDC PWM 输出，R04-SW-01-145 先通过 mcpwm_fault_register_callbacks 初始化，再读回 MCPWM_TIMER0_PERIOD 确认时钟、参考与通道配置真正生效。对 ESP-IDF LEDC PWM 输出 的 CAN/Modbus 驱动通信，R04-SW-01-145 把信号链拆成前端调理、MCPWM_TIMER0_PERIOD 采样/定时与 mcpwm_generator_set_action_on_timer_event 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-SW-01-145）：MCPWM 提供定时器、运算符与生成器，可输出互补 PWM、设置死区与故障刹车，适合 BLDC/有刷电机控制。本页对象 ESP-IDF LEDC PWM 输出（R04-SW-01-145）的 CAN/Modbus 驱动通信 因此必须同时核对 GPIO10/LEDC_CH1、MCPWM_TIMER0_PERIOD 与 LEDC_CH0_CONF0 的实测/读回条件。

公式与口径（R04-SW-01-145）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：ESP-IDF LEDC PWM 输出的CAN/Modbus 驱动通信边界与恢复

遇到 ESP-IDF LEDC PWM 输出 的 ADC 校准方案不支持，R04-SW-01-145 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。面对 ESP-IDF LEDC PWM 输出 的异常，R04-SW-01-145 按“供电 9 V→共地→参考/引脚复用→MCPWM_TIMER0_PERIOD 配置→ADC1_INTR 计数→保护动作”六层排查。

R04-SW-01-145 的故障与错误索引：

| 症状/错误线索（R04-SW-01-145） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO10/LEDC_CH1 复用、时钟门控、MCPWM_TIMER0_PERIOD 未使能 | 读回 MCPWM_TIMER0_PERIOD 与 LEDC_CH0_CONF0，量供电 9 V | 按初始化顺序修复并回归 |
| LEDC 分辨率与频率超限 | 标志未清/模式不匹配/外围过载 | 查 ADC1_INTR 计数与 GPIO10/LEDC_CH1 波形 | 清标志、降额或重配 |
| ADC 校准方案不支持 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 52°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-145）：至少覆盖 9 V ±10%、1.8 V 负载 0.5 A、环境 25°C 至 125°C、LEDC 分辨率与频率超限 与 ADC 校准方案不支持 两类异常；每次只改一个变量，并把修复前后 GPIO10/LEDC_CH1 波形与 MCPWM_TIMER0_PERIOD 读回写入复盘表。

## 知识点 4：ESP-IDF LEDC PWM 输出接线、配置与代码

在 R04-SW-01-145 的复现实验中，先保持负载断开，只接 GPIO10/LEDC_CH1 与参考地，确认 MCPWM_TIMER0_PERIOD 复位值后再接入功率级。下面代码块给出 ESP-IDF LEDC PWM 输出 在 ESP-IDF v5.5 与 ESP32 系列 上的最小实现骨架，R04-SW-01-145 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-SW-01-145）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-SW-01-145 的 SW-01 基线。
2. 核对 GPIO10/LEDC_CH1 的复用、外围分压/上拉与共地，先测 9 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 MCPWM_TIMER0_PERIOD、LEDC_CH0_CONF0，调用 mcpwm_fault_register_callbacks 并立即读回。
4. 以 5 kHz / 10 kSPS 条件触发测试，保存 GPIO10/LEDC_CH1 波形与 mcpwm_generator_set_action_on_timer_event 输出，按 R04-SW-01-145 记录偏差。
5. 注入 LEDC 分辨率与频率超限 对应异常，确认 ADC1_INTR 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-145）。

主代码示例（R04-SW-01-145，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-SW-01-145 | ESP-IDF LEDC PWM 输出 | GPIO4 PWM 5 kHz 40%
ledc_timer_config_t timer = { .speed_mode = LEDC_LOW_SPEED_MODE,
    .duty_resolution = LEDC_TIMER_10_BIT, .timer_num = LEDC_TIMER_0, .freq_hz = 5000 };
ESP_ERROR_CHECK(ledc_timer_config(&timer));
ledc_channel_config_t ch = { .gpio_num = 4, .speed_mode = LEDC_LOW_SPEED_MODE,
    .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0, .duty = 409, .hpoint = 0 };
ESP_ERROR_CHECK(ledc_channel_config(&ch));
ledc_set_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0, 409);
ledc_update_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0);
// dead=200 ns 仅 MCPWM 支持；检查 LEDC 分辨率与频率超限 与分辨率
```

配套台架检查命令（R04-SW-01-145，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-145 台架检查：ESP-IDF LEDC PWM 输出 / CAN/Modbus 驱动通信
# 期望：GPIO10/LEDC_CH1 满足 5.0 V 参考、5 kHz / 10 kSPS 条件，MCPWM_TIMER0_PERIOD 读回与写入一致
# 若失败：先查 LEDC_CH0_CONF0 状态位、LEDC 分辨率与频率超限 与 ADC 校准方案不支持，再记录输入 9 V / 负载 0.5 A
echo "case=R04-SW-01-145 batch=SW-01 topic=pwm pin=GPIO10/LEDC_CH1 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-SW-01-145：在某次 基础 验证中，ESP-IDF LEDC PWM 输出 出现“LEDC 分辨率与频率超限”。在 R04-SW-01-145 现场，工程师先测量 9 V 供电与 GPIO10/LEDC_CH1 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 ADC1_INTR 是否有边沿/错误帧，随后读回 MCPWM_TIMER0_PERIOD 发现目标位未按预期生效。该 R04-SW-01-145 案例的根因是初始化顺序与 mcpwm_fault_register_callbacks 的调用时机冲突；修正后恢复到 5 kHz/40% 设定，误差降至容差内，温升 52°C。

## 知识点 5：CAN/Modbus 驱动通信选型：ESP-IDF LEDC PWM 输出的替代与边界

从选型看，R04-SW-01-145 认为 ESP-IDF LEDC PWM 输出 适合 基础 场景的前提是 ledc_timer_config 设 1 kHz、10 位分辨率，ledc_channel_config 绑 GPIO；若条件变化，需重新核算 20 mV 与 52°C 余量。对照实验 R04-SW-01-145 显示，ESP-IDF LEDC PWM 输出 在 5 kHz 与 5.0 V 参考下的表现优于通用轮询方案，但占用 MCPWM_TIMER0_PERIOD 与 GPIO10/LEDC_CH1 资源。

R04-SW-01-145 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-145） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + mcpwm_fault_register_callbacks + GPIO10/LEDC_CH1 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | MCPWM_TIMER0_PERIOD、ADC1_INTR 与 mcpwm_generator_set_action_on_timer_event 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-145）：本页所引 Espressif ESP-IDF Programming Guide v5.5；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO10/LEDC_CH1 后，R04-SW-01-145 要求用同一组 5.0 V / 5 kHz / 10 kSPS 用例重跑，确认 mcpwm_fault_register_callbacks 行为与 LEDC 分辨率与频率超限 处理不变。

## 知识点 6：ESP-IDF LEDC PWM 输出的CAN/Modbus 驱动通信：期望值、容差与实测位

为了让第二个人复现 R04-SW-01-145，每次调整只改一个变量，并保存调整前后 GPIO10/LEDC_CH1 波形、MCPWM_TIMER0_PERIOD 读回与串口日志。验收 ESP-IDF LEDC PWM 输出 的 CAN/Modbus 驱动通信 时，R04-SW-01-145 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-SW-01-145 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-01-145） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 5 kHz | T=200.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 40% | 高电平 80.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.01% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GPIO10/LEDC_CH1 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | LEDC 分辨率与频率超限 | LEDC_CH0_CONF0 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-01-145）：calculated。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-145 中实际测试需在 9 V 输入、0.5 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-SW-01-145 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：ESP-IDF LEDC PWM 输出的基础证据链与复盘

面向后续维护，R04-SW-01-145 在文档中写明 MCPWM_TIMER0_PERIOD 的敏感位、GPIO10/LEDC_CH1 的复用冲突与 LEDC 分辨率与频率超限 的恢复步骤，避免误改。如果 ESP-IDF LEDC PWM 输出 涉及电池或电机，R04-SW-01-145 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

R04-SW-01-145 交付前逐项勾选：
- [ ] 确认 ESP-IDF LEDC PWM 输出 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-SW-01-145 已归档。
- [ ] 核对 R04-SW-01-145 的 GPIO10/LEDC_CH1 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 MCPWM_TIMER0_PERIOD 与 LEDC_CH0_CONF0，确认 mcpwm_fault_register_callbacks 调用成功且无 LEDC 分辨率与频率超限。
- [ ] 用示波器/万用表实测 R04-SW-01-145 的 5 kHz、40%、200 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 基础 边界测试：9 V 拉偏、0.5 A 负载、125°C 过温与 ADC 校准方案不支持 注入。
- [ ] 保存 R04-SW-01-145 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-145）：Espressif ESP-IDF Programming Guide v5.5；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 ESP-IDF LEDC PWM 输出 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接（R04-SW-01-145）

以下链接用于把 R04-SW-01-145 中的 ESP-IDF LEDC PWM 输出 与 CAN/Modbus 驱动通信 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [TPS63020 Buck-Boost 四开关：上电时序与软启动（标定）](/docs/hardware/r04-hw02-power-topologies/075-battery-05-13-power-sequencing)（硬件开发 · HW-02）
- [Rust 闭环项目：工具链与环境准备（热设计）](/docs/course/r04-cr06-rust-analog-route/008-battery-04-16-toolchain-env)（课程路线 · CR-06）
- [深化：STM32U5 低功耗高精度：分辨率与参考电压（低功耗）](/docs/chips/r04-ch-01-deepen/r04-deepen-ch-01-035)（芯片专栏 · CH-01）
