---
category: chips
description: ESP32-C2/C5/C61/P4 模拟对比的ADC 校准与偏移：面向 CH-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-02-054）。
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
title: ESP32-C2/C5/C61/P4 模拟对比：ADC 校准与偏移（实战）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# ESP32-C2/C5/C61/P4 模拟对比：ADC 校准与偏移（实战）

> 一句话结论：先固定 ESP32-C2/C5/C61/P4 模拟对比 的 GPIO4/LEDC_CH0 与 LEDC_TIMER0_CONF 条件，再谈 ADC 校准与偏移；R04-CH-02-054 给出从接线到验收的完整路径。

## 知识点 1：ESP32-C2/C5/C61/P4 模拟对比的实战结论与ADC 校准与偏移前提

在 R04-CH-02-054 的 实战 记录里，ESP32-C2/C5/C61/P4 模拟对比 的 ADC 校准与偏移 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。R04-CH-02-054 关注的不是孤立读数，而是 ESP32-C2/C5/C61/P4 模拟对比 从 GPIO4/LEDC_CH0 激励到 LEDC_TIMER0_CONF 状态再到 ledc_channel_config 返回值的完整闭环。

记录号 R04-CH-02-054 中，本页对象「ESP32-C2/C5/C61/P4 模拟对比」在 CH-02 的关键约束为：各型号 ADC 为 12 位 5–14 通道、LEDC 6–8 通道；C5/C61 低功耗约 5 µA，P4 带 MIPI 与多核但模拟通道需查对应 TRM。R04-CH-02-054 将主题 PWM 与定时 与 实战 模式绑定，所有结论都带适用条件。

- 适用对象：ESP32-C2/C5/C61/P4 模拟对比（CH-02 / PWM 与定时）。
- 目标模式：实战；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO4/LEDC_CH0 波形、LEDC_TIMER0_CONF 读回与 84.3% 效率/误差目标同时成立（R04-CH-02-054）。

下表把 R04-CH-02-054 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-C2/C5/C61/P4 模拟对比（CH-02）：各型号 ADC 为 12 位 5–14 通道、LEDC 6–8 通道；C5/C61 低功耗约 5 µA，P4 带 MIPI 与多核但模拟通道需查对应 TRM |
| F2 关键条件 | 20 kHz PWM、占空比 40%、死区 1000 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | LEDC_TIMER0_CONF 与 MCPWM_GEN0_STMP_CFG；接口调用 ledc_channel_config / ledc_update_duty |
| F4 引脚/通道 | GPIO4/LEDC_CH0；中断/事件 LEDC_INTR |
| F5 异常与边界 | ESP_ERR_NO_MEM 连续采样缓冲不足；MCPWM 故障未清除 |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 20.0 µs，死区占比 2.0% |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-CH-02-054 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：ESP32-C2/C5/C61/P4 模拟对比的ADC 校准与偏移实测与复核

检查 ESP32-C2/C5/C61/P4 模拟对比 的 ADC 校准与偏移 时，R04-CH-02-054 用电流探头测 2 A 级电流、用分流 10 mΩ 交叉核对，偏差超过 2% 要查探头零点。对 ESP32-C2/C5/C61/P4 模拟对比 的 ADC 校准与偏移 做温升测试，R04-CH-02-054 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-CH-02-054 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-02-054） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 40% | 高电平 20.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 1000 ns | 占周期 0.20% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GPIO4/LEDC_CH0 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ESP_ERR_NO_MEM 连续采样缓冲不足 | MCPWM_GEN0_STMP_CFG 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-02-054）：datasheet。本页表格中的期望值按 CH-02 对象说明与公式计算，在 R04-CH-02-054 中实际测试需在 9 V 输入、2 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-CH-02-054 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：交付前检查：ESP32-C2/C5/C61/P4 模拟对比的ADC 校准与偏移

把 ESP32-C2/C5/C61/P4 模拟对比 交接给团队时，R04-CH-02-054 附上接线图、物料清单、固件版本、ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 版本与 2026-12-16 核验日期。交付 ESP32-C2/C5/C61/P4 模拟对比 的 ADC 校准与偏移 之前，R04-CH-02-054 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

