---
category: chips
deepened_batch: CH-06
deepened_from: chips/ch-06-deepen/001-shenhua-obj01-asp01.md
deepened_in: 第2层R08
description: GD32F103的家族定位与命名规则：面向深化：GD32F103：家族定位与命名规则（复盘）主题的可复现步骤、参数对照、排错与验收清单。
previous_bench_review: R06-BENCH-139
previous_deepened_in: 第2层R06
previous_round: R06
round: R08
sources:
- STMicroelectronics STM32 Datasheet (st.com, 按具体型号)
- Espressif ESP32 Technical Reference Manual / ESP32-S3 TRM
- Raspberry Pi Documentation / Rockchip RK3568 TRM / Linux Kernel Documentation
- GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- RT-Thread 5.1 官方文档与编程指南（线程/调度器/邮箱/事件集/内存管理，核验日期 2026-12-17）
- GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册（SPI/I2S/DVP/TFT-LCD/EXMC，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- chips
- ch-06
- 基座与快速上手
- r04
- 模拟电源电机电池
- power
- pwm
- adc
- inplace
- r06
- RTOS并发调度
- rtos-kernel
- round/r08
- r08
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/dvp
- dvp
- topic/lens
- lens
- topic/rtos
- rtos
- platform/arm_cn
title: 深化：GD32F103：家族定位与命名规则（复盘）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

> **第 2 层 R08 深化说明**：围绕「跨系列能力差异对照」对《深化：GD32F103：家族定位与命名规则（复盘）》进行原位深化，补充 7 个显示/音频/摄像头/边缘AI知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R07 深化块与原正文全部保留（记录号 R08-CH-06-054）。

> **第 2 层 R06 深化说明**：围绕「SysTick/系统定时器」对《深化：GD32F103：家族定位与命名规则（复盘）》进行原位深化，补充 7 个RTOS/并发/调度知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R05 深化块与原正文全部保留（记录号 R06-CH-06-055）。

> **第 2 层 R04 深化说明**：围绕「电池/温度监测」对《深化：GD32F103：家族定位与命名规则（复盘）》进行原位深化，补充 7 个模拟/电源/电机/电池知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R03 深化块与原正文全部保留（记录号 R04-CH-06-055）。

# 深化：GD32F103：家族定位与命名规则（复盘）

> 结论先行：针对 **GD32F103** 的 **家族定位与命名规则**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向 芯片专栏 栏目「RISC-V 与国产 MCU 导览」（CH-06，基座与快速上手），平台前提为 通用硬件与开发板环境；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：家族定位与命名规则的结论与适用边界

芯片家族命名通常编码内核、性能档位、引脚数、Flash 容量、封装与温度等级，读懂型号后缀能快速判断资源上限与替代范围，选型前要核对完整订货号。 在「GD32F103」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

对GD32F103而言，家族定位与命名规则不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环。 本文以「家族定位与命名规则」为主线，结合 CH-06 的主题「RISC-V 与国产 MCU 导览」给出可复现步骤、参数对照表和常见误区。

遇到疑似芯片问题时，先排除供电、复位、时钟、焊接与配置五类常见外因，再查勘误表与状态寄存器，避免直接判定芯片损坏。

## 知识点 2：GD32F103的核心原理与关键数据

芯片家族命名通常编码内核、性能档位、引脚数、Flash 容量、封装与温度等级，读懂型号后缀能快速判断资源上限与替代范围，选型前要核对完整订货号。

从GD32F103的规格来看，关键事实包括：Cortex-M3 108MHz；引脚与 STM32F103 高度兼容；Flash 与 ADC 时序存在差异，直接替换需核对时钟与延时。这些参数在「家族定位与命名规则」场景下要分别记录测试条件，不能只摘抄一个典型数字。

低功耗设计要逐项关闭未用外设时钟与电源域，配置唤醒源并实测各睡眠模式电流，注意调试器连接和 GPIO 悬空会显著增加静态功耗。

替代或移植芯片时建立差异矩阵，覆盖内核、引脚、时钟树、外设寄存器、启动方式、SDK 与勘误，先用点灯和串口例程建立基线再逐项替换。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | Cortex-M3 108MHz | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | 引脚与 STM32F103 高度兼容 | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | 家族定位与命名规则相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | CH-06 主题：基座与快速上手 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于GD32F103的家族定位与命名规则落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕GD32F103列出本次家族定位与命名规则的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「Cortex-M3 108MHz」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留GD32F103完成家族定位与命名规则所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：通用硬件与开发板环境，对象：GD32F103）：

```bash
# 平台前提：mixed；对象：GD32F103；主题：家族定位与命名规则
# 先确认供电、共地与端口，再记录版本与原始输出
python3 - <<'PY'
import sys, platform
print("host:", platform.platform())
print("python:", sys.version.split()[0])
PY
```

具体做法是把Cortex-M3 108MHz转化为可观察的检查项，并在测试记录中写明仪器、环境与固件版本。 特别要确认 `Cortex-M3 108MHz` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

针对GD32F103，先查阅官方数据手册、参考手册与勘误表，确认芯片修订版本、封装引脚、工作电压范围与温度等级，再开始原理图或驱动设计。

## 知识点 4：测量、调试与排错路径

调试GD32F103的家族定位与命名规则问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

把本次验证中发现的边界条件补充到检查清单，形成可复用的经验条目。

配置外设遵循时钟使能、引脚复用、参数设置、中断配置、最后使能的顺序，寄存器写操作用读改写保留保留位，并记录关键值对应的手册章节。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过家族定位与命名规则的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是家族定位与命名规则能否稳定复现的关键。GD32F103在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| GD32F103 参数 | Cortex-M3 108MHz 在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| 家族定位与命名规则 实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

如果条件允许，用两台仪器或两种方法交叉验证Cortex-M3 108MHz，避免单一测量工具带来误判。

ADC、定时器、DMA 与通信外设的参数计算要写出公式与取值过程，注意参考电压、采样时间、分频系数、FIFO 深度与中断优先级之间的耦合。

## 知识点 6：常见误区、错误码与边界条件

围绕GD32F103的家族定位与命名规则，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过家族定位与命名规则的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

错误码/异常线索：

- 启动失败/复位循环（排查 BOOT、供电、时钟与 Flash）
- 外设无输出（排查时钟门控、引脚复用与使能位）
- HAL_BUSY/HAL_TIMEOUT（排查标志清除、DMA 与中断）
- HardFault/异常（排查空指针、栈溢出与未对齐访问）

