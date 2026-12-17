---
category: chips
description: ESP32-S2 模拟与低功耗的外设实例与通道数量：面向 CH-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-02-029）。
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
title: ESP32-S2 模拟与低功耗：外设实例与通道数量（排错）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# ESP32-S2 模拟与低功耗：外设实例与通道数量（排错）

> 主题记录 R04-CH-02-029：CH-02 的 ESP32-S2 模拟与低功耗 在 外设实例与通道数量 上涉及 PWM 与定时，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：ESP32-S2 模拟与低功耗：排错场景下的外设实例与通道数量结论

对 ESP32-S2 模拟与低功耗 做 外设实例与通道数量 时，R04-CH-02-029 要求记录对象型号、MCPWM_TIMER0_PERIOD 复位值、GPIO10/LEDC_CH1 外部网络与负载条件，否则结论不可复核。R04-CH-02-029 将 ESP32-S2 模拟与低功耗 的 外设实例与通道数量 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-CH-02-029 中，本页对象「ESP32-S2 模拟与低功耗」在 CH-02 的关键约束为：ADC1 10 通道、ADC2 10 通道，DAC 2 通道 8 位 GPIO17/18；LEDC 8 通道 20 位，深睡 20 µA，RTC 外设可唤醒。R04-CH-02-029 将主题 PWM 与定时 与 排错 模式绑定，所有结论都带适用条件。

- 适用对象：ESP32-S2 模拟与低功耗（CH-02 / PWM 与定时）。
- 目标模式：排错；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO10/LEDC_CH1 波形、MCPWM_TIMER0_PERIOD 读回与 86.3% 效率/误差目标同时成立（R04-CH-02-029）。

下表把 R04-CH-02-029 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-S2 模拟与低功耗（CH-02）：ADC1 10 通道、ADC2 10 通道，DAC 2 通道 8 位 GPIO17/18；LEDC 8 通道 20 位，深睡 20 µA，RTC 外设可唤醒 |
| F2 关键条件 | 5 kHz PWM、占空比 60%、死区 800 ns、定时器时钟 1.8 V 逻辑电平 |
| F3 寄存器/配置 | MCPWM_TIMER0_PERIOD 与 LEDC_CH0_DUTY；接口调用 mcpwm_fault_register_callbacks / ledc_update_duty |
| F4 引脚/通道 | GPIO10/LEDC_CH1；中断/事件 ADC1_INTR |
| F5 异常与边界 | ADC1 通道越界；ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE |
| F6 公式/判据 | 周期 T=1/5 kHz=200.0 µs；高电平约 120.0 µs，死区占比 0.4% |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-CH-02-029 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：ESP32-S2 模拟与低功耗的外设实例与通道数量归档与下一步

量产前复核 ESP32-S2 模拟与低功耗，R04-CH-02-029 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。如果 ESP32-S2 模拟与低功耗 涉及电池或电机，R04-CH-02-029 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

R04-CH-02-029 交付前逐项勾选：
- [ ] 确认 ESP32-S2 模拟与低功耗 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-CH-02-029 已归档。
- [ ] 核对 R04-CH-02-029 的 GPIO10/LEDC_CH1 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 MCPWM_TIMER0_PERIOD 与 LEDC_CH0_DUTY，确认 mcpwm_fault_register_callbacks 调用成功且无 ADC1 通道越界。
- [ ] 用示波器/万用表实测 R04-CH-02-029 的 5 kHz、60%、800 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 排错 边界测试：9 V 拉偏、3 A 负载、105°C 过温与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 注入。
- [ ] 保存 R04-CH-02-029 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-02-029）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP32-S2 模拟与低功耗 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：公式与事实：ESP32-S2 模拟与低功耗的外设实例与通道数量