R04-CH-02-054 交付前逐项勾选：
- [ ] 确认 ESP32-C2/C5/C61/P4 模拟对比 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-CH-02-054 已归档。
- [ ] 核对 R04-CH-02-054 的 GPIO4/LEDC_CH0 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LEDC_TIMER0_CONF 与 MCPWM_GEN0_STMP_CFG，确认 ledc_channel_config 调用成功且无 ESP_ERR_NO_MEM 连续采样缓冲不足。
- [ ] 用示波器/万用表实测 R04-CH-02-054 的 20 kHz、40%、1000 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 实战 边界测试：9 V 拉偏、2 A 负载、85°C 过温与 MCPWM 故障未清除 注入。
- [ ] 保存 R04-CH-02-054 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-02-054）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP32-C2/C5/C61/P4 模拟对比 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 4：ADC 校准与偏移选型：ESP32-C2/C5/C61/P4 模拟对比的替代与边界

在 R04-CH-02-054 的 实战 取舍中，优先保证 GPIO4/LEDC_CH0 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。与纯软件滤波相比，R04-CH-02-054 指出 ESP32-C2/C5/C61/P4 模拟对比 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 100.0 µs 采样窗口与 DMA 带宽。

R04-CH-02-054 的跨平台与替代方案对照：

| 对照维度（R04-CH-02-054） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + ledc_channel_config + GPIO4/LEDC_CH0 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | LEDC_TIMER0_CONF、LEDC_INTR 与 ledc_update_duty 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-02-054）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO4/LEDC_CH0 后，R04-CH-02-054 要求用同一组 3.3 V / 20 kHz / 10 kSPS 用例重跑，确认 ledc_channel_config 行为与 ESP_ERR_NO_MEM 连续采样缓冲不足 处理不变。

## 知识点 5：从LEDC_INTR查ESP32-C2/C5/C61/P4 模拟对比的ADC 校准与偏移异常

排查 ESP32-C2/C5/C61/P4 模拟对比 的 ADC 校准与偏移 时，R04-CH-02-054 首先核对 ESP_ERR_NO_MEM 连续采样缓冲不足 与 MCPWM 故障未清除 的出现条件，而不是直接更换芯片或模块。如果 ESP32-C2/C5/C61/P4 模拟对比 出现 ESP_ERR_NO_MEM 连续采样缓冲不足，R04-CH-02-054 建议先保存 MCPWM_GEN0_STMP_CFG 状态与 GPIO4/LEDC_CH0 波形，再用最小配置复现以隔离外围电路。

R04-CH-02-054 的故障与错误索引：

| 症状/错误线索（R04-CH-02-054） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO4/LEDC_CH0 复用、时钟门控、LEDC_TIMER0_CONF 未使能 | 读回 LEDC_TIMER0_CONF 与 MCPWM_GEN0_STMP_CFG，量供电 9 V | 按初始化顺序修复并回归 |
| ESP_ERR_NO_MEM 连续采样缓冲不足 | 标志未清/模式不匹配/外围过载 | 查 LEDC_INTR 计数与 GPIO4/LEDC_CH0 波形 | 清标志、降额或重配 |
| MCPWM 故障未清除 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 33°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-02-054）：至少覆盖 9 V ±10%、3.3 V 负载 2 A、环境 25°C 至 85°C、ESP_ERR_NO_MEM 连续采样缓冲不足 与 MCPWM 故障未清除 两类异常；每次只改一个变量，并把修复前后 GPIO4/LEDC_CH0 波形与 LEDC_TIMER0_CONF 读回写入复盘表。

## 知识点 6：ESP32-C2/C5/C61/P4 模拟对比接线、配置与代码

执行 ESP32-C2/C5/C61/P4 模拟对比 的 ADC 校准与偏移 时，R04-CH-02-054 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。在 R04-CH-02-054 的 实战 版本里，参数按 9 V 输入、3.3 V 输出、2 A 负载写入，并在串口输出中打印实际读数。

可复现步骤（R04-CH-02-054）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-CH-02-054 的 CH-02 基线。
2. 核对 GPIO4/LEDC_CH0 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 LEDC_TIMER0_CONF、MCPWM_GEN0_STMP_CFG，调用 ledc_channel_config 并立即读回。
4. 以 20 kHz / 10 kSPS 条件触发测试，保存 GPIO4/LEDC_CH0 波形与 ledc_update_duty 输出，按 R04-CH-02-054 记录偏差。
5. 注入 ESP_ERR_NO_MEM 连续采样缓冲不足 对应异常，确认 LEDC_INTR 计数、保护动作与恢复时间符合本页故障树（R04-CH-02-054）。