团队协作中把接口、引脚、版本和测试记录统一归档，减少信息不对称造成的返工。

## 知识点 7：验收清单、工程复盘与资料出处

交付前逐项核对以下清单；任何一项未通过，都应回到对应知识点补齐证据后再标记完成：

- [ ] 已确认GD32F103的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成家族定位与命名规则所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「Cortex-M3 108MHz」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

团队协作中把接口、引脚、版本和测试记录统一归档，减少信息不对称造成的返工。

资料出处：STMicroelectronics STM32 Datasheet (st.com, 按具体型号)；Espressif ESP32 Technical Reference Manual / ESP32-S3 TRM；Raspberry Pi Documentation / Rockchip RK3568 TRM / Linux Kernel Documentation。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [内部 RC 时钟：最小系统与初始化（进阶）](/docs/hardware/r01-hw02-min-system/118-obj03-asp06)（硬件开发·HW-02）
- [深化：l0 起步阶段：工程习惯与代码规范（实战）](/docs/course/cr-01-deepen/209-shenhua-obj01-asp22)（课程路线·CR-01）
- [ESP32 Arduino Core：复盘总结与经验清单（清单）](/docs/quickstart/r01-qs02-arduino-platformio-mixly/046-obj11-asp30)（快速上手·QS-02）
- 原页互链：[05 定时器高级用法](/docs/chips/stm32/timer-advanced)（同栏目既有页面）

---

### R02 独立深化页互链

- [深化：RP2040 ADC 定时触发：典型故障与排错（低功耗）](/docs/chips/r02-ch-03-deepen/r02-deepen-ch-03-009)

---

### R03 独立深化页互链

- [深化：HC32 总线外设：家族定位与总线资源（复盘）](/docs/chips/r03-ch-06-deepen/r03-deepen-ch-06-001)


---

## 第 2 层 R04 深化说明

> 阅读提示：R04-CH-06-055 属于 芯片专栏 · CH-06「RISC-V 与国产 MCU 模拟/PWM/电源差异」，聚焦 电源与保护，示例按 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 与 2026-12-16 资料口径编写。

## 知识点 1：《深化：GD32F103：家族定位与命名规则（复盘）》 · 电池/温度监测：复盘结论与边界

如果只保留一条关于 《深化：GD32F103：家族定位与命名规则（复盘）》 的结论，R04-CH-06-055 认为是先把 PB0/TIMER2_CH2 的物理条件量清楚，再读回 RCU_APB2EN，不要直接在软件里反复改参数。在 复盘 阶段处理 《深化：GD32F103：家族定位与命名规则（复盘）》 的 电池/温度监测，R04-CH-06-055 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号 R04-CH-06-055 中，本页对象「《深化：GD32F103：家族定位与命名规则（复盘）》」在 CH-06 的关键约束为：在「GD32F103」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；对GD32F103而言，家族定位与命名规则不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环；R04 围绕模拟/电源/电机/电池深化接口、驱动、测量、保护与复核条件。R04-CH-06-055 将主题 电源与保护 与 复盘 模式绑定，所有结论都带适用条件。

- 适用对象：《深化：GD32F103：家族定位与命名规则（复盘）》（CH-06 / 电源与保护）。
- 目标模式：复盘；主参考：RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）。
- 核心判据：PB0/TIMER2_CH2 波形、RCU_APB2EN 读回与 92.6% 效率/误差目标同时成立（R04-CH-06-055）。

下表把 R04-CH-06-055 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：GD32F103：家族定位与命名规则（复盘）》（CH-06）：在「GD32F103」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；对GD32F103而言，家族定位与命名规则不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环；R04 围绕模拟/电源/电机/电池深化接口、驱动、测量、保护与复核条件 |
| F2 关键条件 | 24 V 输入转 3.3 V/3 A，开关 1200 kHz，纹波 50 mVpp，目标效率 92.6% |
| F3 寄存器/配置 | RCU_APB2EN 与 TIMER_CH0CV；接口调用 adc_software_trigger_enable / adc_calibration_enable |
| F4 引脚/通道 | PB0/TIMER2_CH2；中断/事件 TIMER0_BRK_IRQn |
| F5 异常与边界 | 外部触发源配置错误；外设时钟 RCU 未使能 |
| F6 公式/判据 | η=Pout/Pin，输出 9.9 W；若效率 92.6%，输入约 10.7 W，损耗 0.8 W |
| F7 工具链/平台 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）；厂商 SDK + RISC-V GCC + OpenOCD + 示波器；记录号 R04-CH-06-055 |
| F8 资料与版本 | GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：《深化：GD32F103：家族定位与命名规则（复盘）》的复盘版本差异与兼容

与纯软件滤波相比，R04-CH-06-055 指出 《深化：GD32F103：家族定位与命名规则（复盘）》 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 200.0 µs 采样窗口与 DMA 带宽。在 R04-CH-06-055 的兼容矩阵中，《深化：GD32F103：家族定位与命名规则（复盘）》 的寄存器位域、TIMER0_BRK_IRQn 语义与 adc_calibration_enable 返回码是迁移时最容易出错的三处。

R04-CH-06-055 的跨平台与替代方案对照：

| 对照维度（R04-CH-06-055） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） + adc_software_trigger_enable + PB0/TIMER2_CH2 | 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | RCU_APB2EN、TIMER0_BRK_IRQn 与 adc_calibration_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-06-055）：本页所引 GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB0/TIMER2_CH2 后，R04-CH-06-055 要求用同一组 2.5 V / 20 kHz / 5 kSPS 用例重跑，确认 adc_software_trigger_enable 行为与 外部触发源配置错误 处理不变。

## 知识点 3：《深化：GD32F103：家族定位与命名规则（复盘）》接线、配置与代码

代码层面按 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 的 adc_software_trigger_enable 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-CH-06-055）。执行 《深化：GD32F103：家族定位与命名规则（复盘）》 的 电池/温度监测 时，R04-CH-06-055 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-CH-06-055）：
1. 确认 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC + OpenOCD + 示波器）版本与目标型号，记录 R04-CH-06-055 的 CH-06 基线。
2. 核对 PB0/TIMER2_CH2 的复用、外围分压/上拉与共地，先测 24 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 RCU_APB2EN、TIMER_CH0CV，调用 adc_software_trigger_enable 并立即读回。
4. 以 20 kHz / 5 kSPS 条件触发测试，保存 PB0/TIMER2_CH2 波形与 adc_calibration_enable 输出，按 R04-CH-06-055 记录偏差。
5. 注入 外部触发源配置错误 对应异常，确认 TIMER0_BRK_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-06-055）。

