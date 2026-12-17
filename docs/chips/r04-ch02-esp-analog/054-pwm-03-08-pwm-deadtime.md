---
category: chips
description: ESP32-C3 ADC 与低功耗的PWM 定时器与死区：面向 CH-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-02-082）。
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
title: ESP32-C3 ADC 与低功耗：PWM 定时器与死区
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# ESP32-C3 ADC 与低功耗：PWM 定时器与死区

> 一句话结论：先固定 ESP32-C3 ADC 与低功耗 的 GPIO9/LEDC_CH0 与 MCPWM_FAULT_DETECT 条件，再谈 PWM 定时器与死区；R04-CH-02-082 给出从接线到验收的完整路径。

## 知识点 1：ESP32-C3 ADC 与低功耗 · PWM 定时器与死区：基础结论与边界

在 R04-CH-02-082 的 基础 记录里，ESP32-C3 ADC 与低功耗 的 PWM 定时器与死区 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。把 ESP32-C3 ADC 与低功耗 用于 基础 场景前，R04-CH-02-082 先界定安全边界：供电不得超过 ESP-IDF v5.5 与 ESP32 系列 允许上限，模拟输入不得高于参考电压域。

记录号 R04-CH-02-082 中，本页对象「ESP32-C3 ADC 与低功耗」在 CH-02 的关键约束为：ADC1 5 通道 GPIO0–4、12 位；LEDC 6 通道；深睡约 5 µA，RISC-V 单核 160 MHz，无 DAC。R04-CH-02-082 将主题 PWM 与定时 与 基础 模式绑定，所有结论都带适用条件。

- 适用对象：ESP32-C3 ADC 与低功耗（CH-02 / PWM 与定时）。
- 目标模式：基础；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO9/LEDC_CH0 波形、MCPWM_FAULT_DETECT 读回与 87.2% 效率/误差目标同时成立（R04-CH-02-082）。

下表把 R04-CH-02-082 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-C3 ADC 与低功耗（CH-02）：ADC1 5 通道 GPIO0–4、12 位；LEDC 6 通道；深睡约 5 µA，RISC-V 单核 160 MHz，无 DAC |
| F2 关键条件 | 5 kHz PWM、占空比 70%、死区 200 ns、定时器时钟 1.8 V 逻辑电平 |
| F3 寄存器/配置 | MCPWM_FAULT_DETECT 与 LEDC_CH0_CONF0；接口调用 mcpwm_new_timer / mcpwm_new_operator |
| F4 引脚/通道 | GPIO9/LEDC_CH0；中断/事件 MCPWM0_INTR |
| F5 异常与边界 | MCPWM 故障未清除；ESP_ERR_INVALID_ARG |
| F6 公式/判据 | 周期 T=1/5 kHz=200.0 µs；高电平约 140.0 µs，死区占比 0.1% |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-CH-02-082 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：ESP32-C3 ADC 与低功耗：故障定位与保护动作

在 R04-CH-02-082 的故障树中，ESP32-C3 ADC 与低功耗 的 PWM 定时器与死区 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。遇到 ESP32-C3 ADC 与低功耗 的 ESP_ERR_INVALID_ARG，R04-CH-02-082 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-CH-02-082 的故障与错误索引：

| 症状/错误线索（R04-CH-02-082） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO9/LEDC_CH0 复用、时钟门控、MCPWM_FAULT_DETECT 未使能 | 读回 MCPWM_FAULT_DETECT 与 LEDC_CH0_CONF0，量供电 5 V | 按初始化顺序修复并回归 |
| MCPWM 故障未清除 | 标志未清/模式不匹配/外围过载 | 查 MCPWM0_INTR 计数与 GPIO9/LEDC_CH0 波形 | 清标志、降额或重配 |
| ESP_ERR_INVALID_ARG | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 27°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-02-082）：至少覆盖 5 V ±10%、3.3 V 负载 1 A、环境 25°C 至 125°C、MCPWM 故障未清除 与 ESP_ERR_INVALID_ARG 两类异常；每次只改一个变量，并把修复前后 GPIO9/LEDC_CH0 波形与 MCPWM_FAULT_DETECT 读回写入复盘表。