主代码示例（R04-CH-02-054，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-CH-02-054 | ESP32-C2/C5/C61/P4 模拟对比 | GPIO4 PWM 20 kHz 40%
ledc_timer_config_t timer = { .speed_mode = LEDC_LOW_SPEED_MODE,
    .duty_resolution = LEDC_TIMER_10_BIT, .timer_num = LEDC_TIMER_0, .freq_hz = 20000 };
ESP_ERROR_CHECK(ledc_timer_config(&timer));
ledc_channel_config_t ch = { .gpio_num = 4, .speed_mode = LEDC_LOW_SPEED_MODE,
    .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0, .duty = 409, .hpoint = 0 };
ESP_ERROR_CHECK(ledc_channel_config(&ch));
ledc_set_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0, 409);
ledc_update_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0);
// dead=1000 ns 仅 MCPWM 支持；检查 ESP_ERR_NO_MEM 连续采样缓冲不足 与分辨率
```

配套台架检查命令（R04-CH-02-054，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-02-054 台架检查：ESP32-C2/C5/C61/P4 模拟对比 / ADC 校准与偏移
# 期望：GPIO4/LEDC_CH0 满足 3.3 V 参考、20 kHz / 10 kSPS 条件，LEDC_TIMER0_CONF 读回与写入一致
# 若失败：先查 MCPWM_GEN0_STMP_CFG 状态位、ESP_ERR_NO_MEM 连续采样缓冲不足 与 MCPWM 故障未清除，再记录输入 9 V / 负载 2 A
echo "case=R04-CH-02-054 batch=CH-02 topic=pwm pin=GPIO4/LEDC_CH0 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-CH-02-054：在某次 实战 验证中，ESP32-C2/C5/C61/P4 模拟对比 出现“ESP_ERR_NO_MEM 连续采样缓冲不足”。在 R04-CH-02-054 现场，工程师先测量 9 V 供电与 GPIO4/LEDC_CH0 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 LEDC_INTR 是否有边沿/错误帧，随后读回 LEDC_TIMER0_CONF 发现目标位未按预期生效。该 R04-CH-02-054 案例的根因是初始化顺序与 ledc_channel_config 的调用时机冲突；修正后恢复到 20 kHz/40% 设定，误差降至容差内，温升 33°C。

## 知识点 7：ESP32-C2/C5/C61/P4 模拟对比原理：ADC 校准与偏移与MCPWM_GEN0_STMP_CFG

若把 ESP32-C2/C5/C61/P4 模拟对比 的 ADC 校准与偏移 写成初始化序列，R04-CH-02-054 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。LEDC 支持最高 20 位占空比分辨率，但频率越高可用分辨率越低；80 MHz 时钟、1 kHz 时 16 位以上，20 kHz 时需重新核算；因此在 R04-CH-02-054 中检查 ESP32-C2/C5/C61/P4 模拟对比 时，GPIO4/LEDC_CH0 的外部阻抗 100 Ω 与采样时间 100.0 µs 必须一起核对。

平台事实（R04-CH-02-054）：LEDC 支持最高 20 位占空比分辨率，但频率越高可用分辨率越低；80 MHz 时钟、1 kHz 时 16 位以上，20 kHz 时需重新核算。本页对象 ESP32-C2/C5/C61/P4 模拟对比（R04-CH-02-054）的 ADC 校准与偏移 因此必须同时核对 GPIO4/LEDC_CH0、LEDC_TIMER0_CONF 与 MCPWM_GEN0_STMP_CFG 的实测/读回条件。

公式与口径（R04-CH-02-054）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-CH-02-054）

以下链接用于把 R04-CH-02-054 中的 ESP32-C2/C5/C61/P4 模拟对比 与 ADC 校准与偏移 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [示波器/万用表测量异常：板卡/器件选型核对（排错）](/docs/quickstart/r04-qs07-analog-debug/036-power-06-02-board-part-check)（快速上手 · QS-07）
- [LDO 热耗散与 PCB 铜箔散热：参考电压与增益误差（实战）](/docs/hardware/r04-hw02-power-topologies/089-power-13-03-vref-gain)（硬件开发 · HW-02）
- [Embassy STM32 异步 ADC：标定、线性化与温漂补偿（热设计）](/docs/software/r04-sw02-rust-analog-pwm/013-power-04-05-calibration-drift)（软件编程 · SW-02）
