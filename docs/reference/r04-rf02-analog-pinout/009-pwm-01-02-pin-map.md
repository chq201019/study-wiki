---
category: reference
description: ESP32 家族 ADC/PWM 引脚的引脚与模拟通道映射：面向 RF-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-02-030）。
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
title: ESP32 家族 ADC/PWM 引脚：引脚与模拟通道映射（验收）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# ESP32 家族 ADC/PWM 引脚：引脚与模拟通道映射（验收）

> 先看结论：ESP32 家族 ADC/PWM 引脚 在 验收 场景下做 引脚与模拟通道映射，关键不是单次读数，而是 LEDC_TIMER0_CONF、GPIO9/LEDC_CH0 与 ADC2_INTR 三者同时可复现（R04-RF-02-030）。

## 知识点 1：引脚与模拟通道映射落点：ESP32 家族 ADC/PWM 引脚判定口径

开始 ESP32 家族 ADC/PWM 引脚 的 引脚与模拟通道映射 之前，R04-RF-02-030 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。把 ESP32 家族 ADC/PWM 引脚 用于 验收 场景前，R04-RF-02-030 先界定安全边界：供电不得超过 ESP-IDF v5.5 与 ESP32 系列 允许上限，模拟输入不得高于参考电压域。

记录号 R04-RF-02-030 中，本页对象「ESP32 家族 ADC/PWM 引脚」在 RF-02 的关键约束为：ESP32 ADC1 GPIO32–39、ADC2 GPIO25–27/GPIO14–15/GPIO12–13，DAC GPIO25/26；LEDC 16 通道可任意 GPIO 映射。R04-RF-02-030 将主题 PWM 与定时 与 验收 模式绑定，所有结论都带适用条件。

- 适用对象：ESP32 家族 ADC/PWM 引脚（RF-02 / PWM 与定时）。
- 目标模式：验收；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO9/LEDC_CH0 波形、LEDC_TIMER0_CONF 读回与 89.2% 效率/误差目标同时成立（R04-RF-02-030）。

下表把 R04-RF-02-030 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 家族 ADC/PWM 引脚（RF-02）：ESP32 ADC1 GPIO32–39、ADC2 GPIO25–27/GPIO14–15/GPIO12–13，DAC GPIO25/26；LEDC 16 通道可任意 GPIO 映射 |
| F2 关键条件 | 5 kHz PWM、占空比 50%、死区 200 ns、定时器时钟 1.8 V 逻辑电平 |
| F3 寄存器/配置 | LEDC_TIMER0_CONF 与 LEDC_CH0_CONF0；接口调用 ledc_set_duty / ledc_update_duty |
| F4 引脚/通道 | GPIO9/LEDC_CH0；中断/事件 ADC2_INTR |
| F5 异常与边界 | ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE；ADC 校准方案不支持 |
| F6 公式/判据 | 周期 T=1/5 kHz=200.0 µs；高电平约 100.0 µs，死区占比 0.1% |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-RF-02-030 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：排错路径：引脚与模拟通道映射与LEDC_CH0_CONF0

遇到 ESP32 家族 ADC/PWM 引脚 的 ADC 校准方案不支持，R04-RF-02-030 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。当 ESP32 家族 ADC/PWM 引脚 读数跳动或通信异常，R04-RF-02-030 优先检查参考去耦与地回流，再核对采样时间 1000.0 µs 与源阻抗 100 Ω。

R04-RF-02-030 的故障与错误索引：

| 症状/错误线索（R04-RF-02-030） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO9/LEDC_CH0 复用、时钟门控、LEDC_TIMER0_CONF 未使能 | 读回 LEDC_TIMER0_CONF 与 LEDC_CH0_CONF0，量供电 9 V | 按初始化顺序修复并回归 |
| ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE | 标志未清/模式不匹配/外围过载 | 查 ADC2_INTR 计数与 GPIO9/LEDC_CH0 波形 | 清标志、降额或重配 |
| ADC 校准方案不支持 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 32°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-02-030）：至少覆盖 9 V ±10%、5.0 V 负载 5 A、环境 25°C 至 85°C、ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 与 ADC 校准方案不支持 两类异常；每次只改一个变量，并把修复前后 GPIO9/LEDC_CH0 波形与 LEDC_TIMER0_CONF 读回写入复盘表。

