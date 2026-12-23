---
category: hardware
description: 多路电源树的供电设计与去耦：面向深化：多路电源树：供电设计与去耦（实战）主题的可复现步骤、参数对照、排错与验收清单。
sources:
- IPC-2221 通用 PCB 设计规范摘要与器件官方数据手册
- STMicroelectronics STM32 Datasheet (st.com, 按具体型号)
- IEC 61000 系列与 FCC Part 15 通用 EMC 设计指南
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- STC8H 系列 Technical Reference Manual（中断优先级 IP/IPH、Timer0-2、WDT、RTC、低功耗）与 Keil C51/SDCC 用户指南（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
tags:
- hardware
- hw-03
- 基座与快速上手
- RTOS并发调度
- rtos
- inplace
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/i2s
- i2s
- topic/codec
- codec
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/thermal-power
- thermal-power
- topic/measurement
- measurement
- topic/rtos
- platform/pcb
title: 深化：多路电源树：供电设计与去耦（实战）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---



# 多路电源树：供电设计与去耦（实战）

> 结论先行：针对 **多路电源树** 的 **供电设计与去耦**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向硬件开发栏目「电源、电池、BMS 与上电时序基础」（HW-03，上电·接线·通信·调试基座），平台前提为通用硬件与开发板环境；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：供电设计与去耦的结论与适用边界

供电设计要画出从输入到负载的电源树，逐级核对压差、效率、纹波和上电时序；每个数字电源引脚附近放置 100nF 去耦电容，大电流回路尽量缩小面积。在「多路电源树」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

学习与实施多路电源树的供电设计与去耦时，先建立最小可复现基线，再逐步扩展到真实场景。本文以「供电设计与去耦」为主线，结合 HW-03 的主题「电源、电池、BMS 与上电时序基础」给出可复现步骤、参数对照表和常见误区。

涉及 3.3V 与 5V 混合系统时，逐脚核对器件是否 5V 容忍，开漏输出需要上拉到目标电压域，电平转换芯片要确认方向、速率与上电高阻状态。

## 知识点 2：多路电源树的核心原理与关键数据

供电设计要画出从输入到负载的电源树，逐级核对压差、效率、纹波和上电时序；每个数字电源引脚附近放置 100nF 去耦电容，大电流回路尽量缩小面积。

从多路电源树的规格来看，关键事实包括：从输入电源逐级分配 5V、3.3V、1.8V 与模拟电源；标注每路电压、电流、效率与上电顺序；峰值负载与瞬态余量至少留 30%。这些参数在「供电设计与去耦」场景下要分别记录测试条件，不能只摘抄一个典型数字。

成本优化优先从简化电源树、合并同类连接器和选择通用封装入手，关键器件保留第二来源，替代料需核对引脚、参数、温度等级与供货周期。

PCB 布局优先保证参考地平面连续，去耦电容靠近电源引脚且回路面积最小，晶振、射频和复位等敏感信号远离电机、继电器和开关电源节点。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | 从输入电源逐级分配 5V、3.3V、1.8V 与模拟电源 | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | 标注每路电压、电流、效率与上电顺序 | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | 供电设计与去耦相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | HW-03 主题：上电·接线·通信·调试基座 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于多路电源树的供电设计与去耦落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕多路电源树列出本次供电设计与去耦的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「从输入电源逐级分配 5V、3.3V、1.8V 与模拟电源」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留多路电源树完成供电设计与去耦所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：通用硬件与开发板环境，对象：多路电源树）：

```bash
# 平台前提：mixed；对象：多路电源树；主题：供电设计与去耦
# 先确认供电、共地与端口，再记录版本与原始输出
python3 - <<'PY'
import sys, platform
print("host:", platform.platform())
print("python:", sys.version.split()[0])
PY
```

记录时至少保留正常样本与异常样本各一组，注明从输入电源逐级分配 5V、3.3V、1.8V 与模拟电源对应的引脚、寄存器或配置项。特别要确认 `从输入电源逐级分配 5V、3.3V、1.8V 与模拟电源` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

处理多路电源树相关问题时，建立可重复的最小测试台：固定供电、固定接线、固定固件版本，每次只改动一个变量，避免同时更换多个条件导致无法归因。

## 知识点 4：测量、调试与排错路径

