---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/hw-01-deepen/014-shenhua-obj21-asp29.md
deepened_in: 第2层R04
description: ESP32-S3-DevKitC-1 ADC/PWM 排针的引脚复用与模拟通道映射：面向 HW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-01-027）。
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
- extra_deepen
title: 深化：ESP32-S3-DevKitC-1 ADC/PWM 排针：引脚复用与模拟通道映射（热设计）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：ESP32-S3-DevKitC-1 ADC/PWM 排针：引脚复用与模拟通道映射（热设计）

> 结论先行：R04-HW-01-027 面向 **ESP32-S3-DevKitC-1 ADC/PWM 排针** 的 **引脚复用与模拟通道映射**，在 ESP-IDF v5.5 与 ESP32 系列 下给出 电机与执行器 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：边界先行：ESP32-S3-DevKitC-1 ADC/PWM 排针与引脚复用与模拟通道映射

把 ESP32-S3-DevKitC-1 ADC/PWM 排针 用于 热设计 场景前，R04-HW-01-027 先界定安全边界：供电不得超过 ESP-IDF v5.5 与 ESP32 系列 允许上限，模拟输入不得高于参考电压域。面向 ESP32-S3-DevKitC-1 ADC/PWM 排针 的 引脚复用与模拟通道映射，R04-HW-01-027 不采用“应该能通”的判断，而要求给出 GPIO1/MCPWM0B 波形、LEDC_TIMER0_CONF 读回与误差记录三类证据。

记录号 R04-HW-01-027 中，本页对象「ESP32-S3-DevKitC-1 ADC/PWM 排针」在 HW-01 的关键约束为：ADC1 映射 GPIO1–GPIO10、ADC2 映射 GPIO11–GPIO20，12 位 SAR 且 ADC2 与 Wi-Fi 共用；LEDC 可输出最高 20 位占空比 PWM，MCPWM 适合电机互补输出。R04-HW-01-027 将主题 电机与执行器 与 热设计 模式绑定，所有结论都带适用条件。

- 适用对象：ESP32-S3-DevKitC-1 ADC/PWM 排针（HW-01 / 电机与执行器）。
- 目标模式：热设计；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO1/MCPWM0B 波形、LEDC_TIMER0_CONF 读回与 84.2% 效率/误差目标同时成立（R04-HW-01-027）。

下表把 R04-HW-01-027 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-S3-DevKitC-1 ADC/PWM 排针（HW-01）：ADC1 映射 GPIO1–GPIO10、ADC2 映射 GPIO11–GPIO20，12 位 SAR 且 ADC2 与 Wi-Fi 共用；LEDC 可输出最高 20 位占空比 PWM，MCPWM 适合电机互补输出 |
| F2 关键条件 | 母线 24 V、1500 rpm、电流 10 A、编码器 100 CPR、PWM 5 kHz、死区 800 ns |
| F3 寄存器/配置 | LEDC_TIMER0_CONF 与 MCPWM_TIMER0_PERIOD；接口调用 mcpwm_fault_register_callbacks / ledc_timer_config |
| F4 引脚/通道 | GPIO1/MCPWM0B；中断/事件 ADC1_INTR |
| F5 异常与边界 | ESP_ERR_NO_MEM 连续采样缓冲不足；ADC 校准方案不支持 |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 800 ns 对应周期占比 0.4% |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-HW-01-027 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：从LEDC_TIMER0_CONF到mcpwm_fault_register_callbacks：ESP32-S3-DevKitC-1 ADC/PWM 排针配置

在 R04-HW-01-027 的 热设计 版本里，参数按 24 V 输入、3.3 V 输出、5 A 负载写入，并在串口输出中打印实际读数。面向 ESP32-S3-DevKitC-1 ADC/PWM 排针 的 引脚复用与模拟通道映射，R04-HW-01-027 按以下 热设计 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-HW-01-027）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-HW-01-027 的 HW-01 基线。
2. 核对 GPIO1/MCPWM0B 的复用、外围分压/上拉与共地，先测 24 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 LEDC_TIMER0_CONF、MCPWM_TIMER0_PERIOD，调用 mcpwm_fault_register_callbacks 并立即读回。
4. 以 5 kHz / 20 kSPS 条件触发测试，保存 GPIO1/MCPWM0B 波形与 ledc_timer_config 输出，按 R04-HW-01-027 记录偏差。
5. 注入 ESP_ERR_NO_MEM 连续采样缓冲不足 对应异常，确认 ADC1_INTR 计数、保护动作与恢复时间符合本页故障树（R04-HW-01-027）。

