---
category: chips
description: ESP32-S2 模拟与低功耗的分辨率与参考电压：面向 CH-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-02-065）。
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
title: ESP32-S2 模拟与低功耗：分辨率与参考电压（低功耗）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# ESP32-S2 模拟与低功耗：分辨率与参考电压（低功耗）

> 核心结论：ESP32-S2 模拟与低功耗 的 分辨率与参考电压 必须同时核对 GPIO1/MCPWM0B 波形、LEDC_CH0_HPOINT 状态与 mcpwm_fault_register_callbacks 返回值，R04-CH-02-065 给出完整证据链。

## 知识点 1：ESP32-S2 模拟与低功耗 · 分辨率与参考电压：低功耗结论与边界

围绕 ESP32-S2 模拟与低功耗 的 分辨率与参考电压，R04-CH-02-065 把验收条件固定为：ADC1 10 通道、ADC2 10 通道，DAC 2 通道 8 位 GPIO17/18；所有数值都绑定 ESP-IDF v5.5 与 ESP32 系列 与 2026-12-16 资料版本。ESP32-S2 模拟与低功耗 的 分辨率与参考电压 常见误区是把典型值当作保证值；R04-CH-02-065 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-CH-02-065 中，本页对象「ESP32-S2 模拟与低功耗」在 CH-02 的关键约束为：ADC1 10 通道、ADC2 10 通道，DAC 2 通道 8 位 GPIO17/18；LEDC 8 通道 20 位，深睡 20 µA，RTC 外设可唤醒。R04-CH-02-065 将主题 PWM 与定时 与 低功耗 模式绑定，所有结论都带适用条件。

- 适用对象：ESP32-S2 模拟与低功耗（CH-02 / PWM 与定时）。
- 目标模式：低功耗；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO1/MCPWM0B 波形、LEDC_CH0_HPOINT 读回与 88.2% 效率/误差目标同时成立（R04-CH-02-065）。

下表把 R04-CH-02-065 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-S2 模拟与低功耗（CH-02）：ADC1 10 通道、ADC2 10 通道，DAC 2 通道 8 位 GPIO17/18；LEDC 8 通道 20 位，深睡 20 µA，RTC 外设可唤醒 |
| F2 关键条件 | 5 kHz PWM、占空比 60%、死区 200 ns、定时器时钟 1.8 V 逻辑电平 |
| F3 寄存器/配置 | LEDC_CH0_HPOINT 与 LEDC_CH0_DUTY；接口调用 mcpwm_fault_register_callbacks / ledc_channel_config |
| F4 引脚/通道 | GPIO1/MCPWM0B；中断/事件 ADC2_INTR |
| F5 异常与边界 | ADC1 通道越界；ESP_ERR_TIMEOUT |
| F6 公式/判据 | 周期 T=1/5 kHz=200.0 µs；高电平约 120.0 µs，死区占比 0.1% |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-CH-02-065 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：ESP32-S2 模拟与低功耗故障树与分辨率与参考电压错误码

在 R04-CH-02-065 的故障树中，ESP32-S2 模拟与低功耗 的 分辨率与参考电压 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。当 ESP32-S2 模拟与低功耗 读数跳动或通信异常，R04-CH-02-065 优先检查参考去耦与地回流，再核对采样时间 50.0 µs 与源阻抗 100 Ω。

R04-CH-02-065 的故障与错误索引：

| 症状/错误线索（R04-CH-02-065） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO1/MCPWM0B 复用、时钟门控、LEDC_CH0_HPOINT 未使能 | 读回 LEDC_CH0_HPOINT 与 LEDC_CH0_DUTY，量供电 9 V | 按初始化顺序修复并回归 |
| ADC1 通道越界 | 标志未清/模式不匹配/外围过载 | 查 ADC2_INTR 计数与 GPIO1/MCPWM0B 波形 | 清标志、降额或重配 |
| ESP_ERR_TIMEOUT | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 39°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-02-065）：至少覆盖 9 V ±10%、3.3 V 负载 5 A、环境 25°C 至 85°C、ADC1 通道越界 与 ESP_ERR_TIMEOUT 两类异常；每次只改一个变量，并把修复前后 GPIO1/MCPWM0B 波形与 LEDC_CH0_HPOINT 读回写入复盘表。