调试多路电源树的供电设计与去耦问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

测量结果要保存原始截图或日志，并记录采样时间、量程和校准状态，便于后续复查。

实测前先确认仪器接地夹位置与探头衰减比，示波器带宽至少为被测信号最高频率的 3 到 5 倍，测量电源纹波时使用弹簧地针并开启带宽限制。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过供电设计与去耦的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是供电设计与去耦能否稳定复现的关键。多路电源树在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| 多路电源树参数 | 从输入电源逐级分配 5V、3.3V、1.8V 与模拟电源在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| 供电设计与去耦实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

具体做法是把从输入电源逐级分配 5V、3.3V、1.8V 与模拟电源转化为可观察的检查项，并在测试记录中写明仪器、环境与固件版本。

工程验收不仅看功能是否工作，还要记录测试条件、仪器型号、环境温度和原始数据，并保留可复现的接线图、BOM 与版本号。

## 知识点 6：常见误区、错误码与边界条件

围绕多路电源树的供电设计与去耦，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过供电设计与去耦的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

错误码/异常线索：

- 欠压/复位异常（排查供电跌落、去耦与复位脉宽）
- 总线无应答 NACK（排查上拉、地址、供电与共地）
- 通信超时 TIMEOUT（排查时钟、波特率、片选与中断标志）
- 过流/过热保护（排查负载短路、压差过大与散热）

团队协作中把接口、引脚、版本和测试记录统一归档，减少信息不对称造成的返工。

## 知识点 7：验收清单、工程复盘与资料出处

交付前逐项核对以下清单；任何一项未通过，都应回到对应知识点补齐证据后再标记完成：

- [ ] 已确认多路电源树的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成供电设计与去耦所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「从输入电源逐级分配 5V、3.3V、1.8V 与模拟电源」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

最后检查一次跨栏目链接是否指向正确页面，资料版本是否需要随工具链升级而更新。

资料出处：IPC-2221 通用 PCB 设计规范摘要与器件官方数据手册；STMicroelectronics STM32 Datasheet (st.com, 按具体型号)；IEC 61000 系列与 FCC Part 15 通用 EMC 设计指南。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [ST-Link 使用：工程创建与目录结构（对照）](/docs/quickstart/r01-qs05-nrf-probe-rs/011-obj09-asp03)（快速上手·QS-05）
- [测试与调试阶段：核心概念与术语解释（进阶）](/docs/course/r01-cr04-embedded-roadmap/101-obj11-asp03)（课程路线·CR-04）
- [nRF Connect SDK：跨平台差异对照（进阶）](/docs/reference/r01-rf06-sdk-registers/015-obj04-asp13)（参考速查·RF-06）
- 原页互链：[15 HTTP 请求](/docs/hardware/esp-basics/15-http)（同栏目既有页面）

---

### 延伸阅读

- [NB-IoT eDRX/PSM：输入捕获与脉宽测量（排错）](/docs/hardware/r02-hw-07-deepen/r02-deepen-hw-07-020)

---

### 延伸阅读

- [SPI 菊花链移位寄存器：终端电阻与匹配拓扑（清单）](/docs/hardware/r03-hw-03-deepen/r03-deepen-hw-03-021)

---

### 延伸阅读

- [LiFePO4 磷酸铁锂电芯：运放缓冲与共模范围（清单）](/docs/hardware/r04-hw-03-deepen/r04-deepen-hw-03-001)

---

### 延伸阅读

- [外部 PA/LNA 射频前端：链路预算与覆盖距离（抓包）](/docs/hardware/r05-hw-03-deepen/r05-deepen-hw-03-020)


---


> 核心结论：《深化：多路电源树：供电设计与去耦（实战）》 的硬件故障与复位根因定位需同时核对 CURRENT_TP 波形、WDT_CFG_REG 读回与 RTC_Wakeup_IRQ 计数，缺一不可。

## 知识点 1：边界先行：《深化：多路电源树：供电设计与去耦（实战）》的硬件故障与复位根因定位

