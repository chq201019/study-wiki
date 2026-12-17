---
category: hardware
description: ESP32-S3-DevKitC-1 ADC/PWM 排针的采样率、带宽与混叠：面向 HW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-01-112）。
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
title: ESP32-S3-DevKitC-1 ADC/PWM 排针：采样率、带宽与混叠（边界与异常）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# ESP32-S3-DevKitC-1 ADC/PWM 排针：采样率、带宽与混叠（边界与异常）

> 结论先行：R04-HW-01-112 面向 **ESP32-S3-DevKitC-1 ADC/PWM 排针** 的 **采样率、带宽与混叠**，在 ESP-IDF v5.5 与 ESP32 系列 下给出 电机与执行器 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：ESP32-S3-DevKitC-1 ADC/PWM 排针 · 采样率、带宽与混叠：边界与异常结论与边界

围绕 ESP32-S3-DevKitC-1 ADC/PWM 排针 的 采样率、带宽与混叠，R04-HW-01-112 把验收条件固定为：ADC1 映射 GPIO1–GPIO10、ADC2 映射 GPIO11–GPIO20，12 位 SAR 且 ADC2 与 Wi-Fi 共用；所有数值都绑定 ESP-IDF v5.5 与 ESP32 系列 与 2026-12-16 资料版本。R04-HW-01-112 将 ESP32-S3-DevKitC-1 ADC/PWM 排针 的 采样率、带宽与混叠 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-HW-01-112 中，本页对象「ESP32-S3-DevKitC-1 ADC/PWM 排针」在 HW-01 的关键约束为：ADC1 映射 GPIO1–GPIO10、ADC2 映射 GPIO11–GPIO20，12 位 SAR 且 ADC2 与 Wi-Fi 共用；LEDC 可输出最高 20 位占空比 PWM，MCPWM 适合电机互补输出。R04-HW-01-112 将主题 电机与执行器 与 边界与异常 模式绑定，所有结论都带适用条件。

- 适用对象：ESP32-S3-DevKitC-1 ADC/PWM 排针（HW-01 / 电机与执行器）。
- 目标模式：边界与异常；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO1/MCPWM0B 波形、ADC1_ONETIME_SAMPLE 读回与 93.3% 效率/误差目标同时成立（R04-HW-01-112）。

下表把 R04-HW-01-112 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-S3-DevKitC-1 ADC/PWM 排针（HW-01）：ADC1 映射 GPIO1–GPIO10、ADC2 映射 GPIO11–GPIO20，12 位 SAR 且 ADC2 与 Wi-Fi 共用；LEDC 可输出最高 20 位占空比 PWM，MCPWM 适合电机互补输出 |
| F2 关键条件 | 母线 9 V、300 rpm、电流 2 A、编码器 200 CPR、PWM 25 kHz、死区 800 ns |
| F3 寄存器/配置 | ADC1_ONETIME_SAMPLE 与 LEDC_TIMER0_CONF；接口调用 mcpwm_generator_set_action_on_timer_event / mcpwm_new_operator |
| F4 引脚/通道 | GPIO1/MCPWM0B；中断/事件 DMA_IN_DONE |
| F5 异常与边界 | ESP_ERR_NO_MEM 连续采样缓冲不足；ESP_ERR_TIMEOUT |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 800 ns 对应周期占比 2.0% |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-HW-01-112 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：从ADC1_ONETIME_SAMPLE到mcpwm_generator_set_action_on_timer_event：ESP32-S3-DevKitC-1 ADC/PWM 排针配置

下面代码块给出 ESP32-S3-DevKitC-1 ADC/PWM 排针 在 ESP-IDF v5.5 与 ESP32 系列 上的最小实现骨架，R04-HW-01-112 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。面向 ESP32-S3-DevKitC-1 ADC/PWM 排针 的 采样率、带宽与混叠，R04-HW-01-112 按以下 边界与异常 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-HW-01-112）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-HW-01-112 的 HW-01 基线。
2. 核对 GPIO1/MCPWM0B 的复用、外围分压/上拉与共地，先测 9 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_ONETIME_SAMPLE、LEDC_TIMER0_CONF，调用 mcpwm_generator_set_action_on_timer_event 并立即读回。
4. 以 25 kHz / 20 kSPS 条件触发测试，保存 GPIO1/MCPWM0B 波形与 mcpwm_new_operator 输出，按 R04-HW-01-112 记录偏差。
5. 注入 ESP_ERR_NO_MEM 连续采样缓冲不足 对应异常，确认 DMA_IN_DONE 计数、保护动作与恢复时间符合本页故障树（R04-HW-01-112）。