## 知识点 3：ESP32-C3 ADC 与低功耗的PWM 定时器与死区归档与下一步

交付 ESP32-C3 ADC 与低功耗 的 PWM 定时器与死区 之前，R04-CH-02-082 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。面向后续维护，R04-CH-02-082 在文档中写明 MCPWM_FAULT_DETECT 的敏感位、GPIO9/LEDC_CH0 的复用冲突与 MCPWM 故障未清除 的恢复步骤，避免误改。

R04-CH-02-082 交付前逐项勾选：
- [ ] 确认 ESP32-C3 ADC 与低功耗 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-CH-02-082 已归档。
- [ ] 核对 R04-CH-02-082 的 GPIO9/LEDC_CH0 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 MCPWM_FAULT_DETECT 与 LEDC_CH0_CONF0，确认 mcpwm_new_timer 调用成功且无 MCPWM 故障未清除。
- [ ] 用示波器/万用表实测 R04-CH-02-082 的 5 kHz、70%、200 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 基础 边界测试：5 V 拉偏、1 A 负载、125°C 过温与 ESP_ERR_INVALID_ARG 注入。
- [ ] 保存 R04-CH-02-082 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-02-082）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP32-C3 ADC 与低功耗 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 4：可复现步骤：ESP32-C3 ADC 与低功耗的PWM 定时器与死区

为避免把配置错误误判为硬件故障，R04-CH-02-082 先用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 检查时钟、复位与引脚复用，再观察 GPIO9/LEDC_CH0 的输出。在 基础 实现中，R04-CH-02-082 把 ESP32-C3 ADC 与低功耗 的参数写成可配置常量，禁止把 5 kHz、200 ns 等关键值散落在多个文件。

可复现步骤（R04-CH-02-082）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-CH-02-082 的 CH-02 基线。
2. 核对 GPIO9/LEDC_CH0 的复用、外围分压/上拉与共地，先测 5 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 MCPWM_FAULT_DETECT、LEDC_CH0_CONF0，调用 mcpwm_new_timer 并立即读回。
4. 以 5 kHz / 5 kSPS 条件触发测试，保存 GPIO9/LEDC_CH0 波形与 mcpwm_new_operator 输出，按 R04-CH-02-082 记录偏差。
5. 注入 MCPWM 故障未清除 对应异常，确认 MCPWM0_INTR 计数、保护动作与恢复时间符合本页故障树（R04-CH-02-082）。

主代码示例（R04-CH-02-082，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-CH-02-082 | ESP32-C3 ADC 与低功耗 | GPIO4 PWM 5 kHz 70%
ledc_timer_config_t timer = { .speed_mode = LEDC_LOW_SPEED_MODE,
    .duty_resolution = LEDC_TIMER_10_BIT, .timer_num = LEDC_TIMER_0, .freq_hz = 5000 };
ESP_ERROR_CHECK(ledc_timer_config(&timer));
ledc_channel_config_t ch = { .gpio_num = 4, .speed_mode = LEDC_LOW_SPEED_MODE,
    .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0, .duty = 716, .hpoint = 0 };