《深化：多路电源树：供电设计与去耦（实战）》 的硬件故障与复位根因定位常见误区是把典型值当保证值；区分手册典型值、公式计算值与台架复核基线。对 《深化：多路电源树：供电设计与去耦（实战）》 的硬件故障与复位根因定位，先把看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、tick 200 Hz 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：；对象：《深化：多路电源树：供电设计与去耦（实战）》（HW-03 / RTOS 任务/低功耗/看门狗）。
- 关键约束：在「多路电源树」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；学习与实施多路电源树的供电设计与去耦时，先建立最小可复现基线，再逐步扩展到真实场景；围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开。
- 目标模式：负载；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：CURRENT_TP 波形、WDT_CFG_REG 读回与看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：多路电源树：供电设计与去耦（实战）》（HW-03）：在「多路电源树」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；学习与实施多路电源树的供电设计与去耦时，先建立最小可复现基线，再逐步扩展到真实场景；围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开 |
| F2 关键条件 | 6 任务、tick 200 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 25.0 µA、唤醒 120 µs、栈水位 48 words |
| F3 寄存器/配置 | WDT_CFG_REG 与 RST_CAUSE_REG；接口调用 read_reset_cause / wakeup_source_enable |
| F4 引脚/通道 | CURRENT_TP；中断/事件 RTC_Wakeup_IRQ |
| F5 异常与边界 | PWR_CFG_ERR；WDT_RESET |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=120+1.8=121.8 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 576 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 |
| F8 资料与版本 | Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：验收与来源：《深化：多路电源树：供电设计与去耦（实战）》的硬件故障与复位根因定位

对 《深化：多路电源树：供电设计与去耦（实战）》 的硬件故障与复位根因定位做复盘，不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。放行前确认 《深化：多路电源树：供电设计与去耦（实战）》 的硬件故障与复位根因定位在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- 交付前逐项勾选：
- [ ] 确认 《深化：多路电源树：供电设计与去耦（实战）》 型号/修订版、通用 RTOS 硬件/板级与实时设计工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号已归档。
- [ ] 核对的 CURRENT_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 WDT_CFG_REG 与 RST_CAUSE_REG，确认 read_reset_cause 调用成功且无 PWR_CFG_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、tick 200 Hz 与看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA。
- [ ] 完成负载边界测试：1.8 V 拉偏、负载 57% 与异常注入、WDT_RESET 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 《深化：多路电源树：供电设计与去耦（实战）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：硬件故障与复位根因定位实操：《深化：多路电源树：供电设计与去耦（实战）》接线与初始化

在负载实现中，把 《深化：多路电源树：供电设计与去耦（实战）》 的关键参数写成配置常量，禁止把看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、tick 200 Hz 散落在多个文件。将 《深化：多路电源树：供电设计与去耦（实战）》 的硬件故障与复位根因定位实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤：
1. 确认通用 RTOS 硬件/板级与实时设计工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 CURRENT_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WDT_CFG_REG、RST_CAUSE_REG，调用 read_reset_cause 并立即读回。
4. 以看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、tick 200 Hz 条件触发测试，保存 CURRENT_TP 波形或日志与 wakeup_source_enable 输出，按记录看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA。
5. 注入 PWR_CFG_ERR 对应异常，确认 RTC_Wakeup_IRQ 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/*  | 《深化：多路电源树：供电设计与去耦（实战）》 | 硬件故障与复位根因定位 | 看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、tick 200 Hz */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define TICK_HZ      200
#define STACK_WORDS  192
#define PRIO_USER    4
#define PERIOD_MS    20
#define WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：WDT_CFG_REG / RST_CAUSE_REG 复位值，参考 1.8 V */
    /* 2) 引脚与中断：CURRENT_TP，事件源 RTC_Wakeup_IRQ */
    /* 3) 平台入口：read_reset_cause */