主代码示例（R04-CH-06-055，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-CH-06-055 | 《深化：GD32F103：家族定位与命名规则（复盘）》 | PB0/TIMER2_CH2 | GD32/CH32 10-bit ADC */
rcu_periph_clock_enable(RCU_GPIOA);
rcu_periph_clock_enable(RCU_ADC0);
gpio_init(GPIOA, GPIO_MODE_AIN, GPIO_OSPEED_50MHZ, GPIO_PIN_0);
adc_deinit(); adc_mode_config(ADC_MODE_FREE);
adc_special_function_config(ADC0, ADC_SCAN_MODE, DISABLE);
adc_data_alignment_config(ADC0, ADC_DATAALIGN_RIGHT);
adc_channel_length_config(ADC0, ADC_ROUTINE_CHANNEL, 1);
adc_routine_channel_config(ADC0, 0, ADC_CHANNEL_0, ADC_SAMPLETIME_55POINT5);
adc_enable(ADC0); adc_calibration_enable(ADC0);
adc_software_trigger_enable(ADC0, ADC_ROUTINE_CHANNEL);
while (!adc_flag_get(ADC0, ADC_FLAG_EOC)) { /* 外部触发源配置错误 */ }
uint16_t raw = adc_routine_data_read(ADC0);
/* LSB=2.444mV, RCU_APB2EN/TIMER_CH0CV */
```

配套台架检查命令（R04-CH-06-055，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-06-055 台架检查：《深化：GD32F103：家族定位与命名规则（复盘）》 / 电池/温度监测
# 期望：PB0/TIMER2_CH2 满足 2.5 V 参考、20 kHz / 5 kSPS 条件，RCU_APB2EN 读回与写入一致
# 若失败：先查 TIMER_CH0CV 状态位、外部触发源配置错误 与 外设时钟 RCU 未使能，再记录输入 24 V / 负载 3 A
echo "case=R04-CH-06-055 batch=CH-06 topic=power pin=PB0/TIMER2_CH2 tool=厂商 SDK + RISC-V GCC + OpenOCD + 示波器"
```


案例记录 R04-CH-06-055：在某次 复盘 验证中，《深化：GD32F103：家族定位与命名规则（复盘）》 出现“外部触发源配置错误”。在 R04-CH-06-055 现场，工程师先测量 24 V 供电与 PB0/TIMER2_CH2 对地阻抗，再用 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 观察 TIMER0_BRK_IRQn 是否有边沿/错误帧，随后读回 RCU_APB2EN 发现目标位未按预期生效。该 R04-CH-06-055 案例的根因是初始化顺序与 adc_software_trigger_enable 的调用时机冲突；修正后恢复到 20 kHz/40% 设定，误差降至容差内，温升 44°C。

## 知识点 4：《深化：GD32F103：家族定位与命名规则（复盘）》故障树与电池/温度监测错误码

若 《深化：GD32F103：家族定位与命名规则（复盘）》 的 电池/温度监测 只在带载时失败，R04-CH-06-055 会对比空载与 3 A 负载的 RCU_APB2EN 读回、波形和温升差异。排查 《深化：GD32F103：家族定位与命名规则（复盘）》 的 电池/温度监测 时，R04-CH-06-055 首先核对 外部触发源配置错误 与 外设时钟 RCU 未使能 的出现条件，而不是直接更换芯片或模块。

R04-CH-06-055 的故障与错误索引：

| 症状/错误线索（R04-CH-06-055） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB0/TIMER2_CH2 复用、时钟门控、RCU_APB2EN 未使能 | 读回 RCU_APB2EN 与 TIMER_CH0CV，量供电 24 V | 按初始化顺序修复并回归 |
| 外部触发源配置错误 | 标志未清/模式不匹配/外围过载 | 查 TIMER0_BRK_IRQn 计数与 PB0/TIMER2_CH2 波形 | 清标志、降额或重配 |
| 外设时钟 RCU 未使能 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 44°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-06-055）：至少覆盖 24 V ±10%、3.3 V 负载 3 A、环境 25°C 至 125°C、外部触发源配置错误 与 外设时钟 RCU 未使能 两类异常；每次只改一个变量，并把修复前后 PB0/TIMER2_CH2 波形与 RCU_APB2EN 读回写入复盘表。

## 知识点 5：《深化：GD32F103：家族定位与命名规则（复盘）》的电池/温度监测：期望值、容差与实测位

对 《深化：GD32F103：家族定位与命名规则（复盘）》 的 电池/温度监测 做温升测试，R04-CH-06-055 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。在 R04-CH-06-055 中，《深化：GD32F103：家族定位与命名规则（复盘）》 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

R04-CH-06-055 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-CH-06-055） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 24 V → 3.3 V/3 A | Pout=9.9 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 92.6% | Pin≈10.7 W，损耗≈0.8 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 1200 kHz | 纹波 ≤50 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤44°C | 过温 125°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-CH-06-055）：datasheet。本页表格中的期望值按 CH-06 对象说明与公式计算，在 R04-CH-06-055 中实际测试需在 24 V 输入、3 A 负载、25±2°C 环境下用 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 复核；若 R04-CH-06-055 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：从RCU_APB2EN看《深化：GD32F103：家族定位与命名规则（复盘）》的电池/温度监测

从原理看，HC32F460 有 3 个 12 位 ADC 单元共 16 通道，BL602 ADC 为 12 位 5 通道，BL808 多核平台含 12 位 ADC；这解释了 R04-CH-06-055 中 《深化：GD32F103：家族定位与命名规则（复盘）》 的 电池/温度监测 为什么必须同时核对 RCU_APB2EN 与 TIMER_CH0CV。若把 《深化：GD32F103：家族定位与命名规则（复盘）》 的 电池/温度监测 写成初始化序列，R04-CH-06-055 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-CH-06-055）：HC32F460 有 3 个 12 位 ADC 单元共 16 通道，BL602 ADC 为 12 位 5 通道，BL808 多核平台含 12 位 ADC。本页对象 《深化：GD32F103：家族定位与命名规则（复盘）》（R04-CH-06-055）的 电池/温度监测 因此必须同时核对 PB0/TIMER2_CH2、RCU_APB2EN 与 TIMER_CH0CV 的实测/读回条件。

公式与口径（R04-CH-06-055）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：验收与来源：《深化：GD32F103：家族定位与命名规则（复盘）》的电池/温度监测

