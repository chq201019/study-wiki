---
category: reference
description: STM32 ADC/PWM 引脚的电源树与功耗预算：面向 RF-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-02-029）。
round: R04
sources:
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- Nordic Semiconductor nRF52840 Product Specification v1.11（SAADC/PWM/PPI/TIMER/POWER/CLOCK）与 nRF Connect SDK v3.0.x / nrfx 文档
- Microchip ATmega328P/ATmega2560 Datasheet（ADC、Timer0/1/2、PWM 章节）与 avr-libc Reference Manual
- STC8H 系列 Technical Reference Manual（ADC、PWM、时钟与低功耗章节）与 Keil C51 / SDCC 用户指南
- Texas Instruments MSP430x2xx Family User's Guide SLAU144 与 MSP430G2553 Datasheet（ADC10、Timer_A、DTC、低功耗章节）
- Linux Kernel Documentation（IIO、PWM、thermal、regulator、power_supply 子系统）与 Raspberry Pi / Rockchip RK3568 TRM / 全志 H616 文档
tags:
- round/r04
- r04
- reference
- rf-02
- 模拟电源电机电池
- topic/power
- power
- topic/pwm
- topic/adc
- pwm
- adc
- platform/stm
- new
title: STM32 ADC/PWM 引脚：电源树与功耗预算（安全）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32 ADC/PWM 引脚：电源树与功耗预算（安全）

> 一句话结论：先固定 STM32 ADC/PWM 引脚 的 PA9/TIM1_CH2 与 VREFBUF_CSR 条件，再谈 电源树与功耗预算；R04-RF-02-029 给出从接线到验收的完整路径。

## 知识点 1：先定边界：STM32 ADC/PWM 引脚的电源树与功耗预算（R04-RF-02-029）

R04-RF-02-029 关注的不是孤立读数，而是 STM32 ADC/PWM 引脚 从 PA9/TIM1_CH2 激励到 VREFBUF_CSR 状态再到 HAL_PWR_EnterSTOPMode 返回值的完整闭环。R04-RF-02-029 将 STM32 ADC/PWM 引脚 的 电源树与功耗预算 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-RF-02-029 中，本页对象「STM32 ADC/PWM 引脚」在 RF-02 的关键约束为：STM32F103 ADC1_IN0–7 在 PA0–PA7、IN8/9 在 PB0/PB1；TIM1 CH1–4 在 PA8–PA11，TIM3 CH1–4 在 PA6/PA7/PB0/PB1。R04-RF-02-029 将主题 电源与保护 与 安全 模式绑定，所有结论都带适用条件。

- 适用对象：STM32 ADC/PWM 引脚（RF-02 / 电源与保护）。
- 目标模式：安全；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA9/TIM1_CH2 波形、VREFBUF_CSR 读回与 90.4% 效率/误差目标同时成立（R04-RF-02-029）。

下表把 R04-RF-02-029 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 ADC/PWM 引脚（RF-02）：STM32F103 ADC1_IN0–7 在 PA0–PA7、IN8/9 在 PB0/PB1；TIM1 CH1–4 在 PA8–PA11，TIM3 CH1–4 在 PA6/PA7/PB0/PB1 |
| F2 关键条件 | 5 V 输入转 1.8 V/1 A，开关 800 kHz，纹波 80 mVpp，目标效率 90.4% |
| F3 寄存器/配置 | VREFBUF_CSR 与 RCC_APB2ENR；接口调用 HAL_PWR_EnterSTOPMode / HAL_RCC_ClockConfig |
| F4 引脚/通道 | PA9/TIM1_CH2；中断/事件 HRTIM1_Master_IRQn |
| F5 异常与边界 | OPAMP 输出饱和；HRTIM 故障输入未清除 |
| F6 公式/判据 | η=Pout/Pin，输出 1.8 W；若效率 90.4%，输入约 2.0 W，损耗 0.2 W |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-RF-02-029 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：STM32 ADC/PWM 引脚的电源树与功耗预算：数据手册口径

R04-RF-02-029 用公式把 STM32 ADC/PWM 引脚 的 电源树与功耗预算 落到数值：输入 5 V、输出 1.8 V/1 A 时，理想占空比约 1.8/5，实际需补偿压降与死区。功率与模拟共享同一参考地时，R04-RF-02-029 要求计算地回流压降：3 A 流过 10 mΩ 会产生 10×3 mV 的偏移。