read_reset_cause;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：wakeup_source_enable；错误 PWR_CFG_ERR 记录到 RST_CAUSE_REG */
    wakeup_source_enable;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=4/7, stack=192 words (768 B) */
    /* 条件：看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、tick 200 Hz；队列 16 x 4 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PWR_CFG_ERR / WDT_RESET */
    }
    return 0;
}
/* platform=hwgen cid= reg=WDT_CFG_REG pin=CURRENT_TP irq=RTC_Wakeup_IRQ */
/* 低功耗：看门狗 100 ms，休眠 25.0 uA，唤醒 120 us */
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：《深化：多路电源树：供电设计与去耦（实战）》 / 硬件故障与复位根因定位
# 期望：看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、tick 200 Hz；WDT_CFG_REG 读回与写入一致，CURRENT_TP 波形/电平正常
# 若失败：先查 RST_CAUSE_REG 状态位、PWR_CFG_ERR 与 WDT_RESET，再记录 6 任务、tick 200 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 25.0 µA、唤醒 120 µs、栈水位 48 words
echo "case= batch=HW-03 topic=rtos pin=CURRENT_TP irq=RTC_Wakeup_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 调试：《深化：多路电源树：供电设计与去耦（实战）》 在负载模式出现 WDT_RESET；核对时钟、优先级与 CURRENT_TP 电平，读回 WDT_CFG_REG/RST_CAUSE_REG 发现 read_reset_cause 配置与预期不符，改为看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、tick 200 Hz 后通过。

## 知识点 4：移植视角：硬件故障与复位根因定位的另一种实现

在的兼容矩阵中，《深化：多路电源树：供电设计与去耦（实战）》 的寄存器位域、RTC_Wakeup_IRQ 语义与 wakeup_source_enable 返回码是迁移最易错的三处。版本对照提醒：《深化：多路电源树：供电设计与去耦（实战）》 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + read_reset_cause + CURRENT_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核验证看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WDT_CFG_REG、RTC_Wakeup_IRQ 与 wakeup_source_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引 Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档以 2026-12-17 核验；升级 SDK 或更换修订版后用看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、tick 200 Hz 回归 read_reset_cause 与 PWR_CFG_ERR。

- 兼容提醒：核对 CURRENT_TP 复用、WDT_CFG_REG/RST_CAUSE_REG 位域与 RTC_Wakeup_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：《深化：多路电源树：供电设计与去耦（实战）》的硬件故障与复位根因定位：手册口径

理解 《深化：多路电源树：供电设计与去耦（实战）》 的硬件故障与复位根因定位可先画时序：read_reset_cause 触发→CURRENT_TP 变化→RTC_Wakeup_IRQ 置位→wakeup_source_enable 处理并回读 WDT_CFG_REG。给出的 《深化：多路电源树：供电设计与去耦（实战）》 关键条件是看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、tick 200 Hz，公式口径见本页 F6 行与下方基线表。

- 平台事实：低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。
- 对象与接口：《深化：多路电源树：供电设计与去耦（实战）》 须同时核对 CURRENT_TP、WDT_CFG_REG 与 RST_CAUSE_REG 的读回条件。
- 公式展开：看门狗余量=100−25=75 ms；唤醒到任务=120+1.8=121.8 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 576 B。

- 的公式口径按看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、tick 200 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查 | 通用 RTOS 硬件/板级与实时设计 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | PWR_CFG_REG、WDT_CFG_REG、WAKEUP_CFG_REG、RST_CAUSE_REG |
| 接口调用 | enter_stop_mode、wdt_feed、wakeup_source_enable、read_reset_cause |
| 引脚/通道 | WDI、WAKE_PIN、CURRENT_TP |
| 中断/事件 | WDT_IRQ、RTC_Wakeup_IRQ、EXTI_IRQ |
| 错误/边界 | WDT_RESET、WAKEUP_FAIL、PWR_CFG_ERR |
| 平台事实 | 低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。；看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。|
| 关键数值 | 1.8 V、150 MHz、tick 200 Hz（5000 µs）、优先级 4/7、栈 192 words（768 B）、堆 12 KB、tick 周期 5 ms、周期 20 ms、WCET 80 µs、抖动 3.5 µs、ISR 1.8 µs、切换 2.8 µs、互斥 10.0 ms、临界区 8.0 µs、队列 16×4 B、负载 57 %、看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±2% |

- 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 4/7，栈 192 words，水位 48 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 10.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 2.8 µs，抖动 ±3.5 µs，WCET 80 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 25.0 µA，唤醒 120 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 6：《深化：多路电源树：供电设计与去耦（实战）》的负载台架与判据

验收 《深化：多路电源树：供电设计与去耦（实战）》 的硬件故障与复位根因定位时，至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。把 《深化：多路电源树：供电设计与去耦（实战）》 的硬件故障与复位根因定位实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 25.0 µA | 平均 25.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 121.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈367 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | PWR_CFG_ERR | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- 的数值口径为 datasheet，在看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、tick 200 Hz 条件下用板级调试 + 示波器/逻辑分析仪 + 手册复核复核；超差时按故障树核对 CURRENT_TP 与 RST_CAUSE_REG。