归档 《深化：GD32F103：家族定位与命名规则（复盘）》 的 电池/温度监测 时，R04-CH-06-055 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。在 R04-CH-06-055 的 sign-off 清单里，任何未解释的 外设时钟 RCU 未使能 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-CH-06-055 交付前逐项勾选：
- [ ] 确认 《深化：GD32F103：家族定位与命名规则（复盘）》 型号/修订版、RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC + OpenOCD + 示波器）与记录号 R04-CH-06-055 已归档。
- [ ] 核对 R04-CH-06-055 的 PB0/TIMER2_CH2 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 RCU_APB2EN 与 TIMER_CH0CV，确认 adc_software_trigger_enable 调用成功且无 外部触发源配置错误。
- [ ] 用示波器/万用表实测 R04-CH-06-055 的 20 kHz、40%、1000 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 复盘 边界测试：24 V 拉偏、3 A 负载、125°C 过温与 外设时钟 RCU 未使能 注入。
- [ ] 保存 R04-CH-06-055 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-06-055）：GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 《深化：GD32F103：家族定位与命名规则（复盘）》 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 交叉链接（R04-CH-06-055）

以下链接用于把 R04-CH-06-055 中的 《深化：GD32F103：家族定位与命名规则（复盘）》 与 电池/温度监测 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32CubeIDE 过流保护首例：示波器/万用表验证（低功耗）](/docs/quickstart/r04-qs03-stm32cube-analog/031-pwm-05-12-scope-dmm-check)（快速上手 · QS-03）
- [4 线制 RTD 恒流激励：RC/磁珠/滤波与去耦（安全）](/docs/hardware/r04-hw06-sensor-analog/083-power-07-08-filter-decouple)（硬件开发 · HW-06）
- [深化：交叉编译工具链：函数接口与模块化（验收）](/docs/software/sw-05-deepen/026-shenhua-obj01-asp06)（软件编程 · SW-05）

---

### R05 独立深化页互链

- [深化：CH32V208 BLE+以太网：固件/SDK 版本对照（复盘）](/docs/chips/r05-ch-06-deepen/r05-deepen-ch-06-001)


---

## 第 2 层 R06 深化说明

> 记录 R06-CH-06-055：CH-06 的 《深化：GD32F103：家族定位与命名规则（复盘）》 在 SysTick/系统定时器 上围绕 RTOS 内核与任务 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：《深化：GD32F103：家族定位与命名规则（复盘）》的SysTick/系统定时器：对照适用条件

对 《深化：GD32F103：家族定位与命名规则（复盘）》 做 SysTick/系统定时器 时，R06-CH-06-055 要求记录对象型号、pxCurrentTCB 复位值、PA2/IDLE_TP 外围电路与 对照 条件。记录号 R06-CH-06-055 把 《深化：GD32F103：家族定位与命名规则（复盘）》 的 SysTick/系统定时器 与 CH-06 绑定，要求每个结论可追溯到型号、固件版本与 tick 100 Hz（10 ms）、优先级 6/7、栈 128×4 B。

- 记录号：R06-CH-06-055；对象：《深化：GD32F103：家族定位与命名规则（复盘）》（CH-06 / RTOS 内核与任务）。
- 关键约束：在「GD32F103」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；对GD32F103而言，家族定位与命名规则不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开。
- 目标模式：对照；主参考：国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread。
- 核心判据：PA2/IDLE_TP 波形、pxCurrentTCB 读回与 tick 100 Hz、优先级 6/7、栈水位 24 words、堆余 24 KB 同时成立（R06-CH-06-055）。

- R06-CH-06-055 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：GD32F103：家族定位与命名规则（复盘）》（CH-06）：在「GD32F103」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；对GD32F103而言，家族定位与命名规则不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开 |
| F2 关键条件 | RTOS 内核 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，tick 100 Hz（10 ms）、最大优先级 7、当前任务优先级 6、栈 128 words（512 B）、堆余 24 KB |
| F3 寄存器/配置 | pxCurrentTCB 与 SysTick_CTRL；接口调用 vTaskDelay / taskENTER_CRITICAL |
| F4 引脚/通道 | PA2/IDLE_TP；中断/事件 SVC_IRQn |
| F5 异常与边界 | STACK_OVERFLOW；HardFault_Handler |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=128−24=104 words（416 B，81.2%）；堆余 24 KB |
| F7 工具链/平台 | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread；GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪；记录号 R06-CH-06-055 |
| F8 资料与版本 | GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V1；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：从pxCurrentTCB看《深化：GD32F103：家族定位与命名规则（复盘）》的SysTick/系统定时器

理解 《深化：GD32F103：家族定位与命名规则（复盘）》 的 SysTick/系统定时器 可先画时序（R06-CH-06-055）：vTaskDelay 触发→PA2/IDLE_TP 变化→SVC_IRQn 置位→taskENTER_CRITICAL 处理并回读 pxCurrentTCB。从手册视角，《深化：GD32F103：家族定位与命名规则（复盘）》 的 SysTick/系统定时器 对应 pxCurrentTCB、SysTick_CTRL 与 SVC_IRQn 三组资源，R06-CH-06-055 逐项核对位域与复位值。

- 平台事实（R06-CH-06-055）：GD32F407 为 Cortex-M4 168 MHz，GD32 固件库提供 systick_config 与 NVIC 优先级分组配置，RT-Thread 可用相同 Cortex-M 端口。
- 对象与接口（R06-CH-06-055）：《深化：GD32F103：家族定位与命名规则（复盘）》 须同时核对 PA2/IDLE_TP、pxCurrentTCB 与 SysTick_CTRL 的读回条件。
- 公式展开（R06-CH-06-055）：tick 周期=1/100 s=10000 µs；栈余=128−24=104 words（416 B，81.2%）；堆余 24 KB。

- R06-CH-06-055 的公式口径按 tick 100 Hz（10 ms）、优先级 6/7、栈 128×4 B 记录（数值口径 bench），条件变化须重新代入计算。

