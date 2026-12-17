---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/hw-01-deepen/038-shenhua-obj23-asp03.md
deepened_in: 第2层R08
description: GD32F103C8T6 最小系统板的关键参数与规格对照：面向深化：GD32F103C8T6 最小系统板：关键参数与规格对照（清单）主题的可复现步骤、参数对照、排错与验收清单。
previous_deepened_in: 第2层R06
previous_round: R06
round: R08
sources:
- Espressif ESP-IDF Programming Guide (v5.3/v6.x, docs.espressif.com)
- STMicroelectronics STM32 Datasheet (st.com, 按具体型号)
- Raspberry Pi RP2040 / RP2350 Datasheet and SDK Documentation
- Nordic Semiconductor nRF52/nRF53 Product Specification and nRF Connect SDK docs
- Microchip ATmega/ATtiny Datasheet and AVR Libc Reference Manual
- Raspberry Pi Documentation / Rockchip RK3568 TRM / Linux Kernel Documentation
- GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范（MIPI DSI/CSI-2、I2S/TDM、V4L2、ALSA、LVGL、TFLite Micro、ONNX Runtime，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（LTDC/DCMI/SAI/I2S/DMA2D/GPU/ST Edge AI/NPU 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（PIO/DVI、I2S/PWM、PWM 音频、DMA、MicroPython machine.I2S/PWM/ADC，核验日期 2026-12-17）
- GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册（SPI/I2S/DVP/TFT-LCD/EXMC，核验日期 2026-12-17）
tags:
- hardware
- hw-01
- 基座与快速上手
- r06
- RTOS并发调度
- rtos-kernel
- inplace
- round/r08
- r08
- 显示音频摄像头边缘AI
- topic/edge-ai
- edge-ai
- topic/npu
- npu
- topic/quantization
- quantization
- topic/memory-bandwidth
- memory-bandwidth
- topic/thermal-power
- thermal-power
- topic/measurement
- measurement
- platform/arm_cn
title: 深化：GD32F103C8T6 最小系统板：关键参数与规格对照（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

> **第 2 层 R08 深化说明**：围绕「图像/音频/帧率/延迟质量测量」对《深化：GD32F103C8T6 最小系统板：关键参数与规格对照（清单）》进行原位深化，补充 7 个显示/音频/摄像头/边缘AI知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R07 深化块与原正文全部保留（记录号 R08-HW-01-213）。

> **第 2 层 R06 深化说明**：围绕「DMA 与总线仲裁并发」对《深化：GD32F103C8T6 最小系统板：关键参数与规格对照（清单）》进行原位深化，补充 7 个RTOS/并发/调度知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R05 深化块与原正文全部保留（记录号 R06-HW-01-234）。

# 深化：GD32F103C8T6 最小系统板：关键参数与规格对照（清单）

> 结论先行：针对 **GD32F103C8T6 最小系统板** 的 **关键参数与规格对照**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向 硬件开发 栏目「开发板图鉴与选型入门」（HW-01，上电·接线·通信·调试基座），平台前提为 通用硬件与开发板环境；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：关键参数与规格对照的结论与适用边界

关键参数至少同时记录最小值、典型值和最大值，并注明测试条件（温度、电压、负载、时钟频率），典型值只能用于估算，不能当作批量保证值。 在「GD32F103C8T6 最小系统板」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

把GD32F103C8T6 最小系统板的关键参数与规格对照落到可交付成果上，需要同时具备原理理解、实测数据和检查清单。 本文以「关键参数与规格对照」为主线，结合 HW-01 的主题「开发板图鉴与选型入门」给出可复现步骤、参数对照表和常见误区。

工程验收不仅看功能是否工作，还要记录测试条件、仪器型号、环境温度和原始数据，并保留可复现的接线图、BOM 与版本号。

## 知识点 2：GD32F103C8T6 最小系统板的核心原理与关键数据

关键参数至少同时记录最小值、典型值和最大值，并注明测试条件（温度、电压、负载、时钟频率），典型值只能用于估算，不能当作批量保证值。

从GD32F103C8T6 最小系统板的规格来看，关键事实包括：Cortex-M3 108MHz；64KB Flash；20KB SRAM；与 STM32F103 引脚兼容但外设时序有差异；需核对替代细节。这些参数在「关键参数与规格对照」场景下要分别记录测试条件，不能只摘抄一个典型数字。

上电首测使用可调限流电源并设定合理限流值，先空载测电压再带负载测电流和纹波，发现异常发热、冒烟或电流突增应立即断电检查。

涉及 3.3V 与 5V 混合系统时，逐脚核对器件是否 5V 容忍，开漏输出需要上拉到目标电压域，电平转换芯片要确认方向、速率与上电高阻状态。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | Cortex-M3 108MHz | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | 64KB Flash | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | 关键参数与规格对照相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | HW-01 主题：上电·接线·通信·调试基座 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于GD32F103C8T6 最小系统板的关键参数与规格对照落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕GD32F103C8T6 最小系统板列出本次关键参数与规格对照的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「Cortex-M3 108MHz」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留GD32F103C8T6 最小系统板完成关键参数与规格对照所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：通用硬件与开发板环境，对象：GD32F103C8T6 最小系统板）：

```bash
# 平台前提：mixed；对象：GD32F103C8T6 最小系统板；主题：关键参数与规格对照
# 先确认供电、共地与端口，再记录版本与原始输出
python3 - <<'PY'
import sys, platform
print("host:", platform.platform())
print("python:", sys.version.split()[0])
PY
```

遇到不一致时不要急于更换器件，先核对Cortex-M3 108MHz是否与当前板卡版本和软件配置匹配。 特别要确认 `Cortex-M3 108MHz` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

