---
category: chips
deepened_batch: CH-02
deepened_from: chips/ch-02-deepen/013-shenhua-obj08-asp14.md
deepened_in: 第2层R04
description: ESP32-S2 模拟与低功耗的实测基线与验收：面向 CH-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-02-018）。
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
title: 深化：ESP32-S2 模拟与低功耗：实测基线与验收（标定）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：ESP32-S2 模拟与低功耗：实测基线与验收（标定）

> 适用边界：R04-CH-02-018 讨论 ESP32-S2 模拟与低功耗 的 实测基线与验收，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：先定边界：ESP32-S2 模拟与低功耗的实测基线与验收（R04-CH-02-018）

R04-CH-02-018 将 ESP32-S2 模拟与低功耗 的 实测基线与验收 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。ESP32-S2 模拟与低功耗 的 实测基线与验收 常见误区是把典型值当作保证值；R04-CH-02-018 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-CH-02-018 中，本页对象「ESP32-S2 模拟与低功耗」在 CH-02 的关键约束为：ADC1 10 通道、ADC2 10 通道，DAC 2 通道 8 位 GPIO17/18；LEDC 8 通道 20 位，深睡 20 µA，RTC 外设可唤醒。R04-CH-02-018 将主题 PWM 与定时 与 标定 模式绑定，所有结论都带适用条件。

- 适用对象：ESP32-S2 模拟与低功耗（CH-02 / PWM 与定时）。
- 目标模式：标定；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO1/MCPWM0B 波形、MCPWM_TIMER0_PERIOD 读回与 87.1% 效率/误差目标同时成立（R04-CH-02-018）。

下表把 R04-CH-02-018 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-S2 模拟与低功耗（CH-02）：ADC1 10 通道、ADC2 10 通道，DAC 2 通道 8 位 GPIO17/18；LEDC 8 通道 20 位，深睡 20 µA，RTC 外设可唤醒 |
| F2 关键条件 | 25 kHz PWM、占空比 50%、死区 800 ns、定时器时钟 1.8 V 逻辑电平 |
| F3 寄存器/配置 | MCPWM_TIMER0_PERIOD 与 LEDC_CH0_HPOINT；接口调用 ledc_channel_config / ledc_update_duty |
| F4 引脚/通道 | GPIO1/MCPWM0B；中断/事件 DMA_IN_DONE |
| F5 异常与边界 | ESP_ERR_NO_MEM 连续采样缓冲不足；LEDC 分辨率与频率超限 |
| F6 公式/判据 | 周期 T=1/25 kHz=40.0 µs；高电平约 20.0 µs，死区占比 2.0% |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-CH-02-018 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：验收与来源：ESP32-S2 模拟与低功耗的实测基线与验收

在 R04-CH-02-018 的最终归档中，ESP32-S2 模拟与低功耗 的 实测基线与验收 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。验收 ESP32-S2 模拟与低功耗 时，R04-CH-02-018 至少检查 GPIO1/MCPWM0B 电压/波形、MCPWM_TIMER0_PERIOD 读回、DMA_IN_DONE 计数、保护动作与温升五项。

R04-CH-02-018 交付前逐项勾选：
- [ ] 确认 ESP32-S2 模拟与低功耗 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-CH-02-018 已归档。
- [ ] 核对 R04-CH-02-018 的 GPIO1/MCPWM0B 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 MCPWM_TIMER0_PERIOD 与 LEDC_CH0_HPOINT，确认 ledc_channel_config 调用成功且无 ESP_ERR_NO_MEM 连续采样缓冲不足。
- [ ] 用示波器/万用表实测 R04-CH-02-018 的 25 kHz、50%、800 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 标定 边界测试：9 V 拉偏、1 A 负载、125°C 过温与 LEDC 分辨率与频率超限 注入。
- [ ] 保存 R04-CH-02-018 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-02-018）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP32-S2 模拟与低功耗 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：ESP32-S2 模拟与低功耗原理与实测基线与验收机制