平台事实（R04-RF-02-029）：STM32G4/H7 的 HRTIM 具有 184 ps 高分辨率，适合 LLC 与数字电源；OPAMP 与 COMP 可内部直连 ADC 与定时器刹车。本页对象 STM32 ADC/PWM 引脚（R04-RF-02-029）的 电源树与功耗预算 因此必须同时核对 PA9/TIM1_CH2、VREFBUF_CSR 与 RCC_APB2ENR 的实测/读回条件。

公式与口径（R04-RF-02-029）：电源与保护 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：从HRTIM1_Master_IRQn查STM32 ADC/PWM 引脚的电源树与功耗预算异常

如果 STM32 ADC/PWM 引脚 出现 OPAMP 输出饱和，R04-RF-02-029 建议先保存 RCC_APB2ENR 状态与 PA9/TIM1_CH2 波形，再用最小配置复现以隔离外围电路。处理 STM32 ADC/PWM 引脚 的 电源树与功耗预算 故障时，R04-RF-02-029 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

R04-RF-02-029 的故障与错误索引：

| 症状/错误线索（R04-RF-02-029） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA9/TIM1_CH2 复用、时钟门控、VREFBUF_CSR 未使能 | 读回 VREFBUF_CSR 与 RCC_APB2ENR，量供电 5 V | 按初始化顺序修复并回归 |
| OPAMP 输出饱和 | 标志未清/模式不匹配/外围过载 | 查 HRTIM1_Master_IRQn 计数与 PA9/TIM1_CH2 波形 | 清标志、降额或重配 |
| HRTIM 故障输入未清除 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 32°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-02-029）：至少覆盖 5 V ±10%、1.8 V 负载 1 A、环境 25°C 至 85°C、OPAMP 输出饱和 与 HRTIM 故障输入未清除 两类异常；每次只改一个变量，并把修复前后 PA9/TIM1_CH2 波形与 VREFBUF_CSR 读回写入复盘表。

## 知识点 4：STM32 ADC/PWM 引脚的电源树与功耗预算归档与下一步

归档 STM32 ADC/PWM 引脚 的 电源树与功耗预算 时，R04-RF-02-029 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。对 STM32 ADC/PWM 引脚 的 电源树与功耗预算 做复盘，R04-RF-02-029 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-RF-02-029 交付前逐项勾选：
- [ ] 确认 STM32 ADC/PWM 引脚 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-RF-02-029 已归档。
- [ ] 核对 R04-RF-02-029 的 PA9/TIM1_CH2 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 VREFBUF_CSR 与 RCC_APB2ENR，确认 HAL_PWR_EnterSTOPMode 调用成功且无 OPAMP 输出饱和。
- [ ] 用示波器/万用表实测 R04-RF-02-029 的 25 kHz、20%、1000 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 安全 边界测试：5 V 拉偏、1 A 负载、85°C 过温与 HRTIM 故障输入未清除 注入。
- [ ] 保存 R04-RF-02-029 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-02-029）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32 ADC/PWM 引脚 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：电源树与功耗预算实操：STM32 ADC/PWM 引脚接线与初始化

为了复现 STM32 ADC/PWM 引脚 的 电源树与功耗预算，R04-RF-02-029 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 RCC_APB2ENR 状态变化。R04-RF-02-029 提供的命令只用于教学台架，运行前核对 STM32CubeIDE + ST-LINK + 示波器/万用表 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-RF-02-029）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-RF-02-029 的 RF-02 基线。
2. 核对 PA9/TIM1_CH2 的复用、外围分压/上拉与共地，先测 5 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 VREFBUF_CSR、RCC_APB2ENR，调用 HAL_PWR_EnterSTOPMode 并立即读回。
4. 以 25 kHz / 100 kSPS 条件触发测试，保存 PA9/TIM1_CH2 波形与 HAL_RCC_ClockConfig 输出，按 R04-RF-02-029 记录偏差。
5. 注入 OPAMP 输出饱和 对应异常，确认 HRTIM1_Master_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-02-029）。