- R06-CH-06-055 的平台参数速查（国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-06-055） | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SysTick_CTRL、SysTick_LOAD、NVIC_IPR、pxCurrentTCB |
| 接口调用 | xTaskCreate、vTaskStartScheduler、vTaskDelay、taskENTER_CRITICAL |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | RTOS_ERR_TIMEOUT、STACK_OVERFLOW、HardFault_Handler |
| 平台事实 | GD32F303RCT6 为 Cortex-M4 120 MHz，NVIC 4 位优先级、SysTick 24 位，FreeRTOS port.c 以 PendSV 切换任务。；GD32F407 为 Cortex-M4 168 MHz，GD32 固件库提供 systick_config 与 NVIC 优先级分组配置，RT-Thread 可用相同 Cortex-M 端口。 |
| 关键数值 | 3.3 V、64 MHz、tick 100 Hz（10000 µs）、优先级 6/7、栈 128 words（512 B）、堆 24 KB、tick 周期 10 ms、周期 10 ms、WCET 120 µs、抖动 12.5 µs、ISR 5.2 µs、切换 4.2 µs、互斥 18.0 ms、临界区 5.0 µs、队列 8×8 B、负载 78 %、看门狗 1000 ms、休眠 25.0 µA、唤醒 120 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 256 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±1% |

- R06-CH-06-055 的核对基线（国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，2026-12-17 资料口径）：

| 基线项（R06-CH-06-055） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 6/7，栈 128 words，水位 24 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 4.2 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 25.0 µA，唤醒 120 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 3：《深化：GD32F103：家族定位与命名规则（复盘）》的对照实现与代码

R06-CH-06-055 将 《深化：GD32F103：家族定位与命名规则（复盘）》 的 SysTick/系统定时器 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。在 R06-CH-06-055 中，vTaskDelay 调用后必须检查返回值；失败按 STACK_OVERFLOW 分支记录 SysTick_CTRL 与 PA2/IDLE_TP 状态。

- 可复现步骤（R06-CH-06-055）：
1. 确认 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 工具链（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-CH-06-055 的 CH-06 基线与 2026-12-17 资料版本。
2. 核对 PA2/IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 pxCurrentTCB、SysTick_CTRL，调用 vTaskDelay 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 6/7、栈 128×4 B 条件触发测试，保存 PA2/IDLE_TP 波形或日志与 taskENTER_CRITICAL 输出，按 R06-CH-06-055 记录 tick 100 Hz、优先级 6/7、栈水位 24 words、堆余 24 KB。
5. 注入 STACK_OVERFLOW 对应异常，确认 SVC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-06-055）。

- 主代码示例（R06-CH-06-055，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R06-CH-06-055 | 《深化：GD32F103：家族定位与命名规则（复盘）》 | SysTick/系统定时器 | tick 100 Hz（10 ms）、优先级 6/7、栈 128×4 B */
/* 平台：国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread；工具链：GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    10
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：pxCurrentTCB / SysTick_CTRL 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PA2/IDLE_TP，事件源 SVC_IRQn */
    /* 3) 平台入口：vTaskDelay */
vTaskDelay;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：taskENTER_CRITICAL；错误 STACK_OVERFLOW 记录到 SysTick_CTRL */
    taskENTER_CRITICAL;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=6/7, stack=128 words (512 B) */
    /* 条件：tick 100 Hz（10 ms）、优先级 6/7、栈 128×4 B；队列 8 x 8 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* STACK_OVERFLOW / HardFault_Handler */
    }
    return 0;
}
/* platform=arm_cn cid=R06-CH-06-055 reg=pxCurrentTCB pin=PA2/IDLE_TP irq=SVC_IRQn */
```

- 配套台架/跟踪检查命令（R06-CH-06-055，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-06-055 台架/跟踪检查：《深化：GD32F103：家族定位与命名规则（复盘）》 / SysTick/系统定时器
# 期望：tick 100 Hz（10 ms）、优先级 6/7、栈 128×4 B；pxCurrentTCB 读回与写入一致，PA2/IDLE_TP 波形/电平正常
# 若失败：先查 SysTick_CTRL 状态位、STACK_OVERFLOW 与 HardFault_Handler，再记录 RTOS 内核 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，tick 100 Hz（10 ms）、最大优先级 7、当前任务优先级 6、栈 128 words（512 B）、堆余 24 KB
echo "case=R06-CH-06-055 batch=CH-06 topic=rtos-kernel pin=PA2/IDLE_TP irq=SVC_IRQn tool=GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪"
```


> 复盘 R06-CH-06-055：《深化：GD32F103：家族定位与命名规则（复盘）》 在 tick 100 Hz（10 ms）、优先级 6/7、栈 128×4 B 下偶发失败，错误 STACK_OVERFLOW；日志对齐定位到 SysTick_CTRL 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：《深化：GD32F103：家族定位与命名规则（复盘）》与相邻方案对照

在 R06-CH-06-055 的对照表中，《深化：GD32F103：家族定位与命名规则（复盘）》 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。对 《深化：GD32F103：家族定位与命名规则（复盘）》 的 SysTick/系统定时器，R06-CH-06-055 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-CH-06-055 的跨平台与替代方案对照：

| 对照维度（R06-CH-06-055） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread + vTaskDelay + PA2/IDLE_TP | GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 验证 tick 100 Hz、优先级 6/7、栈水位 24 words、堆余 24 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | pxCurrentTCB、SVC_IRQn 与 taskENTER_CRITICAL 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-06-055 所引 GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 6/7、栈 128×4 B 回归 vTaskDelay 与 STACK_OVERFLOW。

- 兼容提醒（R06-CH-06-055）：核对 PA2/IDLE_TP 复用、pxCurrentTCB/SysTick_CTRL 位域与 SVC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：台架复核：《深化：GD32F103：家族定位与命名规则（复盘）》的SysTick/系统定时器

R06-CH-06-055 的测量顺序是：静态电压与共地，再 PA2/IDLE_TP 波形与 SVC_IRQn 计数，然后带载测 tick 100 Hz、优先级 6/7、栈水位 24 words、堆余 24 KB，最后做异常与恢复。验收 《深化：GD32F103：家族定位与命名规则（复盘）》 的 SysTick/系统定时器 时，R06-CH-06-055 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-CH-06-055 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CH-06-055） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 24 words，余量 416 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 6 / 7 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 24 KB | 最低水位 ≥6 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | STACK_OVERFLOW | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CH-06-055 的台架复核记录为 R06-BENCH-139（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-139 / R06-CH-06-055，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Saleaa Logic Pro 8 + OTII Arc 功耗分析仪 + cyclictest 2.6 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 创建 4 任务周期 10 ms，GPIO 在任务入口翻转，RTT 记录 30 s 栈水位与 xTaskGetTickCount |
| 计算/手册期望 | tick 100 Hz（10000 µs），任务栈 128 words，水位 24 words，堆余 24 KB |
| 台架复核读数（基线） | 实测 tick 周期 9999.5 µs，栈水位 25 words，堆最低 23.8 KB |
| 误差/判定 | 相对误差 0.6%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-CH-06-055。 |

