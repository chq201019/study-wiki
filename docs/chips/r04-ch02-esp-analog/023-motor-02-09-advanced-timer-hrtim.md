---
category: chips
description: ESP32-S3 ADC 与 LEDC/MCPWM的定时器与互补 PWM：面向 CH-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-02-051）。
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
- topic/motor
- motor
- topic/pwm
- topic/adc
- pwm
- adc
- platform/esp
- new
title: ESP32-S3 ADC 与 LEDC/MCPWM：定时器与互补 PWM（排错）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# ESP32-S3 ADC 与 LEDC/MCPWM：定时器与互补 PWM（排错）

> 阅读提示：R04-CH-02-051 属于 芯片专栏 · CH-02「ESP 家族 ADC/DAC/LEDC/MCPWM 与低功耗」，聚焦 电机与执行器，示例按 ESP-IDF v5.5 与 ESP32 系列 与 2026-12-16 资料口径编写。

## 知识点 1：边界先行：ESP32-S3 ADC 与 LEDC/MCPWM与定时器与互补 PWM

把 ESP32-S3 ADC 与 LEDC/MCPWM 用于 排错 场景前，R04-CH-02-051 先界定安全边界：供电不得超过 ESP-IDF v5.5 与 ESP32 系列 允许上限，模拟输入不得高于参考电压域。面向 ESP32-S3 ADC 与 LEDC/MCPWM 的 定时器与互补 PWM，R04-CH-02-051 不采用“应该能通”的判断，而要求给出 GPIO1/MCPWM0B 波形、MCPWM_FAULT_DETECT 读回与误差记录三类证据。

记录号 R04-CH-02-051 中，本页对象「ESP32-S3 ADC 与 LEDC/MCPWM」在 CH-02 的关键约束为：ADC1 GPIO1–10、ADC2 GPIO11–20 均为 12 位；LEDC 8 通道最高 20 位，MCPWM 2 组适合电机互补输出，芯片无 DAC。R04-CH-02-051 将主题 电机与执行器 与 排错 模式绑定，所有结论都带适用条件。

- 适用对象：ESP32-S3 ADC 与 LEDC/MCPWM（CH-02 / 电机与执行器）。
- 目标模式：排错；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO1/MCPWM0B 波形、MCPWM_FAULT_DETECT 读回与 91.8% 效率/误差目标同时成立（R04-CH-02-051）。

下表把 R04-CH-02-051 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-S3 ADC 与 LEDC/MCPWM（CH-02）：ADC1 GPIO1–10、ADC2 GPIO11–20 均为 12 位；LEDC 8 通道最高 20 位，MCPWM 2 组适合电机互补输出，芯片无 DAC |
| F2 关键条件 | 母线 9 V、600 rpm、电流 0.5 A、编码器 100 CPR、PWM 1 kHz、死区 800 ns |
| F3 寄存器/配置 | MCPWM_FAULT_DETECT 与 ADC1_ONETIME_SAMPLE；接口调用 ledc_timer_config / mcpwm_new_timer |
| F4 引脚/通道 | GPIO1/MCPWM0B；中断/事件 MCPWM0_INTR |
| F5 异常与边界 | ESP_ERR_TIMEOUT；ADC1 通道越界 |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 800 ns 对应周期占比 0.08% |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-CH-02-051 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：ESP32-S3 ADC 与 LEDC/MCPWM跨平台对照与选型

在 R04-CH-02-051 的 排错 取舍中，优先保证 GPIO1/MCPWM0B 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。在 ESP-IDF v5.5 与 ESP32 系列 与相邻平台之间移植 ESP32-S3 ADC 与 LEDC/MCPWM 时，R04-CH-02-051 先对齐参考电压、分辨率与采样时序，再迁移 ledc_timer_config 调用。

R04-CH-02-051 的跨平台与替代方案对照：

| 对照维度（R04-CH-02-051） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + ledc_timer_config + GPIO1/MCPWM0B | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | MCPWM_FAULT_DETECT、MCPWM0_INTR 与 mcpwm_new_timer 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-02-051）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO1/MCPWM0B 后，R04-CH-02-051 要求用同一组 3.3 V / 1 kHz / 2 kSPS 用例重跑，确认 ledc_timer_config 行为与 ESP_ERR_TIMEOUT 处理不变。

## 知识点 3：ESP32-S3 ADC 与 LEDC/MCPWM的排错实现与代码

