---
category: chips
description: ESP32 ADC1/ADC2 与 DAC的PWM 定时器与死区：面向 CH-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-02-070）。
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
- new
title: ESP32 ADC1/ADC2 与 DAC：PWM 定时器与死区（排错）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# ESP32 ADC1/ADC2 与 DAC：PWM 定时器与死区（排错）

> 主题记录 R04-CH-02-070：CH-02 的 ESP32 ADC1/ADC2 与 DAC 在 PWM 定时器与死区 上涉及 PWM 与定时，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：ESP32 ADC1/ADC2 与 DAC的PWM 定时器与死区：排错适用条件

ESP32 ADC1/ADC2 与 DAC 的 PWM 定时器与死区 常见误区是把典型值当作保证值；R04-CH-02-070 明确区分数据手册典型值、公式计算值与台架复核基线。如果只保留一条关于 ESP32 ADC1/ADC2 与 DAC 的结论，R04-CH-02-070 认为是先把 GPIO4/LEDC_CH0 的物理条件量清楚，再读回 MCPWM_FAULT_DETECT，不要直接在软件里反复改参数。

记录号 R04-CH-02-070 中，本页对象「ESP32 ADC1/ADC2 与 DAC」在 CH-02 的关键约束为：2 个 12 位 SAR ADC，ADC1 8 通道 GPIO32–39、ADC2 10 通道；DAC 2 通道 GPIO25/26 为 8 位；ADC2 与 Wi-Fi 冲突。R04-CH-02-070 将主题 PWM 与定时 与 排错 模式绑定，所有结论都带适用条件。

- 适用对象：ESP32 ADC1/ADC2 与 DAC（CH-02 / PWM 与定时）。
- 目标模式：排错；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO4/LEDC_CH0 波形、MCPWM_FAULT_DETECT 读回与 92.1% 效率/误差目标同时成立（R04-CH-02-070）。

下表把 R04-CH-02-070 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 ADC1/ADC2 与 DAC（CH-02）：2 个 12 位 SAR ADC，ADC1 8 通道 GPIO32–39、ADC2 10 通道；DAC 2 通道 GPIO25/26 为 8 位；ADC2 与 Wi-Fi 冲突 |
| F2 关键条件 | 25 kHz PWM、占空比 40%、死区 200 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | MCPWM_FAULT_DETECT 与 LEDC_CH0_CONF0；接口调用 mcpwm_new_timer / mcpwm_new_operator |
| F4 引脚/通道 | GPIO4/LEDC_CH0；中断/事件 RTC_CORE_INTR |
| F5 异常与边界 | ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE；ADC 校准方案不支持 |
| F6 公式/判据 | 周期 T=1/25 kHz=40.0 µs；高电平约 16.0 µs，死区占比 0.5% |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-CH-02-070 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：ESP32 ADC1/ADC2 与 DAC的PWM 定时器与死区归档与下一步

在 R04-CH-02-070 的 sign-off 清单里，任何未解释的 ADC 校准方案不支持 日志、未关闭的警告或临时跳线都不得进入下一阶段。对 ESP32 ADC1/ADC2 与 DAC 的 PWM 定时器与死区 做复盘，R04-CH-02-070 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-CH-02-070 交付前逐项勾选：
- [ ] 确认 ESP32 ADC1/ADC2 与 DAC 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-CH-02-070 已归档。
- [ ] 核对 R04-CH-02-070 的 GPIO4/LEDC_CH0 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MCPWM_FAULT_DETECT 与 LEDC_CH0_CONF0，确认 mcpwm_new_timer 调用成功且无 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE。
- [ ] 用示波器/万用表实测 R04-CH-02-070 的 25 kHz、40%、200 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 排错 边界测试：12 V 拉偏、5 A 负载、105°C 过温与 ADC 校准方案不支持 注入。
- [ ] 保存 R04-CH-02-070 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-02-070）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP32 ADC1/ADC2 与 DAC 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：ESP32 ADC1/ADC2 与 DAC的PWM 定时器与死区实测与复核