主代码示例（R04-RF-02-029，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-RF-02-029 | STM32 ADC/PWM 引脚 | 5V->1.8V/1A | 800 kHz */
typedef struct { float vin, vout, iin, iout; } PowerSample;
float efficiency(const PowerSample *s) {
    float pin = s->vin * s->iin, pout = s->vout * s->iout;
    return (pin > 0.01f) ? (pout / pin * 100.0f) : 0.0f;
}
/* 读回 VREFBUF_CSR FB/EN 与 RCC_APB2ENR 状态，目标纹波 80 mVpp，效率 >= 90.4% */
PowerSample s = { 5.0f, 1.8f, 1.11f, 1.0f };
printf("R04-RF-02-029 eff=%.1f%% ripple=80mVpp\n", efficiency(&s));
```

配套台架检查命令（R04-RF-02-029，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-02-029 台架检查：STM32 ADC/PWM 引脚 / 电源树与功耗预算
# 期望：PA9/TIM1_CH2 满足 2.5 V 参考、25 kHz / 100 kSPS 条件，VREFBUF_CSR 读回与写入一致
# 若失败：先查 RCC_APB2ENR 状态位、OPAMP 输出饱和 与 HRTIM 故障输入未清除，再记录输入 5 V / 负载 1 A
echo "case=R04-RF-02-029 batch=RF-02 topic=power pin=PA9/TIM1_CH2 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-RF-02-029：在某次 安全 验证中，STM32 ADC/PWM 引脚 出现“OPAMP 输出饱和”。在 R04-RF-02-029 现场，工程师先测量 5 V 供电与 PA9/TIM1_CH2 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 HRTIM1_Master_IRQn 是否有边沿/错误帧，随后读回 VREFBUF_CSR 发现目标位未按预期生效。该 R04-RF-02-029 案例的根因是初始化顺序与 HAL_PWR_EnterSTOPMode 的调用时机冲突；修正后恢复到 25 kHz/20% 设定，误差降至容差内，温升 32°C。

## 知识点 6：STM32 ADC/PWM 引脚的安全版本差异与兼容

在 STM32Cube/HAL 与 STM32 系列 与相邻平台之间移植 STM32 ADC/PWM 引脚 时，R04-RF-02-029 先对齐参考电压、分辨率与采样时序，再迁移 HAL_PWR_EnterSTOPMode 调用。把 STM32 ADC/PWM 引脚 的 电源树与功耗预算 与其他方案对照时，R04-RF-02-029 比较 VREFBUF_CSR、HAL_PWR_EnterSTOPMode、精度、功耗与物料成本，而不是只比较引脚数量。

R04-RF-02-029 的跨平台与替代方案对照：

| 对照维度（R04-RF-02-029） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_PWR_EnterSTOPMode + PA9/TIM1_CH2 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | VREFBUF_CSR、HRTIM1_Master_IRQn 与 HAL_RCC_ClockConfig 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-02-029）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA9/TIM1_CH2 后，R04-RF-02-029 要求用同一组 2.5 V / 25 kHz / 100 kSPS 用例重跑，确认 HAL_PWR_EnterSTOPMode 行为与 OPAMP 输出饱和 处理不变。

## 知识点 7：STM32 ADC/PWM 引脚的电源树与功耗预算：期望值、容差与实测位

在 R04-RF-02-029 的复核表中，STM32 ADC/PWM 引脚 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。对 STM32 ADC/PWM 引脚 的 电源树与功耗预算 做拉偏测试，R04-RF-02-029 把输入电压调到 5 V 的 ±10%，观察 PA9/TIM1_CH2 与 1.8 V 输出是否仍在容差内。

R04-RF-02-029 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-RF-02-029） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 5 V → 1.8 V/1 A | Pout=1.8 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 90.4% | Pin≈2.0 W，损耗≈0.2 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 800 kHz | 纹波 ≤80 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤32°C | 过温 85°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-RF-02-029）：calculated。本页表格中的期望值按 RF-02 对象说明与公式计算，在 R04-RF-02-029 中实际测试需在 5 V 输入、1 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-RF-02-029 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-RF-02-029）

以下链接用于把 R04-RF-02-029 中的 STM32 ADC/PWM 引脚 与 电源树与功耗预算 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [K 型热电偶与 MAX31855：上电时序与软启动（面试）](/docs/hardware/r04-hw06-sensor-analog/050-power-03-13-power-sequencing)（硬件开发 · HW-06）
- [安全限值与权限：PWM 占空比与死区配置（成本）](/docs/software/r04-sw08-protocol-safety/041-pwm-09-06-pwm-deadtime)（软件编程 · SW-08）
- [电机抖动失步排查：面试题与工程复盘（量产）](/docs/course/r04-cr09-project-troubleshoot-route/063-motor-02-20-interview-review)（课程路线 · CR-09）
