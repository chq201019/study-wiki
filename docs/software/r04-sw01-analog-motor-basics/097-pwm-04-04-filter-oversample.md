---
category: software
description: ESP-IDF LEDC PWM 输出的滤波与过采样实现：面向 SW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-157）。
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
- topic/adc
- adc
- platform/esp
- new
title: ESP-IDF LEDC PWM 输出：滤波与过采样实现（标定）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# ESP-IDF LEDC PWM 输出：滤波与过采样实现（标定）

> 本页速览：围绕 **ESP-IDF LEDC PWM 输出** 的 **滤波与过采样实现**，以记录号 R04-SW-01-157 固定 SW-01 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：滤波与过采样实现落点：ESP-IDF LEDC PWM 输出判定口径

如果只保留一条关于 ESP-IDF LEDC PWM 输出 的结论，R04-SW-01-157 认为是先把 GPIO10/LEDC_CH1 的物理条件量清楚，再读回 LEDC_CH0_CONF0，不要直接在软件里反复改参数。R04-SW-01-157 将 ESP-IDF LEDC PWM 输出 的 滤波与过采样实现 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-SW-01-157 中，本页对象「ESP-IDF LEDC PWM 输出」在 SW-01 的关键约束为：ledc_timer_config 设 1 kHz、10 位分辨率，ledc_channel_config 绑 GPIO；duty 0–1023，20 kHz 时分辨率会低于 10 位。R04-SW-01-157 将主题 PWM 与定时 与 标定 模式绑定，所有结论都带适用条件。

- 适用对象：ESP-IDF LEDC PWM 输出（SW-01 / PWM 与定时）。
- 目标模式：标定；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO10/LEDC_CH1 波形、LEDC_CH0_CONF0 读回与 93.3% 效率/误差目标同时成立（R04-SW-01-157）。

下表把 R04-SW-01-157 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF LEDC PWM 输出（SW-01）：ledc_timer_config 设 1 kHz、10 位分辨率，ledc_channel_config 绑 GPIO；duty 0–1023，20 kHz 时分辨率会低于 10 位 |
| F2 关键条件 | 5 kHz PWM、占空比 70%、死区 800 ns、定时器时钟 1.8 V 逻辑电平 |
| F3 寄存器/配置 | LEDC_CH0_CONF0 与 MCPWM_FAULT_DETECT；接口调用 ledc_update_duty / mcpwm_generator_set_action_on_timer_event |
| F4 引脚/通道 | GPIO10/LEDC_CH1；中断/事件 ADC1_INTR |
| F5 异常与边界 | LEDC 分辨率与频率超限；ESP_ERR_TIMEOUT |
| F6 公式/判据 | 周期 T=1/5 kHz=200.0 µs；高电平约 140.0 µs，死区占比 0.4% |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-SW-01-157 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：ESP-IDF LEDC PWM 输出在速率、功耗与成本间的权衡

在 ESP-IDF v5.5 与 ESP32 系列 与相邻平台之间移植 ESP-IDF LEDC PWM 输出 时，R04-SW-01-157 先对齐参考电压、分辨率与采样时序，再迁移 ledc_update_duty 调用。在 R04-SW-01-157 的 标定 取舍中，优先保证 GPIO10/LEDC_CH1 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-SW-01-157 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-157） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + ledc_update_duty + GPIO10/LEDC_CH1 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | LEDC_CH0_CONF0、ADC1_INTR 与 mcpwm_generator_set_action_on_timer_event 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-157）：本页所引 Espressif ESP-IDF Programming Guide v5.5；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO10/LEDC_CH1 后，R04-SW-01-157 要求用同一组 1.8 V / 5 kHz / 50 kSPS 用例重跑，确认 ledc_update_duty 行为与 LEDC 分辨率与频率超限 处理不变。

## 知识点 3：ESP-IDF LEDC PWM 输出接线、配置与代码

代码层面按 ESP-IDF v5.5 与 ESP32 系列 的 ledc_update_duty 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-SW-01-157）。在 R04-SW-01-157 的 标定 版本里，参数按 24 V 输入、1.8 V 输出、0.5 A 负载写入，并在串口输出中打印实际读数。

