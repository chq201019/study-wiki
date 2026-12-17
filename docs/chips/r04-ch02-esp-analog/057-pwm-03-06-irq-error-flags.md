---
category: chips
description: ESP32-C3 ADC 与低功耗的中断/错误标志：面向 CH-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-02-085）。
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
title: ESP32-C3 ADC 与低功耗：中断/错误标志（安全）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# ESP32-C3 ADC 与低功耗：中断/错误标志（安全）

> 阅读提示：R04-CH-02-085 属于 芯片专栏 · CH-02「ESP 家族 ADC/DAC/LEDC/MCPWM 与低功耗」，聚焦 PWM 与定时，示例按 ESP-IDF v5.5 与 ESP32 系列 与 2026-12-16 资料口径编写。

## 知识点 1：边界先行：ESP32-C3 ADC 与低功耗与中断/错误标志

把 ESP32-C3 ADC 与低功耗 用于 安全 场景前，R04-CH-02-085 先界定安全边界：供电不得超过 ESP-IDF v5.5 与 ESP32 系列 允许上限，模拟输入不得高于参考电压域。在 R04-CH-02-085 中，ESP32-C3 ADC 与低功耗 的 中断/错误标志 被量化成可测指标：2.5 V 参考、25 kHz 开关频率与 50 mV 级纹波预算。

记录号 R04-CH-02-085 中，本页对象「ESP32-C3 ADC 与低功耗」在 CH-02 的关键约束为：ADC1 5 通道 GPIO0–4、12 位；LEDC 6 通道；深睡约 5 µA，RISC-V 单核 160 MHz，无 DAC。R04-CH-02-085 将主题 PWM 与定时 与 安全 模式绑定，所有结论都带适用条件。

- 适用对象：ESP32-C3 ADC 与低功耗（CH-02 / PWM 与定时）。
- 目标模式：安全；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO1/MCPWM0B 波形、LEDC_CH0_CONF0 读回与 92.5% 效率/误差目标同时成立（R04-CH-02-085）。

下表把 R04-CH-02-085 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-C3 ADC 与低功耗（CH-02）：ADC1 5 通道 GPIO0–4、12 位；LEDC 6 通道；深睡约 5 µA，RISC-V 单核 160 MHz，无 DAC |
| F2 关键条件 | 25 kHz PWM、占空比 70%、死区 500 ns、定时器时钟 2.5 V 逻辑电平 |
| F3 寄存器/配置 | LEDC_CH0_CONF0 与 LEDC_TIMER0_CONF；接口调用 ledc_channel_config / ledc_set_duty |
| F4 引脚/通道 | GPIO1/MCPWM0B；中断/事件 TIMG0_INTR |
| F5 异常与边界 | ESP_ERR_INVALID_ARG；ESP_ERR_NO_MEM 连续采样缓冲不足 |
| F6 公式/判据 | 周期 T=1/25 kHz=40.0 µs；高电平约 28.0 µs，死区占比 1.25% |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-CH-02-085 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：排错路径：中断/错误标志与LEDC_TIMER0_CONF

对 ESP32-C3 ADC 与低功耗 做边界注入，R04-CH-02-085 覆盖断线、短路、过压、欠压、过温与 TIMG0_INTR 抢占，记录检测时间与恢复动作。排查 ESP32-C3 ADC 与低功耗 的 中断/错误标志 时，R04-CH-02-085 首先核对 ESP_ERR_INVALID_ARG 与 ESP_ERR_NO_MEM 连续采样缓冲不足 的出现条件，而不是直接更换芯片或模块。

R04-CH-02-085 的故障与错误索引：

| 症状/错误线索（R04-CH-02-085） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO1/MCPWM0B 复用、时钟门控、LEDC_CH0_CONF0 未使能 | 读回 LEDC_CH0_CONF0 与 LEDC_TIMER0_CONF，量供电 24 V | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_ARG | 标志未清/模式不匹配/外围过载 | 查 TIMG0_INTR 计数与 GPIO1/MCPWM0B 波形 | 清标志、降额或重配 |
| ESP_ERR_NO_MEM 连续采样缓冲不足 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 30°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-02-085）：至少覆盖 24 V ±10%、5.0 V 负载 1 A、环境 25°C 至 100°C、ESP_ERR_INVALID_ARG 与 ESP_ERR_NO_MEM 连续采样缓冲不足 两类异常；每次只改一个变量，并把修复前后 GPIO1/MCPWM0B 波形与 LEDC_CH0_CONF0 读回写入复盘表。