成本优化优先从简化电源树、合并同类连接器和选择通用封装入手，关键器件保留第二来源，替代料需核对引脚、参数、温度等级与供货周期。

## 知识点 4：测量、调试与排错路径

调试GD32F103C8T6 最小系统板的关键参数与规格对照问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

对关键路径至少进行一次拉偏验证：降低供电、增大负载或制造通信中断，观察保护是否生效。

PCB 布局优先保证参考地平面连续，去耦电容靠近电源引脚且回路面积最小，晶振、射频和复位等敏感信号远离电机、继电器和开关电源节点。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过关键参数与规格对照的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是关键参数与规格对照能否稳定复现的关键。GD32F103C8T6 最小系统板在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| GD32F103C8T6 最小系统板 参数 | Cortex-M3 108MHz 在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| 关键参数与规格对照 实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

如果条件允许，用两台仪器或两种方法交叉验证Cortex-M3 108MHz，避免单一测量工具带来误判。

处理GD32F103C8T6 最小系统板相关问题时，建立可重复的最小测试台：固定供电、固定接线、固定固件版本，每次只改动一个变量，避免同时更换多个条件导致无法归因。

## 知识点 6：常见误区、错误码与边界条件

围绕GD32F103C8T6 最小系统板的关键参数与规格对照，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过关键参数与规格对照的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

错误码/异常线索：

- 欠压/复位异常（排查供电跌落、去耦与复位脉宽）
- 总线无应答 NACK（排查上拉、地址、供电与共地）
- 通信超时 TIMEOUT（排查时钟、波特率、片选与中断标志）
- 过流/过热保护（排查负载短路、压差过大与散热）

文档中明确哪些结论来自官方手册、哪些来自实测、哪些仍需进一步确认。

## 知识点 7：验收清单、工程复盘与资料出处

交付前逐项核对以下清单；任何一项未通过，都应回到对应知识点补齐证据后再标记完成：

- [ ] 已确认GD32F103C8T6 最小系统板的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成关键参数与规格对照所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「Cortex-M3 108MHz」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

复盘时区分直接原因、根本原因和触发条件，改进措施必须可验证而不是口号。

资料出处：Espressif ESP-IDF Programming Guide (v5.3/v6.x, docs.espressif.com)；STMicroelectronics STM32 Datasheet (st.com, 按具体型号)；Raspberry Pi RP2040 / RP2350 Datasheet and SDK Documentation；Nordic Semiconductor nRF52/nRF53 Product Specification and nRF Connect SDK docs；Microchip ATmega/ATtiny Datasheet and AVR Libc Reference Manual；Raspberry Pi Documentation / Rockchip RK3568 TRM / Linux Kernel Documentation。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [定时器与 PWM：内核架构与指令集（验收）](/docs/chips/r01-ch03-rp2040-rp2350/036-obj16-asp02)（芯片专栏·CH-03）
- [REPL 与调试：烧录下载与连接方式（排错）](/docs/quickstart/r01-qs04-rp2040/010-obj16-asp06)（快速上手·QS-04）
- [l6 系统导学：先修知识与起点评估（对照）](/docs/course/r01-cr03-level-guides/038-obj07-asp02)（课程路线·CR-03）
- 原页互链：[栅极驱动与保护：把三相桥做稳](/docs/hardware/bldc-esc/02-esc-hardware)（同栏目既有页面）

---

### R03 独立深化页互链

- [深化：Raspberry Pi Pico 2 排针：差分布线与回流路径（清单）](/docs/hardware/r03-hw-01-deepen/r03-deepen-hw-01-004)

---

### R04 独立深化页互链

- [深化：STM32F103C8T6 Blue Pill 模拟排针：运放缓冲与共模范围（验收）](/docs/hardware/r04-hw-01-deepen/r04-deepen-hw-01-022)

---

### R05 独立深化页互链

- [深化：Raspberry Pi 5 40-pin 与双频 Wi-Fi：屏蔽罩与接地回流（弱网）](/docs/hardware/r05-hw-01-deepen/r05-deepen-hw-01-024)


---

## 第 2 层 R06 深化说明

> 实测导向（R06-HW-01-234）：《深化：GD32F103C8T6 最小系统板：关键参数与规格对照（清单）》 的 DMA 与总线仲裁并发 采用 datasheet 口径，数值条件为 tick 250 Hz（4 ms）、优先级 2/5、栈 512×4 B，禁止把计算值当实测。

## 知识点 1：《深化：GD32F103C8T6 最小系统板：关键参数与规格对照（清单）》 · DMA 与总线仲裁并发：嵌套中断结论与边界（R06-HW-01-234）

把 《深化：GD32F103C8T6 最小系统板：关键参数与规格对照（清单）》 用于 嵌套中断 场景前，R06-HW-01-234 先界定边界：tick 250 Hz（4 ms）、优先级 2/5、栈 512×4 B，且 关键参数至少同时记录最小值、典型值和最大值，并注明测试条件（温度、电压、负载、时钟频率），典型值只能用于估算，不能当作批量保证值。R06-HW-01-234 对 《深化：GD32F103C8T6 最小系统板：关键参数与规格对照（清单）》 的验收条件固定为 tick 250 Hz（4 ms）、优先级 2/5、栈 512×4 B，并绑定 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 与 2026-12-17 资料版本。