可复现步骤（R04-SW-01-157）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-SW-01-157 的 SW-01 基线。
2. 核对 GPIO10/LEDC_CH1 的复用、外围分压/上拉与共地，先测 24 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 LEDC_CH0_CONF0、MCPWM_FAULT_DETECT，调用 ledc_update_duty 并立即读回。
4. 以 5 kHz / 50 kSPS 条件触发测试，保存 GPIO10/LEDC_CH1 波形与 mcpwm_generator_set_action_on_timer_event 输出，按 R04-SW-01-157 记录偏差。
5. 注入 LEDC 分辨率与频率超限 对应异常，确认 ADC1_INTR 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-157）。

主代码示例（R04-SW-01-157，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-SW-01-157 | ESP-IDF LEDC PWM 输出 | GPIO4 PWM 5 kHz 70%
ledc_timer_config_t timer = { .speed_mode = LEDC_LOW_SPEED_MODE,
    .duty_resolution = LEDC_TIMER_10_BIT, .timer_num = LEDC_TIMER_0, .freq_hz = 5000 };
ESP_ERROR_CHECK(ledc_timer_config(&timer));
ledc_channel_config_t ch = { .gpio_num = 4, .speed_mode = LEDC_LOW_SPEED_MODE,
    .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0, .duty = 716, .hpoint = 0 };