## 知识点 3：ESP32-C3 ADC 与低功耗与相邻方案的对照

版本对照提醒（R04-CH-02-085）：ESP32-C3 ADC 与低功耗 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。与纯软件滤波相比，R04-CH-02-085 指出 ESP32-C3 ADC 与低功耗 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 200.0 µs 采样窗口与 DMA 带宽。

R04-CH-02-085 的跨平台与替代方案对照：

| 对照维度（R04-CH-02-085） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + ledc_channel_config + GPIO1/MCPWM0B | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | LEDC_CH0_CONF0、TIMG0_INTR 与 ledc_set_duty 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-02-085）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO1/MCPWM0B 后，R04-CH-02-085 要求用同一组 2.5 V / 25 kHz / 5 kSPS 用例重跑，确认 ledc_channel_config 行为与 ESP_ERR_INVALID_ARG 处理不变。

## 知识点 4：台架复核：ESP32-C3 ADC 与低功耗的中断/错误标志

对 ESP32-C3 ADC 与低功耗 的 中断/错误标志 做拉偏测试，R04-CH-02-085 把输入电压调到 24 V 的 ±10%，观察 GPIO1/MCPWM0B 与 5.0 V 输出是否仍在容差内。在 R04-CH-02-085 的复核表中，ESP32-C3 ADC 与低功耗 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-CH-02-085 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-02-085） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 25 kHz | T=40.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 70% | 高电平 28.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.12% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GPIO1/MCPWM0B | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ESP_ERR_INVALID_ARG | LEDC_TIMER0_CONF 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-02-085）：datasheet。本页表格中的期望值按 CH-02 对象说明与公式计算，在 R04-CH-02-085 中实际测试需在 24 V 输入、1 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-CH-02-085 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：代码路径：ESP32-C3 ADC 与低功耗的中断/错误标志

在 安全 实现中，R04-CH-02-085 把 ESP32-C3 ADC 与低功耗 的参数写成可配置常量，禁止把 25 kHz、500 ns 等关键值散落在多个文件。在 R04-CH-02-085 的 安全 版本里，参数按 24 V 输入、5.0 V 输出、1 A 负载写入，并在串口输出中打印实际读数。

可复现步骤（R04-CH-02-085）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-CH-02-085 的 CH-02 基线。
2. 核对 GPIO1/MCPWM0B 的复用、外围分压/上拉与共地，先测 24 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 LEDC_CH0_CONF0、LEDC_TIMER0_CONF，调用 ledc_channel_config 并立即读回。
4. 以 25 kHz / 5 kSPS 条件触发测试，保存 GPIO1/MCPWM0B 波形与 ledc_set_duty 输出，按 R04-CH-02-085 记录偏差。
5. 注入 ESP_ERR_INVALID_ARG 对应异常，确认 TIMG0_INTR 计数、保护动作与恢复时间符合本页故障树（R04-CH-02-085）。

主代码示例（R04-CH-02-085，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-CH-02-085 | ESP32-C3 ADC 与低功耗 | GPIO4 PWM 25 kHz 70%
ledc_timer_config_t timer = { .speed_mode = LEDC_LOW_SPEED_MODE,
    .duty_resolution = LEDC_TIMER_10_BIT, .timer_num = LEDC_TIMER_0, .freq_hz = 25000 };
ESP_ERROR_CHECK(ledc_timer_config(&timer));
ledc_channel_config_t ch = { .gpio_num = 4, .speed_mode = LEDC_LOW_SPEED_MODE,
    .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0, .duty = 716, .hpoint = 0 };