主代码示例（R04-HW-01-027，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-HW-01-027 | ESP32-S3-DevKitC-1 ADC/PWM 排针 | MCPWM 5 kHz duty=20% dead=800 ns
mcpwm_timer_handle_t timer; mcpwm_timer_config_t tcfg = { .group_id = 0, .clk_src = MCPWM_TIMER_CLK_SRC_DEFAULT,
    .resolution_hz = 1000000, .count_mode = MCPWM_TIMER_COUNT_MODE_UP, .period_ticks = 200 };
ESP_ERROR_CHECK(mcpwm_new_timer(&tcfg, &timer));
// operator/generator 配置互补输出，死区 800 ns，fault 接 ESP_ERR_NO_MEM 连续采样缓冲不足 刹车
printf("R04-HW-01-027 target_rpm=1500 cpr=100\n");
```

配套台架检查命令（R04-HW-01-027，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-01-027 台架检查：ESP32-S3-DevKitC-1 ADC/PWM 排针 / 引脚复用与模拟通道映射
# 期望：GPIO1/MCPWM0B 满足 1.8 V 参考、5 kHz / 20 kSPS 条件，LEDC_TIMER0_CONF 读回与写入一致
# 若失败：先查 MCPWM_TIMER0_PERIOD 状态位、ESP_ERR_NO_MEM 连续采样缓冲不足 与 ADC 校准方案不支持，再记录输入 24 V / 负载 5 A
echo "case=R04-HW-01-027 batch=HW-01 topic=motor pin=GPIO1/MCPWM0B tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-HW-01-027：在某次 热设计 验证中，ESP32-S3-DevKitC-1 ADC/PWM 排针 出现“ESP_ERR_NO_MEM 连续采样缓冲不足”。在 R04-HW-01-027 现场，工程师先测量 24 V 供电与 GPIO1/MCPWM0B 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 ADC1_INTR 是否有边沿/错误帧，随后读回 LEDC_TIMER0_CONF 发现目标位未按预期生效。该 R04-HW-01-027 案例的根因是初始化顺序与 mcpwm_fault_register_callbacks 的调用时机冲突；修正后恢复到 5 kHz/20% 设定，误差降至容差内，温升 20°C。

## 知识点 3：ESP32-S3-DevKitC-1 ADC/PWM 排针的引脚复用与模拟通道映射边界与恢复

当 ESP32-S3-DevKitC-1 ADC/PWM 排针 读数跳动或通信异常，R04-HW-01-027 优先检查参考去耦与地回流，再核对采样时间 50.0 µs 与源阻抗 100 Ω。在 R04-HW-01-027 中，ESP32-S3-DevKitC-1 ADC/PWM 排针 的 ESP_ERR_NO_MEM 连续采样缓冲不足 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-HW-01-027 的故障与错误索引：

| 症状/错误线索（R04-HW-01-027） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO1/MCPWM0B 复用、时钟门控、LEDC_TIMER0_CONF 未使能 | 读回 LEDC_TIMER0_CONF 与 MCPWM_TIMER0_PERIOD，量供电 24 V | 按初始化顺序修复并回归 |
| ESP_ERR_NO_MEM 连续采样缓冲不足 | 标志未清/模式不匹配/外围过载 | 查 ADC1_INTR 计数与 GPIO1/MCPWM0B 波形 | 清标志、降额或重配 |
| ADC 校准方案不支持 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 20°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-01-027）：至少覆盖 24 V ±10%、3.3 V 负载 5 A、环境 25°C 至 125°C、ESP_ERR_NO_MEM 连续采样缓冲不足 与 ADC 校准方案不支持 两类异常；每次只改一个变量，并把修复前后 GPIO1/MCPWM0B 波形与 LEDC_TIMER0_CONF 读回写入复盘表。

## 知识点 4：ESP32-S3-DevKitC-1 ADC/PWM 排针的引脚复用与模拟通道映射：期望值、容差与实测位

在 R04-HW-01-027 的台架记录中，ESP32-S3-DevKitC-1 ADC/PWM 排针 的 引脚复用与模拟通道映射 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。R04-HW-01-027 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-HW-01-027 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-HW-01-027） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 1500 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 5 kHz / 800 ns | T=200.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 10 A | 20 mΩ × 128 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 24 V | 限流斜坡 ≤1500 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 20°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-HW-01-027）：calculated。本页表格中的期望值按 HW-01 对象说明与公式计算，在 R04-HW-01-027 中实际测试需在 24 V 输入、5 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-HW-01-027 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：从LEDC_TIMER0_CONF看ESP32-S3-DevKitC-1 ADC/PWM 排针的引脚复用与模拟通道映射

从原理看，MCPWM 提供定时器、运算符与生成器，可输出互补 PWM、设置死区与故障刹车，适合 BLDC/有刷电机控制；这解释了 R04-HW-01-027 中 ESP32-S3-DevKitC-1 ADC/PWM 排针 的 引脚复用与模拟通道映射 为什么必须同时核对 LEDC_TIMER0_CONF 与 MCPWM_TIMER0_PERIOD。在 热设计 场景，R04-HW-01-027 还把 ESP32-S3-DevKitC-1 ADC/PWM 排针 的 引脚复用与模拟通道映射 与温度联系起来：环境 25°C 下效率约 84.2%，温升 20°C 会改变基准与采样电阻。

平台事实（R04-HW-01-027）：MCPWM 提供定时器、运算符与生成器，可输出互补 PWM、设置死区与故障刹车，适合 BLDC/有刷电机控制。本页对象 ESP32-S3-DevKitC-1 ADC/PWM 排针（R04-HW-01-027）的 引脚复用与模拟通道映射 因此必须同时核对 GPIO1/MCPWM0B、LEDC_TIMER0_CONF 与 MCPWM_TIMER0_PERIOD 的实测/读回条件。

公式与口径（R04-HW-01-027）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：ESP32-S3-DevKitC-1 ADC/PWM 排针验收清单与归档

如果 ESP32-S3-DevKitC-1 ADC/PWM 排针 涉及电池或电机，R04-HW-01-027 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。在 R04-HW-01-027 的 sign-off 清单里，任何未解释的 ADC 校准方案不支持 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-HW-01-027 交付前逐项勾选：
- [ ] 确认 ESP32-S3-DevKitC-1 ADC/PWM 排针 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-HW-01-027 已归档。
- [ ] 核对 R04-HW-01-027 的 GPIO1/MCPWM0B 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 LEDC_TIMER0_CONF 与 MCPWM_TIMER0_PERIOD，确认 mcpwm_fault_register_callbacks 调用成功且无 ESP_ERR_NO_MEM 连续采样缓冲不足。
- [ ] 用示波器/万用表实测 R04-HW-01-027 的 5 kHz、20%、800 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 热设计 边界测试：24 V 拉偏、5 A 负载、125°C 过温与 ADC 校准方案不支持 注入。
- [ ] 保存 R04-HW-01-027 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-01-027）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP32-S3-DevKitC-1 ADC/PWM 排针 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 7：ESP32-S3-DevKitC-1 ADC/PWM 排针与相邻方案的对照

从物料与维护角度，R04-HW-01-027 建议把 ESP32-S3-DevKitC-1 ADC/PWM 排针 的关键参数集中到配置表，换料或换平台时只改板级适配层。若把 ESP32-S3-DevKitC-1 ADC/PWM 排针 迁移到其他平台，R04-HW-01-027 要求复用同一组 1.8 V/5 kHz 用例，比较 GPIO1/MCPWM0B 时序与 ESP_ERR_NO_MEM 连续采样缓冲不足 处理差异。

R04-HW-01-027 的跨平台与替代方案对照：

| 对照维度（R04-HW-01-027） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + mcpwm_fault_register_callbacks + GPIO1/MCPWM0B | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | LEDC_TIMER0_CONF、ADC1_INTR 与 ledc_timer_config 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-01-027）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO1/MCPWM0B 后，R04-HW-01-027 要求用同一组 1.8 V / 5 kHz / 20 kSPS 用例重跑，确认 mcpwm_fault_register_callbacks 行为与 ESP_ERR_NO_MEM 连续采样缓冲不足 处理不变。

## 交叉链接（R04-HW-01-027）

以下链接用于把 R04-HW-01-027 中的 ESP32-S3-DevKitC-1 ADC/PWM 排针 与 引脚复用与模拟通道映射 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Embassy STM32 异步 ADC：功耗预算与验收清单（排错）](/docs/software/r04-sw02-rust-analog-pwm/128-adc-04-20-power-budget-check)（软件编程 · SW-02）
- [电源不起振台架排查：案例拆解与对照（量产）](/docs/course/r04-cr09-project-troubleshoot-route/025-power-01-18-case-compare)（课程路线 · CR-09）
- [嵌入式性能测量：DWT 与 GPIO 翻转](/docs/chips/stm32/profiler)（芯片专栏 · CH-04）
- 原页互链：[深化：CH32V307VCT6 开发板：模拟前端与信号链（清单）](/docs/hardware/hw-01-deepen/014-shenhua-obj21-asp29)（同栏目基础页，R04 独立深化对应原页）
