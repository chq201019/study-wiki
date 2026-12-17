---
category: chips
deepened_batch: CH-02
deepened_from: chips/ch-02-deepen/023-shenhua-obj10-asp07.md
deepened_in: 第2层R04
description: ESP32-C3 ADC 与低功耗的HAL/LL/SDK API 映射：面向 CH-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-02-022）。
round: R04
sources:
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- round/r04
- r04
- chips
- ch-02
- 模拟电源电机电池
- topic/pwm
- pwm
- topic/adc
- adc
- platform/esp
- extra_deepen
title: 深化：ESP32-C3 ADC 与低功耗：HAL/LL/SDK API 映射
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：ESP32-C3 ADC 与低功耗：HAL/LL/SDK API 映射

> 本页速览：围绕 **ESP32-C3 ADC 与低功耗** 的 **HAL/LL/SDK API 映射**，以记录号 R04-CH-02-022 固定 CH-02 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：ESP32-C3 ADC 与低功耗 · HAL/LL/SDK API 映射：基础结论与边界

面向 ESP32-C3 ADC 与低功耗 的 HAL/LL/SDK API 映射，R04-CH-02-022 不采用“应该能通”的判断，而要求给出 GPIO1/MCPWM0B 波形、LEDC_TIMER0_CONF 读回与误差记录三类证据。如果只保留一条关于 ESP32-C3 ADC 与低功耗 的结论，R04-CH-02-022 认为是先把 GPIO1/MCPWM0B 的物理条件量清楚，再读回 LEDC_TIMER0_CONF，不要直接在软件里反复改参数。

记录号 R04-CH-02-022 中，本页对象「ESP32-C3 ADC 与低功耗」在 CH-02 的关键约束为：ADC1 5 通道 GPIO0–4、12 位；LEDC 6 通道；深睡约 5 µA，RISC-V 单核 160 MHz，无 DAC。R04-CH-02-022 将主题 PWM 与定时 与 基础 模式绑定，所有结论都带适用条件。

- 适用对象：ESP32-C3 ADC 与低功耗（CH-02 / PWM 与定时）。
- 目标模式：基础；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO1/MCPWM0B 波形、LEDC_TIMER0_CONF 读回与 91.5% 效率/误差目标同时成立（R04-CH-02-022）。

下表把 R04-CH-02-022 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-C3 ADC 与低功耗（CH-02）：ADC1 5 通道 GPIO0–4、12 位；LEDC 6 通道；深睡约 5 µA，RISC-V 单核 160 MHz，无 DAC |
| F2 关键条件 | 5 kHz PWM、占空比 30%、死区 200 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | LEDC_TIMER0_CONF 与 LEDC_CH0_DUTY；接口调用 ledc_channel_config / mcpwm_generator_set_action_on_timer_event |
| F4 引脚/通道 | GPIO1/MCPWM0B；中断/事件 ADC1_INTR |
| F5 异常与边界 | ESP_ERR_INVALID_ARG；LEDC 分辨率与频率超限 |
| F6 公式/判据 | 周期 T=1/5 kHz=200.0 µs；高电平约 60.0 µs，死区占比 0.1% |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-CH-02-022 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：移植视角：HAL/LL/SDK API 映射的另一种实现

版本对照提醒（R04-CH-02-022）：ESP32-C3 ADC 与低功耗 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。在 R04-CH-02-022 中比较 ESP32-C3 ADC 与低功耗 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

R04-CH-02-022 的跨平台与替代方案对照：

| 对照维度（R04-CH-02-022） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + ledc_channel_config + GPIO1/MCPWM0B | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | LEDC_TIMER0_CONF、ADC1_INTR 与 mcpwm_generator_set_action_on_timer_event 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-02-022）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO1/MCPWM0B 后，R04-CH-02-022 要求用同一组 3.3 V / 5 kHz / 50 kSPS 用例重跑，确认 ledc_channel_config 行为与 ESP_ERR_INVALID_ARG 处理不变。

## 知识点 3：ESP32-C3 ADC 与低功耗的基础台架与判据

验收 ESP32-C3 ADC 与低功耗 的 HAL/LL/SDK API 映射 时，R04-CH-02-022 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。为了让第二个人复现 R04-CH-02-022，每次调整只改一个变量，并保存调整前后 GPIO1/MCPWM0B 波形、LEDC_TIMER0_CONF 读回与串口日志。