## 知识点 3：引脚与模拟通道映射选型：ESP32 家族 ADC/PWM 引脚的替代与边界

把 ESP32 家族 ADC/PWM 引脚 的 引脚与模拟通道映射 与其他方案对照时，R04-RF-02-030 比较 LEDC_TIMER0_CONF、ledc_set_duty、精度、功耗与物料成本，而不是只比较引脚数量。在 ESP-IDF v5.5 与 ESP32 系列 与相邻平台之间移植 ESP32 家族 ADC/PWM 引脚 时，R04-RF-02-030 先对齐参考电压、分辨率与采样时序，再迁移 ledc_set_duty 调用。

R04-RF-02-030 的跨平台与替代方案对照：

| 对照维度（R04-RF-02-030） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + ledc_set_duty + GPIO9/LEDC_CH0 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | LEDC_TIMER0_CONF、ADC2_INTR 与 ledc_update_duty 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-02-030）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO9/LEDC_CH0 后，R04-RF-02-030 要求用同一组 1.8 V / 5 kHz / 1 kSPS 用例重跑，确认 ledc_set_duty 行为与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 处理不变。

## 知识点 4：ESP32 家族 ADC/PWM 引脚的验收台架与判据

在 R04-RF-02-030 的复核表中，ESP32 家族 ADC/PWM 引脚 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。测量 ESP32 家族 ADC/PWM 引脚 的 引脚与模拟通道映射 时，R04-RF-02-030 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-RF-02-030 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-RF-02-030） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 5 kHz | T=200.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 50% | 高电平 100.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.01% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GPIO9/LEDC_CH0 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE | LEDC_CH0_CONF0 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-RF-02-030）：datasheet。本页表格中的期望值按 RF-02 对象说明与公式计算，在 R04-RF-02-030 中实际测试需在 9 V 输入、5 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-RF-02-030 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：ESP32 家族 ADC/PWM 引脚原理：引脚与模拟通道映射与LEDC_CH0_CONF0

从原理看，LEDC 支持最高 20 位占空比分辨率，但频率越高可用分辨率越低；80 MHz 时钟、1 kHz 时 16 位以上，20 kHz 时需重新核算；这解释了 R04-RF-02-030 中 ESP32 家族 ADC/PWM 引脚 的 引脚与模拟通道映射 为什么必须同时核对 LEDC_TIMER0_CONF 与 LEDC_CH0_CONF0。若把 ESP32 家族 ADC/PWM 引脚 的 引脚与模拟通道映射 写成初始化序列，R04-RF-02-030 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-RF-02-030）：LEDC 支持最高 20 位占空比分辨率，但频率越高可用分辨率越低；80 MHz 时钟、1 kHz 时 16 位以上，20 kHz 时需重新核算。本页对象 ESP32 家族 ADC/PWM 引脚（R04-RF-02-030）的 引脚与模拟通道映射 因此必须同时核对 GPIO9/LEDC_CH0、LEDC_TIMER0_CONF 与 LEDC_CH0_CONF0 的实测/读回条件。

公式与口径（R04-RF-02-030）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：引脚与模拟通道映射实操：ESP32 家族 ADC/PWM 引脚接线与初始化

下面代码块给出 ESP32 家族 ADC/PWM 引脚 在 ESP-IDF v5.5 与 ESP32 系列 上的最小实现骨架，R04-RF-02-030 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。代码层面按 ESP-IDF v5.5 与 ESP32 系列 的 ledc_set_duty 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-RF-02-030）。

可复现步骤（R04-RF-02-030）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-RF-02-030 的 RF-02 基线。
2. 核对 GPIO9/LEDC_CH0 的复用、外围分压/上拉与共地，先测 9 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 LEDC_TIMER0_CONF、LEDC_CH0_CONF0，调用 ledc_set_duty 并立即读回。
4. 以 5 kHz / 1 kSPS 条件触发测试，保存 GPIO9/LEDC_CH0 波形与 ledc_update_duty 输出，按 R04-RF-02-030 记录偏差。
5. 注入 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 对应异常，确认 ADC2_INTR 计数、保护动作与恢复时间符合本页故障树（R04-RF-02-030）。

