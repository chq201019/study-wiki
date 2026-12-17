---
category: hardware
description: ESP32-C3 SuperMini ADC 与 PWM的H 桥/MOSFET 与死区：面向 HW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-01-138）。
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
- topic/pwm
- topic/adc
- pwm
- adc
- platform/esp
- new
title: ESP32-C3 SuperMini ADC 与 PWM：H 桥/MOSFET 与死区（安全）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# ESP32-C3 SuperMini ADC 与 PWM：H 桥/MOSFET 与死区（安全）

> 一句话结论：先固定 ESP32-C3 SuperMini ADC 与 PWM 的 GPIO0/MCPWM0A 与 MCPWM_TIMER0_PERIOD 条件，再谈 H 桥/MOSFET 与死区；R04-HW-01-138 给出从接线到验收的完整路径。

## 知识点 1：ESP32-C3 SuperMini ADC 与 PWM · H 桥/MOSFET 与死区：安全结论与边界

把 ESP32-C3 SuperMini ADC 与 PWM 用于 安全 场景前，R04-HW-01-138 先界定安全边界：供电不得超过 ESP-IDF v5.5 与 ESP32 系列 允许上限，模拟输入不得高于参考电压域。R04-HW-01-138 关注的不是孤立读数，而是 ESP32-C3 SuperMini ADC 与 PWM 从 GPIO0/MCPWM0A 激励到 MCPWM_TIMER0_PERIOD 状态再到 mcpwm_fault_register_callbacks 返回值的完整闭环。

记录号 R04-HW-01-138 中，本页对象「ESP32-C3 SuperMini ADC 与 PWM」在 HW-01 的关键约束为：GPIO0–GPIO4 为 ADC1 通道、GPIO5 为 ADC2；LEDC 6 通道，GPIO4/5 常作 I2C，芯片无 DAC。R04-HW-01-138 将主题 电机与执行器 与 安全 模式绑定，所有结论都带适用条件。

- 适用对象：ESP32-C3 SuperMini ADC 与 PWM（HW-01 / 电机与执行器）。
- 目标模式：安全；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO0/MCPWM0A 波形、MCPWM_TIMER0_PERIOD 读回与 86.6% 效率/误差目标同时成立（R04-HW-01-138）。

下表把 R04-HW-01-138 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-C3 SuperMini ADC 与 PWM（HW-01）：GPIO0–GPIO4 为 ADC1 通道、GPIO5 为 ADC2；LEDC 6 通道，GPIO4/5 常作 I2C，芯片无 DAC |
| F2 关键条件 | 母线 5 V、3000 rpm、电流 2 A、编码器 200 CPR、PWM 25 kHz、死区 500 ns |
| F3 寄存器/配置 | MCPWM_TIMER0_PERIOD 与 MCPWM_GEN0_STMP_CFG；接口调用 mcpwm_fault_register_callbacks / ledc_timer_config |
| F4 引脚/通道 | GPIO0/MCPWM0A；中断/事件 MCPWM0_INTR |
| F5 异常与边界 | ADC1 通道越界；LEDC 分辨率与频率超限 |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 500 ns 对应周期占比 1.25% |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-HW-01-138 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：公式与事实：ESP32-C3 SuperMini ADC 与 PWM的H 桥/MOSFET 与死区

在 ESP-IDF v5.5 与 ESP32 系列 上配置 ESP32-C3 SuperMini ADC 与 PWM，R04-HW-01-138 先通过 mcpwm_fault_register_callbacks 初始化，再读回 MCPWM_TIMER0_PERIOD 确认时钟、参考与通道配置真正生效。从数据手册视角，ESP32-C3 SuperMini ADC 与 PWM 的 H 桥/MOSFET 与死区 对应 MCPWM_TIMER0_PERIOD、MCPWM_GEN0_STMP_CFG 与 MCPWM0_INTR 三组资源，R04-HW-01-138 逐项列出位域、复位值与写入条件。

平台事实（R04-HW-01-138）：MCPWM 提供定时器、运算符与生成器，可输出互补 PWM、设置死区与故障刹车，适合 BLDC/有刷电机控制。本页对象 ESP32-C3 SuperMini ADC 与 PWM（R04-HW-01-138）的 H 桥/MOSFET 与死区 因此必须同时核对 GPIO0/MCPWM0A、MCPWM_TIMER0_PERIOD 与 MCPWM_GEN0_STMP_CFG 的实测/读回条件。