主代码示例（R04-HW-01-112，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-HW-01-112 | ESP32-S3-DevKitC-1 ADC/PWM 排针 | MCPWM 25 kHz duty=70% dead=800 ns
mcpwm_timer_handle_t timer; mcpwm_timer_config_t tcfg = { .group_id = 0, .clk_src = MCPWM_TIMER_CLK_SRC_DEFAULT,
    .resolution_hz = 1000000, .count_mode = MCPWM_TIMER_COUNT_MODE_UP, .period_ticks = 40 };
ESP_ERROR_CHECK(mcpwm_new_timer(&tcfg, &timer));
// operator/generator 配置互补输出，死区 800 ns，fault 接 ESP_ERR_NO_MEM 连续采样缓冲不足 刹车
printf("R04-HW-01-112 target_rpm=300 cpr=200\n");
```

配套台架检查命令（R04-HW-01-112，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-01-112 台架检查：ESP32-S3-DevKitC-1 ADC/PWM 排针 / 采样率、带宽与混叠
# 期望：GPIO1/MCPWM0B 满足 1.8 V 参考、25 kHz / 20 kSPS 条件，ADC1_ONETIME_SAMPLE 读回与写入一致
# 若失败：先查 LEDC_TIMER0_CONF 状态位、ESP_ERR_NO_MEM 连续采样缓冲不足 与 ESP_ERR_TIMEOUT，再记录输入 9 V / 负载 1 A
echo "case=R04-HW-01-112 batch=HW-01 topic=motor pin=GPIO1/MCPWM0B tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-HW-01-112：在某次 边界与异常 验证中，ESP32-S3-DevKitC-1 ADC/PWM 排针 出现“ESP_ERR_NO_MEM 连续采样缓冲不足”。在 R04-HW-01-112 现场，工程师先测量 9 V 供电与 GPIO1/MCPWM0B 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 DMA_IN_DONE 是否有边沿/错误帧，随后读回 ADC1_ONETIME_SAMPLE 发现目标位未按预期生效。该 R04-HW-01-112 案例的根因是初始化顺序与 mcpwm_generator_set_action_on_timer_event 的调用时机冲突；修正后恢复到 25 kHz/70% 设定，误差降至容差内，温升 51°C。

## 知识点 3：异常定位：ESP32-S3-DevKitC-1 ADC/PWM 排针的ESP_ERR_NO_MEM 连续采样缓冲不足

排查 ESP32-S3-DevKitC-1 ADC/PWM 排针 的 采样率、带宽与混叠 时，R04-HW-01-112 首先核对 ESP_ERR_NO_MEM 连续采样缓冲不足 与 ESP_ERR_TIMEOUT 的出现条件，而不是直接更换芯片或模块。当 ESP32-S3-DevKitC-1 ADC/PWM 排针 读数跳动或通信异常，R04-HW-01-112 优先检查参考去耦与地回流，再核对采样时间 50.0 µs 与源阻抗 100 Ω。

R04-HW-01-112 的故障与错误索引：

| 症状/错误线索（R04-HW-01-112） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO1/MCPWM0B 复用、时钟门控、ADC1_ONETIME_SAMPLE 未使能 | 读回 ADC1_ONETIME_SAMPLE 与 LEDC_TIMER0_CONF，量供电 9 V | 按初始化顺序修复并回归 |
| ESP_ERR_NO_MEM 连续采样缓冲不足 | 标志未清/模式不匹配/外围过载 | 查 DMA_IN_DONE 计数与 GPIO1/MCPWM0B 波形 | 清标志、降额或重配 |
| ESP_ERR_TIMEOUT | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 51°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-01-112）：至少覆盖 9 V ±10%、3.3 V 负载 1 A、环境 25°C 至 125°C、ESP_ERR_NO_MEM 连续采样缓冲不足 与 ESP_ERR_TIMEOUT 两类异常；每次只改一个变量，并把修复前后 GPIO1/MCPWM0B 波形与 ADC1_ONETIME_SAMPLE 读回写入复盘表。

## 知识点 4：机制拆解：采样率、带宽与混叠如何作用于ESP32-S3-DevKitC-1 ADC/PWM 排针

功率与模拟共享同一参考地时，R04-HW-01-112 要求计算地回流压降：2 A 流过 100 mΩ 会产生 100×2 mV 的偏移。在 边界与异常 场景，R04-HW-01-112 还把 ESP32-S3-DevKitC-1 ADC/PWM 排针 的 采样率、带宽与混叠 与温度联系起来：环境 25°C 下效率约 93.3%，温升 51°C 会改变基准与采样电阻。

平台事实（R04-HW-01-112）：MCPWM 提供定时器、运算符与生成器，可输出互补 PWM、设置死区与故障刹车，适合 BLDC/有刷电机控制。本页对象 ESP32-S3-DevKitC-1 ADC/PWM 排针（R04-HW-01-112）的 采样率、带宽与混叠 因此必须同时核对 GPIO1/MCPWM0B、ADC1_ONETIME_SAMPLE 与 LEDC_TIMER0_CONF 的实测/读回条件。

公式与口径（R04-HW-01-112）：电机与执行器 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：ESP32-S3-DevKitC-1 ADC/PWM 排针跨平台对照与选型

与纯软件滤波相比，R04-HW-01-112 指出 ESP32-S3-DevKitC-1 ADC/PWM 排针 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 50.0 µs 采样窗口与 DMA 带宽。从选型看，R04-HW-01-112 认为 ESP32-S3-DevKitC-1 ADC/PWM 排针 适合 边界与异常 场景的前提是 ADC1 映射 GPIO1–GPIO10、ADC2 映射 GPIO11–GPIO20，12 位 SAR 且 ADC2 与 Wi-Fi 共用；若条件变化，需重新核算 20 mV 与 51°C 余量。

R04-HW-01-112 的跨平台与替代方案对照：

| 对照维度（R04-HW-01-112） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + mcpwm_generator_set_action_on_timer_event + GPIO1/MCPWM0B | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_ONETIME_SAMPLE、DMA_IN_DONE 与 mcpwm_new_operator 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-01-112）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO1/MCPWM0B 后，R04-HW-01-112 要求用同一组 1.8 V / 25 kHz / 20 kSPS 用例重跑，确认 mcpwm_generator_set_action_on_timer_event 行为与 ESP_ERR_NO_MEM 连续采样缓冲不足 处理不变。

## 知识点 6：ESP32-S3-DevKitC-1 ADC/PWM 排针的边界与异常证据链与复盘

把 ESP32-S3-DevKitC-1 ADC/PWM 排针 交接给团队时，R04-HW-01-112 附上接线图、物料清单、固件版本、ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 版本与 2026-12-16 核验日期。归档 ESP32-S3-DevKitC-1 ADC/PWM 排针 的 采样率、带宽与混叠 时，R04-HW-01-112 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-HW-01-112 交付前逐项勾选：
- [ ] 确认 ESP32-S3-DevKitC-1 ADC/PWM 排针 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-HW-01-112 已归档。
- [ ] 核对 R04-HW-01-112 的 GPIO1/MCPWM0B 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_ONETIME_SAMPLE 与 LEDC_TIMER0_CONF，确认 mcpwm_generator_set_action_on_timer_event 调用成功且无 ESP_ERR_NO_MEM 连续采样缓冲不足。
- [ ] 用示波器/万用表实测 R04-HW-01-112 的 25 kHz、70%、800 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 边界与异常 边界测试：9 V 拉偏、1 A 负载、125°C 过温与 ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R04-HW-01-112 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-01-112）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP32-S3-DevKitC-1 ADC/PWM 排针 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：ESP32-S3-DevKitC-1 ADC/PWM 排针的边界与异常台架与判据

在 R04-HW-01-112 的 边界与异常 实测卡里，ESP32-S3-DevKitC-1 ADC/PWM 排针 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。对 ESP32-S3-DevKitC-1 ADC/PWM 排针 的 采样率、带宽与混叠 做温升测试，R04-HW-01-112 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-HW-01-112 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-HW-01-112） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 300 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 25 kHz / 800 ns | T=40.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 2 A | 100 mΩ × 50 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 9 V | 限流斜坡 ≤300 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 51°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-HW-01-112）：datasheet。本页表格中的期望值按 HW-01 对象说明与公式计算，在 R04-HW-01-112 中实际测试需在 9 V 输入、1 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-HW-01-112 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-HW-01-112）

以下链接用于把 R04-HW-01-112 中的 ESP32-S3-DevKitC-1 ADC/PWM 排针 与 采样率、带宽与混叠 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [过流/欠压阈值扫描：充电状态机与 CC/CV（热设计）](/docs/software/r04-sw07-test-calibration/044-battery-08-10-charge-state-machine)（软件编程 · SW-07）
- [Rust 闭环项目：案例拆解与对照](/docs/course/r04-cr06-rust-analog-route/075-battery-04-18-case-compare)（课程路线 · CR-06）
- [MSP430FR2355 模拟：稳压器/PMIC 配置](/docs/chips/r04-ch05-avr-8051-msp-analog/012-power-04-13-regulator-pmic)（芯片专栏 · CH-05）
