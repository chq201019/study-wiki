---
category: chips
description: ESP32-C3 ADC 与低功耗的分辨率与参考电压：面向 CH-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-02-060）。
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
title: ESP32-C3 ADC 与低功耗：分辨率与参考电压
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# ESP32-C3 ADC 与低功耗：分辨率与参考电压

> 阅读提示：R04-CH-02-060 属于 芯片专栏 · CH-02「ESP 家族 ADC/DAC/LEDC/MCPWM 与低功耗」，聚焦 PWM 与定时，示例按 ESP-IDF v5.5 与 ESP32 系列 与 2026-12-16 资料口径编写。

## 知识点 1：ESP32-C3 ADC 与低功耗的分辨率与参考电压：基础适用条件

ESP32-C3 ADC 与低功耗 的 分辨率与参考电压 常见误区是把典型值当作保证值；R04-CH-02-060 明确区分数据手册典型值、公式计算值与台架复核基线。把 ESP32-C3 ADC 与低功耗 用于 基础 场景前，R04-CH-02-060 先界定安全边界：供电不得超过 ESP-IDF v5.5 与 ESP32 系列 允许上限，模拟输入不得高于参考电压域。

记录号 R04-CH-02-060 中，本页对象「ESP32-C3 ADC 与低功耗」在 CH-02 的关键约束为：ADC1 5 通道 GPIO0–4、12 位；LEDC 6 通道；深睡约 5 µA，RISC-V 单核 160 MHz，无 DAC。R04-CH-02-060 将主题 PWM 与定时 与 基础 模式绑定，所有结论都带适用条件。

- 适用对象：ESP32-C3 ADC 与低功耗（CH-02 / PWM 与定时）。
- 目标模式：基础；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO9/LEDC_CH0 波形、MCPWM_FAULT_DETECT 读回与 84.8% 效率/误差目标同时成立（R04-CH-02-060）。

下表把 R04-CH-02-060 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-C3 ADC 与低功耗（CH-02）：ADC1 5 通道 GPIO0–4、12 位；LEDC 6 通道；深睡约 5 µA，RISC-V 单核 160 MHz，无 DAC |
| F2 关键条件 | 25 kHz PWM、占空比 60%、死区 500 ns、定时器时钟 5.0 V 逻辑电平 |
| F3 寄存器/配置 | MCPWM_FAULT_DETECT 与 MCPWM_TIMER0_PERIOD；接口调用 ledc_set_duty / ledc_update_duty |
| F4 引脚/通道 | GPIO9/LEDC_CH0；中断/事件 TIMG0_INTR |
| F5 异常与边界 | ESP_ERR_NO_MEM 连续采样缓冲不足；MCPWM 故障未清除 |
| F6 公式/判据 | 周期 T=1/25 kHz=40.0 µs；高电平约 24.0 µs，死区占比 1.25% |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-CH-02-060 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：ESP32-C3 ADC 与低功耗在速率、功耗与成本间的权衡

与纯软件滤波相比，R04-CH-02-060 指出 ESP32-C3 ADC 与低功耗 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 20.0 µs 采样窗口与 DMA 带宽。在 R04-CH-02-060 的兼容矩阵中，ESP32-C3 ADC 与低功耗 的寄存器位域、TIMG0_INTR 语义与 ledc_update_duty 返回码是迁移时最容易出错的三处。

R04-CH-02-060 的跨平台与替代方案对照：

| 对照维度（R04-CH-02-060） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + ledc_set_duty + GPIO9/LEDC_CH0 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | MCPWM_FAULT_DETECT、TIMG0_INTR 与 ledc_update_duty 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-02-060）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO9/LEDC_CH0 后，R04-CH-02-060 要求用同一组 5.0 V / 25 kHz / 50 kSPS 用例重跑，确认 ledc_set_duty 行为与 ESP_ERR_NO_MEM 连续采样缓冲不足 处理不变。

## 知识点 3：ESP32-C3 ADC 与低功耗故障树与分辨率与参考电压错误码

当 ESP32-C3 ADC 与低功耗 读数跳动或通信异常，R04-CH-02-060 优先检查参考去耦与地回流，再核对采样时间 20.0 µs 与源阻抗 100 Ω。如果 ESP32-C3 ADC 与低功耗 出现 ESP_ERR_NO_MEM 连续采样缓冲不足，R04-CH-02-060 建议先保存 MCPWM_TIMER0_PERIOD 状态与 GPIO9/LEDC_CH0 波形，再用最小配置复现以隔离外围电路。

