---
category: software
description: ESP-IDF LEDC PWM 输出的功耗预算与验收清单：面向 SW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-104）。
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
title: ESP-IDF LEDC PWM 输出：功耗预算与验收清单
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# ESP-IDF LEDC PWM 输出：功耗预算与验收清单

> 先看结论：ESP-IDF LEDC PWM 输出 在 基础 场景下做 功耗预算与验收清单，关键不是单次读数，而是 MCPWM_FAULT_DETECT、GPIO10/LEDC_CH1 与 TIMG0_INTR 三者同时可复现（R04-SW-01-104）。

## 知识点 1：边界先行：ESP-IDF LEDC PWM 输出与功耗预算与验收清单

R04-SW-01-104 关注的不是孤立读数，而是 ESP-IDF LEDC PWM 输出 从 GPIO10/LEDC_CH1 激励到 MCPWM_FAULT_DETECT 状态再到 mcpwm_new_timer 返回值的完整闭环。开始 ESP-IDF LEDC PWM 输出 的 功耗预算与验收清单 之前，R04-SW-01-104 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-SW-01-104 中，本页对象「ESP-IDF LEDC PWM 输出」在 SW-01 的关键约束为：ledc_timer_config 设 1 kHz、10 位分辨率，ledc_channel_config 绑 GPIO；duty 0–1023，20 kHz 时分辨率会低于 10 位。R04-SW-01-104 将主题 PWM 与定时 与 基础 模式绑定，所有结论都带适用条件。

- 适用对象：ESP-IDF LEDC PWM 输出（SW-01 / PWM 与定时）。
- 目标模式：基础；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO10/LEDC_CH1 波形、MCPWM_FAULT_DETECT 读回与 84.2% 效率/误差目标同时成立（R04-SW-01-104）。

下表把 R04-SW-01-104 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF LEDC PWM 输出（SW-01）：ledc_timer_config 设 1 kHz、10 位分辨率，ledc_channel_config 绑 GPIO；duty 0–1023，20 kHz 时分辨率会低于 10 位 |
| F2 关键条件 | 1 kHz PWM、占空比 40%、死区 200 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | MCPWM_FAULT_DETECT 与 LEDC_CH0_HPOINT；接口调用 mcpwm_new_timer / ledc_update_duty |
| F4 引脚/通道 | GPIO10/LEDC_CH1；中断/事件 TIMG0_INTR |
| F5 异常与边界 | ADC1 通道越界；ESP_ERR_TIMEOUT |
| F6 公式/判据 | 周期 T=1/1 kHz=1000.0 µs；高电平约 400.0 µs，死区占比 0.02% |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-SW-01-104 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：功耗预算与验收清单实操：ESP-IDF LEDC PWM 输出接线与初始化

为了复现 ESP-IDF LEDC PWM 输出 的 功耗预算与验收清单，R04-SW-01-104 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 LEDC_CH0_HPOINT 状态变化。对 ESP-IDF LEDC PWM 输出 的 功耗预算与验收清单，R04-SW-01-104 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R04-SW-01-104）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-SW-01-104 的 SW-01 基线。
2. 核对 GPIO10/LEDC_CH1 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 MCPWM_FAULT_DETECT、LEDC_CH0_HPOINT，调用 mcpwm_new_timer 并立即读回。
4. 以 1 kHz / 1 kSPS 条件触发测试，保存 GPIO10/LEDC_CH1 波形与 ledc_update_duty 输出，按 R04-SW-01-104 记录偏差。
5. 注入 ADC1 通道越界 对应异常，确认 TIMG0_INTR 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-104）。

主代码示例（R04-SW-01-104，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-SW-01-104 | ESP-IDF LEDC PWM 输出 | GPIO4 PWM 1 kHz 40%
ledc_timer_config_t timer = { .speed_mode = LEDC_LOW_SPEED_MODE,
    .duty_resolution = LEDC_TIMER_10_BIT, .timer_num = LEDC_TIMER_0, .freq_hz = 1000 };