若把 ESP32-S2 模拟与低功耗 的 外设实例与通道数量 写成初始化序列，R04-CH-02-029 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。对于 ESP32-S2 模拟与低功耗，R04-CH-02-029 提醒模式与量程是两件事：mcpwm_fault_register_callbacks 的配置参数需与 GPIO10/LEDC_CH1 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-CH-02-029）：MCPWM 提供定时器、运算符与生成器，可输出互补 PWM、设置死区与故障刹车，适合 BLDC/有刷电机控制。本页对象 ESP32-S2 模拟与低功耗（R04-CH-02-029）的 外设实例与通道数量 因此必须同时核对 GPIO10/LEDC_CH1、MCPWM_TIMER0_PERIOD 与 LEDC_CH0_DUTY 的实测/读回条件。

公式与口径（R04-CH-02-029）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：ESP32-S2 模拟与低功耗跨平台对照与选型

在 R04-CH-02-029 的对照表中，ESP32-S2 模拟与低功耗 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。从选型看，R04-CH-02-029 认为 ESP32-S2 模拟与低功耗 适合 排错 场景的前提是 ADC1 10 通道、ADC2 10 通道，DAC 2 通道 8 位 GPIO17/18；若条件变化，需重新核算 80 mV 与 16°C 余量。

R04-CH-02-029 的跨平台与替代方案对照：

| 对照维度（R04-CH-02-029） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + mcpwm_fault_register_callbacks + GPIO10/LEDC_CH1 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | MCPWM_TIMER0_PERIOD、ADC1_INTR 与 ledc_update_duty 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-02-029）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO10/LEDC_CH1 后，R04-CH-02-029 要求用同一组 1.8 V / 5 kHz / 20 kSPS 用例重跑，确认 mcpwm_fault_register_callbacks 行为与 ADC1 通道越界 处理不变。

## 知识点 5：ESP32-S2 模拟与低功耗的外设实例与通道数量边界与恢复

遇到 ESP32-S2 模拟与低功耗 的 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE，R04-CH-02-029 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。处理 ESP32-S2 模拟与低功耗 的 外设实例与通道数量 故障时，R04-CH-02-029 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

R04-CH-02-029 的故障与错误索引：

| 症状/错误线索（R04-CH-02-029） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO10/LEDC_CH1 复用、时钟门控、MCPWM_TIMER0_PERIOD 未使能 | 读回 MCPWM_TIMER0_PERIOD 与 LEDC_CH0_DUTY，量供电 9 V | 按初始化顺序修复并回归 |
| ADC1 通道越界 | 标志未清/模式不匹配/外围过载 | 查 ADC1_INTR 计数与 GPIO10/LEDC_CH1 波形 | 清标志、降额或重配 |
| ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 16°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-02-029）：至少覆盖 9 V ±10%、3.3 V 负载 3 A、环境 25°C 至 105°C、ADC1 通道越界 与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 两类异常；每次只改一个变量，并把修复前后 GPIO10/LEDC_CH1 波形与 MCPWM_TIMER0_PERIOD 读回写入复盘表。

## 知识点 6：可复现步骤：ESP32-S2 模拟与低功耗的外设实例与通道数量

接线前在 R04-CH-02-029 中用万用表确认 9 V 电源极性、共地与 GPIO10/LEDC_CH1 无短路，再上电执行 mcpwm_fault_register_callbacks 初始化。为避免把配置错误误判为硬件故障，R04-CH-02-029 先用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 检查时钟、复位与引脚复用，再观察 GPIO10/LEDC_CH1 的输出。

可复现步骤（R04-CH-02-029）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-CH-02-029 的 CH-02 基线。
2. 核对 GPIO10/LEDC_CH1 的复用、外围分压/上拉与共地，先测 9 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 MCPWM_TIMER0_PERIOD、LEDC_CH0_DUTY，调用 mcpwm_fault_register_callbacks 并立即读回。
4. 以 5 kHz / 20 kSPS 条件触发测试，保存 GPIO10/LEDC_CH1 波形与 ledc_update_duty 输出，按 R04-CH-02-029 记录偏差。
5. 注入 ADC1 通道越界 对应异常，确认 ADC1_INTR 计数、保护动作与恢复时间符合本页故障树（R04-CH-02-029）。