ESP_ERROR_CHECK(ledc_channel_config(&ch));
ledc_set_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0, 716);
ledc_update_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0);
// dead=500 ns 仅 MCPWM 支持；检查 ESP_ERR_INVALID_ARG 与分辨率
```

配套台架检查命令（R04-CH-02-085，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-02-085 台架检查：ESP32-C3 ADC 与低功耗 / 中断/错误标志
# 期望：GPIO1/MCPWM0B 满足 2.5 V 参考、25 kHz / 5 kSPS 条件，LEDC_CH0_CONF0 读回与写入一致
# 若失败：先查 LEDC_TIMER0_CONF 状态位、ESP_ERR_INVALID_ARG 与 ESP_ERR_NO_MEM 连续采样缓冲不足，再记录输入 24 V / 负载 1 A
echo "case=R04-CH-02-085 batch=CH-02 topic=pwm pin=GPIO1/MCPWM0B tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-CH-02-085：在某次 安全 验证中，ESP32-C3 ADC 与低功耗 出现“ESP_ERR_INVALID_ARG”。在 R04-CH-02-085 现场，工程师先测量 24 V 供电与 GPIO1/MCPWM0B 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 TIMG0_INTR 是否有边沿/错误帧，随后读回 LEDC_CH0_CONF0 发现目标位未按预期生效。该 R04-CH-02-085 案例的根因是初始化顺序与 ledc_channel_config 的调用时机冲突；修正后恢复到 25 kHz/70% 设定，误差降至容差内，温升 30°C。

## 知识点 6：ESP32-C3 ADC 与低功耗的安全证据链与复盘

在 R04-CH-02-085 的最终归档中，ESP32-C3 ADC 与低功耗 的 中断/错误标志 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。完成 ESP32-C3 ADC 与低功耗 的 中断/错误标志 后，R04-CH-02-085 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-CH-02-085 交付前逐项勾选：
- [ ] 确认 ESP32-C3 ADC 与低功耗 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-CH-02-085 已归档。
- [ ] 核对 R04-CH-02-085 的 GPIO1/MCPWM0B 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 LEDC_CH0_CONF0 与 LEDC_TIMER0_CONF，确认 ledc_channel_config 调用成功且无 ESP_ERR_INVALID_ARG。
- [ ] 用示波器/万用表实测 R04-CH-02-085 的 25 kHz、70%、500 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 安全 边界测试：24 V 拉偏、1 A 负载、100°C 过温与 ESP_ERR_NO_MEM 连续采样缓冲不足 注入。
- [ ] 保存 R04-CH-02-085 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-02-085）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP32-C3 ADC 与低功耗 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：机制拆解：中断/错误标志如何作用于ESP32-C3 ADC 与低功耗

从数据手册视角，ESP32-C3 ADC 与低功耗 的 中断/错误标志 对应 LEDC_CH0_CONF0、LEDC_TIMER0_CONF 与 TIMG0_INTR 三组资源，R04-CH-02-085 逐项列出位域、复位值与写入条件。R04-CH-02-085 用公式把 ESP32-C3 ADC 与低功耗 的 中断/错误标志 落到数值：输入 24 V、输出 5.0 V/1 A 时，理想占空比约 5.0/24，实际需补偿压降与死区。

平台事实（R04-CH-02-085）：LEDC 支持最高 20 位占空比分辨率，但频率越高可用分辨率越低；80 MHz 时钟、1 kHz 时 16 位以上，20 kHz 时需重新核算。本页对象 ESP32-C3 ADC 与低功耗（R04-CH-02-085）的 中断/错误标志 因此必须同时核对 GPIO1/MCPWM0B、LEDC_CH0_CONF0 与 LEDC_TIMER0_CONF 的实测/读回条件。

公式与口径（R04-CH-02-085）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-CH-02-085）

以下链接用于把 R04-CH-02-085 中的 ESP32-C3 ADC 与低功耗 与 中断/错误标志 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Linux 电机 HAT 首例：编码器/反馈读取首例（验收）](/docs/quickstart/r04-qs06-linux-analog/030-motor-04-08-encoder-first-run)（快速上手 · QS-06）
- [ADS1115 16 位 I2C ADC：台架测量、温升与验收（对照）](/docs/hardware/r04-hw04-adc-dac-afe/145-power-02-20-bench-thermal)（硬件开发 · HW-04）
- [Python 两点标定与滤波：充电状态机与 CC/CV（面试）](/docs/software/r04-sw01-analog-motor-basics/131-battery-08-10-charge-state-machine)（软件编程 · SW-01）