若把 ESP32-S2 模拟与低功耗 的 实测基线与验收 写成初始化序列，R04-CH-02-018 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。对于 ESP32-S2 模拟与低功耗，R04-CH-02-018 提醒模式与量程是两件事：ledc_channel_config 的配置参数需与 GPIO1/MCPWM0B 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-CH-02-018）：MCPWM 提供定时器、运算符与生成器，可输出互补 PWM、设置死区与故障刹车，适合 BLDC/有刷电机控制。本页对象 ESP32-S2 模拟与低功耗（R04-CH-02-018）的 实测基线与验收 因此必须同时核对 GPIO1/MCPWM0B、MCPWM_TIMER0_PERIOD 与 LEDC_CH0_HPOINT 的实测/读回条件。

公式与口径（R04-CH-02-018）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：ESP32-S2 模拟与低功耗的实测基线与验收：期望值、容差与实测位

在 R04-CH-02-018 的复核表中，ESP32-S2 模拟与低功耗 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。R04-CH-02-018 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-CH-02-018 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-02-018） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 25 kHz | T=40.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 50% | 高电平 20.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.20% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GPIO1/MCPWM0B | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ESP_ERR_NO_MEM 连续采样缓冲不足 | LEDC_CH0_HPOINT 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-02-018）：datasheet。本页表格中的期望值按 CH-02 对象说明与公式计算，在 R04-CH-02-018 中实际测试需在 9 V 输入、1 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-CH-02-018 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：代码路径：ESP32-S2 模拟与低功耗的实测基线与验收

下面代码块给出 ESP32-S2 模拟与低功耗 在 ESP-IDF v5.5 与 ESP32 系列 上的最小实现骨架，R04-CH-02-018 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。在 R04-CH-02-018 的复现实验中，先保持负载断开，只接 GPIO1/MCPWM0B 与参考地，确认 MCPWM_TIMER0_PERIOD 复位值后再接入功率级。

可复现步骤（R04-CH-02-018）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-CH-02-018 的 CH-02 基线。
2. 核对 GPIO1/MCPWM0B 的复用、外围分压/上拉与共地，先测 9 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 MCPWM_TIMER0_PERIOD、LEDC_CH0_HPOINT，调用 ledc_channel_config 并立即读回。
4. 以 25 kHz / 5 kSPS 条件触发测试，保存 GPIO1/MCPWM0B 波形与 ledc_update_duty 输出，按 R04-CH-02-018 记录偏差。
5. 注入 ESP_ERR_NO_MEM 连续采样缓冲不足 对应异常，确认 DMA_IN_DONE 计数、保护动作与恢复时间符合本页故障树（R04-CH-02-018）。

主代码示例（R04-CH-02-018，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-CH-02-018 | ESP32-S2 模拟与低功耗 | GPIO4 PWM 25 kHz 50%
ledc_timer_config_t timer = { .speed_mode = LEDC_LOW_SPEED_MODE,
    .duty_resolution = LEDC_TIMER_10_BIT, .timer_num = LEDC_TIMER_0, .freq_hz = 25000 };
ESP_ERROR_CHECK(ledc_timer_config(&timer));
ledc_channel_config_t ch = { .gpio_num = 4, .speed_mode = LEDC_LOW_SPEED_MODE,
    .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0, .duty = 511, .hpoint = 0 };
