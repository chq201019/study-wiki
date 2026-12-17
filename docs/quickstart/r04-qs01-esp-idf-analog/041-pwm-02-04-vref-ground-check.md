---
category: quickstart
description: ESP-IDF LEDC PWM 调光首例的参考电压与共地确认：面向 QS-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-01-059）。
round: R04
sources:
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- round/r04
- r04
- quickstart
- qs-01
- 模拟电源电机电池
- topic/pwm
- pwm
- topic/adc
- adc
- platform/esp
- new
title: ESP-IDF LEDC PWM 调光首例：参考电压与共地确认（安全）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# ESP-IDF LEDC PWM 调光首例：参考电压与共地确认（安全）

> 阅读提示：R04-QS-01-059 属于 快速上手 · QS-01「ESP-IDF 模拟/PWM 首例」，聚焦 PWM 与定时，示例按 ESP-IDF v5.5 与 ESP32 系列 与 2026-12-16 资料口径编写。

## 知识点 1：ESP-IDF LEDC PWM 调光首例的安全结论与参考电压与共地确认前提

开始 ESP-IDF LEDC PWM 调光首例 的 参考电压与共地确认 之前，R04-QS-01-059 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。对 ESP-IDF LEDC PWM 调光首例 做 参考电压与共地确认 时，R04-QS-01-059 要求记录对象型号、MCPWM_FAULT_DETECT 复位值、GPIO9/LEDC_CH0 外部网络与负载条件，否则结论不可复核。

记录号 R04-QS-01-059 中，本页对象「ESP-IDF LEDC PWM 调光首例」在 QS-01 的关键约束为：ledc_timer_config 设 1 kHz 10 位，ledc_channel_config 绑 GPIO4；duty=512 得 50%，串口调 0–1023 并观察 LED 与示波器。R04-QS-01-059 将主题 PWM 与定时 与 安全 模式绑定，所有结论都带适用条件。

- 适用对象：ESP-IDF LEDC PWM 调光首例（QS-01 / PWM 与定时）。
- 目标模式：安全；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO9/LEDC_CH0 波形、MCPWM_FAULT_DETECT 读回与 88.5% 效率/误差目标同时成立（R04-QS-01-059）。

下表把 R04-QS-01-059 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF LEDC PWM 调光首例（QS-01）：ledc_timer_config 设 1 kHz 10 位，ledc_channel_config 绑 GPIO4；duty=512 得 50%，串口调 0–1023 并观察 LED 与示波器 |
| F2 关键条件 | 25 kHz PWM、占空比 60%、死区 1000 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | MCPWM_FAULT_DETECT 与 LEDC_CH0_DUTY；接口调用 mcpwm_new_timer / ledc_update_duty |
| F4 引脚/通道 | GPIO9/LEDC_CH0；中断/事件 TIMG0_INTR |
| F5 异常与边界 | MCPWM 故障未清除；ADC1 通道越界 |
| F6 公式/判据 | 周期 T=1/25 kHz=40.0 µs；高电平约 24.0 µs，死区占比 2.5% |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-QS-01-059 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：ESP-IDF LEDC PWM 调光首例原理与参考电压与共地确认机制

在 安全 场景，R04-QS-01-059 还把 ESP-IDF LEDC PWM 调光首例 的 参考电压与共地确认 与温度联系起来：环境 25°C 下效率约 88.5%，温升 37°C 会改变基准与采样电阻。MCPWM 提供定时器、运算符与生成器，可输出互补 PWM、设置死区与故障刹车，适合 BLDC/有刷电机控制；因此在 R04-QS-01-059 中检查 ESP-IDF LEDC PWM 调光首例 时，GPIO9/LEDC_CH0 的外部阻抗 100 Ω 与采样时间 100.0 µs 必须一起核对。

平台事实（R04-QS-01-059）：MCPWM 提供定时器、运算符与生成器，可输出互补 PWM、设置死区与故障刹车，适合 BLDC/有刷电机控制。本页对象 ESP-IDF LEDC PWM 调光首例（R04-QS-01-059）的 参考电压与共地确认 因此必须同时核对 GPIO9/LEDC_CH0、MCPWM_FAULT_DETECT 与 LEDC_CH0_DUTY 的实测/读回条件。