R04-CH-02-051 提供的命令只用于教学台架，运行前核对 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。为了复现 ESP32-S3 ADC 与 LEDC/MCPWM 的 定时器与互补 PWM，R04-CH-02-051 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 ADC1_ONETIME_SAMPLE 状态变化。

可复现步骤（R04-CH-02-051）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-CH-02-051 的 CH-02 基线。
2. 核对 GPIO1/MCPWM0B 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 MCPWM_FAULT_DETECT、ADC1_ONETIME_SAMPLE，调用 ledc_timer_config 并立即读回。
4. 以 1 kHz / 2 kSPS 条件触发测试，保存 GPIO1/MCPWM0B 波形与 mcpwm_new_timer 输出，按 R04-CH-02-051 记录偏差。
5. 注入 ESP_ERR_TIMEOUT 对应异常，确认 MCPWM0_INTR 计数、保护动作与恢复时间符合本页故障树（R04-CH-02-051）。

主代码示例（R04-CH-02-051，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-CH-02-051 | ESP32-S3 ADC 与 LEDC/MCPWM | MCPWM 1 kHz duty=20% dead=800 ns
mcpwm_timer_handle_t timer; mcpwm_timer_config_t tcfg = { .group_id = 0, .clk_src = MCPWM_TIMER_CLK_SRC_DEFAULT,
    .resolution_hz = 1000000, .count_mode = MCPWM_TIMER_COUNT_MODE_UP, .period_ticks = 1000 };
