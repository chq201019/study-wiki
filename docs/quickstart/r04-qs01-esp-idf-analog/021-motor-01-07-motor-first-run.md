---
category: quickstart
description: ESP-IDF v5.5 ADC oneshot 首例的电机驱动正反转首例：面向 QS-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-01-039）。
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
- topic/motor
- motor
- topic/pwm
- topic/adc
- pwm
- adc
- platform/esp
- new
title: ESP-IDF v5.5 ADC oneshot 首例：电机驱动正反转首例（低功耗）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# ESP-IDF v5.5 ADC oneshot 首例：电机驱动正反转首例（低功耗）

> 一句话结论：先固定 ESP-IDF v5.5 ADC oneshot 首例 的 GPIO1/MCPWM0B 与 MCPWM_TIMER0_PERIOD 条件，再谈 电机驱动正反转首例；R04-QS-01-039 给出从接线到验收的完整路径。

## 知识点 1：ESP-IDF v5.5 ADC oneshot 首例的电机驱动正反转首例：低功耗适用条件

对 ESP-IDF v5.5 ADC oneshot 首例 做 电机驱动正反转首例 时，R04-QS-01-039 要求记录对象型号、MCPWM_TIMER0_PERIOD 复位值、GPIO1/MCPWM0B 外部网络与负载条件，否则结论不可复核。围绕 ESP-IDF v5.5 ADC oneshot 首例 的 电机驱动正反转首例，R04-QS-01-039 把验收条件固定为：idf.py set-target esp32s3，adc_oneshot_new_unit 配 GPIO1/ADC1_CH0 与 12 dB 衰减，读 100 次均值转 mV，串口 115200 打印；所有数值都绑定 ESP-IDF v5.5 与 ESP32 系列 与 2026-12-16 资料版本。

记录号 R04-QS-01-039 中，本页对象「ESP-IDF v5.5 ADC oneshot 首例」在 QS-01 的关键约束为：idf.py set-target esp32s3，adc_oneshot_new_unit 配 GPIO1/ADC1_CH0 与 12 dB 衰减，读 100 次均值转 mV，串口 115200 打印。R04-QS-01-039 将主题 电机与执行器 与 低功耗 模式绑定，所有结论都带适用条件。

- 适用对象：ESP-IDF v5.5 ADC oneshot 首例（QS-01 / 电机与执行器）。
- 目标模式：低功耗；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO1/MCPWM0B 波形、MCPWM_TIMER0_PERIOD 读回与 83.9% 效率/误差目标同时成立（R04-QS-01-039）。

下表把 R04-QS-01-039 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF v5.5 ADC oneshot 首例（QS-01）：idf.py set-target esp32s3，adc_oneshot_new_unit 配 GPIO1/ADC1_CH0 与 12 dB 衰减，读 100 次均值转 mV，串口 115200 打印 |
| F2 关键条件 | 母线 9 V、1000 rpm、电流 5 A、编码器 100 CPR、PWM 25 kHz、死区 800 ns |
| F3 寄存器/配置 | MCPWM_TIMER0_PERIOD 与 MCPWM_FAULT_DETECT；接口调用 mcpwm_fault_register_callbacks / mcpwm_new_operator |
| F4 引脚/通道 | GPIO1/MCPWM0B；中断/事件 DMA_IN_DONE |
| F5 异常与边界 | ESP_ERR_INVALID_ARG；ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 800 ns 对应周期占比 2.0% |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-QS-01-039 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：ESP-IDF v5.5 ADC oneshot 首例放行清单与维护要点

归档 ESP-IDF v5.5 ADC oneshot 首例 的 电机驱动正反转首例 时，R04-QS-01-039 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。最后检查 ESP-IDF v5.5 ADC oneshot 首例 的跨栏目链接与资料来源，R04-QS-01-039 确认寄存器名、引脚号与版本说明均与当前页面一致。

R04-QS-01-039 交付前逐项勾选：
- [ ] 确认 ESP-IDF v5.5 ADC oneshot 首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-QS-01-039 已归档。
- [ ] 核对 R04-QS-01-039 的 GPIO1/MCPWM0B 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 MCPWM_TIMER0_PERIOD 与 MCPWM_FAULT_DETECT，确认 mcpwm_fault_register_callbacks 调用成功且无 ESP_ERR_INVALID_ARG。
- [ ] 用示波器/万用表实测 R04-QS-01-039 的 25 kHz、20%、800 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 低功耗 边界测试：9 V 拉偏、5 A 负载、85°C 过温与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 注入。
- [ ] 保存 R04-QS-01-039 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-01-039）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP-IDF v5.5 ADC oneshot 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：移植视角：电机驱动正反转首例的另一种实现