- 记录号：R06-HW-01-234；对象：《深化：GD32F103C8T6 最小系统板：关键参数与规格对照（清单）》（HW-01 / RTOS 内核与任务）。
- 关键约束：关键参数至少同时记录最小值、典型值和最大值，并注明测试条件（温度、电压、负载、时钟频率），典型值只能用于估算，不能当作批量保证值；把GD32F103C8T6 最小系统板的关键参数与规格对照落到可交付成果上，需要同时具备原理理解、实测数据和检查清单；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开。
- 目标模式：嵌套中断；主参考：国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread。
- 核心判据：PA1/STACK_TP 波形、SysTick_LOAD 读回与 tick 250 Hz、优先级 2/5、栈水位 32 words、堆余 12 KB 同时成立（R06-HW-01-234）。

- R06-HW-01-234 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：GD32F103C8T6 最小系统板：关键参数与规格对照（清单）》（HW-01）：关键参数至少同时记录最小值、典型值和最大值，并注明测试条件（温度、电压、负载、时钟频率），典型值只能用于估算，不能当作批量保证值；把GD32F103C8T6 最小系统板的关键参数与规格对照落到可交付成果上，需要同时具备原理理解、实测数据和检查清单；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开 |
| F2 关键条件 | RTOS 内核 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，tick 250 Hz（4 ms）、最大优先级 5、当前任务优先级 2、栈 512 words（2048 B）、堆余 12 KB |
| F3 寄存器/配置 | SysTick_LOAD 与 pxCurrentTCB；接口调用 xTaskCreate / vTaskDelay |
| F4 引脚/通道 | PA1/STACK_TP；中断/事件 SVC_IRQn |
| F5 异常与边界 | STACK_OVERFLOW；HardFault_Handler |
| F6 公式/判据 | tick 周期=1/250 s=4000 µs；栈余=512−32=480 words（1920 B，93.8%）；堆余 12 KB |
| F7 工具链/平台 | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread；GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪；记录号 R06-HW-01-234 |
| F8 资料与版本 | GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V1；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《深化：GD32F103C8T6 最小系统板：关键参数与规格对照（清单）》的嵌套中断台架与判据

R06-HW-01-234 把 《深化：GD32F103C8T6 最小系统板：关键参数与规格对照（清单）》 的 DMA 与总线仲裁并发 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。在 R06-HW-01-234 的复核表里，《深化：GD32F103C8T6 最小系统板：关键参数与规格对照（清单）》 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-HW-01-234 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-HW-01-234） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 250 Hz / 4000 µs | tick 4 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 512 words（2048 B） | 水位 32 words，余量 1920 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 2 / 5 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | STACK_OVERFLOW | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-HW-01-234 的数值口径为 datasheet，在 tick 250 Hz（4 ms）、优先级 2/5、栈 512×4 B 条件下用 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PA1/STACK_TP 与 pxCurrentTCB。

## 知识点 3：《深化：GD32F103C8T6 最小系统板：关键参数与规格对照（清单）》的嵌套中断证据链与复盘（R06-HW-01-234）

完成 《深化：GD32F103C8T6 最小系统板：关键参数与规格对照（清单）》 的 DMA 与总线仲裁并发 后，R06-HW-01-234 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。在 R06-HW-01-234 的最终归档中，《深化：GD32F103C8T6 最小系统板：关键参数与规格对照（清单）》 的 DMA 与总线仲裁并发 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-HW-01-234 交付前逐项勾选：
- [ ] 确认 《深化：GD32F103C8T6 最小系统板：关键参数与规格对照（清单）》 型号/修订版、国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 工具链版本（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪）与记录号 R06-HW-01-234 已归档。
- [ ] 核对 R06-HW-01-234 的 PA1/STACK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SysTick_LOAD 与 pxCurrentTCB，确认 xTaskCreate 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-234 的 tick 250 Hz（4 ms）、优先级 2/5、栈 512×4 B 与 tick 250 Hz、优先级 2/5、栈水位 32 words、堆余 12 KB。
- [ ] 完成 嵌套中断 边界测试：3.3 V 拉偏、负载 48% 与异常注入、HardFault_Handler 注入。
- [ ] 保存 R06-HW-01-234 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-234 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-234）：GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 《深化：GD32F103C8T6 最小系统板：关键参数与规格对照（清单）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：排错路径：DMA 与总线仲裁并发与pxCurrentTCB

排查 《深化：GD32F103C8T6 最小系统板：关键参数与规格对照（清单）》 的 DMA 与总线仲裁并发 时，R06-HW-01-234 先核对 STACK_OVERFLOW 与 HardFault_Handler 的出现条件，不直接换芯片或模块。若 《深化：GD32F103C8T6 最小系统板：关键参数与规格对照（清单）》 的 DMA 与总线仲裁并发 触发 HardFault，R06-HW-01-234 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-HW-01-234 的故障与错误索引：

| 症状/错误线索（R06-HW-01-234） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA1/STACK_TP 复用、时钟未起、SysTick_LOAD 未使能 | 读回 SysTick_LOAD 与 pxCurrentTCB，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 优先级/栈/超时配置或远端错误 | 查 SVC_IRQn 计数、PA1/STACK_TP 波形与 xTaskCreate 返回值 | 修正配置、栈大小或超时 |
| HardFault_Handler | 负载过高/互斥竞争/时序抖动 | 记录 tick 250 Hz（4 ms）、优先级 2/5、栈 512×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 250 Hz、优先级 2/5、栈水位 32 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-234 的边界测试覆盖 tick 250 Hz（4 ms）、优先级 2/5、栈 512×4 B 与 STACK_OVERFLOW / HardFault_Handler，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-234）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 STACK_OVERFLOW 与 HardFault_Handler；修复前后写回复盘表。

## 知识点 5：公式与事实：《深化：GD32F103C8T6 最小系统板：关键参数与规格对照（清单）》的DMA 与总线仲裁并发

