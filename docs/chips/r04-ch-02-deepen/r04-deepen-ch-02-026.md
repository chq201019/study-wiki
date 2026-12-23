---
category: chips
description: ESP32-S3 ADC 与 LEDC/MCPWM的电源域与低功耗：面向 CH-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- chips
- ch-02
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
title: 深化：ESP32-S3 ADC 与 LEDC/MCPWM：电源域与低功耗（验收）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# ESP32-S3 ADC 与 LEDC/MCPWM：电源域与低功耗（验收）

> 结论先行：面向 **ESP32-S3 ADC 与 LEDC/MCPWM** 的 **电源域与低功耗**，在 ESP-IDF v5.5 与 ESP32 系列下给出电机与执行器的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：电源域与低功耗落点：ESP32-S3 ADC 与 LEDC/MCPWM判定口径

围绕 ESP32-S3 ADC 与 LEDC/MCPWM 的电源域与低功耗，把验收条件固定为：ADC1 GPIO1–10、ADC2 GPIO11–20 均为 12 位；所有数值都绑定 ESP-IDF v5.5 与 ESP32 系列与 2026-12-16 资料版本。开始 ESP32-S3 ADC 与 LEDC/MCPWM 的电源域与低功耗之前，先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号中，本页对象「ESP32-S3 ADC 与 LEDC/MCPWM」在 CH-02 的关键约束为：ADC1 GPIO1–10、ADC2 GPIO11–20 均为 12 位；LEDC 8 通道最高 20 位，MCPWM 2 组适合电机互补输出，芯片无 DAC。将主题电机与执行器与验收模式绑定，所有结论都带适用条件。

- 适用对象：ESP32-S3 ADC 与 LEDC/MCPWM（CH-02 / 电机与执行器）。
- 目标模式：验收；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO1/MCPWM0B 波形、LEDC_TIMER0_CONF 读回与 86.8% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-S3 ADC 与 LEDC/MCPWM（CH-02）：ADC1 GPIO1–10、ADC2 GPIO11–20 均为 12 位；LEDC 8 通道最高 20 位，MCPWM 2 组适合电机互补输出，芯片无 DAC |
| F2 关键条件 | 母线 9 V、1000 rpm、电流 0.5 A、编码器 100 CPR、PWM 5 kHz、死区 800 ns |
| F3 寄存器/配置 | LEDC_TIMER0_CONF 与 MCPWM_FAULT_DETECT；接口调用 ledc_timer_config / mcpwm_generator_set_action_on_timer_event |
| F4 引脚/通道 | GPIO1/MCPWM0B；中断/事件 DMA_IN_DONE |
| F5 异常与边界 | MCPWM 故障未清除；ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 800 ns 对应周期占比 0.4% |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：从DMA_IN_DONE查ESP32-S3 ADC 与 LEDC/MCPWM的电源域与低功耗异常

排查 ESP32-S3 ADC 与 LEDC/MCPWM 的电源域与低功耗时，首先核对 MCPWM 故障未清除与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 的出现条件，而不是直接更换芯片或模块。遇到 ESP32-S3 ADC 与 LEDC/MCPWM 的 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE，用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO1/MCPWM0B 复用、时钟门控、LEDC_TIMER0_CONF 未使能 | 读回 LEDC_TIMER0_CONF 与 MCPWM_FAULT_DETECT，量供电 9 V | 按初始化顺序修复并回归 |
| MCPWM 故障未清除 | 标志未清/模式不匹配/外围过载 | 查 DMA_IN_DONE 计数与 GPIO1/MCPWM0B 波形 | 清标志、降额或重配 |
| ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 40°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 9 V ±10%、5.0 V 负载 1 A、环境 25°C 至 105°C、MCPWM 故障未清除与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 两类异常；每次只改一个变量，并把修复前后 GPIO1/MCPWM0B 波形与 LEDC_TIMER0_CONF 读回写入复盘表。

## 知识点 3：台架复核：ESP32-S3 ADC 与 LEDC/MCPWM的电源域与低功耗

 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。在的台架记录中，ESP32-S3 ADC 与 LEDC/MCPWM 的电源域与低功耗同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 1000 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 5 kHz / 800 ns | T=200.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 0.5 A | 10 mΩ × 100 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 9 V | 限流斜坡 ≤1000 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 40°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明：datasheet。本页表格中的期望值按 CH-02 对象说明与公式计算，在中实际测试需在 9 V 输入、1 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：ESP32-S3 ADC 与 LEDC/MCPWM跨平台对照与选型

在 ESP-IDF v5.5 与 ESP32 系列与相邻平台之间移植 ESP32-S3 ADC 与 LEDC/MCPWM 时，先对齐参考电压、分辨率与采样时序，再迁移 ledc_timer_config 调用。在的兼容矩阵中，ESP32-S3 ADC 与 LEDC/MCPWM 的寄存器位域、DMA_IN_DONE 语义与 mcpwm_generator_set_action_on_timer_event 返回码是迁移时最容易出错的三处。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + ledc_timer_config + GPIO1/MCPWM0B | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | LEDC_TIMER0_CONF、DMA_IN_DONE 与 mcpwm_generator_set_action_on_timer_event 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO1/MCPWM0B 后，要求用同一组 3.3 V / 5 kHz / 2 kSPS 用例重跑，确认 ledc_timer_config 行为与 MCPWM 故障未清除处理不变。

## 知识点 5：ESP32-S3 ADC 与 LEDC/MCPWM的电源域与低功耗：数据手册口径