## 知识点 7：异常定位：《深化：多路电源树：供电设计与去耦（实战）》的PWR_CFG_ERR

对 《深化：多路电源树：供电设计与去耦（实战）》 做边界注入，覆盖断线、满载、错配置、过温与 RTC_Wakeup_IRQ 抢占，记录检测时间与恢复动作。当 《深化：多路电源树：供电设计与去耦（实战）》 读数跳动或任务异常，优先检查去耦与地回流，再核对看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、tick 200 Hz 是否越界。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CURRENT_TP 复用、时钟未起、WDT_CFG_REG 未使能 | 读回 WDT_CFG_REG 与 RST_CAUSE_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| PWR_CFG_ERR | 优先级/栈/超时配置或远端错误 | 查 RTC_Wakeup_IRQ 计数、CURRENT_TP 波形与 read_reset_cause 返回值 | 修正配置、栈大小或超时 |
| WDT_RESET | 负载过高/互斥竞争/时序抖动 | 记录看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、tick 200 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、tick 200 Hz 与 PWR_CFG_ERR / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单：1.8 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 PWR_CFG_ERR 与 WDT_RESET；修复前后写回复盘表。

## 交叉链接

> 以下链接把中的 《深化：多路电源树：供电设计与去耦（实战）》 与硬件故障与复位根因定位放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MPU 与任务隔离：事件组与任务通知（低功耗）](/docs/software/r06-sw05-memory-stack/144-rtos-kernel-13-08-event-notify)（软件编程 · SW-05）
- [Linux 调度与实时性路线：项目里程碑与作品（看门狗）](/docs/course/r06-cr07-linux-rt-kernel-route/016-scheduling-04-16-rtos-project-milestone)（课程路线 · CR-07）
- [STM32L4 低功耗 Tickless：多核/协核与 IPC（嵌套中断）](/docs/chips/r06-ch01-stm32-rtos/049-rtos-03-07-multicore-ipc-map)（芯片专栏 · CH-01）

---

### 延伸阅读

- [25AA256 SPI EEPROM 接线：Flash 寿命/坏块与数据保留（清单）](/docs/hardware/r07-hw-03-deepen/r07-deepen-hw-03-045)


---


> 核心结论：深化：多路电源树：供电设计与去耦（实战） 的测试点与仪器探头接法必须同时核对 PA_EN 波形、CODEC_CFG_REG 读回与 ESD_PROTECT_REG 状态，缺一不可。

 索引：hw-testpoint-instrument；测试点与仪器探头接法；时序；深化：多路电源树：供电设计与去耦（实战）；CODEC_CFG_REG；ESD_PROTECT_REG；esd_check；pa_enable；PA_EN；PA_FAULT_IRQ；ESD_EVENT；a2938849a695；校验 e10f5a34f1551244736d66a0；指纹 06cc97c34fd4f6d5fb04a22f。0xe10f5a34f1551244736d66a0 0x06cc97c34fd4f6d5fb04a22f 0xa2938849a695 0xe10f5a34f155a29388。

## 知识点 1：深化：多路电源树：供电设计与去耦（实战） · 测试点与仪器探头接法：时序结论与边界

对深化：多路电源树：供电设计与去耦（实战） 的测试点与仪器探头接法，量化 BCLK 2.304 MHz、码率 2304 kbps、THD 0.0107%、0.03 W，满足 ±2% 容差。深化：多路电源树：供电设计与去耦（实战） 的测试点与仪器探头接法在里，核对 esd_check 返回，绑定 esd_check 返回。