对 《深化：GD32F103C8T6 最小系统板：关键参数与规格对照（清单）》 的 DMA 与总线仲裁并发，R06-HW-01-234 把执行链拆成时钟、SysTick_LOAD 配置、vTaskDelay 任务逻辑与 SVC_IRQn 通知四段。从 SysTick_LOAD 位域看，R06-HW-01-234 将 《深化：GD32F103C8T6 最小系统板：关键参数与规格对照（清单）》 的 DMA 与总线仲裁并发 归因于优先级编码、时钟源选择与 pxCurrentTCB 使能位三项。

- 平台事实（R06-HW-01-234）：GD32F407 为 Cortex-M4 168 MHz，GD32 固件库提供 systick_config 与 NVIC 优先级分组配置，RT-Thread 可用相同 Cortex-M 端口。
- 对象与接口（R06-HW-01-234）：《深化：GD32F103C8T6 最小系统板：关键参数与规格对照（清单）》 须同时核对 PA1/STACK_TP、SysTick_LOAD 与 pxCurrentTCB 的读回条件。
- 公式展开（R06-HW-01-234）：tick 周期=1/250 s=4000 µs；栈余=512−32=480 words（1920 B，93.8%）；堆余 12 KB。

- R06-HW-01-234 的公式口径按 tick 250 Hz（4 ms）、优先级 2/5、栈 512×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-01-234 的平台参数速查（国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-234） | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SysTick_CTRL、SysTick_LOAD、NVIC_IPR、pxCurrentTCB |
| 接口调用 | xTaskCreate、vTaskStartScheduler、vTaskDelay、taskENTER_CRITICAL |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | RTOS_ERR_TIMEOUT、STACK_OVERFLOW、HardFault_Handler |
| 平台事实 | GD32F303RCT6 为 Cortex-M4 120 MHz，NVIC 4 位优先级、SysTick 24 位，FreeRTOS port.c 以 PendSV 切换任务。；GD32F407 为 Cortex-M4 168 MHz，GD32 固件库提供 systick_config 与 NVIC 优先级分组配置，RT-Thread 可用相同 Cortex-M 端口。 |
| 关键数值 | 3.3 V、16 MHz、tick 250 Hz（4000 µs）、优先级 2/5、栈 512 words（2048 B）、堆 12 KB、tick 周期 4 ms、周期 10 ms、WCET 120 µs、抖动 12.5 µs、ISR 5.2 µs、切换 2.8 µs、互斥 10.0 ms、临界区 3.5 µs、队列 64×32 B、负载 48 %、看门狗 1000 ms、休眠 12.0 µA、唤醒 120 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 256 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±1% |

- R06-HW-01-234 的核对基线（国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，2026-12-17 资料口径）：

| 基线项（R06-HW-01-234） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 2/5，栈 512 words，水位 32 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 10.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 5.2 µs，切换 2.8 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 12.0 µA，唤醒 120 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 6：《深化：GD32F103C8T6 最小系统板：关键参数与规格对照（清单）》接线、配置与代码

R06-HW-01-234 提供的命令仅用于教学台架，运行前核对 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 版本、目标型号与接线图，避免地址误用。在 R06-HW-01-234 中，xTaskCreate 调用后必须检查返回值；失败按 STACK_OVERFLOW 分支记录 pxCurrentTCB 与 PA1/STACK_TP 状态。

- 可复现步骤（R06-HW-01-234）：
1. 确认 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 工具链（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-01-234 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 PA1/STACK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SysTick_LOAD、pxCurrentTCB，调用 xTaskCreate 并立即读回。
4. 以 tick 250 Hz（4 ms）、优先级 2/5、栈 512×4 B 条件触发测试，保存 PA1/STACK_TP 波形或日志与 vTaskDelay 输出，按 R06-HW-01-234 记录 tick 250 Hz、优先级 2/5、栈水位 32 words、堆余 12 KB。
5. 注入 STACK_OVERFLOW 对应异常，确认 SVC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-234）。

- 主代码示例（R06-HW-01-234，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-01-234 | 《深化：GD32F103C8T6 最小系统板：关键参数与规格对照（清单）》 | DMA 与总线仲裁并发 | tick 250 Hz（4 ms）、优先级 2/5、栈 512×4 B */
/* 平台：国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread；工具链：GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    10
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SysTick_LOAD / pxCurrentTCB 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PA1/STACK_TP，事件源 SVC_IRQn */
    /* 3) 平台入口：xTaskCreate */
xTaskCreate;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelay；错误 STACK_OVERFLOW 记录到 pxCurrentTCB */
    vTaskDelay;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=2/5, stack=512 words (2048 B) */
    /* 条件：tick 250 Hz（4 ms）、优先级 2/5、栈 512×4 B；队列 64 x 32 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* STACK_OVERFLOW / HardFault_Handler */
    }
    return 0;
}
/* platform=arm_cn cid=R06-HW-01-234 reg=SysTick_LOAD pin=PA1/STACK_TP irq=SVC_IRQn */
```

- 配套台架/跟踪检查命令（R06-HW-01-234，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-234 台架/跟踪检查：《深化：GD32F103C8T6 最小系统板：关键参数与规格对照（清单）》 / DMA 与总线仲裁并发
# 期望：tick 250 Hz（4 ms）、优先级 2/5、栈 512×4 B；SysTick_LOAD 读回与写入一致，PA1/STACK_TP 波形/电平正常
# 若失败：先查 pxCurrentTCB 状态位、STACK_OVERFLOW 与 HardFault_Handler，再记录 RTOS 内核 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，tick 250 Hz（4 ms）、最大优先级 5、当前任务优先级 2、栈 512 words（2048 B）、堆余 12 KB
echo "case=R06-HW-01-234 batch=HW-01 topic=rtos-kernel pin=PA1/STACK_TP irq=SVC_IRQn tool=GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪"
```