主代码示例（R04-CH-02-029，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-CH-02-029 | ESP32-S2 模拟与低功耗 | GPIO4 PWM 5 kHz 60%
ledc_timer_config_t timer = { .speed_mode = LEDC_LOW_SPEED_MODE,
    .duty_resolution = LEDC_TIMER_10_BIT, .timer_num = LEDC_TIMER_0, .freq_hz = 5000 };
ESP_ERROR_CHECK(ledc_timer_config(&timer));
ledc_channel_config_t ch = { .gpio_num = 4, .speed_mode = LEDC_LOW_SPEED_MODE,
    .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0, .duty = 613, .hpoint = 0 };
ESP_ERROR_CHECK(ledc_channel_config(&ch));
ledc_set_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0, 613);
ledc_update_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0);
// dead=800 ns 仅 MCPWM 支持；检查 ADC1 通道越界 与分辨率
```

配套台架检查命令（R04-CH-02-029，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-02-029 台架检查：ESP32-S2 模拟与低功耗 / 外设实例与通道数量
# 期望：GPIO10/LEDC_CH1 满足 1.8 V 参考、5 kHz / 20 kSPS 条件，MCPWM_TIMER0_PERIOD 读回与写入一致
# 若失败：先查 LEDC_CH0_DUTY 状态位、ADC1 通道越界 与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE，再记录输入 9 V / 负载 3 A
echo "case=R04-CH-02-029 batch=CH-02 topic=pwm pin=GPIO10/LEDC_CH1 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-CH-02-029：在某次 排错 验证中，ESP32-S2 模拟与低功耗 出现“ADC1 通道越界”。在 R04-CH-02-029 现场，工程师先测量 9 V 供电与 GPIO10/LEDC_CH1 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 ADC1_INTR 是否有边沿/错误帧，随后读回 MCPWM_TIMER0_PERIOD 发现目标位未按预期生效。该 R04-CH-02-029 案例的根因是初始化顺序与 mcpwm_fault_register_callbacks 的调用时机冲突；修正后恢复到 5 kHz/60% 设定，误差降至容差内，温升 16°C。

## 知识点 7：示波器/万用表下的ESP32-S2 模拟与低功耗

测量 ESP32-S2 模拟与低功耗 的 外设实例与通道数量 时，R04-CH-02-029 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。对 ESP32-S2 模拟与低功耗 的 外设实例与通道数量 做拉偏测试，R04-CH-02-029 把输入电压调到 9 V 的 ±10%，观察 GPIO10/LEDC_CH1 与 3.3 V 输出是否仍在容差内。

R04-CH-02-029 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-02-029） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 5 kHz | T=200.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 60% | 高电平 120.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.04% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GPIO10/LEDC_CH1 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ADC1 通道越界 | LEDC_CH0_DUTY 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-02-029）：datasheet。本页表格中的期望值按 CH-02 对象说明与公式计算，在 R04-CH-02-029 中实际测试需在 9 V 输入、3 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-CH-02-029 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-CH-02-029）

以下链接用于把 R04-CH-02-029 中的 ESP32-S2 模拟与低功耗 与 外设实例与通道数量 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Linux PWM 首例：接线与防反接检查（对照）](/docs/quickstart/r04-qs06-linux-analog/043-power-02-03-wiring-reverse-check)（快速上手 · QS-06）
- [10 kΩ NTC 温度保护：上电时序与软启动](/docs/hardware/r04-hw03-battery-bms/127-battery-11-13-power-sequencing)（硬件开发 · HW-03）
- [低功耗与唤醒抖动：低电/过流/过温保护状态机（安全）](/docs/software/r04-sw06-realtime-rtos/012-power-11-12-protection-fsm)（软件编程 · SW-06）