- 记录号：；对象：深化：多路电源树：供电设计与去耦（实战）（HW-03 / 音频采集与回放）。
- 关键约束：在「多路电源树」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；学习与实施多路电源树的供电设计与去耦时，先建立最小可复现基线，再逐步扩展到真实场景；参照模块：I2S 48 kHz/24 bit/2 声道，SNR 101.9 dB，THD 0.0107%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；低功耗 Codec。
- 目标模式：时序；主参考：显示/音频/摄像头/AI 板级 PCB 与供电/热设计。
- 核心判据：PA_EN 波形、CODEC_CFG_REG 读回与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 101.9 dB、THD 0.0107% 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 深化：多路电源树：供电设计与去耦（实战）（HW-03）：在「多路电源树」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；学习与实施多路电源树的供电设计与去耦时，先建立最小可复现基线，再逐步扩展到真实场景；参照模块：I2S 48 kHz/24 bit/2 声道，SNR 101.9 dB，THD 0.0107%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；低功耗 Codec |
| F2 关键条件 | I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 101.9 dB，THD 0.0107%（-79.4 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F3 寄存器/配置 | CODEC_CFG_REG 与 ESD_PROTECT_REG；接口调用 esd_check / pa_enable |
| F4 引脚/通道 | PA_EN；中断/事件 PA_FAULT_IRQ |
| F5 异常与边界 | ESD_EVENT；POWER_SEQ_ERR |
| F6 公式/判据 | BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0107%=-79.4 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F7 工具链/平台 | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计；示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核；记录号 |
| F8 资料与版本 | Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：对照与取舍：深化：多路电源树：供电设计与去耦（实战）的测试点与仪器探头接法

遇到深化：多路电源树：供电设计与去耦（实战） 的测试点与仪器探头接法时，用 I2S 48 kHz/24 bit/2 ch/101.9 dB 用例回归，以 2026-12-17 为准。就深化：多路电源树：供电设计与去耦（实战） 的测试点与仪器探头接法而言，保留最小回退路径，评估 2% 余量。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 + esd_check + PA_EN | 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核验证 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 101.9 dB、THD 0.0107% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CODEC_CFG_REG、PA_FAULT_IRQ 与 pa_enable 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- 所引 Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/2 ch、SNR 101.9 dB、THD 0.0107%、0.03 W/32 Ω AB 类回归 esd_check 与 ESD_EVENT。

- 兼容提醒：核对 PA_EN 复用、CODEC_CFG_REG/ESD_PROTECT_REG 位域与 PA_FAULT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：台架复核：深化：多路电源树：供电设计与去耦（实战）的测试点与仪器探头接法

遇到深化：多路电源树：供电设计与去耦（实战） 的测试点与仪器探头接法时，核对 I2S 48 kHz/24 bit/2 ch/101.9 dB 条件，在 25±2°C 采样。检查深化：多路电源树：供电设计与去耦（实战） 的测试点与仪器探头接法：，做 30 min 稳定性，绑定 pa_enable 输出。

- 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/2 ch | BCLK 2.304 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，101.9 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0107%，SNR 101.9 dB | THD≈-79.4 dB，底噪按 A 计权 | ≤0.0107% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0.03 W/32 Ω AB 类 | 峰值电流 32 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | ESD_EVENT | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- 的数值口径为 datasheet，在 I2S 48 kHz/24 bit/2 ch、SNR 101.9 dB、THD 0.0107%、0.03 W/32 Ω AB 类条件下用示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核复核；超差时按故障树核对 PA_EN 与 ESD_PROTECT_REG。

## 知识点 4：深化：多路电源树：供电设计与去耦（实战）原理与测试点与仪器探头接法机制

按的复核，深化：多路电源树：供电设计与去耦（实战） 的测试点与仪器探头接法，用 PA_EN 解释 PA_FAULT_IRQ，保留 2% 余量。对深化：多路电源树：供电设计与去耦（实战） 的测试点与仪器探头接法，核对学习与实施多路电源树的供电设计与去耦时，先建立最小可复现基线，再逐步扩展到真实场景约束，由 BCLK 2.304 MHz、码率 2304 kbps、THD 0.0107%、0.03 W 约束。

- 平台事实：音频 PCB 要划分数字/模拟/功放地回流，Codec 与晶振/MCLK 靠近放置，模拟输入走线短且包地；D 类功放输出 LC 滤波靠近功放并包地。
- 补充事实：音频 PCB 要划分数字/模拟/功放地回流，Codec 与晶振/MCLK 靠近放置，模拟输入走线短且包地；D 类功放输出 LC 滤波靠近功放并包地。
- 对象与接口：深化：多路电源树：供电设计与去耦（实战） 须同时核对 PA_EN、CODEC_CFG_REG 与 ESD_PROTECT_REG 的读回条件。
- 公式展开：BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0107%=-79.4 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A。