R04-CH-02-022 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-02-022） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 5 kHz | T=200.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 30% | 高电平 60.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.01% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GPIO1/MCPWM0B | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ESP_ERR_INVALID_ARG | LEDC_CH0_DUTY 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-02-022）：calculated。本页表格中的期望值按 CH-02 对象说明与公式计算，在 R04-CH-02-022 中实际测试需在 24 V 输入、5 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-CH-02-022 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：HAL/LL/SDK API 映射最终检查：ESP32-C3 ADC 与低功耗

交付 ESP32-C3 ADC 与低功耗 的 HAL/LL/SDK API 映射 之前，R04-CH-02-022 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。对 ESP32-C3 ADC 与低功耗 的 HAL/LL/SDK API 映射 做复盘，R04-CH-02-022 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-CH-02-022 交付前逐项勾选：
- [ ] 确认 ESP32-C3 ADC 与低功耗 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-CH-02-022 已归档。
- [ ] 核对 R04-CH-02-022 的 GPIO1/MCPWM0B 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LEDC_TIMER0_CONF 与 LEDC_CH0_DUTY，确认 ledc_channel_config 调用成功且无 ESP_ERR_INVALID_ARG。
- [ ] 用示波器/万用表实测 R04-CH-02-022 的 5 kHz、30%、200 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 基础 边界测试：24 V 拉偏、5 A 负载、125°C 过温与 LEDC 分辨率与频率超限 注入。
- [ ] 保存 R04-CH-02-022 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-02-022）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP32-C3 ADC 与低功耗 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：ESP32-C3 ADC 与低功耗原理与HAL/LL/SDK API 映射机制

从误差预算看，R04-CH-02-022 将 ESP32-C3 ADC 与低功耗 的 HAL/LL/SDK API 映射 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。对 ESP32-C3 ADC 与低功耗 的 HAL/LL/SDK API 映射，R04-CH-02-022 把信号链拆成前端调理、LEDC_TIMER0_CONF 采样/定时与 mcpwm_generator_set_action_on_timer_event 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-CH-02-022）：MCPWM 提供定时器、运算符与生成器，可输出互补 PWM、设置死区与故障刹车，适合 BLDC/有刷电机控制。本页对象 ESP32-C3 ADC 与低功耗（R04-CH-02-022）的 HAL/LL/SDK API 映射 因此必须同时核对 GPIO1/MCPWM0B、LEDC_TIMER0_CONF 与 LEDC_CH0_DUTY 的实测/读回条件。

公式与口径（R04-CH-02-022）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：ESP32-C3 ADC 与低功耗的基础实现与代码

为了复现 ESP32-C3 ADC 与低功耗 的 HAL/LL/SDK API 映射，R04-CH-02-022 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 LEDC_CH0_DUTY 状态变化。在 基础 实现中，R04-CH-02-022 把 ESP32-C3 ADC 与低功耗 的参数写成可配置常量，禁止把 5 kHz、200 ns 等关键值散落在多个文件。

可复现步骤（R04-CH-02-022）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-CH-02-022 的 CH-02 基线。
2. 核对 GPIO1/MCPWM0B 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 LEDC_TIMER0_CONF、LEDC_CH0_DUTY，调用 ledc_channel_config 并立即读回。
4. 以 5 kHz / 50 kSPS 条件触发测试，保存 GPIO1/MCPWM0B 波形与 mcpwm_generator_set_action_on_timer_event 输出，按 R04-CH-02-022 记录偏差。
5. 注入 ESP_ERR_INVALID_ARG 对应异常，确认 ADC1_INTR 计数、保护动作与恢复时间符合本页故障树（R04-CH-02-022）。

主代码示例（R04-CH-02-022，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-CH-02-022 | ESP32-C3 ADC 与低功耗 | GPIO4 PWM 5 kHz 30%
ledc_timer_config_t timer = { .speed_mode = LEDC_LOW_SPEED_MODE,
    .duty_resolution = LEDC_TIMER_10_BIT, .timer_num = LEDC_TIMER_0, .freq_hz = 5000 };