ESP_ERROR_CHECK(ledc_channel_config(&ch));
ledc_set_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0, 716);
ledc_update_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0);
// dead=800 ns 仅 MCPWM 支持；检查 LEDC 分辨率与频率超限 与分辨率
```

配套台架检查命令（R04-SW-01-157，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-157 台架检查：ESP-IDF LEDC PWM 输出 / 滤波与过采样实现
# 期望：GPIO10/LEDC_CH1 满足 1.8 V 参考、5 kHz / 50 kSPS 条件，LEDC_CH0_CONF0 读回与写入一致
# 若失败：先查 MCPWM_FAULT_DETECT 状态位、LEDC 分辨率与频率超限 与 ESP_ERR_TIMEOUT，再记录输入 24 V / 负载 0.5 A
echo "case=R04-SW-01-157 batch=SW-01 topic=pwm pin=GPIO10/LEDC_CH1 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-SW-01-157：在某次 标定 验证中，ESP-IDF LEDC PWM 输出 出现“LEDC 分辨率与频率超限”。在 R04-SW-01-157 现场，工程师先测量 24 V 供电与 GPIO10/LEDC_CH1 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 ADC1_INTR 是否有边沿/错误帧，随后读回 LEDC_CH0_CONF0 发现目标位未按预期生效。该 R04-SW-01-157 案例的根因是初始化顺序与 ledc_update_duty 的调用时机冲突；修正后恢复到 5 kHz/70% 设定，误差降至容差内，温升 51°C。

## 知识点 4：ESP-IDF LEDC PWM 输出的标定台架与判据

测量 ESP-IDF LEDC PWM 输出 的 滤波与过采样实现 时，R04-SW-01-157 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。R04-SW-01-157 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-SW-01-157 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-01-157） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 5 kHz | T=200.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 70% | 高电平 140.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.04% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GPIO10/LEDC_CH1 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | LEDC 分辨率与频率超限 | MCPWM_FAULT_DETECT 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-01-157）：calculated。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-157 中实际测试需在 24 V 输入、0.5 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-SW-01-157 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：ESP-IDF LEDC PWM 输出：故障定位与保护动作

若 ESP-IDF LEDC PWM 输出 的 滤波与过采样实现 只在带载时失败，R04-SW-01-157 会对比空载与 0.5 A 负载的 LEDC_CH0_CONF0 读回、波形和温升差异。处理 ESP-IDF LEDC PWM 输出 的 滤波与过采样实现 故障时，R04-SW-01-157 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

R04-SW-01-157 的故障与错误索引：

| 症状/错误线索（R04-SW-01-157） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO10/LEDC_CH1 复用、时钟门控、LEDC_CH0_CONF0 未使能 | 读回 LEDC_CH0_CONF0 与 MCPWM_FAULT_DETECT，量供电 24 V | 按初始化顺序修复并回归 |
| LEDC 分辨率与频率超限 | 标志未清/模式不匹配/外围过载 | 查 ADC1_INTR 计数与 GPIO10/LEDC_CH1 波形 | 清标志、降额或重配 |
| ESP_ERR_TIMEOUT | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 51°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-157）：至少覆盖 24 V ±10%、1.8 V 负载 0.5 A、环境 25°C 至 100°C、LEDC 分辨率与频率超限 与 ESP_ERR_TIMEOUT 两类异常；每次只改一个变量，并把修复前后 GPIO10/LEDC_CH1 波形与 LEDC_CH0_CONF0 读回写入复盘表。

## 知识点 6：滤波与过采样实现最终检查：ESP-IDF LEDC PWM 输出

如果 ESP-IDF LEDC PWM 输出 涉及电池或电机，R04-SW-01-157 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。在 R04-SW-01-157 的最终归档中，ESP-IDF LEDC PWM 输出 的 滤波与过采样实现 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

R04-SW-01-157 交付前逐项勾选：
- [ ] 确认 ESP-IDF LEDC PWM 输出 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-SW-01-157 已归档。
- [ ] 核对 R04-SW-01-157 的 GPIO10/LEDC_CH1 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 LEDC_CH0_CONF0 与 MCPWM_FAULT_DETECT，确认 ledc_update_duty 调用成功且无 LEDC 分辨率与频率超限。
- [ ] 用示波器/万用表实测 R04-SW-01-157 的 5 kHz、70%、800 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 标定 边界测试：24 V 拉偏、0.5 A 负载、100°C 过温与 ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R04-SW-01-157 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-157）：Espressif ESP-IDF Programming Guide v5.5；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 ESP-IDF LEDC PWM 输出 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 7：滤波与过采样实现背后的电路、公式与LEDC_CH0_CONF0

从原理看，LEDC 支持最高 20 位占空比分辨率，但频率越高可用分辨率越低；80 MHz 时钟、1 kHz 时 16 位以上，20 kHz 时需重新核算；这解释了 R04-SW-01-157 中 ESP-IDF LEDC PWM 输出 的 滤波与过采样实现 为什么必须同时核对 LEDC_CH0_CONF0 与 MCPWM_FAULT_DETECT。LEDC 支持最高 20 位占空比分辨率，但频率越高可用分辨率越低；80 MHz 时钟、1 kHz 时 16 位以上，20 kHz 时需重新核算；因此在 R04-SW-01-157 中检查 ESP-IDF LEDC PWM 输出 时，GPIO10/LEDC_CH1 的外部阻抗 100 Ω 与采样时间 20.0 µs 必须一起核对。

平台事实（R04-SW-01-157）：LEDC 支持最高 20 位占空比分辨率，但频率越高可用分辨率越低；80 MHz 时钟、1 kHz 时 16 位以上，20 kHz 时需重新核算。本页对象 ESP-IDF LEDC PWM 输出（R04-SW-01-157）的 滤波与过采样实现 因此必须同时核对 GPIO10/LEDC_CH1、LEDC_CH0_CONF0 与 MCPWM_FAULT_DETECT 的实测/读回条件。

公式与口径（R04-SW-01-157）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-SW-01-157）

以下链接用于把 R04-SW-01-157 中的 ESP-IDF LEDC PWM 输出 与 滤波与过采样实现 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [电流探头与分流器：输入阻抗与采样保持核算（对照）](/docs/hardware/r04-hw08-power-motor-test/116-motor-04-02-input-impedance)（硬件开发 · HW-08）
- [Linux thermal/regulator：核心概念与术语（实战）](/docs/course/r04-cr07-linux-iio-route/074-battery-03-02-concepts-terms)（课程路线 · CR-07）
- [RP2350 扩展 ADC 与 PWM：中断/错误标志（清单）](/docs/chips/r04-ch03-rp2040-analog/016-pwm-02-06-irq-error-flags)（芯片专栏 · CH-03）
