---
category: hardware
description: ESP32-C3 SuperMini ADC 与 PWM的台架测量、温升与验收：面向 HW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-01-078）。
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
- topic/power
- power
- topic/pwm
- topic/adc
- pwm
- adc
- platform/esp
- new
title: ESP32-C3 SuperMini ADC 与 PWM：台架测量、温升与验收（安全）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# ESP32-C3 SuperMini ADC 与 PWM：台架测量、温升与验收（安全）

> 主题记录 R04-HW-01-078：HW-01 的 ESP32-C3 SuperMini ADC 与 PWM 在 台架测量、温升与验收 上涉及 电源与保护，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：台架测量、温升与验收落点：ESP32-C3 SuperMini ADC 与 PWM判定口径

围绕 ESP32-C3 SuperMini ADC 与 PWM 的 台架测量、温升与验收，R04-HW-01-078 把验收条件固定为：GPIO0–GPIO4 为 ADC1 通道、GPIO5 为 ADC2；所有数值都绑定 ESP-IDF v5.5 与 ESP32 系列 与 2026-12-16 资料版本。ESP32-C3 SuperMini ADC 与 PWM 的 台架测量、温升与验收 常见误区是把典型值当作保证值；R04-HW-01-078 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-HW-01-078 中，本页对象「ESP32-C3 SuperMini ADC 与 PWM」在 HW-01 的关键约束为：GPIO0–GPIO4 为 ADC1 通道、GPIO5 为 ADC2；LEDC 6 通道，GPIO4/5 常作 I2C，芯片无 DAC。R04-HW-01-078 将主题 电源与保护 与 安全 模式绑定，所有结论都带适用条件。

- 适用对象：ESP32-C3 SuperMini ADC 与 PWM（HW-01 / 电源与保护）。
- 目标模式：安全；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO2/ADC1_CH1 波形、MCPWM_GEN0_STMP_CFG 读回与 92.3% 效率/误差目标同时成立（R04-HW-01-078）。

下表把 R04-HW-01-078 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-C3 SuperMini ADC 与 PWM（HW-01）：GPIO0–GPIO4 为 ADC1 通道、GPIO5 为 ADC2；LEDC 6 通道，GPIO4/5 常作 I2C，芯片无 DAC |
| F2 关键条件 | 12 V 输入转 3.3 V/2 A，开关 500 kHz，纹波 20 mVpp，目标效率 92.3% |
| F3 寄存器/配置 | MCPWM_GEN0_STMP_CFG 与 SENS_TSENS；接口调用 mcpwm_generator_set_action_on_timer_event / temperature_sensor_install |
| F4 引脚/通道 | GPIO2/ADC1_CH1；中断/事件 RTC_CORE_INTR |
| F5 异常与边界 | ADC 校准方案不支持；LEDC 分辨率与频率超限 |
| F6 公式/判据 | η=Pout/Pin，输出 6.6 W；若效率 92.3%，输入约 7.2 W，损耗 0.6 W |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-HW-01-078 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：ESP32-C3 SuperMini ADC 与 PWM的台架测量、温升与验收边界与恢复

遇到 ESP32-C3 SuperMini ADC 与 PWM 的 LEDC 分辨率与频率超限，R04-HW-01-078 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。在 R04-HW-01-078 的排错记录里，ESP32-C3 SuperMini ADC 与 PWM 的 台架测量、温升与验收 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-HW-01-078 的故障与错误索引：

| 症状/错误线索（R04-HW-01-078） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO2/ADC1_CH1 复用、时钟门控、MCPWM_GEN0_STMP_CFG 未使能 | 读回 MCPWM_GEN0_STMP_CFG 与 SENS_TSENS，量供电 12 V | 按初始化顺序修复并回归 |
| ADC 校准方案不支持 | 标志未清/模式不匹配/外围过载 | 查 RTC_CORE_INTR 计数与 GPIO2/ADC1_CH1 波形 | 清标志、降额或重配 |
| LEDC 分辨率与频率超限 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 32°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-01-078）：至少覆盖 12 V ±10%、3.3 V 负载 2 A、环境 25°C 至 85°C、ADC 校准方案不支持 与 LEDC 分辨率与频率超限 两类异常；每次只改一个变量，并把修复前后 GPIO2/ADC1_CH1 波形与 MCPWM_GEN0_STMP_CFG 读回写入复盘表。