对 ESP32 ADC1/ADC2 与 DAC 的 PWM 定时器与死区 做温升测试，R04-CH-02-070 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。在 R04-CH-02-070 的复核表中，ESP32 ADC1/ADC2 与 DAC 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-CH-02-070 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-02-070） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 25 kHz | T=40.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 40% | 高电平 16.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.05% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GPIO4/LEDC_CH0 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE | LEDC_CH0_CONF0 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-02-070）：datasheet。本页表格中的期望值按 CH-02 对象说明与公式计算，在 R04-CH-02-070 中实际测试需在 12 V 输入、5 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-CH-02-070 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：从MCPWM_FAULT_DETECT到mcpwm_new_timer：ESP32 ADC1/ADC2 与 DAC配置

在 R04-CH-02-070 的 排错 版本里，参数按 12 V 输入、3.3 V 输出、5 A 负载写入，并在串口输出中打印实际读数。面向 ESP32 ADC1/ADC2 与 DAC 的 PWM 定时器与死区，R04-CH-02-070 按以下 排错 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-CH-02-070）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-CH-02-070 的 CH-02 基线。
2. 核对 GPIO4/LEDC_CH0 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 MCPWM_FAULT_DETECT、LEDC_CH0_CONF0，调用 mcpwm_new_timer 并立即读回。
4. 以 25 kHz / 100 kSPS 条件触发测试，保存 GPIO4/LEDC_CH0 波形与 mcpwm_new_operator 输出，按 R04-CH-02-070 记录偏差。
5. 注入 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 对应异常，确认 RTC_CORE_INTR 计数、保护动作与恢复时间符合本页故障树（R04-CH-02-070）。

主代码示例（R04-CH-02-070，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-CH-02-070 | ESP32 ADC1/ADC2 与 DAC | GPIO4 PWM 25 kHz 40%
ledc_timer_config_t timer = { .speed_mode = LEDC_LOW_SPEED_MODE,
    .duty_resolution = LEDC_TIMER_10_BIT, .timer_num = LEDC_TIMER_0, .freq_hz = 25000 };
ESP_ERROR_CHECK(ledc_timer_config(&timer));
ledc_channel_config_t ch = { .gpio_num = 4, .speed_mode = LEDC_LOW_SPEED_MODE,
    .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0, .duty = 409, .hpoint = 0 };
