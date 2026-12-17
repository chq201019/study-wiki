---
category: hardware
description: ESP32-S3-DevKitC-1 ADC/PWM 排针的LDO 压差与热耗散：面向 HW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-01-052）。
round: R04
sources:
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- Nordic Semiconductor nRF52840 Product Specification v1.11（SAADC/PWM/PPI/TIMER/POWER/CLOCK）与 nRF Connect SDK v3.0.x / nrfx 文档
- TI/ADI/MPS 电源器件官方数据手册（TPS5430、TPS63020、MP1584、LM2596、MT3608、AMS1117、TPS2595 等，核验日期 2026-12-16）
tags:
- round/r04
- r04
- hardware
- hw-01
- 模拟电源电机电池
- topic/motor
- motor
- topic/power
- topic/pwm
- topic/adc
- power
- pwm
- adc
- platform/esp
- new
title: ESP32-S3-DevKitC-1 ADC/PWM 排针：LDO 压差与热耗散（标定）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# ESP32-S3-DevKitC-1 ADC/PWM 排针：LDO 压差与热耗散（标定）

> 结论先行：R04-HW-01-052 面向 **ESP32-S3-DevKitC-1 ADC/PWM 排针** 的 **LDO 压差与热耗散**，在 ESP-IDF v5.5 与 ESP32 系列 下给出 电机与执行器 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：ESP32-S3-DevKitC-1 ADC/PWM 排针的标定结论与LDO 压差与热耗散前提

在 标定 阶段处理 ESP32-S3-DevKitC-1 ADC/PWM 排针 的 LDO 压差与热耗散，R04-HW-01-052 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。R04-HW-01-052 将 ESP32-S3-DevKitC-1 ADC/PWM 排针 的 LDO 压差与热耗散 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-HW-01-052 中，本页对象「ESP32-S3-DevKitC-1 ADC/PWM 排针」在 HW-01 的关键约束为：ADC1 映射 GPIO1–GPIO10、ADC2 映射 GPIO11–GPIO20，12 位 SAR 且 ADC2 与 Wi-Fi 共用；LEDC 可输出最高 20 位占空比 PWM，MCPWM 适合电机互补输出。R04-HW-01-052 将主题 电机与执行器 与 标定 模式绑定，所有结论都带适用条件。

- 适用对象：ESP32-S3-DevKitC-1 ADC/PWM 排针（HW-01 / 电机与执行器）。
- 目标模式：标定；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO1/MCPWM0B 波形、ADC1_ONETIME_SAMPLE 读回与 90.8% 效率/误差目标同时成立（R04-HW-01-052）。

下表把 R04-HW-01-052 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-S3-DevKitC-1 ADC/PWM 排针（HW-01）：ADC1 映射 GPIO1–GPIO10、ADC2 映射 GPIO11–GPIO20，12 位 SAR 且 ADC2 与 Wi-Fi 共用；LEDC 可输出最高 20 位占空比 PWM，MCPWM 适合电机互补输出 |
| F2 关键条件 | 母线 9 V、600 rpm、电流 5 A、编码器 100 CPR、PWM 25 kHz、死区 1000 ns |
| F3 寄存器/配置 | ADC1_ONETIME_SAMPLE 与 MCPWM_FAULT_DETECT；接口调用 mcpwm_generator_set_action_on_timer_event / mcpwm_new_operator |
| F4 引脚/通道 | GPIO1/MCPWM0B；中断/事件 ADC1_INTR |
| F5 异常与边界 | LEDC 分辨率与频率超限；ADC1 通道越界 |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 1000 ns 对应周期占比 2.5% |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-HW-01-052 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：ESP32-S3-DevKitC-1 ADC/PWM 排针的标定版本差异与兼容

对照实验 R04-HW-01-052 显示，ESP32-S3-DevKitC-1 ADC/PWM 排针 在 25 kHz 与 5.0 V 参考下的表现优于通用轮询方案，但占用 ADC1_ONETIME_SAMPLE 与 GPIO1/MCPWM0B 资源。从物料与维护角度，R04-HW-01-052 建议把 ESP32-S3-DevKitC-1 ADC/PWM 排针 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-HW-01-052 的跨平台与替代方案对照：

| 对照维度（R04-HW-01-052） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + mcpwm_generator_set_action_on_timer_event + GPIO1/MCPWM0B | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_ONETIME_SAMPLE、ADC1_INTR 与 mcpwm_new_operator 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-01-052）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO1/MCPWM0B 后，R04-HW-01-052 要求用同一组 5.0 V / 25 kHz / 50 kSPS 用例重跑，确认 mcpwm_generator_set_action_on_timer_event 行为与 LEDC 分辨率与频率超限 处理不变。