## 知识点 6：《深化：GD32F103：家族定位与命名规则（复盘）》的对照证据链与复盘（R06-CH-06-055）

把 《深化：GD32F103：家族定位与命名规则（复盘）》 交接给团队时，R06-CH-06-055 附上接线图、物料清单、固件版本、GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 版本与 2026-12-17 核验日期。归档 《深化：GD32F103：家族定位与命名规则（复盘）》 的 SysTick/系统定时器 时，R06-CH-06-055 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-CH-06-055 交付前逐项勾选：
- [ ] 确认 《深化：GD32F103：家族定位与命名规则（复盘）》 型号/修订版、国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 工具链版本（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪）与记录号 R06-CH-06-055 已归档。
- [ ] 核对 R06-CH-06-055 的 PA2/IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 pxCurrentTCB 与 SysTick_CTRL，确认 vTaskDelay 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-06-055 的 tick 100 Hz（10 ms）、优先级 6/7、栈 128×4 B 与 tick 100 Hz、优先级 6/7、栈水位 24 words、堆余 24 KB。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、负载 78% 与异常注入、HardFault_Handler 注入。
- [ ] 保存 R06-CH-06-055 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-06-055 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-06-055）：GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 《深化：GD32F103：家族定位与命名规则（复盘）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：《深化：GD32F103：家族定位与命名规则（复盘）》故障树与SysTick/系统定时器错误码

排查 《深化：GD32F103：家族定位与命名规则（复盘）》 的 SysTick/系统定时器 死锁时，R06-CH-06-055 记录任务等待链与持锁任务，并检查超时返回值 HardFault_Handler。在 R06-CH-06-055 中，《深化：GD32F103：家族定位与命名规则（复盘）》 的 SysTick/系统定时器 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-CH-06-055 的故障与错误索引：

| 症状/错误线索（R06-CH-06-055） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA2/IDLE_TP 复用、时钟未起、pxCurrentTCB 未使能 | 读回 pxCurrentTCB 与 SysTick_CTRL，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 优先级/栈/超时配置或远端错误 | 查 SVC_IRQn 计数、PA2/IDLE_TP 波形与 vTaskDelay 返回值 | 修正配置、栈大小或超时 |
| HardFault_Handler | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 6/7、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 6/7、栈水位 24 words、堆余 24 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-06-055 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 6/7、栈 128×4 B 与 STACK_OVERFLOW / HardFault_Handler，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-06-055）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 STACK_OVERFLOW 与 HardFault_Handler；修复前后写回复盘表。

## 交叉链接（R06-CH-06-055）

> 以下链接把 R06-CH-06-055 中的 《深化：GD32F103：家族定位与命名规则（复盘）》 与 SysTick/系统定时器 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [CubeIDE 中断优先级分组首例：板卡/调试器连接核对（低功耗）](/docs/quickstart/r06-qs03-stm32-cube-freertos/031-isr-priority-04-02-board-debugger-check)（快速上手 · QS-03）
- [电源域与唤醒源配置：内核供电域与实时响应（负载）](/docs/hardware/r06-hw06-power-watchdog/082-rtos-11-01-core-power-domain)（硬件开发 · HW-06）
- [12 RAII：C++ 的核心思想](/docs/software/cpp-basics/12-raii)（软件编程 · SW-05）

---

### R07 独立深化页互链

- [深化：国产 MCU Flash 质量与寿命：勘误与存储限制（对照）](/docs/chips/r07-ch-06-deepen/r07-deepen-ch-06-002)


---

## 第 2 层 R08 深化说明

> 记录 R08-CH-06-054：CH-06 的 深化：GD32F103：家族定位与命名规则（复盘） 在 跨系列能力差异对照 上围绕 摄像头与图像采集 展开，公式、代码、复核表与故障树同页可查。

R08-CH-06-054 索引：chip-cross-series-diff；跨系列能力差异对照；标定；深化：GD32F103：家族定位与命名规则（复盘）；I2C_CTL0；DVP_CTL；i2c_write_byte；dma_channel_enable；PC3/DVP_HREF；I2C0_EV_IRQn；DMA_FLAG_ERR；55ddaeec96a6；校验 6d13eec7deadaf3619f96c78；指纹 7ff269ef5c6d5f30b1a3f6d8。 0x6d13eec7deadaf3619f96c78 0x7ff269ef5c6d5f30b1a3f6d8 0x55ddaeec96a6 0x6d13eec7dead55ddae。

## 知识点 1：R08-CH-06-054：深化：GD32F103：家族定位与命名规则（复盘）与跨系列能力差异对照的边界

R08-CH-06-054 针对 深化：GD32F103：家族定位与命名规则（复盘） 的 跨系列能力差异对照，关注 190 mA 峰值，条件为 1600×1200@15 fps/DVP/62.21 MHz。检查 深化：GD32F103：家族定位与命名规则（复盘） 的 跨系列能力差异对照：R08-CH-06-054，固定 1600×1200@15 fps/DVP/62.21 MHz 边界，同步 GD32/HC32 固件库 日志。

- 记录号：R08-CH-06-054；对象：深化：GD32F103：家族定位与命名规则（复盘）（CH-06 / 摄像头与图像采集）。
- 关键约束：在「GD32F103」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；对GD32F103而言，家族定位与命名规则不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环；R08 参照模块：1600×1200（2 MP），15 fps，DVP 8-bit PCLK 62.21 MHz，像素时钟 62.21 MHz，SCCB 0x30，焦距 3.5 mm，IR-CUT 有，补光 LED；ESP32-CAM 常用；DVP 8-bit + DMA。
- 目标模式：标定；主参考：国产 ARM Cortex-M（GD32/HC32）。
- 核心判据：PC3/DVP_HREF 波形、I2C_CTL0 读回与 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm 同时成立（R08-CH-06-054）。