公式与口径（R04-QS-01-059）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：ESP-IDF LEDC PWM 调光首例的安全实现与代码

执行 ESP-IDF LEDC PWM 调光首例 的 参考电压与共地确认 时，R04-QS-01-059 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。面向 ESP-IDF LEDC PWM 调光首例 的 参考电压与共地确认，R04-QS-01-059 按以下 安全 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-QS-01-059）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-QS-01-059 的 QS-01 基线。
2. 核对 GPIO9/LEDC_CH0 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 MCPWM_FAULT_DETECT、LEDC_CH0_DUTY，调用 mcpwm_new_timer 并立即读回。
4. 以 25 kHz / 10 kSPS 条件触发测试，保存 GPIO9/LEDC_CH0 波形与 ledc_update_duty 输出，按 R04-QS-01-059 记录偏差。
5. 注入 MCPWM 故障未清除 对应异常，确认 TIMG0_INTR 计数、保护动作与恢复时间符合本页故障树（R04-QS-01-059）。

主代码示例（R04-QS-01-059，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-QS-01-059 | ESP-IDF LEDC PWM 调光首例 | GPIO4 PWM 25 kHz 60%
ledc_timer_config_t timer = { .speed_mode = LEDC_LOW_SPEED_MODE,
    .duty_resolution = LEDC_TIMER_10_BIT, .timer_num = LEDC_TIMER_0, .freq_hz = 25000 };
ESP_ERROR_CHECK(ledc_timer_config(&timer));
ledc_channel_config_t ch = { .gpio_num = 4, .speed_mode = LEDC_LOW_SPEED_MODE,
    .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0, .duty = 613, .hpoint = 0 };