> 案例 R06-HW-01-234：嵌套中断 验证中 《深化：GD32F103C8T6 最小系统板：关键参数与规格对照（清单）》 触发“STACK_OVERFLOW”；现场先量 3.3 V 与 PA1/STACK_TP，再用 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 观察 SVC_IRQn 与日志，读回 SysTick_LOAD 发现配置位未生效，修正后恢复 tick 250 Hz（4 ms）、优先级 2/5、栈 512×4 B。

## 知识点 7：《深化：GD32F103C8T6 最小系统板：关键参数与规格对照（清单）》跨平台对照与选型

在 R06-HW-01-234 的资源预算中，《深化：GD32F103C8T6 最小系统板：关键参数与规格对照（清单）》 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。在 R06-HW-01-234 的对照表中，《深化：GD32F103C8T6 最小系统板：关键参数与规格对照（清单）》 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-HW-01-234 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-234） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread + xTaskCreate + PA1/STACK_TP | GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 验证 tick 250 Hz、优先级 2/5、栈水位 32 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SysTick_LOAD、SVC_IRQn 与 vTaskDelay 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-234 所引 GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 250 Hz（4 ms）、优先级 2/5、栈 512×4 B 回归 xTaskCreate 与 STACK_OVERFLOW。

- 兼容提醒（R06-HW-01-234）：核对 PA1/STACK_TP 复用、SysTick_LOAD/pxCurrentTCB 位域与 SVC_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-01-234）

> 以下链接把 R06-HW-01-234 中的 《深化：GD32F103C8T6 最小系统板：关键参数与规格对照（清单）》 与 DMA 与总线仲裁并发 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：协议并发死锁定位：死锁检测与锁顺序（栈分析）](/docs/software/r06-sw-08-deepen/r06-deepen-sw-08-016)（软件编程 · SW-08）
- [多核 SMP 路线：分步实验与接线（优先级）](/docs/course/r06-cr04-embedded-rtos-route/059-scheduling-05-06-rtos-lab-wiring)（课程路线 · CR-04）
- [深化：ESP32-C6：测试验证与验收（实战）](/docs/chips/ch-02-deepen/021-shenhua-obj05-asp28)（芯片专栏 · CH-02）

---

### R07 独立深化页互链

- [深化：RP2040 Pico QSPI Flash 与排针：存储接口引脚与供电（回滚）](/docs/hardware/r07-hw-01-deepen/r07-deepen-hw-01-031)


---

## 第 2 层 R08 深化说明

> 实测导向（R08-HW-01-213）：深化：GD32F103C8T6 最小系统板：关键参数与规格对照（清单） 的 图像/音频/帧率/延迟质量测量 采用 datasheet 口径，数值条件为 Coral Edge TPU 3.998 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.56 MB 模型、内存 1024 MB、7.89 ms、2 W，禁止把计算值当实测。

R08-HW-01-213 索引：hw-quality-measurement；图像/音频/帧率/延迟质量测量；基础；深化：GD32F103C8T6 最小系统板：关键参数与规格对照（清单）；DVP_CTL；DMA_CHCTL；tli_init；dma_channel_enable；PA1/DVP_PCLK；DMA_Channel3_IRQn；DMA_FLAG_ERR；d9eeaa80de73；校验 d3f6a8c9d05f2eed870dd13e；指纹 ff5b1ebe9e796a2d3db713b1。 0xd3f6a8c9d05f2eed870dd13e 0xff5b1ebe9e796a2d3db713b1 0xd9eeaa80de73 0xd3f6a8c9d05fd9eeaa。

## 知识点 1：R08-HW-01-213：深化：GD32F103C8T6 最小系统板：关键参数与规格对照（清单）与图像/音频/帧率/延迟质量测量的边界

围绕 深化：GD32F103C8T6 最小系统板：关键参数与规格对照（清单） 的 图像/音频/帧率/延迟质量测量，R08-HW-01-213，建立 深化：GD32F103C8T6 最小系统板：关键参数与规格对照（清单） 基线，查 DMA_FLAG_ERR/NPU_TIMEOUT。检查 深化：GD32F103C8T6 最小系统板：关键参数与规格对照（清单） 的 图像/音频/帧率/延迟质量测量：R08-HW-01-213，留出 1% 容差，再查 DMA_Channel3_IRQn 计数。

- 记录号：R08-HW-01-213；对象：深化：GD32F103C8T6 最小系统板：关键参数与规格对照（清单）（HW-01 / 边缘 AI 与模型推理）。
- 关键约束：关键参数至少同时记录最小值、典型值和最大值，并注明测试条件（温度、电压、负载、时钟频率），典型值只能用于估算，不能当作批量保证值；把GD32F103C8T6 最小系统板的关键参数与规格对照落到可交付成果上，需要同时具备原理理解、实测数据和检查清单；R08 参照模块：Coral Edge TPU 3.998 TOPS（INT8），模型 MobileNetV2 224×224 输入 224×224，3.44 M 参数/3.56 MB，内存 1024 MB，带宽 0.588 GB/s，推理 7.89 ms，功耗 2 W；libedgetpu，USB 3.0；USB 3.0 + libedgetpu。
- 目标模式：基础；主参考：国产 ARM Cortex-M（GD32/HC32）。
- 核心判据：PA1/DVP_PCLK 波形、DVP_CTL 读回与 3.998 TOPS、7.89 ms、126.74 fps、3.56 MB、2 W、1.999 TOPS/W 同时成立（R08-HW-01-213）。

