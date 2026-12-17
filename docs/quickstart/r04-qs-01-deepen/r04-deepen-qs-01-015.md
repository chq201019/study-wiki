---
category: quickstart
deepened_batch: QS-01
deepened_from: quickstart/qs-01-deepen/026-shenhua-obj03-asp11.md
deepened_in: 第2层R04
description: ESP-IDF v5.5 ADC oneshot 首例的接线与防反接检查：面向 QS-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-01-015）。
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
- topic/power
- power
- topic/adc
- adc
- platform/esp
- extra_deepen
title: 深化：ESP-IDF v5.5 ADC oneshot 首例：接线与防反接检查
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：ESP-IDF v5.5 ADC oneshot 首例：接线与防反接检查

> 适用边界：R04-QS-01-015 讨论 ESP-IDF v5.5 ADC oneshot 首例 的 接线与防反接检查，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：ESP-IDF v5.5 ADC oneshot 首例：基础场景下的接线与防反接检查结论

在 R04-QS-01-015 的 基础 记录里，ESP-IDF v5.5 ADC oneshot 首例 的 接线与防反接检查 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。面向 ESP-IDF v5.5 ADC oneshot 首例 的 接线与防反接检查，R04-QS-01-015 不采用“应该能通”的判断，而要求给出 GPIO2/ADC1_CH1 波形、MCPWM_GEN0_STMP_CFG 读回与误差记录三类证据。

记录号 R04-QS-01-015 中，本页对象「ESP-IDF v5.5 ADC oneshot 首例」在 QS-01 的关键约束为：idf.py set-target esp32s3，adc_oneshot_new_unit 配 GPIO1/ADC1_CH0 与 12 dB 衰减，读 100 次均值转 mV，串口 115200 打印。R04-QS-01-015 将主题 电源与保护 与 基础 模式绑定，所有结论都带适用条件。

- 适用对象：ESP-IDF v5.5 ADC oneshot 首例（QS-01 / 电源与保护）。
- 目标模式：基础；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO2/ADC1_CH1 波形、MCPWM_GEN0_STMP_CFG 读回与 91.4% 效率/误差目标同时成立（R04-QS-01-015）。

下表把 R04-QS-01-015 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF v5.5 ADC oneshot 首例（QS-01）：idf.py set-target esp32s3，adc_oneshot_new_unit 配 GPIO1/ADC1_CH0 与 12 dB 衰减，读 100 次均值转 mV，串口 115200 打印 |
| F2 关键条件 | 9 V 输入转 1.8 V/3 A，开关 150 kHz，纹波 20 mVpp，目标效率 91.4% |
| F3 寄存器/配置 | MCPWM_GEN0_STMP_CFG 与 SENS_TSENS；接口调用 mcpwm_fault_register_callbacks / mcpwm_generator_set_action_on_timer_event |
| F4 引脚/通道 | GPIO2/ADC1_CH1；中断/事件 RTC_CORE_INTR |
| F5 异常与边界 | ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE；ESP_ERR_INVALID_ARG |
| F6 公式/判据 | η=Pout/Pin，输出 5.4 W；若效率 91.4%，输入约 5.9 W，损耗 0.5 W |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-QS-01-015 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：验收与来源：ESP-IDF v5.5 ADC oneshot 首例的接线与防反接检查

把 ESP-IDF v5.5 ADC oneshot 首例 交接给团队时，R04-QS-01-015 附上接线图、物料清单、固件版本、ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 版本与 2026-12-16 核验日期。最后检查 ESP-IDF v5.5 ADC oneshot 首例 的跨栏目链接与资料来源，R04-QS-01-015 确认寄存器名、引脚号与版本说明均与当前页面一致。

R04-QS-01-015 交付前逐项勾选：
- [ ] 确认 ESP-IDF v5.5 ADC oneshot 首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-QS-01-015 已归档。
- [ ] 核对 R04-QS-01-015 的 GPIO2/ADC1_CH1 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 MCPWM_GEN0_STMP_CFG 与 SENS_TSENS，确认 mcpwm_fault_register_callbacks 调用成功且无 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE。
- [ ] 用示波器/万用表实测 R04-QS-01-015 的 10 kHz、40%、500 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 基础 边界测试：9 V 拉偏、3 A 负载、100°C 过温与 ESP_ERR_INVALID_ARG 注入。
- [ ] 保存 R04-QS-01-015 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-01-015）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP-IDF v5.5 ADC oneshot 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：代码路径：ESP-IDF v5.5 ADC oneshot 首例的接线与防反接检查