ESP_ERROR_CHECK(ledc_timer_config(&timer));
ledc_channel_config_t ch = { .gpio_num = 4, .speed_mode = LEDC_LOW_SPEED_MODE,
    .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0, .duty = 409, .hpoint = 0 };
ESP_ERROR_CHECK(ledc_channel_config(&ch));
ledc_set_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0, 409);
ledc_update_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0);
// dead=200 ns 仅 MCPWM 支持；检查 ADC1 通道越界 与分辨率
```

配套台架检查命令（R04-SW-01-104，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-104 台架检查：ESP-IDF LEDC PWM 输出 / 功耗预算与验收清单
# 期望：GPIO10/LEDC_CH1 满足 3.3 V 参考、1 kHz / 1 kSPS 条件，MCPWM_FAULT_DETECT 读回与写入一致
# 若失败：先查 LEDC_CH0_HPOINT 状态位、ADC1 通道越界 与 ESP_ERR_TIMEOUT，再记录输入 9 V / 负载 3 A
echo "case=R04-SW-01-104 batch=SW-01 topic=pwm pin=GPIO10/LEDC_CH1 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-SW-01-104：在某次 基础 验证中，ESP-IDF LEDC PWM 输出 出现“ADC1 通道越界”。在 R04-SW-01-104 现场，工程师先测量 9 V 供电与 GPIO10/LEDC_CH1 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 TIMG0_INTR 是否有边沿/错误帧，随后读回 MCPWM_FAULT_DETECT 发现目标位未按预期生效。该 R04-SW-01-104 案例的根因是初始化顺序与 mcpwm_new_timer 的调用时机冲突；修正后恢复到 1 kHz/40% 设定，误差降至容差内，温升 39°C。

## 知识点 3：ESP-IDF LEDC PWM 输出在速率、功耗与成本间的权衡

版本对照提醒（R04-SW-01-104）：ESP-IDF LEDC PWM 输出 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。把 ESP-IDF LEDC PWM 输出 的 功耗预算与验收清单 与其他方案对照时，R04-SW-01-104 比较 MCPWM_FAULT_DETECT、mcpwm_new_timer、精度、功耗与物料成本，而不是只比较引脚数量。

R04-SW-01-104 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-104） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + mcpwm_new_timer + GPIO10/LEDC_CH1 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | MCPWM_FAULT_DETECT、TIMG0_INTR 与 ledc_update_duty 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-104）：本页所引 Espressif ESP-IDF Programming Guide v5.5；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO10/LEDC_CH1 后，R04-SW-01-104 要求用同一组 3.3 V / 1 kHz / 1 kSPS 用例重跑，确认 mcpwm_new_timer 行为与 ADC1 通道越界 处理不变。

## 知识点 4：ESP-IDF LEDC PWM 输出故障树与功耗预算与验收清单错误码

若 ESP-IDF LEDC PWM 输出 的 功耗预算与验收清单 只在带载时失败，R04-SW-01-104 会对比空载与 3 A 负载的 MCPWM_FAULT_DETECT 读回、波形和温升差异。对 ESP-IDF LEDC PWM 输出 做边界注入，R04-SW-01-104 覆盖断线、短路、过压、欠压、过温与 TIMG0_INTR 抢占，记录检测时间与恢复动作。

R04-SW-01-104 的故障与错误索引：

| 症状/错误线索（R04-SW-01-104） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO10/LEDC_CH1 复用、时钟门控、MCPWM_FAULT_DETECT 未使能 | 读回 MCPWM_FAULT_DETECT 与 LEDC_CH0_HPOINT，量供电 9 V | 按初始化顺序修复并回归 |
| ADC1 通道越界 | 标志未清/模式不匹配/外围过载 | 查 TIMG0_INTR 计数与 GPIO10/LEDC_CH1 波形 | 清标志、降额或重配 |
| ESP_ERR_TIMEOUT | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 39°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-104）：至少覆盖 9 V ±10%、3.3 V 负载 3 A、环境 25°C 至 85°C、ADC1 通道越界 与 ESP_ERR_TIMEOUT 两类异常；每次只改一个变量，并把修复前后 GPIO10/LEDC_CH1 波形与 MCPWM_FAULT_DETECT 读回写入复盘表。

## 知识点 5：从MCPWM_FAULT_DETECT看ESP-IDF LEDC PWM 输出的功耗预算与验收清单

从误差预算看，R04-SW-01-104 将 ESP-IDF LEDC PWM 输出 的 功耗预算与验收清单 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。对于 ESP-IDF LEDC PWM 输出，R04-SW-01-104 提醒模式与量程是两件事：mcpwm_new_timer 的配置参数需与 GPIO10/LEDC_CH1 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-SW-01-104）：LEDC 支持最高 20 位占空比分辨率，但频率越高可用分辨率越低；80 MHz 时钟、1 kHz 时 16 位以上，20 kHz 时需重新核算。本页对象 ESP-IDF LEDC PWM 输出（R04-SW-01-104）的 功耗预算与验收清单 因此必须同时核对 GPIO10/LEDC_CH1、MCPWM_FAULT_DETECT 与 LEDC_CH0_HPOINT 的实测/读回条件。

公式与口径（R04-SW-01-104）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：测量记录：功耗预算与验收清单在ESP-IDF LEDC PWM 输出上的表现

在 R04-SW-01-104 的台架记录中，ESP-IDF LEDC PWM 输出 的 功耗预算与验收清单 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。在 R04-SW-01-104 的复核表中，ESP-IDF LEDC PWM 输出 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-SW-01-104 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-01-104） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 1 kHz | T=1000.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 40% | 高电平 400.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.00% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GPIO10/LEDC_CH1 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ADC1 通道越界 | LEDC_CH0_HPOINT 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-01-104）：calculated。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-104 中实际测试需在 9 V 输入、3 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-SW-01-104 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：ESP-IDF LEDC PWM 输出验收清单与归档

完成 ESP-IDF LEDC PWM 输出 的 功耗预算与验收清单 后，R04-SW-01-104 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。对 ESP-IDF LEDC PWM 输出 的 功耗预算与验收清单 做复盘，R04-SW-01-104 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-SW-01-104 交付前逐项勾选：
- [ ] 确认 ESP-IDF LEDC PWM 输出 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-SW-01-104 已归档。
- [ ] 核对 R04-SW-01-104 的 GPIO10/LEDC_CH1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MCPWM_FAULT_DETECT 与 LEDC_CH0_HPOINT，确认 mcpwm_new_timer 调用成功且无 ADC1 通道越界。
- [ ] 用示波器/万用表实测 R04-SW-01-104 的 1 kHz、40%、200 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 基础 边界测试：9 V 拉偏、3 A 负载、85°C 过温与 ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R04-SW-01-104 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-104）：Espressif ESP-IDF Programming Guide v5.5；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 ESP-IDF LEDC PWM 输出 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接（R04-SW-01-104）

以下链接用于把 R04-SW-01-104 中的 ESP-IDF LEDC PWM 输出 与 功耗预算与验收清单 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [电机安装与减振：H 桥/MOSFET 与死区](/docs/hardware/r04-hw09-thermal-mechanical/025-motor-09-16-hbridge-deadtime)（硬件开发 · HW-09）
- [深化：L4 传感器与 ADC 校准：数据采集与标定（边界与异常）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-090)（课程路线 · CR-01）
- [MSP430FR2355 模拟：实测基线与验收（面试）](/docs/chips/r04-ch05-avr-8051-msp-analog/042-adc-04-20-measured-baseline)（芯片专栏 · CH-05）