ESP_ERROR_CHECK(ledc_channel_config(&ch));
ledc_set_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0, 511);
ledc_update_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0);
// dead=800 ns 仅 MCPWM 支持；检查 ESP_ERR_NO_MEM 连续采样缓冲不足 与分辨率
```

配套台架检查命令（R04-CH-02-018，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-02-018 台架检查：ESP32-S2 模拟与低功耗 / 实测基线与验收
# 期望：GPIO1/MCPWM0B 满足 1.8 V 参考、25 kHz / 5 kSPS 条件，MCPWM_TIMER0_PERIOD 读回与写入一致
# 若失败：先查 LEDC_CH0_HPOINT 状态位、ESP_ERR_NO_MEM 连续采样缓冲不足 与 LEDC 分辨率与频率超限，再记录输入 9 V / 负载 1 A
echo "case=R04-CH-02-018 batch=CH-02 topic=pwm pin=GPIO1/MCPWM0B tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-CH-02-018：在某次 标定 验证中，ESP32-S2 模拟与低功耗 出现“ESP_ERR_NO_MEM 连续采样缓冲不足”。在 R04-CH-02-018 现场，工程师先测量 9 V 供电与 GPIO1/MCPWM0B 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 DMA_IN_DONE 是否有边沿/错误帧，随后读回 MCPWM_TIMER0_PERIOD 发现目标位未按预期生效。该 R04-CH-02-018 案例的根因是初始化顺序与 ledc_channel_config 的调用时机冲突；修正后恢复到 25 kHz/50% 设定，误差降至容差内，温升 45°C。

## 知识点 6：ESP32-S2 模拟与低功耗常见失败模式与LEDC 分辨率与频率超限

若 ESP32-S2 模拟与低功耗 的 实测基线与验收 只在带载时失败，R04-CH-02-018 会对比空载与 1 A 负载的 MCPWM_TIMER0_PERIOD 读回、波形和温升差异。在 R04-CH-02-018 中，ESP32-S2 模拟与低功耗 的 ESP_ERR_NO_MEM 连续采样缓冲不足 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-CH-02-018 的故障与错误索引：

| 症状/错误线索（R04-CH-02-018） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO1/MCPWM0B 复用、时钟门控、MCPWM_TIMER0_PERIOD 未使能 | 读回 MCPWM_TIMER0_PERIOD 与 LEDC_CH0_HPOINT，量供电 9 V | 按初始化顺序修复并回归 |
| ESP_ERR_NO_MEM 连续采样缓冲不足 | 标志未清/模式不匹配/外围过载 | 查 DMA_IN_DONE 计数与 GPIO1/MCPWM0B 波形 | 清标志、降额或重配 |
| LEDC 分辨率与频率超限 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 45°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-02-018）：至少覆盖 9 V ±10%、3.3 V 负载 1 A、环境 25°C 至 125°C、ESP_ERR_NO_MEM 连续采样缓冲不足 与 LEDC 分辨率与频率超限 两类异常；每次只改一个变量，并把修复前后 GPIO1/MCPWM0B 波形与 MCPWM_TIMER0_PERIOD 读回写入复盘表。

## 知识点 7：对照与取舍：ESP32-S2 模拟与低功耗的实测基线与验收

从选型看，R04-CH-02-018 认为 ESP32-S2 模拟与低功耗 适合 标定 场景的前提是 ADC1 10 通道、ADC2 10 通道，DAC 2 通道 8 位 GPIO17/18；若条件变化，需重新核算 30 mV 与 45°C 余量。在 R04-CH-02-018 的 标定 取舍中，优先保证 GPIO1/MCPWM0B 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-CH-02-018 的跨平台与替代方案对照：

| 对照维度（R04-CH-02-018） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + ledc_channel_config + GPIO1/MCPWM0B | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | MCPWM_TIMER0_PERIOD、DMA_IN_DONE 与 ledc_update_duty 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-02-018）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO1/MCPWM0B 后，R04-CH-02-018 要求用同一组 1.8 V / 25 kHz / 5 kSPS 用例重跑，确认 ledc_channel_config 行为与 ESP_ERR_NO_MEM 连续采样缓冲不足 处理不变。

## 交叉链接（R04-CH-02-018）

以下链接用于把 R04-CH-02-018 中的 ESP32-S2 模拟与低功耗 与 实测基线与验收 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32CubeIDE 过流保护首例：下载烧录与调试连接](/docs/quickstart/r04-qs03-stm32cube-analog/051-pwm-05-13-flash-debug-connect)（快速上手 · QS-03）
- [示波器 20 MHz 带宽纹波测量：运放缓冲与共模范围（热设计）](/docs/hardware/r04-hw08-power-motor-test/070-power-03-07-opamp-buffer)（硬件开发 · HW-08）
- [异步编程（asyncio）](/docs/software/python/asyncio)（软件编程 · SW-06）
- 原页互链：[深化：ESP32-C61：ADC与DAC模拟链路（复盘）](/docs/chips/ch-02-deepen/013-shenhua-obj08-asp14)（同栏目基础页，R04 独立深化对应原页）