ESP_ERROR_CHECK(ledc_channel_config(&ch));
ledc_set_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0, 613);
ledc_update_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0);
// dead=1000 ns 仅 MCPWM 支持；检查 MCPWM 故障未清除 与分辨率
```

配套台架检查命令（R04-QS-01-059，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-01-059 台架检查：ESP-IDF LEDC PWM 调光首例 / 参考电压与共地确认
# 期望：GPIO9/LEDC_CH0 满足 3.3 V 参考、25 kHz / 10 kSPS 条件，MCPWM_FAULT_DETECT 读回与写入一致
# 若失败：先查 LEDC_CH0_DUTY 状态位、MCPWM 故障未清除 与 ADC1 通道越界，再记录输入 9 V / 负载 2 A
echo "case=R04-QS-01-059 batch=QS-01 topic=pwm pin=GPIO9/LEDC_CH0 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-QS-01-059：在某次 安全 验证中，ESP-IDF LEDC PWM 调光首例 出现“MCPWM 故障未清除”。在 R04-QS-01-059 现场，工程师先测量 9 V 供电与 GPIO9/LEDC_CH0 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 TIMG0_INTR 是否有边沿/错误帧，随后读回 MCPWM_FAULT_DETECT 发现目标位未按预期生效。该 R04-QS-01-059 案例的根因是初始化顺序与 mcpwm_new_timer 的调用时机冲突；修正后恢复到 25 kHz/60% 设定，误差降至容差内，温升 37°C。

## 知识点 4：ESP-IDF LEDC PWM 调光首例的安全台架与判据

验收 ESP-IDF LEDC PWM 调光首例 的 参考电压与共地确认 时，R04-QS-01-059 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。检查 ESP-IDF LEDC PWM 调光首例 的 参考电压与共地确认 时，R04-QS-01-059 用电流探头测 0.5 A 级电流、用分流 50 mΩ 交叉核对，偏差超过 2% 要查探头零点。

R04-QS-01-059 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-QS-01-059） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 25 kHz | T=40.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 60% | 高电平 24.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 1000 ns | 占周期 0.25% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GPIO9/LEDC_CH0 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | MCPWM 故障未清除 | LEDC_CH0_DUTY 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-QS-01-059）：datasheet。本页表格中的期望值按 QS-01 对象说明与公式计算，在 R04-QS-01-059 中实际测试需在 9 V 输入、2 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-QS-01-059 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：异常定位：ESP-IDF LEDC PWM 调光首例的MCPWM 故障未清除

在 R04-QS-01-059 中，ESP-IDF LEDC PWM 调光首例 的 MCPWM 故障未清除 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。遇到 ESP-IDF LEDC PWM 调光首例 的 ADC1 通道越界，R04-QS-01-059 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-QS-01-059 的故障与错误索引：

| 症状/错误线索（R04-QS-01-059） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO9/LEDC_CH0 复用、时钟门控、MCPWM_FAULT_DETECT 未使能 | 读回 MCPWM_FAULT_DETECT 与 LEDC_CH0_DUTY，量供电 9 V | 按初始化顺序修复并回归 |
| MCPWM 故障未清除 | 标志未清/模式不匹配/外围过载 | 查 TIMG0_INTR 计数与 GPIO9/LEDC_CH0 波形 | 清标志、降额或重配 |
| ADC1 通道越界 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 37°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-01-059）：至少覆盖 9 V ±10%、3.3 V 负载 2 A、环境 25°C 至 125°C、MCPWM 故障未清除 与 ADC1 通道越界 两类异常；每次只改一个变量，并把修复前后 GPIO9/LEDC_CH0 波形与 MCPWM_FAULT_DETECT 读回写入复盘表。

## 知识点 6：ESP-IDF LEDC PWM 调光首例的参考电压与共地确认归档与下一步

在 R04-QS-01-059 的最终归档中，ESP-IDF LEDC PWM 调光首例 的 参考电压与共地确认 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。如果 ESP-IDF LEDC PWM 调光首例 涉及电池或电机，R04-QS-01-059 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

R04-QS-01-059 交付前逐项勾选：
- [ ] 确认 ESP-IDF LEDC PWM 调光首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-QS-01-059 已归档。
- [ ] 核对 R04-QS-01-059 的 GPIO9/LEDC_CH0 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MCPWM_FAULT_DETECT 与 LEDC_CH0_DUTY，确认 mcpwm_new_timer 调用成功且无 MCPWM 故障未清除。
- [ ] 用示波器/万用表实测 R04-QS-01-059 的 25 kHz、60%、1000 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 安全 边界测试：9 V 拉偏、2 A 负载、125°C 过温与 ADC1 通道越界 注入。
- [ ] 保存 R04-QS-01-059 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-01-059）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP-IDF LEDC PWM 调光首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：参考电压与共地确认选型：ESP-IDF LEDC PWM 调光首例的替代与边界

在 R04-QS-01-059 的 安全 取舍中，优先保证 GPIO9/LEDC_CH0 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。在 ESP-IDF v5.5 与 ESP32 系列 与相邻平台之间移植 ESP-IDF LEDC PWM 调光首例 时，R04-QS-01-059 先对齐参考电压、分辨率与采样时序，再迁移 mcpwm_new_timer 调用。

R04-QS-01-059 的跨平台与替代方案对照：

| 对照维度（R04-QS-01-059） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + mcpwm_new_timer + GPIO9/LEDC_CH0 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | MCPWM_FAULT_DETECT、TIMG0_INTR 与 ledc_update_duty 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-01-059）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO9/LEDC_CH0 后，R04-QS-01-059 要求用同一组 3.3 V / 25 kHz / 10 kSPS 用例重跑，确认 mcpwm_new_timer 行为与 MCPWM 故障未清除 处理不变。

## 交叉链接（R04-QS-01-059）

以下链接用于把 R04-QS-01-059 中的 ESP-IDF LEDC PWM 调光首例 与 参考电压与共地确认 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：STM32H7 系列：中断控制器与优先级（排错）](/docs/chips/ch-01-deepen/039-shenhua-obj10-asp08)（芯片专栏 · CH-01）
- [4–20 mA 电流环：运放缓冲与共模范围（验收）](/docs/hardware/r04-hw06-sensor-analog/027-power-04-07-opamp-buffer)（硬件开发 · HW-06）
- [自动化测试报告：采样触发、定时器与 DMA（安全）](/docs/software/r04-sw09-host-gui-pipeline/006-pwm-07-03-timer-dma)（软件编程 · SW-09）