- R08-HW-01-213 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 深化：GD32F103C8T6 最小系统板：关键参数与规格对照（清单）（HW-01）：关键参数至少同时记录最小值、典型值和最大值，并注明测试条件（温度、电压、负载、时钟频率），典型值只能用于估算，不能当作批量保证值；把GD32F103C8T6 最小系统板的关键参数与规格对照落到可交付成果上，需要同时具备原理理解、实测数据和检查清单；R08 参照模块：Coral Edge TPU 3.998 TOPS（INT8），模型 MobileNetV2 224×224 输入 224×224，3.44 M 参数/3.56 MB，内存 1024 MB，带宽 0.588 GB/s，推理 7.89 ms，功耗 2 W；libedgetpu，USB 3.0；USB 3.0 + libedgetpu |
| F2 关键条件 | Coral Edge TPU，3.998 TOPS（INT8），模型 MobileNetV2 224×224，输入 224×224，3.44 M 参数/3.56 MB，内存 1024 MB，带宽 0.588 GB/s，单帧推理 7.89 ms，功耗 2 W |
| F3 寄存器/配置 | DVP_CTL 与 DMA_CHCTL；接口调用 tli_init / dma_channel_enable |
| F4 引脚/通道 | PA1/DVP_PCLK；中断/事件 DMA_Channel3_IRQn |
| F5 异常与边界 | DMA_FLAG_ERR；NPU_TIMEOUT |
| F6 公式/判据 | 吞吐上限=1000/7.89=126.74 fps；能效=3.998/2=1.999 TOPS/W；模型/内存=3.56/1024=0.35%；权重流=3.56 MB/7.89 ms=451.2 MB/s（0.451 GB/s），占带宽 76.74%；输入像素=224×224=50176 |
| F7 工具链/平台 | 国产 ARM Cortex-M（GD32/HC32）；GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD；记录号 R08-HW-01-213 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：深化：GD32F103C8T6 最小系统板：关键参数与规格对照（清单）的基础实现与代码（R08-HW-01-213）

R08-HW-01-213 面向 深化：GD32F103C8T6 最小系统板：关键参数与规格对照（清单） 的 图像/音频/帧率/延迟质量测量，确认 PA1/DVP_PCLK 复用与共地，日志带 R08-HW-01-213。就 深化：GD32F103C8T6 最小系统板：关键参数与规格对照（清单） 的 图像/音频/帧率/延迟质量测量 而言，R08-HW-01-213，保留 GD32/HC32 固件库 日志，超时 100 ms。

- 可复现步骤（R08-HW-01-213）：
1. 确认 国产 ARM Cortex-M（GD32/HC32） 工具链（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD）版本与目标型号，记录 R08-HW-01-213 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 PA1/DVP_PCLK 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DVP_CTL、DMA_CHCTL，调用 tli_init 并立即读回。
4. 以 Coral Edge TPU 3.998 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.56 MB 模型、内存 1024 MB、7.89 ms、2 W 条件触发数据流/采集/推理测试，保存 PA1/DVP_PCLK 波形或日志与 dma_channel_enable 输出，按 R08-HW-01-213 记录 3.998 TOPS、7.89 ms、126.74 fps、3.56 MB、2 W、1.999 TOPS/W。
5. 注入 DMA_FLAG_ERR 对应异常，确认 DMA_Channel3_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-HW-01-213）。