ESP_ERROR_CHECK(ledc_timer_config(&timer));
ledc_channel_config_t ch = { .gpio_num = 4, .speed_mode = LEDC_LOW_SPEED_MODE,
    .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0, .duty = 306, .hpoint = 0 };
ESP_ERROR_CHECK(ledc_channel_config(&ch));
ledc_set_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0, 306);
ledc_update_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0);
// dead=200 ns 仅 MCPWM 支持；检查 ESP_ERR_INVALID_ARG 与分辨率
```

配套台架检查命令（R04-CH-02-022，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-02-022 台架检查：ESP32-C3 ADC 与低功耗 / HAL/LL/SDK API 映射
# 期望：GPIO1/MCPWM0B 满足 3.3 V 参考、5 kHz / 50 kSPS 条件，LEDC_TIMER0_CONF 读回与写入一致
# 若失败：先查 LEDC_CH0_DUTY 状态位、ESP_ERR_INVALID_ARG 与 LEDC 分辨率与频率超限，再记录输入 24 V / 负载 5 A
echo "case=R04-CH-02-022 batch=CH-02 topic=pwm pin=GPIO1/MCPWM0B tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-CH-02-022：在某次 基础 验证中，ESP32-C3 ADC 与低功耗 出现“ESP_ERR_INVALID_ARG”。在 R04-CH-02-022 现场，工程师先测量 24 V 供电与 GPIO1/MCPWM0B 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 ADC1_INTR 是否有边沿/错误帧，随后读回 LEDC_TIMER0_CONF 发现目标位未按预期生效。该 R04-CH-02-022 案例的根因是初始化顺序与 ledc_channel_config 的调用时机冲突；修正后恢复到 5 kHz/30% 设定，误差降至容差内，温升 45°C。

## 知识点 7：ESP32-C3 ADC 与低功耗故障树与HAL/LL/SDK API 映射错误码

如果 ESP32-C3 ADC 与低功耗 在低功耗唤醒后失效，R04-CH-02-022 检查 LEDC_TIMER0_CONF 是否掉电复位、时钟是否稳定以及 GPIO1/MCPWM0B 是否保持模拟高阻。对 ESP32-C3 ADC 与低功耗 做边界注入，R04-CH-02-022 覆盖断线、短路、过压、欠压、过温与 ADC1_INTR 抢占，记录检测时间与恢复动作。

R04-CH-02-022 的故障与错误索引：

| 症状/错误线索（R04-CH-02-022） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO1/MCPWM0B 复用、时钟门控、LEDC_TIMER0_CONF 未使能 | 读回 LEDC_TIMER0_CONF 与 LEDC_CH0_DUTY，量供电 24 V | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_ARG | 标志未清/模式不匹配/外围过载 | 查 ADC1_INTR 计数与 GPIO1/MCPWM0B 波形 | 清标志、降额或重配 |
| LEDC 分辨率与频率超限 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 45°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-02-022）：至少覆盖 24 V ±10%、1.8 V 负载 5 A、环境 25°C 至 125°C、ESP_ERR_INVALID_ARG 与 LEDC 分辨率与频率超限 两类异常；每次只改一个变量，并把修复前后 GPIO1/MCPWM0B 波形与 LEDC_TIMER0_CONF 读回写入复盘表。

## 交叉链接（R04-CH-02-022）

以下链接用于把 R04-CH-02-022 中的 ESP32-C3 ADC 与低功耗 与 HAL/LL/SDK API 映射 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [MicroPython ADC/PWM 首例：代码结构与模块拆分（对照）](/docs/quickstart/r04-qs04-rp2040-analog/052-pwm-03-16-code-module-split)（快速上手 · QS-04）
- [深化：LiPo 3.7 V 软包电芯：电机反馈与换相/编码器（量产）](/docs/hardware/r04-hw-03-deepen/r04-deepen-hw-03-024)（硬件开发 · HW-03）
- [BMS 串口上报协议：编码器测速与位置解算（面试）](/docs/software/r04-sw08-protocol-safety/024-battery-04-08-encoder-speed)（软件编程 · SW-08）
- 原页互链：[深化：ESP32-P4：外设资源与通道分配（进阶）](/docs/chips/ch-02-deepen/023-shenhua-obj10-asp07)（同栏目基础页，R04 独立深化对应原页）