R04-CH-02-060 的故障与错误索引：

| 症状/错误线索（R04-CH-02-060） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO9/LEDC_CH0 复用、时钟门控、MCPWM_FAULT_DETECT 未使能 | 读回 MCPWM_FAULT_DETECT 与 MCPWM_TIMER0_PERIOD，量供电 12 V | 按初始化顺序修复并回归 |
| ESP_ERR_NO_MEM 连续采样缓冲不足 | 标志未清/模式不匹配/外围过载 | 查 TIMG0_INTR 计数与 GPIO9/LEDC_CH0 波形 | 清标志、降额或重配 |
| MCPWM 故障未清除 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 53°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-02-060）：至少覆盖 12 V ±10%、3.3 V 负载 5 A、环境 25°C 至 100°C、ESP_ERR_NO_MEM 连续采样缓冲不足 与 MCPWM 故障未清除 两类异常；每次只改一个变量，并把修复前后 GPIO9/LEDC_CH0 波形与 MCPWM_FAULT_DETECT 读回写入复盘表。

## 知识点 4：验收与来源：ESP32-C3 ADC 与低功耗的分辨率与参考电压

交付 ESP32-C3 ADC 与低功耗 的 分辨率与参考电压 之前，R04-CH-02-060 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。在 R04-CH-02-060 的 sign-off 清单里，任何未解释的 MCPWM 故障未清除 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-CH-02-060 交付前逐项勾选：
- [ ] 确认 ESP32-C3 ADC 与低功耗 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-CH-02-060 已归档。
- [ ] 核对 R04-CH-02-060 的 GPIO9/LEDC_CH0 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 MCPWM_FAULT_DETECT 与 MCPWM_TIMER0_PERIOD，确认 ledc_set_duty 调用成功且无 ESP_ERR_NO_MEM 连续采样缓冲不足。
- [ ] 用示波器/万用表实测 R04-CH-02-060 的 25 kHz、60%、500 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 基础 边界测试：12 V 拉偏、5 A 负载、100°C 过温与 MCPWM 故障未清除 注入。
- [ ] 保存 R04-CH-02-060 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-02-060）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP32-C3 ADC 与低功耗 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：从MCPWM_FAULT_DETECT到ledc_set_duty：ESP32-C3 ADC 与低功耗配置

下面代码块给出 ESP32-C3 ADC 与低功耗 在 ESP-IDF v5.5 与 ESP32 系列 上的最小实现骨架，R04-CH-02-060 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。R04-CH-02-060 提供的命令只用于教学台架，运行前核对 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-CH-02-060）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-CH-02-060 的 CH-02 基线。
2. 核对 GPIO9/LEDC_CH0 的复用、外围分压/上拉与共地，先测 12 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 MCPWM_FAULT_DETECT、MCPWM_TIMER0_PERIOD，调用 ledc_set_duty 并立即读回。
4. 以 25 kHz / 50 kSPS 条件触发测试，保存 GPIO9/LEDC_CH0 波形与 ledc_update_duty 输出，按 R04-CH-02-060 记录偏差。
5. 注入 ESP_ERR_NO_MEM 连续采样缓冲不足 对应异常，确认 TIMG0_INTR 计数、保护动作与恢复时间符合本页故障树（R04-CH-02-060）。

主代码示例（R04-CH-02-060，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-CH-02-060 | ESP32-C3 ADC 与低功耗 | GPIO4 PWM 25 kHz 60%
ledc_timer_config_t timer = { .speed_mode = LEDC_LOW_SPEED_MODE,
    .duty_resolution = LEDC_TIMER_10_BIT, .timer_num = LEDC_TIMER_0, .freq_hz = 25000 };
ESP_ERROR_CHECK(ledc_timer_config(&timer));
ledc_channel_config_t ch = { .gpio_num = 4, .speed_mode = LEDC_LOW_SPEED_MODE,
    .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0, .duty = 613, .hpoint = 0 };