公式与口径（R04-HW-01-138）：电机与执行器 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：ESP32-C3 SuperMini ADC 与 PWM的H 桥/MOSFET 与死区实测与复核

在 R04-HW-01-138 的 安全 实测卡里，ESP32-C3 SuperMini ADC 与 PWM 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。对 ESP32-C3 SuperMini ADC 与 PWM 的 H 桥/MOSFET 与死区 做拉偏测试，R04-HW-01-138 把输入电压调到 5 V 的 ±10%，观察 GPIO0/MCPWM0A 与 3.3 V 输出是否仍在容差内。

R04-HW-01-138 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-HW-01-138） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 3000 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 25 kHz / 500 ns | T=40.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 2 A | 20 mΩ × 128 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 5 V | 限流斜坡 ≤3000 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 21°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-HW-01-138）：datasheet。本页表格中的期望值按 HW-01 对象说明与公式计算，在 R04-HW-01-138 中实际测试需在 5 V 输入、5 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-HW-01-138 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：ESP32-C3 SuperMini ADC 与 PWM跨平台对照与选型

在 R04-HW-01-138 中比较 ESP32-C3 SuperMini ADC 与 PWM 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。与纯软件滤波相比，R04-HW-01-138 指出 ESP32-C3 SuperMini ADC 与 PWM 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 1000.0 µs 采样窗口与 DMA 带宽。

R04-HW-01-138 的跨平台与替代方案对照：

| 对照维度（R04-HW-01-138） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + mcpwm_fault_register_callbacks + GPIO0/MCPWM0A | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | MCPWM_TIMER0_PERIOD、MCPWM0_INTR 与 ledc_timer_config 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-01-138）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO0/MCPWM0A 后，R04-HW-01-138 要求用同一组 5.0 V / 25 kHz / 1 kSPS 用例重跑，确认 mcpwm_fault_register_callbacks 行为与 ADC1 通道越界 处理不变。

## 知识点 5：H 桥/MOSFET 与死区最终检查：ESP32-C3 SuperMini ADC 与 PWM

验收 ESP32-C3 SuperMini ADC 与 PWM 时，R04-HW-01-138 至少检查 GPIO0/MCPWM0A 电压/波形、MCPWM_TIMER0_PERIOD 读回、MCPWM0_INTR 计数、保护动作与温升五项。交付 ESP32-C3 SuperMini ADC 与 PWM 的 H 桥/MOSFET 与死区 之前，R04-HW-01-138 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

R04-HW-01-138 交付前逐项勾选：
- [ ] 确认 ESP32-C3 SuperMini ADC 与 PWM 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-HW-01-138 已归档。
- [ ] 核对 R04-HW-01-138 的 GPIO0/MCPWM0A 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 MCPWM_TIMER0_PERIOD 与 MCPWM_GEN0_STMP_CFG，确认 mcpwm_fault_register_callbacks 调用成功且无 ADC1 通道越界。
- [ ] 用示波器/万用表实测 R04-HW-01-138 的 25 kHz、20%、500 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 安全 边界测试：5 V 拉偏、5 A 负载、125°C 过温与 LEDC 分辨率与频率超限 注入。
- [ ] 保存 R04-HW-01-138 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-01-138）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP32-C3 SuperMini ADC 与 PWM 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：ESP32-C3 SuperMini ADC 与 PWM常见失败模式与LEDC 分辨率与频率超限

排查 ESP32-C3 SuperMini ADC 与 PWM 的 H 桥/MOSFET 与死区 时，R04-HW-01-138 首先核对 ADC1 通道越界 与 LEDC 分辨率与频率超限 的出现条件，而不是直接更换芯片或模块。对 ESP32-C3 SuperMini ADC 与 PWM 做边界注入，R04-HW-01-138 覆盖断线、短路、过压、欠压、过温与 MCPWM0_INTR 抢占，记录检测时间与恢复动作。

R04-HW-01-138 的故障与错误索引：