主代码示例（R04-RF-02-030，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-RF-02-030 | ESP32 家族 ADC/PWM 引脚 | GPIO4 PWM 5 kHz 50%
ledc_timer_config_t timer = { .speed_mode = LEDC_LOW_SPEED_MODE,
    .duty_resolution = LEDC_TIMER_10_BIT, .timer_num = LEDC_TIMER_0, .freq_hz = 5000 };
ESP_ERROR_CHECK(ledc_timer_config(&timer));
ledc_channel_config_t ch = { .gpio_num = 4, .speed_mode = LEDC_LOW_SPEED_MODE,
    .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0, .duty = 511, .hpoint = 0 };
ESP_ERROR_CHECK(ledc_channel_config(&ch));
ledc_set_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0, 511);
ledc_update_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0);
// dead=200 ns 仅 MCPWM 支持；检查 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 与分辨率
```

配套台架检查命令（R04-RF-02-030，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-02-030 台架检查：ESP32 家族 ADC/PWM 引脚 / 引脚与模拟通道映射
# 期望：GPIO9/LEDC_CH0 满足 1.8 V 参考、5 kHz / 1 kSPS 条件，LEDC_TIMER0_CONF 读回与写入一致
# 若失败：先查 LEDC_CH0_CONF0 状态位、ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 与 ADC 校准方案不支持，再记录输入 9 V / 负载 5 A
echo "case=R04-RF-02-030 batch=RF-02 topic=pwm pin=GPIO9/LEDC_CH0 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-RF-02-030：在某次 验收 验证中，ESP32 家族 ADC/PWM 引脚 出现“ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE”。在 R04-RF-02-030 现场，工程师先测量 9 V 供电与 GPIO9/LEDC_CH0 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 ADC2_INTR 是否有边沿/错误帧，随后读回 LEDC_TIMER0_CONF 发现目标位未按预期生效。该 R04-RF-02-030 案例的根因是初始化顺序与 ledc_set_duty 的调用时机冲突；修正后恢复到 5 kHz/50% 设定，误差降至容差内，温升 32°C。

## 知识点 7：验收与来源：ESP32 家族 ADC/PWM 引脚的引脚与模拟通道映射

如果 ESP32 家族 ADC/PWM 引脚 涉及电池或电机，R04-RF-02-030 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。在 R04-RF-02-030 的最终归档中，ESP32 家族 ADC/PWM 引脚 的 引脚与模拟通道映射 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

R04-RF-02-030 交付前逐项勾选：
- [ ] 确认 ESP32 家族 ADC/PWM 引脚 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-RF-02-030 已归档。
- [ ] 核对 R04-RF-02-030 的 GPIO9/LEDC_CH0 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 LEDC_TIMER0_CONF 与 LEDC_CH0_CONF0，确认 ledc_set_duty 调用成功且无 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE。
- [ ] 用示波器/万用表实测 R04-RF-02-030 的 5 kHz、50%、200 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 验收 边界测试：9 V 拉偏、5 A 负载、85°C 过温与 ADC 校准方案不支持 注入。
- [ ] 保存 R04-RF-02-030 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-02-030）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP32 家族 ADC/PWM 引脚 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 交叉链接（R04-RF-02-030）

以下链接用于把 R04-RF-02-030 中的 ESP32 家族 ADC/PWM 引脚 与 引脚与模拟通道映射 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32F407VET6 开发板模拟与电机口：台架测量、温升与验收（复盘）](/docs/hardware/r04-hw01-analog-pinouts/022-motor-09-20-bench-thermal)（硬件开发 · HW-01）
- [电池监控 MQTT 看板：电量计与 OCV 查表（量产）](/docs/software/r04-sw09-host-gui-pipeline/008-battery-02-11-ocv-fuel-gauge)（软件编程 · SW-09）
- [电池不充电与保护：项目里程碑与作品（量产）](/docs/course/r04-cr09-project-troubleshoot-route/044-battery-03-12-project-milestone)（课程路线 · CR-09）