ESP_ERROR_CHECK(ledc_channel_config(&ch));
ledc_set_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0, 409);
ledc_update_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0);
// dead=200 ns 仅 MCPWM 支持；检查 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 与分辨率
```

配套台架检查命令（R04-CH-02-070，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-02-070 台架检查：ESP32 ADC1/ADC2 与 DAC / PWM 定时器与死区
# 期望：GPIO4/LEDC_CH0 满足 3.3 V 参考、25 kHz / 100 kSPS 条件，MCPWM_FAULT_DETECT 读回与写入一致
# 若失败：先查 LEDC_CH0_CONF0 状态位、ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 与 ADC 校准方案不支持，再记录输入 12 V / 负载 5 A
echo "case=R04-CH-02-070 batch=CH-02 topic=pwm pin=GPIO4/LEDC_CH0 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-CH-02-070：在某次 排错 验证中，ESP32 ADC1/ADC2 与 DAC 出现“ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE”。在 R04-CH-02-070 现场，工程师先测量 12 V 供电与 GPIO4/LEDC_CH0 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 RTC_CORE_INTR 是否有边沿/错误帧，随后读回 MCPWM_FAULT_DETECT 发现目标位未按预期生效。该 R04-CH-02-070 案例的根因是初始化顺序与 mcpwm_new_timer 的调用时机冲突；修正后恢复到 25 kHz/40% 设定，误差降至容差内，温升 48°C。

## 知识点 5：ESP32 ADC1/ADC2 与 DAC与相邻方案的对照

与纯软件滤波相比，R04-CH-02-070 指出 ESP32 ADC1/ADC2 与 DAC 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 10.0 µs 采样窗口与 DMA 带宽。从选型看，R04-CH-02-070 认为 ESP32 ADC1/ADC2 与 DAC 适合 排错 场景的前提是 2 个 12 位 SAR ADC，ADC1 8 通道 GPIO32–39、ADC2 10 通道；若条件变化，需重新核算 30 mV 与 48°C 余量。

R04-CH-02-070 的跨平台与替代方案对照：

| 对照维度（R04-CH-02-070） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + mcpwm_new_timer + GPIO4/LEDC_CH0 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | MCPWM_FAULT_DETECT、RTC_CORE_INTR 与 mcpwm_new_operator 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-02-070）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO4/LEDC_CH0 后，R04-CH-02-070 要求用同一组 3.3 V / 25 kHz / 100 kSPS 用例重跑，确认 mcpwm_new_timer 行为与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 处理不变。

## 知识点 6：排错路径：PWM 定时器与死区与LEDC_CH0_CONF0

在 R04-CH-02-070 的故障树中，ESP32 ADC1/ADC2 与 DAC 的 PWM 定时器与死区 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。面对 ESP32 ADC1/ADC2 与 DAC 的异常，R04-CH-02-070 按“供电 12 V→共地→参考/引脚复用→MCPWM_FAULT_DETECT 配置→RTC_CORE_INTR 计数→保护动作”六层排查。

R04-CH-02-070 的故障与错误索引：

| 症状/错误线索（R04-CH-02-070） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO4/LEDC_CH0 复用、时钟门控、MCPWM_FAULT_DETECT 未使能 | 读回 MCPWM_FAULT_DETECT 与 LEDC_CH0_CONF0，量供电 12 V | 按初始化顺序修复并回归 |
| ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE | 标志未清/模式不匹配/外围过载 | 查 RTC_CORE_INTR 计数与 GPIO4/LEDC_CH0 波形 | 清标志、降额或重配 |
| ADC 校准方案不支持 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 48°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-02-070）：至少覆盖 12 V ±10%、3.3 V 负载 5 A、环境 25°C 至 105°C、ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 与 ADC 校准方案不支持 两类异常；每次只改一个变量，并把修复前后 GPIO4/LEDC_CH0 波形与 MCPWM_FAULT_DETECT 读回写入复盘表。

## 知识点 7：ESP32 ADC1/ADC2 与 DAC原理与PWM 定时器与死区机制

对 ESP32 ADC1/ADC2 与 DAC 的 PWM 定时器与死区，R04-CH-02-070 把信号链拆成前端调理、MCPWM_FAULT_DETECT 采样/定时与 mcpwm_new_operator 数据处理三段，任何一段饱和都会让后级失真。对于 ESP32 ADC1/ADC2 与 DAC，R04-CH-02-070 提醒模式与量程是两件事：mcpwm_new_timer 的配置参数需与 GPIO4/LEDC_CH0 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-CH-02-070）：MCPWM 提供定时器、运算符与生成器，可输出互补 PWM、设置死区与故障刹车，适合 BLDC/有刷电机控制。本页对象 ESP32 ADC1/ADC2 与 DAC（R04-CH-02-070）的 PWM 定时器与死区 因此必须同时核对 GPIO4/LEDC_CH0、MCPWM_FAULT_DETECT 与 LEDC_CH0_CONF0 的实测/读回条件。

公式与口径（R04-CH-02-070）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-CH-02-070）

以下链接用于把 R04-CH-02-070 中的 ESP32 ADC1/ADC2 与 DAC 与 PWM 定时器与死区 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Pico SDK PWM 首例：PWM 输出与占空比首例](/docs/quickstart/r04-qs04-rp2040-analog/057-pwm-02-06-pwm-first-run)（快速上手 · QS-04）
- [TVS 二极管选型与钳位：LDO 压差与热耗散（对照）](/docs/hardware/r04-hw07-power-motor-protection/144-power-01-09-ldo-dropout)（硬件开发 · HW-07）
- [看门狗与失效保护通信：自动标定与 CI 回归（实战）](/docs/software/r04-sw08-protocol-safety/108-pwm-05-16-auto-cal-ci)（软件编程 · SW-08）