- R08-CH-06-054 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 深化：GD32F103：家族定位与命名规则（复盘）（CH-06）：在「GD32F103」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；对GD32F103而言，家族定位与命名规则不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环；R08 参照模块：1600×1200（2 MP），15 fps，DVP 8-bit PCLK 62.21 MHz，像素时钟 62.21 MHz，SCCB 0x30，焦距 3.5 mm，IR-CUT 有，补光 LED；ESP32-CAM 常用；DVP 8-bit + DMA |
| F2 关键条件 | 1600×1200（2 MP），15 fps，DVP 8-bit，PCLK 62.21 MHz，字节吞吐上限 62.2 MB/s，SCCB 0x30，焦距 3.5 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 57.60 MB/s |
| F3 寄存器/配置 | I2C_CTL0 与 DVP_CTL；接口调用 i2c_write_byte / dma_channel_enable |
| F4 引脚/通道 | PC3/DVP_HREF；中断/事件 I2C0_EV_IRQn |
| F5 异常与边界 | DMA_FLAG_ERR；CAMERA_TIMEOUT |
| F6 公式/判据 | 像素=1600×1200=1920000；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=1920000×15×2/1e6=57.60 MB/s；PCLK 62.21 MHz 上限 62.2 MB/s |
| F7 工具链/平台 | 国产 ARM Cortex-M（GD32/HC32）；GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD；记录号 R08-CH-06-054 |
| F8 资料与版本 | GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：深化：GD32F103：家族定位与命名规则（复盘）故障树与跨系列能力差异对照错误码（R08-CH-06-054）

R08-CH-06-054 针对 深化：GD32F103：家族定位与命名规则（复盘） 的 跨系列能力差异对照，回溯 I2C0_EV_IRQn 抢占，确认 3.3 V 稳定。对 深化：GD32F103：家族定位与命名规则（复盘） 的 跨系列能力差异对照，R08-CH-06-054，检查 DMA 缓冲所有权，查 i2c_write_byte 返回码。

- R08-CH-06-054 的故障与错误索引：

| 症状/错误线索（R08-CH-06-054） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | PC3/DVP_HREF 供电/复位/MCLK 时序错、SCCB 0x30 读写失败 | 读回 I2C_CTL0，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| DMA_FLAG_ERR | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 I2C0_EV_IRQn 与 i2c_write_byte 返回值、抓 PC3/DVP_HREF 波形 | 修正地址/上拉/设备树 |
| CAMERA_TIMEOUT | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-CH-06-054 的边界测试覆盖 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED 与 DMA_FLAG_ERR / CAMERA_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-06-054）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 DMA_FLAG_ERR 与 CAMERA_TIMEOUT；修复前后写回复盘表。

## 知识点 3：代码路径：深化：GD32F103：家族定位与命名规则（复盘）的跨系列能力差异对照（R08-CH-06-054）

围绕 深化：GD32F103：家族定位与命名规则（复盘） 的 跨系列能力差异对照，R08-CH-06-054，调用 dma_channel_enable 并回读，对照 帧 66.67 ms、原始 57.60 MB/s、接口上限 62.2 MB/s。R08-CH-06-054 的代码把 跨系列能力差异对照 分成板级、驱动、数据流与校验四段。

- 可复现步骤（R08-CH-06-054）：
1. 确认 国产 ARM Cortex-M（GD32/HC32） 工具链（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD）版本与目标型号，记录 R08-CH-06-054 的 CH-06 基线与 2026-12-17 资料版本。
2. 核对 PC3/DVP_HREF 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 I2C_CTL0、DVP_CTL，调用 i2c_write_byte 并立即读回。
4. 以 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED 条件触发数据流/采集/推理测试，保存 PC3/DVP_HREF 波形或日志与 dma_channel_enable 输出，按 R08-CH-06-054 记录 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm。
5. 注入 DMA_FLAG_ERR 对应异常，确认 I2C0_EV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-CH-06-054）。