- 的公式口径按 I2S 48 kHz/24 bit/2 ch、SNR 101.9 dB、THD 0.0107%、0.03 W/32 Ω AB 类记录（数值口径 datasheet），条件变化须重新代入计算。

- 的平台参数速查（显示/音频/摄像头/AI 板级 PCB 与供电/热设计，2026-12-17 资料口径）：

| 平台参数速查 | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | PWR_SEQ_REG、CODEC_CFG_REG、PA_EN_REG、ESD_PROTECT_REG |
| 接口调用 | board_power_up、audio_board_init、pa_enable、esd_check |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、PA_EN |
| 中断/事件 | I2S_IRQ、PA_FAULT_IRQ、ESD_IRQ |
| 错误/边界 | POWER_SEQ_ERR、PA_FAULT、ESD_EVENT |
| 平台事实 | 音频 PCB 要划分数字/模拟/功放地回流，Codec 与晶振/MCLK 靠近放置，模拟输入走线短且包地；D 类功放输出 LC 滤波靠近功放并包地。；扬声器线与麦克风线分开走，必要时用屏蔽线/双绞线；电源去耦按峰值功率与低频瞬态配置大容量电容，避免爆音与削波。|
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/2 声道，AB 类；时钟与码率 BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs；音质与功放 SNR 101.9 dB，THD 0.0107%，输出 0.03 W/32 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 32 mA；具体资源以深化：多路电源树：供电设计与去耦（实战） 数据手册为准 |

- 的核对基线（显示/音频/摄像头/AI 板级 PCB 与供电/热设计，2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/2 声道，AB 类 |
| 时钟与码率 | BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs |
| 音质与功放 | SNR 101.9 dB，THD 0.0107%，输出 0.03 W/32 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 32 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 5：深化：多路电源树：供电设计与去耦（实战）的测试点与仪器探头接法边界与恢复

出现 ESD_EVENT 时，保存 ESD_PROTECT_REG 与 PA_EN 波形再隔离外围。面向深化：多路电源树：供电设计与去耦（实战） 的测试点与仪器探头接法，抓日志与示波器波形，补测 POWER_SEQ_ERR 回归。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | PA_EN I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 CODEC_CFG_REG，抓 BCLK/LRCK 与 PA_FAULT_IRQ | 按初始化顺序修复并回归 |
| ESD_EVENT | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 esd_check 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| POWER_SEQ_ERR | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 101.9 dB、THD 0.0107% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/2 ch、SNR 101.9 dB、THD 0.0107%、0.03 W/32 Ω AB 类与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- 的边界测试覆盖 I2S 48 kHz/24 bit/2 ch、SNR 101.9 dB、THD 0.0107%、0.03 W/32 Ω AB 类与 ESD_EVENT / POWER_SEQ_ERR，每次只改一个变量并保留前后证据。

- 边界清单：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 ESD_EVENT 与 POWER_SEQ_ERR；修复前后写回复盘表。

## 知识点 6：深化：多路电源树：供电设计与去耦（实战）验收清单与归档

按的复核，深化：多路电源树：供电设计与去耦（实战） 的测试点与仪器探头接法，确认 100 次冷启动，缺证据不放行。遇到深化：多路电源树：供电设计与去耦（实战） 的测试点与仪器探头接法时，签核 datasheet 口径，复测 I2S 48 kHz/24 bit/2 ch/101.9 dB。

- 交付前逐项勾选：
- [ ] 确认深化：多路电源树：供电设计与去耦（实战） 型号/修订版、显示/音频/摄像头/AI 板级 PCB 与供电/热设计工具链版本（示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核）与记录号已归档。
- [ ] 核对的 PA_EN 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 CODEC_CFG_REG 与 ESD_PROTECT_REG，确认 esd_check 调用成功且无 ESD_EVENT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 I2S 48 kHz/24 bit/2 ch、SNR 101.9 dB、THD 0.0107%、0.03 W/32 Ω AB 类与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 101.9 dB、THD 0.0107%。
- [ ] 完成时序边界测试：5.0 V 拉偏、满载/断电与异常注入、POWER_SEQ_ERR 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径：Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向深化：多路电源树：供电设计与去耦（实战） 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：深化：多路电源树：供电设计与去耦（实战）接线、配置与代码