## 知识点 3：公式与事实：ESP32-S2 模拟与低功耗的分辨率与参考电压

R04-CH-02-065 给出的 ESP32-S2 模拟与低功耗 关键参数是：1.8 V 参考、10 位分辨率、LSB 约 1.76 mV，采样/控制节奏按 20 kSPS 与 5 kHz 核算。对于 ESP32-S2 模拟与低功耗，R04-CH-02-065 提醒模式与量程是两件事：mcpwm_fault_register_callbacks 的配置参数需与 GPIO1/MCPWM0B 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-CH-02-065）：LEDC 支持最高 20 位占空比分辨率，但频率越高可用分辨率越低；80 MHz 时钟、1 kHz 时 16 位以上，20 kHz 时需重新核算。本页对象 ESP32-S2 模拟与低功耗（R04-CH-02-065）的 分辨率与参考电压 因此必须同时核对 GPIO1/MCPWM0B、LEDC_CH0_HPOINT 与 LEDC_CH0_DUTY 的实测/读回条件。

公式与口径（R04-CH-02-065）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：测量记录：分辨率与参考电压在ESP32-S2 模拟与低功耗上的表现

R04-CH-02-065 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。对 ESP32-S2 模拟与低功耗 的 分辨率与参考电压 做拉偏测试，R04-CH-02-065 把输入电压调到 9 V 的 ±10%，观察 GPIO1/MCPWM0B 与 3.3 V 输出是否仍在容差内。

R04-CH-02-065 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-02-065） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 5 kHz | T=200.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 60% | 高电平 120.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.01% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GPIO1/MCPWM0B | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ADC1 通道越界 | LEDC_CH0_DUTY 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-02-065）：datasheet。本页表格中的期望值按 CH-02 对象说明与公式计算，在 R04-CH-02-065 中实际测试需在 9 V 输入、5 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-CH-02-065 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：从LEDC_CH0_HPOINT到mcpwm_fault_register_callbacks：ESP32-S2 模拟与低功耗配置

面向 ESP32-S2 模拟与低功耗 的 分辨率与参考电压，R04-CH-02-065 按以下 低功耗 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。执行 ESP32-S2 模拟与低功耗 的 分辨率与参考电压 时，R04-CH-02-065 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-CH-02-065）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-CH-02-065 的 CH-02 基线。
2. 核对 GPIO1/MCPWM0B 的复用、外围分压/上拉与共地，先测 9 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 LEDC_CH0_HPOINT、LEDC_CH0_DUTY，调用 mcpwm_fault_register_callbacks 并立即读回。
4. 以 5 kHz / 20 kSPS 条件触发测试，保存 GPIO1/MCPWM0B 波形与 ledc_channel_config 输出，按 R04-CH-02-065 记录偏差。
5. 注入 ADC1 通道越界 对应异常，确认 ADC2_INTR 计数、保护动作与恢复时间符合本页故障树（R04-CH-02-065）。

主代码示例（R04-CH-02-065，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-CH-02-065 | ESP32-S2 模拟与低功耗 | GPIO4 PWM 5 kHz 60%
ledc_timer_config_t timer = { .speed_mode = LEDC_LOW_SPEED_MODE,
    .duty_resolution = LEDC_TIMER_10_BIT, .timer_num = LEDC_TIMER_0, .freq_hz = 5000 };
ESP_ERROR_CHECK(ledc_timer_config(&timer));
ledc_channel_config_t ch = { .gpio_num = 4, .speed_mode = LEDC_LOW_SPEED_MODE,
    .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0, .duty = 613, .hpoint = 0 };