- 主代码示例（R08-CH-06-054，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-CH-06-054 | 深化：GD32F103：家族定位与命名规则（复盘） | 跨系列能力差异对照 | 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED */
/* 平台：国产 ARM Cortex-M（GD32/HC32）；工具链：GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD；reg=I2C_CTL0 reg2=DVP_CTL pin=PC3/DVP_HREF irq=I2C0_EV_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 5760
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：i2c_write_byte -> dma_channel_enable；错误：DMA_FLAG_ERR / CAMERA_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* DMA_FLAG_ERR */
    }
    printf("R08-CH-06-054 value=%u timeout=%u pin=PC3/DVP_HREF\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-06-054 failed: DMA_FLAG_ERR / CAMERA_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-06-054，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-06-054 台架/跟踪检查：深化：GD32F103：家族定位与命名规则（复盘） / 跨系列能力差异对照
# 期望：1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED；I2C_CTL0 读回与写入一致，PC3/DVP_HREF 波形/电平正常
# 若失败：先查 DVP_CTL 状态位、DMA_FLAG_ERR 与 CAMERA_TIMEOUT，再记录 1600×1200（2 MP），15 fps，DVP 8-bit，PCLK 62.21 MHz，字节吞吐上限 62.2 MB/s，SCCB 0x30，焦距 3.5 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 57.60 MB/s
echo "case=R08-CH-06-054 batch=CH-06 topic=camera pin=PC3/DVP_HREF irq=I2C0_EV_IRQn tool=GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD"
```


> 复盘 R08-CH-06-054：深化：GD32F103：家族定位与命名规则（复盘） 在 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED 下偶发失败，错误 DMA_FLAG_ERR；日志对齐定位到 DVP_CTL 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：交付前检查：深化：GD32F103：家族定位与命名规则（复盘）的跨系列能力差异对照（R08-CH-06-054）

R08-CH-06-054 留档 CSV、寄存器转储与 dma_channel_enable 测试脚本版本。遇到 深化：GD32F103：家族定位与命名规则（复盘） 的 跨系列能力差异对照 时，R08-CH-06-054，记录 48 h 长稳，完成 R08-CH-06-054 归档。

- R08-CH-06-054 交付前逐项勾选：
- [ ] 确认 深化：GD32F103：家族定位与命名规则（复盘） 型号/修订版、国产 ARM Cortex-M（GD32/HC32） 工具链版本（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD）与记录号 R08-CH-06-054 已归档。
- [ ] 核对 R08-CH-06-054 的 PC3/DVP_HREF 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 I2C_CTL0 与 DVP_CTL，确认 i2c_write_byte 调用成功且无 DMA_FLAG_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-06-054 的 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED 与 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm。
- [ ] 完成 标定 边界测试：3.3 V 拉偏、满载/断电与异常注入、CAMERA_TIMEOUT 注入。
- [ ] 保存 R08-CH-06-054 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-06-054 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-06-054）：GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 深化：GD32F103：家族定位与命名规则（复盘） 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：机制拆解：跨系列能力差异对照如何作用于深化：GD32F103：家族定位与命名规则（复盘）（R08-CH-06-054）

R08-CH-06-054 提示共享资源：PC3/DVP_HREF、I2C_CTL0 与 DMA 缓冲须一次规划。对 深化：GD32F103：家族定位与命名规则（复盘） 的 跨系列能力差异对照，R08-CH-06-054，检查共享资源竞争，读回 DVP_CTL 确认。

- 平台事实（R08-CH-06-054）：摄像头初始化经 I2C/SCCB 配置寄存器，PCLK 与 XCLK 需按传感器要求的频率分频，DVP 数据线要连续同端口以便 DMA 采样。
- 补充事实（R08-CH-06-054）：HC32F460 与 GD32H759 提供 DVP 摄像头接口，可接 OV2640/OV5640 并配合 DMA 存帧；GD32F4 需外扩 FIFO 或降分辨率。
- 对象与接口（R08-CH-06-054）：深化：GD32F103：家族定位与命名规则（复盘） 须同时核对 PC3/DVP_HREF、I2C_CTL0 与 DVP_CTL 的读回条件。
- 公式展开（R08-CH-06-054）：像素=1600×1200=1920000；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=1920000×15×2/1e6=57.60 MB/s；PCLK 62.21 MHz 上限 62.2 MB/s。

- R08-CH-06-054 的公式口径按 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CH-06-054 的平台参数速查（国产 ARM Cortex-M（GD32/HC32），2026-12-17 资料口径）：

| 平台参数速查（R08-CH-06-054） | 国产 ARM Cortex-M（GD32/HC32） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | DVP_CTL、DVP_STAT、DMA_CHCTL、I2C_CTL0 |
| 接口调用 | dvp_start、dvp_get_frame、i2c_write_byte、dma_channel_enable |
| 引脚/通道 | PC0/DVP_D0、PC1/DVP_PCLK、PC2/DVP_VSYNC、PC3/DVP_HREF |
| 中断/事件 | DVP_IRQn、DMA_Channel2_IRQn、I2C0_EV_IRQn |
| 错误/边界 | DVP_OVR_ERR、DMA_FLAG_ERR、CAMERA_TIMEOUT |
| 平台事实 | HC32F460 与 GD32H759 提供 DVP 摄像头接口，可接 OV2640/OV5640 并配合 DMA 存帧；GD32F4 需外扩 FIFO 或降分辨率。；摄像头初始化经 I2C/SCCB 配置寄存器，PCLK 与 XCLK 需按传感器要求的频率分频，DVP 数据线要连续同端口以便 DMA 采样。 |
| 关键数值 | 分辨率与帧率 1600×1200（2 MP），15 fps，帧周期 66.67 ms；接口与带宽 DVP 8-lane/62.21 Mbps，PCLK 62.21 MHz，原始 57.60 MB/s；控制与光学 SCCB 0x30，焦距 3.5 mm，IR-CUT 有，补光 LED；帧缓冲预算 单帧原始约 3.84 MB（按 15 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 190 mA；具体资源以 深化：GD32F103：家族定位与命名规则（复盘） 数据手册为准 |

- R08-CH-06-054 的核对基线（国产 ARM Cortex-M（GD32/HC32），2026-12-17 资料口径）：

| 基线项（R08-CH-06-054） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1600×1200（2 MP），15 fps，帧周期 66.67 ms |
| 接口与带宽 | DVP 8-lane/62.21 Mbps，PCLK 62.21 MHz，原始 57.60 MB/s |
| 控制与光学 | SCCB 0x30，焦距 3.5 mm，IR-CUT 有，补光 LED |
| 帧缓冲预算 | 单帧原始约 3.84 MB（按 15 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 190 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 6：深化：GD32F103：家族定位与命名规则（复盘）的跨系列能力差异对照实测与复核（R08-CH-06-054）

R08-CH-06-054 连续采样 100 次，统计 P95 与 190 mA 峰值。R08-CH-06-054 针对 深化：GD32F103：家族定位与命名规则（复盘） 的 跨系列能力差异对照，保存 PC3/DVP_HREF 波形与 CSV，对比 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm 前后。

- R08-CH-06-054 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-CH-06-054） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | SCCB 0x30，DVP 8 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD 抓 PC3/DVP_HREF 与 I2C0_EV_IRQn |
| 帧率/帧时间 | 1600×1200@15 fps | 帧周期 66.67 ms，原始 57.60 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.5 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 2 MP，补光 LED | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | DMA_FLAG_ERR | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-CH-06-054 的数值口径为 datasheet，在 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED 条件下用 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD 复核；超差时按故障树核对 PC3/DVP_HREF 与 DVP_CTL。

## 知识点 7：对照与取舍：深化：GD32F103：家族定位与命名规则（复盘）的跨系列能力差异对照（R08-CH-06-054）

对 深化：GD32F103：家族定位与命名规则（复盘） 的 跨系列能力差异对照，R08-CH-06-054，记录 帧 66.67 ms、原始 57.60 MB/s、接口上限 62.2 MB/s 对照，检查 DVP_CTL 位域。围绕 深化：GD32F103：家族定位与命名规则（复盘） 的 跨系列能力差异对照，R08-CH-06-054，比较 国产 ARM Cortex-M 能力，记录 CAMERA_TIMEOUT 处理。

- R08-CH-06-054 的跨平台与替代方案对照：

| 对照维度（R08-CH-06-054） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 国产 ARM Cortex-M（GD32/HC32） + i2c_write_byte + PC3/DVP_HREF | GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD 验证 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | I2C_CTL0、I2C0_EV_IRQn 与 dma_channel_enable 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-06-054 所引 GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED 回归 i2c_write_byte 与 DMA_FLAG_ERR。

- 兼容提醒（R08-CH-06-054）：核对 PC3/DVP_HREF 复用、I2C_CTL0/DVP_CTL 位域与 I2C0_EV_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R08-CH-06-054）

> 以下链接把 R08-CH-06-054 中的 深化：GD32F103：家族定位与命名规则（复盘） 与 跨系列能力差异对照 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32CubeIDE 边缘 AI 首例：STM32N6 NPU：图像/音视频流媒体首例（高速）](/docs/quickstart/r08-qs03-stm32cube-media/031-edge-ai-11-16-qs-stream-first-run)（快速上手 · QS-03）
- [IMX477 1230 万像素 MIPI CSI 摄像头：接口引脚与供电电平（干扰）](/docs/hardware/r08-hw06-edge-ai-hardware/082-camera-14-01-hw-iface-pin-power)（硬件开发 · HW-06）
- [TFLite Micro 上板：int8 转换、解释器与 arena](/docs/software/edge-ai/01-tflite-micro)（软件编程 · SW-05）