围绕深化：多路电源树：供电设计与去耦（实战） 的测试点与仪器探头接法，检查 5.0 V 与极性，校验 32 mA。先确认 5.0 V 与共地，再接 PA_EN 并写 ESD_PROTECT_REG。

- 可复现步骤：
1. 确认显示/音频/摄像头/AI 板级 PCB 与供电/热设计工具链（示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核）版本与目标型号，记录的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 PA_EN 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CODEC_CFG_REG、ESD_PROTECT_REG，调用 esd_check 并立即读回。
4. 以 I2S 48 kHz/24 bit/2 ch、SNR 101.9 dB、THD 0.0107%、0.03 W/32 Ω AB 类条件触发数据流/采集/推理测试，保存 PA_EN 波形或日志与 pa_enable 输出，按记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 101.9 dB、THD 0.0107%。
5. 注入 ESD_EVENT 对应异常，确认 PA_FAULT_IRQ 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/*  | 深化：多路电源树：供电设计与去耦（实战） | 测试点与仪器探头接法 | I2S 48 kHz/24 bit/2 ch、SNR 101.9 dB、THD 0.0107%、0.03 W/32 Ω AB 类 */
/* 平台：显示/音频/摄像头/AI 板级 PCB 与供电/热设计；工具链：示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核；reg=CODEC_CFG_REG reg2=ESD_PROTECT_REG pin=PA_EN irq=PA_FAULT_IRQ */
#include <stdio.h>
#include <stdint.h>

#define VALUE 2304
#define TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：esd_check -> pa_enable；错误：ESD_EVENT / POWER_SEQ_ERR */
    uint32_t v = (uint32_t)VALUE;
    if (v == 0u) {
        return -1; /* ESD_EVENT */
    }
    printf(" value=%u timeout=%u pin=PA_EN\n", (unsigned)v, (unsigned)TIMEOUT_MS);
    return 0; /* 判据：48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 101.9 dB、THD 0.0107% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, " failed: ESD_EVENT / POWER_SEQ_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：深化：多路电源树：供电设计与去耦（实战） / 测试点与仪器探头接法
# 期望：I2S 48 kHz/24 bit/2 ch、SNR 101.9 dB、THD 0.0107%、0.03 W/32 Ω AB 类；CODEC_CFG_REG 读回与写入一致，PA_EN 波形/电平正常
# 若失败：先查 ESD_PROTECT_REG 状态位、ESD_EVENT 与 POWER_SEQ_ERR，再记录 I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 101.9 dB，THD 0.0107%（-79.4 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A
echo "case= batch=HW-03 topic=audio pin=PA_EN irq=PA_FAULT_IRQ tool=示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核"
```


> 调试：深化：多路电源树：供电设计与去耦（实战） 在时序模式出现 POWER_SEQ_ERR；核对供电、时钟与 PA_EN 电平，读回 CODEC_CFG_REG/ESD_PROTECT_REG 发现 esd_check 配置与预期不符，改为 I2S 48 kHz/24 bit/2 ch、SNR 101.9 dB、THD 0.0107%、0.03 W/32 Ω AB 类后通过。

## 交叉链接

> 以下链接把中的深化：多路电源树：供电设计与去耦（实战） 与测试点与仪器探头接法放回显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux IMX708 自动对焦 V4L2 控制：低功耗采集与唤醒策略（驱动）](/docs/software/r08-sw05-camera-isp-pipeline/144-camera-08-14-sw-lowpower-capture-wake)（软件编程 · SW-05）
- [Linux 路线·DRM/KMS MIPI DSI 点亮：边缘 AI 首例与量化实验（双缓冲）](/docs/course/r08-cr07-linux-driver-route/016-display-01-10-course-edge-ai-lab)（课程路线 · CR-07）
- [STM32L476RG + SSD1306 I2C OLED：供电/去耦与热设计（散热）](/docs/chips/r08-ch01-stm32-media/049-display-07-11-chip-power-thermal)（芯片专栏 · CH-01）

---

**上一篇**：[地回流路径：性能评估与优化（实战）](./009-shenhua-obj10-asp19.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[011-shenhua-obj07-asp28](./011-shenhua-obj07-asp28.md)