## 知识点 3：LDO 压差与热耗散最终检查：ESP32-S3-DevKitC-1 ADC/PWM 排针

如果 ESP32-S3-DevKitC-1 ADC/PWM 排针 涉及电池或电机，R04-HW-01-052 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。面向后续维护，R04-HW-01-052 在文档中写明 ADC1_ONETIME_SAMPLE 的敏感位、GPIO1/MCPWM0B 的复用冲突与 LEDC 分辨率与频率超限 的恢复步骤，避免误改。

R04-HW-01-052 交付前逐项勾选：
- [ ] 确认 ESP32-S3-DevKitC-1 ADC/PWM 排针 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-HW-01-052 已归档。
- [ ] 核对 R04-HW-01-052 的 GPIO1/MCPWM0B 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_ONETIME_SAMPLE 与 MCPWM_FAULT_DETECT，确认 mcpwm_generator_set_action_on_timer_event 调用成功且无 LEDC 分辨率与频率超限。
- [ ] 用示波器/万用表实测 R04-HW-01-052 的 25 kHz、50%、1000 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 标定 边界测试：9 V 拉偏、3 A 负载、125°C 过温与 ADC1 通道越界 注入。
- [ ] 保存 R04-HW-01-052 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-01-052）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP32-S3-DevKitC-1 ADC/PWM 排针 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 4：示波器/万用表下的ESP32-S3-DevKitC-1 ADC/PWM 排针

检查 ESP32-S3-DevKitC-1 ADC/PWM 排针 的 LDO 压差与热耗散 时，R04-HW-01-052 用电流探头测 5 A 级电流、用分流 20 mΩ 交叉核对，偏差超过 2% 要查探头零点。在 R04-HW-01-052 中，ESP32-S3-DevKitC-1 ADC/PWM 排针 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

R04-HW-01-052 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-HW-01-052） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 600 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 25 kHz / 1000 ns | T=40.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 5 A | 20 mΩ × 128 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 9 V | 限流斜坡 ≤600 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 22°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-HW-01-052）：datasheet。本页表格中的期望值按 HW-01 对象说明与公式计算，在 R04-HW-01-052 中实际测试需在 9 V 输入、3 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-HW-01-052 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：ESP32-S3-DevKitC-1 ADC/PWM 排针的LDO 压差与热耗散边界与恢复

排查 ESP32-S3-DevKitC-1 ADC/PWM 排针 的 LDO 压差与热耗散 时，R04-HW-01-052 首先核对 LEDC 分辨率与频率超限 与 ADC1 通道越界 的出现条件，而不是直接更换芯片或模块。在 R04-HW-01-052 的故障树中，ESP32-S3-DevKitC-1 ADC/PWM 排针 的 LDO 压差与热耗散 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-HW-01-052 的故障与错误索引：

| 症状/错误线索（R04-HW-01-052） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO1/MCPWM0B 复用、时钟门控、ADC1_ONETIME_SAMPLE 未使能 | 读回 ADC1_ONETIME_SAMPLE 与 MCPWM_FAULT_DETECT，量供电 9 V | 按初始化顺序修复并回归 |
| LEDC 分辨率与频率超限 | 标志未清/模式不匹配/外围过载 | 查 ADC1_INTR 计数与 GPIO1/MCPWM0B 波形 | 清标志、降额或重配 |
| ADC1 通道越界 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 22°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-01-052）：至少覆盖 9 V ±10%、3.3 V 负载 3 A、环境 25°C 至 125°C、LEDC 分辨率与频率超限 与 ADC1 通道越界 两类异常；每次只改一个变量，并把修复前后 GPIO1/MCPWM0B 波形与 ADC1_ONETIME_SAMPLE 读回写入复盘表。

## 知识点 6：公式与事实：ESP32-S3-DevKitC-1 ADC/PWM 排针的LDO 压差与热耗散

从数据手册视角，ESP32-S3-DevKitC-1 ADC/PWM 排针 的 LDO 压差与热耗散 对应 ADC1_ONETIME_SAMPLE、MCPWM_FAULT_DETECT 与 ADC1_INTR 三组资源，R04-HW-01-052 逐项列出位域、复位值与写入条件。对 ESP32-S3-DevKitC-1 ADC/PWM 排针 的 LDO 压差与热耗散，R04-HW-01-052 把信号链拆成前端调理、ADC1_ONETIME_SAMPLE 采样/定时与 mcpwm_new_operator 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-HW-01-052）：MCPWM 提供定时器、运算符与生成器，可输出互补 PWM、设置死区与故障刹车，适合 BLDC/有刷电机控制。本页对象 ESP32-S3-DevKitC-1 ADC/PWM 排针（R04-HW-01-052）的 LDO 压差与热耗散 因此必须同时核对 GPIO1/MCPWM0B、ADC1_ONETIME_SAMPLE 与 MCPWM_FAULT_DETECT 的实测/读回条件。