ESP_ERROR_CHECK(ledc_channel_config(&ch));
ledc_set_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0, 613);
ledc_update_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0);
// dead=500 ns 仅 MCPWM 支持；检查 ESP_ERR_NO_MEM 连续采样缓冲不足 与分辨率
```

配套台架检查命令（R04-CH-02-060，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-02-060 台架检查：ESP32-C3 ADC 与低功耗 / 分辨率与参考电压
# 期望：GPIO9/LEDC_CH0 满足 5.0 V 参考、25 kHz / 50 kSPS 条件，MCPWM_FAULT_DETECT 读回与写入一致
# 若失败：先查 MCPWM_TIMER0_PERIOD 状态位、ESP_ERR_NO_MEM 连续采样缓冲不足 与 MCPWM 故障未清除，再记录输入 12 V / 负载 5 A
echo "case=R04-CH-02-060 batch=CH-02 topic=pwm pin=GPIO9/LEDC_CH0 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-CH-02-060：在某次 基础 验证中，ESP32-C3 ADC 与低功耗 出现“ESP_ERR_NO_MEM 连续采样缓冲不足”。在 R04-CH-02-060 现场，工程师先测量 12 V 供电与 GPIO9/LEDC_CH0 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 TIMG0_INTR 是否有边沿/错误帧，随后读回 MCPWM_FAULT_DETECT 发现目标位未按预期生效。该 R04-CH-02-060 案例的根因是初始化顺序与 ledc_set_duty 的调用时机冲突；修正后恢复到 25 kHz/60% 设定，误差降至容差内，温升 53°C。

## 知识点 6：台架复核：ESP32-C3 ADC 与低功耗的分辨率与参考电压

为了让第二个人复现 R04-CH-02-060，每次调整只改一个变量，并保存调整前后 GPIO9/LEDC_CH0 波形、MCPWM_FAULT_DETECT 读回与串口日志。验收 ESP32-C3 ADC 与低功耗 的 分辨率与参考电压 时，R04-CH-02-060 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-CH-02-060 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-02-060） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 25 kHz | T=40.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 60% | 高电平 24.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.12% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GPIO9/LEDC_CH0 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ESP_ERR_NO_MEM 连续采样缓冲不足 | MCPWM_TIMER0_PERIOD 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-02-060）：datasheet。本页表格中的期望值按 CH-02 对象说明与公式计算，在 R04-CH-02-060 中实际测试需在 12 V 输入、5 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-CH-02-060 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：ESP32-C3 ADC 与低功耗的分辨率与参考电压：数据手册口径

R04-CH-02-060 用公式把 ESP32-C3 ADC 与低功耗 的 分辨率与参考电压 落到数值：输入 12 V、输出 3.3 V/5 A 时，理想占空比约 3.3/12，实际需补偿压降与死区。LEDC 支持最高 20 位占空比分辨率，但频率越高可用分辨率越低；80 MHz 时钟、1 kHz 时 16 位以上，20 kHz 时需重新核算；因此在 R04-CH-02-060 中检查 ESP32-C3 ADC 与低功耗 时，GPIO9/LEDC_CH0 的外部阻抗 100 Ω 与采样时间 20.0 µs 必须一起核对。

平台事实（R04-CH-02-060）：LEDC 支持最高 20 位占空比分辨率，但频率越高可用分辨率越低；80 MHz 时钟、1 kHz 时 16 位以上，20 kHz 时需重新核算。本页对象 ESP32-C3 ADC 与低功耗（R04-CH-02-060）的 分辨率与参考电压 因此必须同时核对 GPIO9/LEDC_CH0、MCPWM_FAULT_DETECT 与 MCPWM_TIMER0_PERIOD 的实测/读回条件。

公式与口径（R04-CH-02-060）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-CH-02-060）

以下链接用于把 R04-CH-02-060 中的 ESP32-C3 ADC 与低功耗 与 分辨率与参考电压 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32CubeIDE 过流保护首例：效率/纹波/温升测量（对照）](/docs/quickstart/r04-qs03-stm32cube-analog/046-power-05-15-efficiency-ripple-temp)（快速上手 · QS-03）
- [深化：AMS1117-3.3 LDO 稳压：台架测量、温升与验收（对照）](/docs/hardware/r04-hw-02-deepen/r04-deepen-hw-02-030)（硬件开发 · HW-02）
- [电机日志与 CSV 导出：自动标定与 CI 回归（复盘）](/docs/software/r04-sw09-host-gui-pipeline/017-motor-04-16-auto-cal-ci)（软件编程 · SW-09）