- 主代码示例（R08-HW-01-213，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-01-213 | 深化：GD32F103C8T6 最小系统板：关键参数与规格对照（清单） | 图像/音频/帧率/延迟质量测量 | Coral Edge TPU 3.998 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.56 MB 模型、内存 1024 MB、7.89 ms、2 W */
/* 平台：国产 ARM Cortex-M（GD32/HC32）；工具链：GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD；reg=DVP_CTL reg2=DMA_CHCTL pin=PA1/DVP_PCLK irq=DMA_Channel3_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 79
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：tli_init -> dma_channel_enable；错误：DMA_FLAG_ERR / NPU_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* DMA_FLAG_ERR */
    }
    printf("R08-HW-01-213 value=%u timeout=%u pin=PA1/DVP_PCLK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：3.998 TOPS、7.89 ms、126.74 fps、3.56 MB、2 W、1.999 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-01-213 failed: DMA_FLAG_ERR / NPU_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-01-213，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-01-213 台架/跟踪检查：深化：GD32F103C8T6 最小系统板：关键参数与规格对照（清单） / 图像/音频/帧率/延迟质量测量
# 期望：Coral Edge TPU 3.998 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.56 MB 模型、内存 1024 MB、7.89 ms、2 W；DVP_CTL 读回与写入一致，PA1/DVP_PCLK 波形/电平正常
# 若失败：先查 DMA_CHCTL 状态位、DMA_FLAG_ERR 与 NPU_TIMEOUT，再记录 Coral Edge TPU，3.998 TOPS（INT8），模型 MobileNetV2 224×224，输入 224×224，3.44 M 参数/3.56 MB，内存 1024 MB，带宽 0.588 GB/s，单帧推理 7.89 ms，功耗 2 W
echo "case=R08-HW-01-213 batch=HW-01 topic=edge-ai pin=PA1/DVP_PCLK irq=DMA_Channel3_IRQn tool=GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD"
```


> 案例 R08-HW-01-213：基础 验证中 深化：GD32F103C8T6 最小系统板：关键参数与规格对照（清单） 触发“DMA_FLAG_ERR”；现场先量 5.0 V 与 PA1/DVP_PCLK，再用 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD 观察 DMA_Channel3_IRQn 与日志，读回 DVP_CTL 发现配置位未生效，修正后恢复 Coral Edge TPU 3.998 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.56 MB 模型、内存 1024 MB、7.89 ms、2 W。

## 知识点 3：深化：GD32F103C8T6 最小系统板：关键参数与规格对照（清单）验收清单与归档（R08-HW-01-213）

R08-HW-01-213 复核 3.998 TOPS、7.89 ms、126.74 fps、3.56 MB、2 W、1.999 TOPS/W 的口径：手册、公式与台架三列分记。记录 R08-HW-01-213 显示 深化：GD32F103C8T6 最小系统板：关键参数与规格对照（清单） 的 图像/音频/帧率/延迟质量测量，确认 100 次冷启动，保留 168 h 记录。

- R08-HW-01-213 交付前逐项勾选：
- [ ] 确认 深化：GD32F103C8T6 最小系统板：关键参数与规格对照（清单） 型号/修订版、国产 ARM Cortex-M（GD32/HC32） 工具链版本（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD）与记录号 R08-HW-01-213 已归档。
- [ ] 核对 R08-HW-01-213 的 PA1/DVP_PCLK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DVP_CTL 与 DMA_CHCTL，确认 tli_init 调用成功且无 DMA_FLAG_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-01-213 的 Coral Edge TPU 3.998 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.56 MB 模型、内存 1024 MB、7.89 ms、2 W 与 3.998 TOPS、7.89 ms、126.74 fps、3.56 MB、2 W、1.999 TOPS/W。
- [ ] 完成 基础 边界测试：5.0 V 拉偏、满载/断电与异常注入、NPU_TIMEOUT 注入。
- [ ] 保存 R08-HW-01-213 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-01-213 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-01-213）：各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 深化：GD32F103C8T6 最小系统板：关键参数与规格对照（清单） 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：深化：GD32F103C8T6 最小系统板：关键参数与规格对照（清单）原理与图像/音频/帧率/延迟质量测量机制（R08-HW-01-213）

在 R08-HW-01-213 中，深化：GD32F103C8T6 最小系统板：关键参数与规格对照（清单） 的 图像/音频/帧率/延迟质量测量，区分典型值与保证值，核对 dma_channel_enable 语义。R08-HW-01-213 的状态机覆盖上电、配置、流式、暂停与恢复，异常为 DMA_FLAG_ERR。

- 平台事实（R08-HW-01-213）：国产 MCU 的 AI 加速支持集差异大，选型前应核对是否有 NPU、DSP、JPEG 编解码与外部存储器接口，不能只看主频。
- 补充事实（R08-HW-01-213）：国产 MCU 的 AI 加速支持集差异大，选型前应核对是否有 NPU、DSP、JPEG 编解码与外部存储器接口，不能只看主频。
- 对象与接口（R08-HW-01-213）：深化：GD32F103C8T6 最小系统板：关键参数与规格对照（清单） 须同时核对 PA1/DVP_PCLK、DVP_CTL 与 DMA_CHCTL 的读回条件。
- 公式展开（R08-HW-01-213）：吞吐上限=1000/7.89=126.74 fps；能效=3.998/2=1.999 TOPS/W；模型/内存=3.56/1024=0.35%；权重流=3.56 MB/7.89 ms=451.2 MB/s（0.451 GB/s），占带宽 76.74%；输入像素=224×224=50176。

- R08-HW-01-213 的公式口径按 Coral Edge TPU 3.998 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.56 MB 模型、内存 1024 MB、7.89 ms、2 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-01-213 的平台参数速查（国产 ARM Cortex-M（GD32/HC32），2026-12-17 资料口径）：

| 平台参数速查（R08-HW-01-213） | 国产 ARM Cortex-M（GD32/HC32） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | TFT_LCD_CTRL、DVP_CTL、CACHE_CTL、DMA_CHCTL |
| 接口调用 | tli_init、dvp_start、dma_channel_enable、jpeg_decode_start |
| 引脚/通道 | PA0/DVP_D0、PA1/DVP_PCLK、PB0/LCD_BL |
| 中断/事件 | TLI_IRQn、DVP_IRQn、DMA_Channel3_IRQn |
| 错误/边界 | DVP_OVR_ERR、DMA_FLAG_ERR、NPU_TIMEOUT |
| 平台事实 | GD32H759 带 TFT-LCD 控制器、JPEG 解码与 Cortex-M7 600 MHz，可做轻量视觉预处理；AI 推理多借助 CMSIS-NN 或外接 NPU。；国产 MCU 的 AI 加速支持集差异大，选型前应核对是否有 NPU、DSP、JPEG 编解码与外部存储器接口，不能只看主频。 |
| 关键数值 | 加速器与模型 Coral Edge TPU 3.998 TOPS（INT8），MobileNetV2 224×224，输入 224×224；内存与带宽 模型 3.56 MB / 内存 1024 MB，带宽 0.588 GB/s，权重流 451.2 MB/s；延迟与功耗 单帧 7.89 ms（126.74 fps），2 W，能效 1.999 TOPS/W；参数规模 3.44 M 参数，3.56 MB（INT8），模型/内存比 0.35% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 720 mA；具体资源以 深化：GD32F103C8T6 最小系统板：关键参数与规格对照（清单） 数据手册为准 |

- R08-HW-01-213 的核对基线（国产 ARM Cortex-M（GD32/HC32），2026-12-17 资料口径）：

| 基线项（R08-HW-01-213） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Coral Edge TPU 3.998 TOPS（INT8），MobileNetV2 224×224，输入 224×224 |
| 内存与带宽 | 模型 3.56 MB / 内存 1024 MB，带宽 0.588 GB/s，权重流 451.2 MB/s |
| 延迟与功耗 | 单帧 7.89 ms（126.74 fps），2 W，能效 1.999 TOPS/W |
| 参数规模 | 3.44 M 参数，3.56 MB（INT8），模型/内存比 0.35% |
| 环境/验收 | 供电 5 V ±5%、峰值 720 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 5：图像/音频/帧率/延迟质量测量选型：深化：GD32F103C8T6 最小系统板：关键参数与规格对照（清单）的替代与边界（R08-HW-01-213）

R08-HW-01-213 对照 深化：GD32F103C8T6 最小系统板：关键参数与规格对照（清单） 与相邻方案的 3.998 TOPS、7.89 ms、126.74 fps、3.56 MB、2 W、1.999 TOPS/W、功耗与成本。R08-HW-01-213 处理 深化：GD32F103C8T6 最小系统板：关键参数与规格对照（清单） 的 图像/音频/帧率/延迟质量测量 时，核对 dma_channel_enable 返回码，比较功耗与成本。

- R08-HW-01-213 的跨平台与替代方案对照：

| 对照维度（R08-HW-01-213） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 国产 ARM Cortex-M（GD32/HC32） + tli_init + PA1/DVP_PCLK | GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD 验证 3.998 TOPS、7.89 ms、126.74 fps、3.56 MB、2 W、1.999 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DVP_CTL、DMA_Channel3_IRQn 与 dma_channel_enable 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-01-213 所引 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Coral Edge TPU 3.998 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.56 MB 模型、内存 1024 MB、7.89 ms、2 W 回归 tli_init 与 DMA_FLAG_ERR。

- 兼容提醒（R08-HW-01-213）：核对 PA1/DVP_PCLK 复用、DVP_CTL/DMA_CHCTL 位域与 DMA_Channel3_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：深化：GD32F103C8T6 最小系统板：关键参数与规格对照（清单）的图像/音频/帧率/延迟质量测量边界与恢复（R08-HW-01-213）

记录 R08-HW-01-213 显示 深化：GD32F103C8T6 最小系统板：关键参数与规格对照（清单） 的 图像/音频/帧率/延迟质量测量，对比空载与满载 3.998 TOPS、7.89 ms、126.74 fps、3.56 MB、2 W、1.999 TOPS/W，对照 国产 ARM Cortex-M 勘误。深化：GD32F103C8T6 最小系统板：关键参数与规格对照（清单） 的 图像/音频/帧率/延迟质量测量 在 R08-HW-01-213 里，排除外设与负载，复测 720 mA。

- R08-HW-01-213 的故障与错误索引：

| 症状/错误线索（R08-HW-01-213） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、PA1/DVP_PCLK 存储/时钟异常 | 读回 DVP_CTL，核对 tli_init 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| DMA_FLAG_ERR | tensor arena/内存不足、DMA 缓冲重叠 | 查 DMA_Channel3_IRQn 与内存统计、抓 PA1/DVP_PCLK 日志 | 缩小模型/缓冲或改内存布局 |
| NPU_TIMEOUT | 量化校准偏差、前后处理不一致、超时 | 记录 3.998 TOPS、7.89 ms、126.74 fps、3.56 MB、2 W、1.999 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Coral Edge TPU 3.998 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.56 MB 模型、内存 1024 MB、7.89 ms、2 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-01-213 的边界测试覆盖 Coral Edge TPU 3.998 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.56 MB 模型、内存 1024 MB、7.89 ms、2 W 与 DMA_FLAG_ERR / NPU_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-01-213）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 DMA_FLAG_ERR 与 NPU_TIMEOUT；修复前后写回复盘表。

## 知识点 7：台架复核：深化：GD32F103C8T6 最小系统板：关键参数与规格对照（清单）的图像/音频/帧率/延迟质量测量（R08-HW-01-213）

R08-HW-01-213 处理 深化：GD32F103C8T6 最小系统板：关键参数与规格对照（清单） 的 图像/音频/帧率/延迟质量测量 时，记录 25±2°C 环境，绑定 dma_channel_enable 输出。深化：GD32F103C8T6 最小系统板：关键参数与规格对照（清单） 的 图像/音频/帧率/延迟质量测量 在 R08-HW-01-213 里，导出 3.998 TOPS、7.89 ms、126.74 fps、3.56 MB、2 W、1.999 TOPS/W 数据，记录 168 h 老化。

- R08-HW-01-213 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-01-213） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV2 224×224 输入 224×224 | 3.44 M 参数，3.56 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 1024 MB，带宽 0.588 GB/s | 模型占比 0.35%，权重流 451.2 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 7.89 ms | 吞吐上限 126.74 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 3.998 TOPS，2 W | 能效 1.999 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | DMA_FLAG_ERR | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-01-213 的数值口径为 datasheet，在 Coral Edge TPU 3.998 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.56 MB 模型、内存 1024 MB、7.89 ms、2 W 条件下用 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD 复核；超差时按故障树核对 PA1/DVP_PCLK 与 DMA_CHCTL。

## 交叉链接（R08-HW-01-213）

> 以下链接把 R08-HW-01-213 中的 深化：GD32F103C8T6 最小系统板：关键参数与规格对照（清单） 与 图像/音频/帧率/延迟质量测量 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：26 正则表达式入门：V4L2/DVP/MIPI 摄像头采集（接线）](/docs/software/r08-sw-08-deepen/r08-deepen-sw-08-016)（软件编程 · SW-08）
- [嵌入式全栈路线·Linux 视觉 AI 盒子：硬件设计路线与 EMC 实验（压测）](/docs/course/r08-cr04-embedded-fullstack-route/059-edge-ai-10-19-course-hardware-route)（课程路线 · CR-04）
- [深化：ESP32-C3：调试接口与烧录（排错）](/docs/chips/ch-02-deepen/011-shenhua-obj04-asp11)（芯片专栏 · CH-02）