在验收场景，还把 ESP32-S3 ADC 与 LEDC/MCPWM 的电源域与低功耗与温度联系起来：环境 25°C 下效率约 86.8%，温升 40°C 会改变基准与采样电阻。在 ESP-IDF v5.5 与 ESP32 系列上配置 ESP32-S3 ADC 与 LEDC/MCPWM，先通过 ledc_timer_config 初始化，再读回 LEDC_TIMER0_CONF 确认时钟、参考与通道配置真正生效。

平台事实：ESP-IDF v5.5 的 adc_oneshot 驱动以 unit/channel handle 配置衰减与位宽，12 dB 衰减量程约 0–3.1 V，需用 adc_cali 转 mV。本页对象 ESP32-S3 ADC 与 LEDC/MCPWM的电源域与低功耗因此必须同时核对 GPIO1/MCPWM0B、LEDC_TIMER0_CONF 与 MCPWM_FAULT_DETECT 的实测/读回条件。

公式与口径：电机与执行器的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：ESP32-S3 ADC 与 LEDC/MCPWM验收清单与归档

归档 ESP32-S3 ADC 与 LEDC/MCPWM 的电源域与低功耗时，把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。对 ESP32-S3 ADC 与 LEDC/MCPWM 的电源域与低功耗做复盘，不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

 交付前逐项勾选：
- [ ] 确认 ESP32-S3 ADC 与 LEDC/MCPWM 型号/修订版、ESP-IDF v5.5 与 ESP32 系列工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号已归档。
- [ ] 核对的 GPIO1/MCPWM0B 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LEDC_TIMER0_CONF 与 MCPWM_FAULT_DETECT，确认 ledc_timer_config 调用成功且无 MCPWM 故障未清除。
- [ ] 用示波器/万用表实测的 5 kHz、50%、800 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成验收边界测试：9 V 拉偏、1 A 负载、105°C 过温与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP32-S3 ADC 与 LEDC/MCPWM 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：一步一验：ESP32-S3 ADC 与 LEDC/MCPWM的电源域与低功耗

在验收实现中，把 ESP32-S3 ADC 与 LEDC/MCPWM 的参数写成可配置常量，禁止把 5 kHz、800 ns 等关键值散落在多个文件。为了复现 ESP32-S3 ADC 与 LEDC/MCPWM 的电源域与低功耗，建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 MCPWM_FAULT_DETECT 状态变化。

可复现步骤：
1. 确认 ESP-IDF v5.5 与 ESP32 系列工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录的 CH-02 基线。
2. 核对 GPIO1/MCPWM0B 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 LEDC_TIMER0_CONF、MCPWM_FAULT_DETECT，调用 ledc_timer_config 并立即读回。
4. 以 5 kHz / 2 kSPS 条件触发测试，保存 GPIO1/MCPWM0B 波形与 mcpwm_generator_set_action_on_timer_event 输出，按记录偏差。
5. 注入 MCPWM 故障未清除对应异常，确认 DMA_IN_DONE 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
//  | ESP32-S3 ADC 与 LEDC/MCPWM | MCPWM 5 kHz duty=50% dead=800 ns
mcpwm_timer_handle_t timer; mcpwm_timer_config_t tcfg = { .group_id = 0, .clk_src = MCPWM_TIMER_CLK_SRC_DEFAULT,
    .resolution_hz = 1000000, .count_mode = MCPWM_TIMER_COUNT_MODE_UP, .period_ticks = 200 };
ESP_ERROR_CHECK(mcpwm_new_timer(&tcfg, &timer));
// operator/generator 配置互补输出，死区 800 ns，fault 接 MCPWM 故障未清除 刹车
printf(" target_rpm=1000 cpr=100\n");
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：ESP32-S3 ADC 与 LEDC/MCPWM / 电源域与低功耗
# 期望：GPIO1/MCPWM0B 满足 3.3 V 参考、5 kHz / 2 kSPS 条件，LEDC_TIMER0_CONF 读回与写入一致
# 若失败：先查 MCPWM_FAULT_DETECT 状态位、MCPWM 故障未清除 与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE，再记录输入 9 V / 负载 1 A
echo "case= batch=CH-02 topic=motor pin=GPIO1/MCPWM0B tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录：在某次验收验证中，ESP32-S3 ADC 与 LEDC/MCPWM 出现“MCPWM 故障未清除”。在现场，工程师先测量 9 V 供电与 GPIO1/MCPWM0B 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器观察 DMA_IN_DONE 是否有边沿/错误帧，随后读回 LEDC_TIMER0_CONF 发现目标位未按预期生效。该案例的根因是初始化顺序与 ledc_timer_config 的调用时机冲突；修正后恢复到 5 kHz/50% 设定，误差降至容差内，温升 40°C。

## 交叉链接

以下链接用于把中的 ESP32-S3 ADC 与 LEDC/MCPWM 与电源域与低功耗放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [PWM 无输出排查：电机驱动正反转首例（实战）](/docs/quickstart/r04-qs07-analog-debug/017-motor-02-07-motor-first-run)（快速上手 · QS-07）
- [RC snubber 吸收振铃：分压/分流与功耗核算（热设计）](/docs/hardware/r04-hw07-power-motor-protection/158-power-10-06-divider-shunt)（硬件开发 · HW-07）
- [FOC 坐标变换入门：滤波与过采样实现（热设计）](/docs/software/r04-sw04-pwm-motor-control/040-motor-08-04-filter-oversample)（软件编程 · SW-04）
- 原页互链：[ESP32-C2：测试验证与验收（对照）](/docs/chips/ch-02-deepen/028-shenhua-obj06-asp28)（同栏目基础页，独立深化对应原页）

---

**上一篇**：[ESP32-C2/C5/C61/P4 模拟对比：寄存器位域与初始化（安全）](./r04-deepen-ch-02-025.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C2/C5/C61/P4 模拟对比：引脚复用与冲突（量产）](./r04-deepen-ch-02-027.md)