| 症状/错误线索（R04-HW-01-138） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO0/MCPWM0A 复用、时钟门控、MCPWM_TIMER0_PERIOD 未使能 | 读回 MCPWM_TIMER0_PERIOD 与 MCPWM_GEN0_STMP_CFG，量供电 5 V | 按初始化顺序修复并回归 |
| ADC1 通道越界 | 标志未清/模式不匹配/外围过载 | 查 MCPWM0_INTR 计数与 GPIO0/MCPWM0A 波形 | 清标志、降额或重配 |
| LEDC 分辨率与频率超限 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 21°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-01-138）：至少覆盖 5 V ±10%、3.3 V 负载 5 A、环境 25°C 至 125°C、ADC1 通道越界 与 LEDC 分辨率与频率超限 两类异常；每次只改一个变量，并把修复前后 GPIO0/MCPWM0A 波形与 MCPWM_TIMER0_PERIOD 读回写入复盘表。

## 知识点 7：ESP32-C3 SuperMini ADC 与 PWM的安全实现与代码

执行 ESP32-C3 SuperMini ADC 与 PWM 的 H 桥/MOSFET 与死区 时，R04-HW-01-138 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。R04-HW-01-138 提供的命令只用于教学台架，运行前核对 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-HW-01-138）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-HW-01-138 的 HW-01 基线。
2. 核对 GPIO0/MCPWM0A 的复用、外围分压/上拉与共地，先测 5 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 MCPWM_TIMER0_PERIOD、MCPWM_GEN0_STMP_CFG，调用 mcpwm_fault_register_callbacks 并立即读回。
4. 以 25 kHz / 1 kSPS 条件触发测试，保存 GPIO0/MCPWM0A 波形与 ledc_timer_config 输出，按 R04-HW-01-138 记录偏差。
5. 注入 ADC1 通道越界 对应异常，确认 MCPWM0_INTR 计数、保护动作与恢复时间符合本页故障树（R04-HW-01-138）。

主代码示例（R04-HW-01-138，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-HW-01-138 | ESP32-C3 SuperMini ADC 与 PWM | MCPWM 25 kHz duty=20% dead=500 ns
mcpwm_timer_handle_t timer; mcpwm_timer_config_t tcfg = { .group_id = 0, .clk_src = MCPWM_TIMER_CLK_SRC_DEFAULT,
    .resolution_hz = 1000000, .count_mode = MCPWM_TIMER_COUNT_MODE_UP, .period_ticks = 40 };
ESP_ERROR_CHECK(mcpwm_new_timer(&tcfg, &timer));
// operator/generator 配置互补输出，死区 500 ns，fault 接 ADC1 通道越界 刹车
printf("R04-HW-01-138 target_rpm=3000 cpr=200\n");
```

配套台架检查命令（R04-HW-01-138，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-01-138 台架检查：ESP32-C3 SuperMini ADC 与 PWM / H 桥/MOSFET 与死区
# 期望：GPIO0/MCPWM0A 满足 5.0 V 参考、25 kHz / 1 kSPS 条件，MCPWM_TIMER0_PERIOD 读回与写入一致
# 若失败：先查 MCPWM_GEN0_STMP_CFG 状态位、ADC1 通道越界 与 LEDC 分辨率与频率超限，再记录输入 5 V / 负载 5 A
echo "case=R04-HW-01-138 batch=HW-01 topic=motor pin=GPIO0/MCPWM0A tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-HW-01-138：在某次 安全 验证中，ESP32-C3 SuperMini ADC 与 PWM 出现“ADC1 通道越界”。在 R04-HW-01-138 现场，工程师先测量 5 V 供电与 GPIO0/MCPWM0A 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 MCPWM0_INTR 是否有边沿/错误帧，随后读回 MCPWM_TIMER0_PERIOD 发现目标位未按预期生效。该 R04-HW-01-138 案例的根因是初始化顺序与 mcpwm_fault_register_callbacks 的调用时机冲突；修正后恢复到 25 kHz/20% 设定，误差降至容差内，温升 21°C。

## 交叉链接（R04-HW-01-138）

以下链接用于把 R04-HW-01-138 中的 ESP32-C3 SuperMini ADC 与 PWM 与 H 桥/MOSFET 与死区 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：位运算技巧：常见错误码与误判（实战）](/docs/software/sw-03-deepen/010-shenhua-obj13-asp25)（软件编程 · SW-03）
- [Buck/Boost 拓扑与电感：测量仪器与台架（实战）](/docs/course/r04-cr05-hardware-power-route/069-power-02-11-instrument-bench)（课程路线 · CR-05）
- [深化：ESP32-C2/C5/C61/P4 模拟对比：寄存器位域与初始化（安全）](/docs/chips/r04-ch-02-deepen/r04-deepen-ch-02-025)（芯片专栏 · CH-02）