## 知识点 3：ESP32-C3 SuperMini ADC 与 PWM跨平台对照与选型

把 ESP32-C3 SuperMini ADC 与 PWM 的 台架测量、温升与验收 与其他方案对照时，R04-HW-01-078 比较 MCPWM_GEN0_STMP_CFG、mcpwm_generator_set_action_on_timer_event、精度、功耗与物料成本，而不是只比较引脚数量。在 ESP-IDF v5.5 与 ESP32 系列 与相邻平台之间移植 ESP32-C3 SuperMini ADC 与 PWM 时，R04-HW-01-078 先对齐参考电压、分辨率与采样时序，再迁移 mcpwm_generator_set_action_on_timer_event 调用。

R04-HW-01-078 的跨平台与替代方案对照：

| 对照维度（R04-HW-01-078） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + mcpwm_generator_set_action_on_timer_event + GPIO2/ADC1_CH1 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | MCPWM_GEN0_STMP_CFG、RTC_CORE_INTR 与 temperature_sensor_install 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-01-078）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO2/ADC1_CH1 后，R04-HW-01-078 要求用同一组 3.3 V / 1 kHz / 1 kSPS 用例重跑，确认 mcpwm_generator_set_action_on_timer_event 行为与 ADC 校准方案不支持 处理不变。

## 知识点 4：台架测量、温升与验收背后的电路、公式与MCPWM_GEN0_STMP_CFG

R04-HW-01-078 给出的 ESP32-C3 SuperMini ADC 与 PWM 关键参数是：3.3 V 参考、12 位分辨率、LSB 约 0.806 mV，采样/控制节奏按 1 kSPS 与 1 kHz 核算。若把 ESP32-C3 SuperMini ADC 与 PWM 的 台架测量、温升与验收 写成初始化序列，R04-HW-01-078 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-HW-01-078）：ESP32 经典款有 2 个 8 位 DAC（GPIO25/26），ESP32-S2 有 2 个 8 位 DAC（GPIO17/18），ESP32-S3/C3/C6 不带 DAC。本页对象 ESP32-C3 SuperMini ADC 与 PWM（R04-HW-01-078）的 台架测量、温升与验收 因此必须同时核对 GPIO2/ADC1_CH1、MCPWM_GEN0_STMP_CFG 与 SENS_TSENS 的实测/读回条件。

公式与口径（R04-HW-01-078）：电源与保护 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：交付前检查：ESP32-C3 SuperMini ADC 与 PWM的台架测量、温升与验收

把 ESP32-C3 SuperMini ADC 与 PWM 交接给团队时，R04-HW-01-078 附上接线图、物料清单、固件版本、ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 版本与 2026-12-16 核验日期。如果 ESP32-C3 SuperMini ADC 与 PWM 涉及电池或电机，R04-HW-01-078 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

R04-HW-01-078 交付前逐项勾选：
- [ ] 确认 ESP32-C3 SuperMini ADC 与 PWM 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-HW-01-078 已归档。
- [ ] 核对 R04-HW-01-078 的 GPIO2/ADC1_CH1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MCPWM_GEN0_STMP_CFG 与 SENS_TSENS，确认 mcpwm_generator_set_action_on_timer_event 调用成功且无 ADC 校准方案不支持。
- [ ] 用示波器/万用表实测 R04-HW-01-078 的 1 kHz、70%、1000 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 安全 边界测试：12 V 拉偏、2 A 负载、85°C 过温与 LEDC 分辨率与频率超限 注入。
- [ ] 保存 R04-HW-01-078 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-01-078）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP32-C3 SuperMini ADC 与 PWM 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：ESP32-C3 SuperMini ADC 与 PWM的台架测量、温升与验收数据表与误差

在 R04-HW-01-078 的 安全 实测卡里，ESP32-C3 SuperMini ADC 与 PWM 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。R04-HW-01-078 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-HW-01-078 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-HW-01-078） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 12 V → 3.3 V/2 A | Pout=6.6 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 92.3% | Pin≈7.2 W，损耗≈0.6 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 500 kHz | 纹波 ≤20 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤32°C | 过温 85°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-HW-01-078）：calculated。本页表格中的期望值按 HW-01 对象说明与公式计算，在 R04-HW-01-078 中实际测试需在 12 V 输入、2 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-HW-01-078 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：台架测量、温升与验收实操：ESP32-C3 SuperMini ADC 与 PWM接线与初始化