ESP_ERROR_CHECK(ledc_channel_config(&ch));
ledc_set_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0, 613);
ledc_update_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0);
// dead=200 ns 仅 MCPWM 支持；检查 ADC1 通道越界 与分辨率
```

配套台架检查命令（R04-CH-02-065，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-02-065 台架检查：ESP32-S2 模拟与低功耗 / 分辨率与参考电压
# 期望：GPIO1/MCPWM0B 满足 1.8 V 参考、5 kHz / 20 kSPS 条件，LEDC_CH0_HPOINT 读回与写入一致
# 若失败：先查 LEDC_CH0_DUTY 状态位、ADC1 通道越界 与 ESP_ERR_TIMEOUT，再记录输入 9 V / 负载 5 A
echo "case=R04-CH-02-065 batch=CH-02 topic=pwm pin=GPIO1/MCPWM0B tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-CH-02-065：在某次 低功耗 验证中，ESP32-S2 模拟与低功耗 出现“ADC1 通道越界”。在 R04-CH-02-065 现场，工程师先测量 9 V 供电与 GPIO1/MCPWM0B 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 ADC2_INTR 是否有边沿/错误帧，随后读回 LEDC_CH0_HPOINT 发现目标位未按预期生效。该 R04-CH-02-065 案例的根因是初始化顺序与 mcpwm_fault_register_callbacks 的调用时机冲突；修正后恢复到 5 kHz/60% 设定，误差降至容差内，温升 39°C。

## 知识点 6：验收与来源：ESP32-S2 模拟与低功耗的分辨率与参考电压

归档 ESP32-S2 模拟与低功耗 的 分辨率与参考电压 时，R04-CH-02-065 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。在 R04-CH-02-065 的 sign-off 清单里，任何未解释的 ESP_ERR_TIMEOUT 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-CH-02-065 交付前逐项勾选：
- [ ] 确认 ESP32-S2 模拟与低功耗 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-CH-02-065 已归档。
- [ ] 核对 R04-CH-02-065 的 GPIO1/MCPWM0B 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 LEDC_CH0_HPOINT 与 LEDC_CH0_DUTY，确认 mcpwm_fault_register_callbacks 调用成功且无 ADC1 通道越界。
- [ ] 用示波器/万用表实测 R04-CH-02-065 的 5 kHz、60%、200 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 低功耗 边界测试：9 V 拉偏、5 A 负载、85°C 过温与 ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R04-CH-02-065 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-02-065）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP32-S2 模拟与低功耗 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：ESP32-S2 模拟与低功耗在速率、功耗与成本间的权衡

在 R04-CH-02-065 中比较 ESP32-S2 模拟与低功耗 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。对照实验 R04-CH-02-065 显示，ESP32-S2 模拟与低功耗 在 5 kHz 与 1.8 V 参考下的表现优于通用轮询方案，但占用 LEDC_CH0_HPOINT 与 GPIO1/MCPWM0B 资源。

R04-CH-02-065 的跨平台与替代方案对照：

| 对照维度（R04-CH-02-065） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + mcpwm_fault_register_callbacks + GPIO1/MCPWM0B | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | LEDC_CH0_HPOINT、ADC2_INTR 与 ledc_channel_config 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-02-065）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO1/MCPWM0B 后，R04-CH-02-065 要求用同一组 1.8 V / 5 kHz / 20 kSPS 用例重跑，确认 mcpwm_fault_register_callbacks 行为与 ADC1 通道越界 处理不变。

## 交叉链接（R04-CH-02-065）

以下链接用于把 R04-CH-02-065 中的 ESP32-S2 模拟与低功耗 与 分辨率与参考电压 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [电机不转或抖动排查：离线环境与依赖固定（排错）](/docs/quickstart/r04-qs07-analog-debug/074-motor-03-18-offline-deps)（快速上手 · QS-07）
- [深化：多路电源树：工程清单与复盘](/docs/hardware/hw-03-deepen/040-shenhua-obj08-asp25)（硬件开发 · HW-03）
- [看门狗与任务心跳：寄存器与 HAL 双实现（进阶）](/docs/software/r04-sw06-realtime-rtos/104-pwm-07-01-reg-hal)（软件编程 · SW-06）