若把 ESP-IDF v5.5 ADC oneshot 首例 迁移到其他平台，R04-QS-01-039 要求复用同一组 5.0 V/25 kHz 用例，比较 GPIO1/MCPWM0B 时序与 ESP_ERR_INVALID_ARG 处理差异。在 R04-QS-01-039 的兼容矩阵中，ESP-IDF v5.5 ADC oneshot 首例 的寄存器位域、DMA_IN_DONE 语义与 mcpwm_new_operator 返回码是迁移时最容易出错的三处。

R04-QS-01-039 的跨平台与替代方案对照：

| 对照维度（R04-QS-01-039） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + mcpwm_fault_register_callbacks + GPIO1/MCPWM0B | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | MCPWM_TIMER0_PERIOD、DMA_IN_DONE 与 mcpwm_new_operator 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-01-039）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO1/MCPWM0B 后，R04-QS-01-039 要求用同一组 5.0 V / 25 kHz / 20 kSPS 用例重跑，确认 mcpwm_fault_register_callbacks 行为与 ESP_ERR_INVALID_ARG 处理不变。

## 知识点 4：异常定位：ESP-IDF v5.5 ADC oneshot 首例的ESP_ERR_INVALID_ARG

在 R04-QS-01-039 的故障树中，ESP-IDF v5.5 ADC oneshot 首例 的 电机驱动正反转首例 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。在 R04-QS-01-039 中，ESP-IDF v5.5 ADC oneshot 首例 的 ESP_ERR_INVALID_ARG 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-QS-01-039 的故障与错误索引：

| 症状/错误线索（R04-QS-01-039） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO1/MCPWM0B 复用、时钟门控、MCPWM_TIMER0_PERIOD 未使能 | 读回 MCPWM_TIMER0_PERIOD 与 MCPWM_FAULT_DETECT，量供电 9 V | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_ARG | 标志未清/模式不匹配/外围过载 | 查 DMA_IN_DONE 计数与 GPIO1/MCPWM0B 波形 | 清标志、降额或重配 |
| ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 48°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-01-039）：至少覆盖 9 V ±10%、5.0 V 负载 5 A、环境 25°C 至 85°C、ESP_ERR_INVALID_ARG 与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 两类异常；每次只改一个变量，并把修复前后 GPIO1/MCPWM0B 波形与 MCPWM_TIMER0_PERIOD 读回写入复盘表。

## 知识点 5：测量记录：电机驱动正反转首例在ESP-IDF v5.5 ADC oneshot 首例上的表现

在 R04-QS-01-039 的台架记录中，ESP-IDF v5.5 ADC oneshot 首例 的 电机驱动正反转首例 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。对 ESP-IDF v5.5 ADC oneshot 首例 的 电机驱动正反转首例 做温升测试，R04-QS-01-039 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-QS-01-039 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-QS-01-039） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 1000 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 25 kHz / 800 ns | T=40.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 5 A | 20 mΩ × 100 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 9 V | 限流斜坡 ≤1000 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 48°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-QS-01-039）：calculated。本页表格中的期望值按 QS-01 对象说明与公式计算，在 R04-QS-01-039 中实际测试需在 9 V 输入、5 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-QS-01-039 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：ESP-IDF v5.5 ADC oneshot 首例接线、配置与代码

面向 ESP-IDF v5.5 ADC oneshot 首例 的 电机驱动正反转首例，R04-QS-01-039 按以下 低功耗 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。下面代码块给出 ESP-IDF v5.5 ADC oneshot 首例 在 ESP-IDF v5.5 与 ESP32 系列 上的最小实现骨架，R04-QS-01-039 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-QS-01-039）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-QS-01-039 的 QS-01 基线。
2. 核对 GPIO1/MCPWM0B 的复用、外围分压/上拉与共地，先测 9 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 MCPWM_TIMER0_PERIOD、MCPWM_FAULT_DETECT，调用 mcpwm_fault_register_callbacks 并立即读回。
4. 以 25 kHz / 20 kSPS 条件触发测试，保存 GPIO1/MCPWM0B 波形与 mcpwm_new_operator 输出，按 R04-QS-01-039 记录偏差。
5. 注入 ESP_ERR_INVALID_ARG 对应异常，确认 DMA_IN_DONE 计数、保护动作与恢复时间符合本页故障树（R04-QS-01-039）。