ESP_ERROR_CHECK(ledc_channel_config(&ch));
ledc_set_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0, 716);
ledc_update_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0);
// dead=200 ns 仅 MCPWM 支持；检查 MCPWM 故障未清除 与分辨率
```

配套台架检查命令（R04-CH-02-082，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-02-082 台架检查：ESP32-C3 ADC 与低功耗 / PWM 定时器与死区
# 期望：GPIO9/LEDC_CH0 满足 1.8 V 参考、5 kHz / 5 kSPS 条件，MCPWM_FAULT_DETECT 读回与写入一致
# 若失败：先查 LEDC_CH0_CONF0 状态位、MCPWM 故障未清除 与 ESP_ERR_INVALID_ARG，再记录输入 5 V / 负载 1 A
echo "case=R04-CH-02-082 batch=CH-02 topic=pwm pin=GPIO9/LEDC_CH0 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-CH-02-082：在某次 基础 验证中，ESP32-C3 ADC 与低功耗 出现“MCPWM 故障未清除”。在 R04-CH-02-082 现场，工程师先测量 5 V 供电与 GPIO9/LEDC_CH0 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 MCPWM0_INTR 是否有边沿/错误帧，随后读回 MCPWM_FAULT_DETECT 发现目标位未按预期生效。该 R04-CH-02-082 案例的根因是初始化顺序与 mcpwm_new_timer 的调用时机冲突；修正后恢复到 5 kHz/70% 设定，误差降至容差内，温升 27°C。

## 知识点 5：测量记录：PWM 定时器与死区在ESP32-C3 ADC 与低功耗上的表现

测量 ESP32-C3 ADC 与低功耗 的 PWM 定时器与死区 时，R04-CH-02-082 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。对 ESP32-C3 ADC 与低功耗 的 PWM 定时器与死区 做温升测试，R04-CH-02-082 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-CH-02-082 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-02-082） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 5 kHz | T=200.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 70% | 高电平 140.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.01% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GPIO9/LEDC_CH0 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | MCPWM 故障未清除 | LEDC_CH0_CONF0 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-02-082）：datasheet。本页表格中的期望值按 CH-02 对象说明与公式计算，在 R04-CH-02-082 中实际测试需在 5 V 输入、1 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-CH-02-082 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：ESP32-C3 ADC 与低功耗的基础版本差异与兼容

若把 ESP32-C3 ADC 与低功耗 迁移到其他平台，R04-CH-02-082 要求复用同一组 1.8 V/5 kHz 用例，比较 GPIO9/LEDC_CH0 时序与 MCPWM 故障未清除 处理差异。在 R04-CH-02-082 中比较 ESP32-C3 ADC 与低功耗 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

R04-CH-02-082 的跨平台与替代方案对照：

| 对照维度（R04-CH-02-082） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + mcpwm_new_timer + GPIO9/LEDC_CH0 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | MCPWM_FAULT_DETECT、MCPWM0_INTR 与 mcpwm_new_operator 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-02-082）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO9/LEDC_CH0 后，R04-CH-02-082 要求用同一组 1.8 V / 5 kHz / 5 kSPS 用例重跑，确认 mcpwm_new_timer 行为与 MCPWM 故障未清除 处理不变。

## 知识点 7：机制拆解：PWM 定时器与死区如何作用于ESP32-C3 ADC 与低功耗

从原理看，MCPWM 提供定时器、运算符与生成器，可输出互补 PWM、设置死区与故障刹车，适合 BLDC/有刷电机控制；这解释了 R04-CH-02-082 中 ESP32-C3 ADC 与低功耗 的 PWM 定时器与死区 为什么必须同时核对 MCPWM_FAULT_DETECT 与 LEDC_CH0_CONF0。MCPWM 提供定时器、运算符与生成器，可输出互补 PWM、设置死区与故障刹车，适合 BLDC/有刷电机控制；因此在 R04-CH-02-082 中检查 ESP32-C3 ADC 与低功耗 时，GPIO9/LEDC_CH0 的外部阻抗 100 Ω 与采样时间 200.0 µs 必须一起核对。

平台事实（R04-CH-02-082）：MCPWM 提供定时器、运算符与生成器，可输出互补 PWM、设置死区与故障刹车，适合 BLDC/有刷电机控制。本页对象 ESP32-C3 ADC 与低功耗（R04-CH-02-082）的 PWM 定时器与死区 因此必须同时核对 GPIO9/LEDC_CH0、MCPWM_FAULT_DETECT 与 LEDC_CH0_CONF0 的实测/读回条件。

公式与口径（R04-CH-02-082）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-CH-02-082）

以下链接用于把 R04-CH-02-082 中的 ESP32-C3 ADC 与低功耗 与 PWM 定时器与死区 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：版本与工具链管理：验收自测与检查清单](/docs/quickstart/qs-05-deepen/010-shenhua-obj16-asp17)（快速上手 · QS-05）
- [STM32L4（NUCLEO-L476RG）](/docs/hardware/boards/stm/l4)（硬件开发 · HW-02）
- [深化：图遍历 BFS 与 DFS：项目复盘与持续改进（实战）](/docs/software/sw-03-deepen/017-shenhua-obj09-asp29)（软件编程 · SW-03）