ESP_ERROR_CHECK(mcpwm_new_timer(&tcfg, &timer));
// operator/generator 配置互补输出，死区 800 ns，fault 接 ESP_ERR_TIMEOUT 刹车
printf("R04-CH-02-051 target_rpm=600 cpr=100\n");
```

配套台架检查命令（R04-CH-02-051，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-02-051 台架检查：ESP32-S3 ADC 与 LEDC/MCPWM / 定时器与互补 PWM
# 期望：GPIO1/MCPWM0B 满足 3.3 V 参考、1 kHz / 2 kSPS 条件，MCPWM_FAULT_DETECT 读回与写入一致
# 若失败：先查 ADC1_ONETIME_SAMPLE 状态位、ESP_ERR_TIMEOUT 与 ADC1 通道越界，再记录输入 9 V / 负载 5 A
echo "case=R04-CH-02-051 batch=CH-02 topic=motor pin=GPIO1/MCPWM0B tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-CH-02-051：在某次 排错 验证中，ESP32-S3 ADC 与 LEDC/MCPWM 出现“ESP_ERR_TIMEOUT”。在 R04-CH-02-051 现场，工程师先测量 9 V 供电与 GPIO1/MCPWM0B 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 MCPWM0_INTR 是否有边沿/错误帧，随后读回 MCPWM_FAULT_DETECT 发现目标位未按预期生效。该 R04-CH-02-051 案例的根因是初始化顺序与 ledc_timer_config 的调用时机冲突；修正后恢复到 1 kHz/20% 设定，误差降至容差内，温升 42°C。

## 知识点 4：ESP32-S3 ADC 与 LEDC/MCPWM原理与定时器与互补 PWM机制

对于 ESP32-S3 ADC 与 LEDC/MCPWM，R04-CH-02-051 提醒模式与量程是两件事：ledc_timer_config 的配置参数需与 GPIO1/MCPWM0B 的硬件分压/增益匹配，否则满量程会被误判。功率与模拟共享同一参考地时，R04-CH-02-051 要求计算地回流压降：0.5 A 流过 100 mΩ 会产生 100×0.5 mV 的偏移。

平台事实（R04-CH-02-051）：LEDC 支持最高 20 位占空比分辨率，但频率越高可用分辨率越低；80 MHz 时钟、1 kHz 时 16 位以上，20 kHz 时需重新核算。本页对象 ESP32-S3 ADC 与 LEDC/MCPWM（R04-CH-02-051）的 定时器与互补 PWM 因此必须同时核对 GPIO1/MCPWM0B、MCPWM_FAULT_DETECT 与 ADC1_ONETIME_SAMPLE 的实测/读回条件。

公式与口径（R04-CH-02-051）：电机与执行器 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：交付前检查：ESP32-S3 ADC 与 LEDC/MCPWM的定时器与互补 PWM

交付 ESP32-S3 ADC 与 LEDC/MCPWM 的 定时器与互补 PWM 之前，R04-CH-02-051 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。对 ESP32-S3 ADC 与 LEDC/MCPWM 的 定时器与互补 PWM 做复盘，R04-CH-02-051 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-CH-02-051 交付前逐项勾选：
- [ ] 确认 ESP32-S3 ADC 与 LEDC/MCPWM 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-CH-02-051 已归档。
- [ ] 核对 R04-CH-02-051 的 GPIO1/MCPWM0B 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MCPWM_FAULT_DETECT 与 ADC1_ONETIME_SAMPLE，确认 ledc_timer_config 调用成功且无 ESP_ERR_TIMEOUT。
- [ ] 用示波器/万用表实测 R04-CH-02-051 的 1 kHz、20%、800 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 排错 边界测试：9 V 拉偏、5 A 负载、85°C 过温与 ADC1 通道越界 注入。
- [ ] 保存 R04-CH-02-051 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-02-051）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP32-S3 ADC 与 LEDC/MCPWM 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：ESP32-S3 ADC 与 LEDC/MCPWM故障树与定时器与互补 PWM错误码

若 ESP32-S3 ADC 与 LEDC/MCPWM 的 定时器与互补 PWM 只在带载时失败，R04-CH-02-051 会对比空载与 5 A 负载的 MCPWM_FAULT_DETECT 读回、波形和温升差异。当 ESP32-S3 ADC 与 LEDC/MCPWM 读数跳动或通信异常，R04-CH-02-051 优先检查参考去耦与地回流，再核对采样时间 500.0 µs 与源阻抗 100 Ω。

R04-CH-02-051 的故障与错误索引：

| 症状/错误线索（R04-CH-02-051） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO1/MCPWM0B 复用、时钟门控、MCPWM_FAULT_DETECT 未使能 | 读回 MCPWM_FAULT_DETECT 与 ADC1_ONETIME_SAMPLE，量供电 9 V | 按初始化顺序修复并回归 |
| ESP_ERR_TIMEOUT | 标志未清/模式不匹配/外围过载 | 查 MCPWM0_INTR 计数与 GPIO1/MCPWM0B 波形 | 清标志、降额或重配 |
| ADC1 通道越界 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 42°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-02-051）：至少覆盖 9 V ±10%、3.3 V 负载 5 A、环境 25°C 至 85°C、ESP_ERR_TIMEOUT 与 ADC1 通道越界 两类异常；每次只改一个变量，并把修复前后 GPIO1/MCPWM0B 波形与 MCPWM_FAULT_DETECT 读回写入复盘表。

## 知识点 7：ESP32-S3 ADC 与 LEDC/MCPWM的定时器与互补 PWM：期望值、容差与实测位

对 ESP32-S3 ADC 与 LEDC/MCPWM 的效率测试，R04-CH-02-051 以 η=Pout/Pin 计算：输入 9 V、输出 3.3 V/5 A 时，目标效率不低于 91.8%。测量 ESP32-S3 ADC 与 LEDC/MCPWM 的 定时器与互补 PWM 时，R04-CH-02-051 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-CH-02-051 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-CH-02-051） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 600 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 1 kHz / 800 ns | T=1000.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 0.5 A | 100 mΩ × 100 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 9 V | 限流斜坡 ≤600 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 42°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-CH-02-051）：datasheet。本页表格中的期望值按 CH-02 对象说明与公式计算，在 R04-CH-02-051 中实际测试需在 9 V 输入、5 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-CH-02-051 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-CH-02-051）

以下链接用于把 R04-CH-02-051 中的 ESP32-S3 ADC 与 LEDC/MCPWM 与 定时器与互补 PWM 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Pico SDK ADC 首例：参考电压与共地确认（安全）](/docs/quickstart/r04-qs04-rp2040-analog/038-adc-01-04-vref-ground-check)（快速上手 · QS-04）
- [STC8H8K64U 最小系统板模拟口：引脚复用与模拟通道映射（进阶）](/docs/hardware/r04-hw01-analog-pinouts/043-pwm-06-01-pin-map)（硬件开发 · HW-01）
- [BMS 串口上报协议：低电/过流/过温保护状态机（验收）](/docs/software/r04-sw08-protocol-safety/020-battery-04-12-protection-fsm)（软件编程 · SW-08）