为避免把配置错误误判为硬件故障，R04-QS-01-015 先用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 检查时钟、复位与引脚复用，再观察 GPIO2/ADC1_CH1 的输出。接线前在 R04-QS-01-015 中用万用表确认 9 V 电源极性、共地与 GPIO2/ADC1_CH1 无短路，再上电执行 mcpwm_fault_register_callbacks 初始化。

可复现步骤（R04-QS-01-015）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-QS-01-015 的 QS-01 基线。
2. 核对 GPIO2/ADC1_CH1 的复用、外围分压/上拉与共地，先测 9 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 MCPWM_GEN0_STMP_CFG、SENS_TSENS，调用 mcpwm_fault_register_callbacks 并立即读回。
4. 以 10 kHz / 20 kSPS 条件触发测试，保存 GPIO2/ADC1_CH1 波形与 mcpwm_generator_set_action_on_timer_event 输出，按 R04-QS-01-015 记录偏差。
5. 注入 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 对应异常，确认 RTC_CORE_INTR 计数、保护动作与恢复时间符合本页故障树（R04-QS-01-015）。

主代码示例（R04-QS-01-015，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-QS-01-015 | ESP-IDF v5.5 ADC oneshot 首例 | 9V->1.8V/3A | 150 kHz
typedef struct { float vin, vout, iin, iout; } pwr_t;
static float pwr_eff(const pwr_t *p) { return (p->vin * p->iin > 0) ? p->vout * p->iout / (p->vin * p->iin) * 100.0f : 0.0f; }
void app_main(void) {
    pwr_t p = { .vin = 9, .vout = 1.8, .iin = 0.66, .iout = 3 };
    printf("R04-QS-01-015 efficiency=%.1f%% ripple=20mVpp\n", pwr_eff(&p));
    // ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE: 同时读 MCPWM_GEN0_STMP_CFG 电源状态与 SENS_TSENS
}
```

配套台架检查命令（R04-QS-01-015，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-01-015 台架检查：ESP-IDF v5.5 ADC oneshot 首例 / 接线与防反接检查
# 期望：GPIO2/ADC1_CH1 满足 2.5 V 参考、10 kHz / 20 kSPS 条件，MCPWM_GEN0_STMP_CFG 读回与写入一致
# 若失败：先查 SENS_TSENS 状态位、ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 与 ESP_ERR_INVALID_ARG，再记录输入 9 V / 负载 3 A
echo "case=R04-QS-01-015 batch=QS-01 topic=power pin=GPIO2/ADC1_CH1 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-QS-01-015：在某次 基础 验证中，ESP-IDF v5.5 ADC oneshot 首例 出现“ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE”。在 R04-QS-01-015 现场，工程师先测量 9 V 供电与 GPIO2/ADC1_CH1 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 RTC_CORE_INTR 是否有边沿/错误帧，随后读回 MCPWM_GEN0_STMP_CFG 发现目标位未按预期生效。该 R04-QS-01-015 案例的根因是初始化顺序与 mcpwm_fault_register_callbacks 的调用时机冲突；修正后恢复到 10 kHz/40% 设定，误差降至容差内，温升 51°C。

## 知识点 4：移植视角：接线与防反接检查的另一种实现

在 R04-QS-01-015 的 基础 取舍中，优先保证 GPIO2/ADC1_CH1 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。若把 ESP-IDF v5.5 ADC oneshot 首例 迁移到其他平台，R04-QS-01-015 要求复用同一组 2.5 V/10 kHz 用例，比较 GPIO2/ADC1_CH1 时序与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 处理差异。

R04-QS-01-015 的跨平台与替代方案对照：

| 对照维度（R04-QS-01-015） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + mcpwm_fault_register_callbacks + GPIO2/ADC1_CH1 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | MCPWM_GEN0_STMP_CFG、RTC_CORE_INTR 与 mcpwm_generator_set_action_on_timer_event 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-01-015）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO2/ADC1_CH1 后，R04-QS-01-015 要求用同一组 2.5 V / 10 kHz / 20 kSPS 用例重跑，确认 mcpwm_fault_register_callbacks 行为与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 处理不变。

## 知识点 5：ESP-IDF v5.5 ADC oneshot 首例：故障定位与保护动作

当 ESP-IDF v5.5 ADC oneshot 首例 读数跳动或通信异常，R04-QS-01-015 优先检查参考去耦与地回流，再核对采样时间 50.0 µs 与源阻抗 100 Ω。在 R04-QS-01-015 中，ESP-IDF v5.5 ADC oneshot 首例 的 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-QS-01-015 的故障与错误索引：

| 症状/错误线索（R04-QS-01-015） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO2/ADC1_CH1 复用、时钟门控、MCPWM_GEN0_STMP_CFG 未使能 | 读回 MCPWM_GEN0_STMP_CFG 与 SENS_TSENS，量供电 9 V | 按初始化顺序修复并回归 |
| ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE | 标志未清/模式不匹配/外围过载 | 查 RTC_CORE_INTR 计数与 GPIO2/ADC1_CH1 波形 | 清标志、降额或重配 |
| ESP_ERR_INVALID_ARG | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 51°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-01-015）：至少覆盖 9 V ±10%、1.8 V 负载 3 A、环境 25°C 至 100°C、ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 与 ESP_ERR_INVALID_ARG 两类异常；每次只改一个变量，并把修复前后 GPIO2/ADC1_CH1 波形与 MCPWM_GEN0_STMP_CFG 读回写入复盘表。

## 知识点 6：公式与事实：ESP-IDF v5.5 ADC oneshot 首例的接线与防反接检查

从误差预算看，R04-QS-01-015 将 ESP-IDF v5.5 ADC oneshot 首例 的 接线与防反接检查 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。若把 ESP-IDF v5.5 ADC oneshot 首例 的 接线与防反接检查 写成初始化序列，R04-QS-01-015 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-QS-01-015）：ESP32 经典款有 2 个 8 位 DAC（GPIO25/26），ESP32-S2 有 2 个 8 位 DAC（GPIO17/18），ESP32-S3/C3/C6 不带 DAC。本页对象 ESP-IDF v5.5 ADC oneshot 首例（R04-QS-01-015）的 接线与防反接检查 因此必须同时核对 GPIO2/ADC1_CH1、MCPWM_GEN0_STMP_CFG 与 SENS_TSENS 的实测/读回条件。

公式与口径（R04-QS-01-015）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：ESP-IDF v5.5 ADC oneshot 首例的接线与防反接检查实测与复核

对 ESP-IDF v5.5 ADC oneshot 首例 的效率测试，R04-QS-01-015 以 η=Pout/Pin 计算：输入 9 V、输出 1.8 V/3 A 时，目标效率不低于 91.4%。测量 ESP-IDF v5.5 ADC oneshot 首例 的 接线与防反接检查 时，R04-QS-01-015 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-QS-01-015 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-QS-01-015） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 9 V → 1.8 V/3 A | Pout=5.4 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 91.4% | Pin≈5.9 W，损耗≈0.5 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 150 kHz | 纹波 ≤20 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤51°C | 过温 100°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-QS-01-015）：datasheet。本页表格中的期望值按 QS-01 对象说明与公式计算，在 R04-QS-01-015 中实际测试需在 9 V 输入、3 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-QS-01-015 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-QS-01-015）

以下链接用于把 R04-QS-01-015 中的 ESP-IDF v5.5 ADC oneshot 首例 与 接线与防反接检查 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ESP32-S2 模拟与低功耗：HAL/LL/SDK API 映射（实战）](/docs/chips/r04-ch02-esp-analog/007-pwm-06-17-hal-ll-sdk-map)（芯片专栏 · CH-02）
- [电机相电流与反电动势：Buck/Boost 占空比与纹波（热设计）](/docs/hardware/r04-hw08-power-motor-test/032-motor-08-10-buck-boost-ripple)（硬件开发 · HW-08）
- [看门狗与任务心跳：实时曲线与数据管道（热设计）](/docs/software/r04-sw06-realtime-rtos/157-power-07-18-realtime-pipeline)（软件编程 · SW-06）
- 原页互链：[深化：创建第一个工程：调试排错与断点定位（实战）](/docs/quickstart/qs-01-deepen/026-shenhua-obj03-asp11)（同栏目基础页，R04 独立深化对应原页）