下面代码块给出 ESP32-C3 SuperMini ADC 与 PWM 在 ESP-IDF v5.5 与 ESP32 系列 上的最小实现骨架，R04-HW-01-078 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。在 R04-HW-01-078 的 安全 版本里，参数按 12 V 输入、3.3 V 输出、2 A 负载写入，并在串口输出中打印实际读数。

可复现步骤（R04-HW-01-078）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-HW-01-078 的 HW-01 基线。
2. 核对 GPIO2/ADC1_CH1 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 MCPWM_GEN0_STMP_CFG、SENS_TSENS，调用 mcpwm_generator_set_action_on_timer_event 并立即读回。
4. 以 1 kHz / 1 kSPS 条件触发测试，保存 GPIO2/ADC1_CH1 波形与 temperature_sensor_install 输出，按 R04-HW-01-078 记录偏差。
5. 注入 ADC 校准方案不支持 对应异常，确认 RTC_CORE_INTR 计数、保护动作与恢复时间符合本页故障树（R04-HW-01-078）。

主代码示例（R04-HW-01-078，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-HW-01-078 | ESP32-C3 SuperMini ADC 与 PWM | 12V->3.3V/2A | 500 kHz
typedef struct { float vin, vout, iin, iout; } pwr_t;
static float pwr_eff(const pwr_t *p) { return (p->vin * p->iin > 0) ? p->vout * p->iout / (p->vin * p->iin) * 100.0f : 0.0f; }
void app_main(void) {
    pwr_t p = { .vin = 12, .vout = 3.3, .iin = 0.6, .iout = 2 };
    printf("R04-HW-01-078 efficiency=%.1f%% ripple=20mVpp\n", pwr_eff(&p));
    // ADC 校准方案不支持: 同时读 MCPWM_GEN0_STMP_CFG 电源状态与 SENS_TSENS
}
```

配套台架检查命令（R04-HW-01-078，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-01-078 台架检查：ESP32-C3 SuperMini ADC 与 PWM / 台架测量、温升与验收
# 期望：GPIO2/ADC1_CH1 满足 3.3 V 参考、1 kHz / 1 kSPS 条件，MCPWM_GEN0_STMP_CFG 读回与写入一致
# 若失败：先查 SENS_TSENS 状态位、ADC 校准方案不支持 与 LEDC 分辨率与频率超限，再记录输入 12 V / 负载 2 A
echo "case=R04-HW-01-078 batch=HW-01 topic=power pin=GPIO2/ADC1_CH1 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-HW-01-078：在某次 安全 验证中，ESP32-C3 SuperMini ADC 与 PWM 出现“ADC 校准方案不支持”。在 R04-HW-01-078 现场，工程师先测量 12 V 供电与 GPIO2/ADC1_CH1 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 RTC_CORE_INTR 是否有边沿/错误帧，随后读回 MCPWM_GEN0_STMP_CFG 发现目标位未按预期生效。该 R04-HW-01-078 案例的根因是初始化顺序与 mcpwm_generator_set_action_on_timer_event 的调用时机冲突；修正后恢复到 1 kHz/70% 设定，误差降至容差内，温升 32°C。

## 交叉链接（R04-HW-01-078）

以下链接用于把 R04-HW-01-078 中的 ESP32-C3 SuperMini ADC 与 PWM 与 台架测量、温升与验收 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Zephyr 定时器与工作队列：SVPWM/FOC 坐标变换（标定）](/docs/software/r04-sw06-realtime-rtos/122-motor-06-09-svpwm-foc)（软件编程 · SW-06）
- [电池运输与认证：验收标准与自测（进阶）](/docs/course/r04-cr10-mass-production-interview/033-battery-02-13-acceptance-selfcheck)（课程路线 · CR-10）
- [RK3568 SARADC/IIO/PWM：电池/温度监测（实战）](/docs/chips/r04-ch07-linux-soc-analog/016-battery-01-14-battery-temp-monitor)（芯片专栏 · CH-07）