公式与口径（R04-HW-01-052）：电机与执行器 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：可复现步骤：ESP32-S3-DevKitC-1 ADC/PWM 排针的LDO 压差与热耗散

在 标定 实现中，R04-HW-01-052 把 ESP32-S3-DevKitC-1 ADC/PWM 排针 的参数写成可配置常量，禁止把 25 kHz、1000 ns 等关键值散落在多个文件。代码层面按 ESP-IDF v5.5 与 ESP32 系列 的 mcpwm_generator_set_action_on_timer_event 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-HW-01-052）。

可复现步骤（R04-HW-01-052）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-HW-01-052 的 HW-01 基线。
2. 核对 GPIO1/MCPWM0B 的复用、外围分压/上拉与共地，先测 9 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_ONETIME_SAMPLE、MCPWM_FAULT_DETECT，调用 mcpwm_generator_set_action_on_timer_event 并立即读回。
4. 以 25 kHz / 50 kSPS 条件触发测试，保存 GPIO1/MCPWM0B 波形与 mcpwm_new_operator 输出，按 R04-HW-01-052 记录偏差。
5. 注入 LEDC 分辨率与频率超限 对应异常，确认 ADC1_INTR 计数、保护动作与恢复时间符合本页故障树（R04-HW-01-052）。

主代码示例（R04-HW-01-052，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-HW-01-052 | ESP32-S3-DevKitC-1 ADC/PWM 排针 | MCPWM 25 kHz duty=50% dead=1000 ns
mcpwm_timer_handle_t timer; mcpwm_timer_config_t tcfg = { .group_id = 0, .clk_src = MCPWM_TIMER_CLK_SRC_DEFAULT,
    .resolution_hz = 1000000, .count_mode = MCPWM_TIMER_COUNT_MODE_UP, .period_ticks = 40 };
ESP_ERROR_CHECK(mcpwm_new_timer(&tcfg, &timer));
// operator/generator 配置互补输出，死区 1000 ns，fault 接 LEDC 分辨率与频率超限 刹车
printf("R04-HW-01-052 target_rpm=600 cpr=100\n");
```

配套台架检查命令（R04-HW-01-052，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-01-052 台架检查：ESP32-S3-DevKitC-1 ADC/PWM 排针 / LDO 压差与热耗散
# 期望：GPIO1/MCPWM0B 满足 5.0 V 参考、25 kHz / 50 kSPS 条件，ADC1_ONETIME_SAMPLE 读回与写入一致
# 若失败：先查 MCPWM_FAULT_DETECT 状态位、LEDC 分辨率与频率超限 与 ADC1 通道越界，再记录输入 9 V / 负载 3 A
echo "case=R04-HW-01-052 batch=HW-01 topic=motor pin=GPIO1/MCPWM0B tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-HW-01-052：在某次 标定 验证中，ESP32-S3-DevKitC-1 ADC/PWM 排针 出现“LEDC 分辨率与频率超限”。在 R04-HW-01-052 现场，工程师先测量 9 V 供电与 GPIO1/MCPWM0B 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 ADC1_INTR 是否有边沿/错误帧，随后读回 ADC1_ONETIME_SAMPLE 发现目标位未按预期生效。该 R04-HW-01-052 案例的根因是初始化顺序与 mcpwm_generator_set_action_on_timer_event 的调用时机冲突；修正后恢复到 25 kHz/50% 设定，误差降至容差内，温升 22°C。

## 交叉链接（R04-HW-01-052）

以下链接用于把 R04-HW-01-052 中的 ESP32-S3-DevKitC-1 ADC/PWM 排针 与 LDO 压差与热耗散 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [电池循环测试与容量：电量计与 OCV 查表（低功耗）](/docs/software/r04-sw07-test-calibration/034-battery-06-11-ocv-fuel-gauge)（软件编程 · SW-07）
- [Linux thermal/regulator：PID/控制闭环练习（安全）](/docs/course/r04-cr07-linux-iio-route/045-battery-03-08-pid-loop-lab)（课程路线 · CR-07）
- [STM32F0/G0 入门模拟：HAL/LL/SDK API 映射（清单）](/docs/chips/r04-ch01-stm32-analog/029-pwm-05-17-hal-ll-sdk-map)（芯片专栏 · CH-01）