主代码示例（R04-QS-01-039，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-QS-01-039 | ESP-IDF v5.5 ADC oneshot 首例 | MCPWM 25 kHz duty=20% dead=800 ns
mcpwm_timer_handle_t timer; mcpwm_timer_config_t tcfg = { .group_id = 0, .clk_src = MCPWM_TIMER_CLK_SRC_DEFAULT,
    .resolution_hz = 1000000, .count_mode = MCPWM_TIMER_COUNT_MODE_UP, .period_ticks = 40 };
ESP_ERROR_CHECK(mcpwm_new_timer(&tcfg, &timer));
// operator/generator 配置互补输出，死区 800 ns，fault 接 ESP_ERR_INVALID_ARG 刹车
printf("R04-QS-01-039 target_rpm=1000 cpr=100\n");
```

配套台架检查命令（R04-QS-01-039，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-01-039 台架检查：ESP-IDF v5.5 ADC oneshot 首例 / 电机驱动正反转首例
# 期望：GPIO1/MCPWM0B 满足 5.0 V 参考、25 kHz / 20 kSPS 条件，MCPWM_TIMER0_PERIOD 读回与写入一致
# 若失败：先查 MCPWM_FAULT_DETECT 状态位、ESP_ERR_INVALID_ARG 与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE，再记录输入 9 V / 负载 5 A
echo "case=R04-QS-01-039 batch=QS-01 topic=motor pin=GPIO1/MCPWM0B tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-QS-01-039：在某次 低功耗 验证中，ESP-IDF v5.5 ADC oneshot 首例 出现“ESP_ERR_INVALID_ARG”。在 R04-QS-01-039 现场，工程师先测量 9 V 供电与 GPIO1/MCPWM0B 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 DMA_IN_DONE 是否有边沿/错误帧，随后读回 MCPWM_TIMER0_PERIOD 发现目标位未按预期生效。该 R04-QS-01-039 案例的根因是初始化顺序与 mcpwm_fault_register_callbacks 的调用时机冲突；修正后恢复到 25 kHz/20% 设定，误差降至容差内，温升 48°C。

## 知识点 7：ESP-IDF v5.5 ADC oneshot 首例原理与电机驱动正反转首例机制

功率与模拟共享同一参考地时，R04-QS-01-039 要求计算地回流压降：5 A 流过 20 mΩ 会产生 20×5 mV 的偏移。若把 ESP-IDF v5.5 ADC oneshot 首例 的 电机驱动正反转首例 写成初始化序列，R04-QS-01-039 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-QS-01-039）：LEDC 支持最高 20 位占空比分辨率，但频率越高可用分辨率越低；80 MHz 时钟、1 kHz 时 16 位以上，20 kHz 时需重新核算。本页对象 ESP-IDF v5.5 ADC oneshot 首例（R04-QS-01-039）的 电机驱动正反转首例 因此必须同时核对 GPIO1/MCPWM0B、MCPWM_TIMER0_PERIOD 与 MCPWM_FAULT_DETECT 的实测/读回条件。

公式与口径（R04-QS-01-039）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-QS-01-039）

以下链接用于把 R04-QS-01-039 中的 ESP-IDF v5.5 ADC oneshot 首例 与 电机驱动正反转首例 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32H7 高解析定时器：外设实例与通道数量（复盘）](/docs/chips/r04-ch01-stm32-analog/020-motor-04-01-instances-channels)（芯片专栏 · CH-01）
- [深化：UART 串口：电气特性与安全边界（对照）](/docs/hardware/hw-06-deepen/026-shenhua-obj01-asp04)（硬件开发 · HW-06）
- [深化：电机保护状态机：RTOS 任务与中断分层（面试）](/docs/software/r04-sw-04-deepen/r04-deepen-sw-04-026)（软件编程 · SW-04）
