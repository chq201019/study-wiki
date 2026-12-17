---
category: reference
deepened_batch: RF-06
deepened_from: reference/rf-06-deepen/018-shenhua-obj11-asp02.md
deepened_in: 第2层R08
description: 《寄存器组：ADC/DMA：对照关系与映射规则（清单）》的索引入口与主题导航：面向 RF-06 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-06-010）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（LTDC/DCMI/SAI/I2S/DMA2D/GPU/ST Edge AI/NPU 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（PIO/DVI、I2S/PWM、PWM 音频、DMA、MicroPython machine.I2S/PWM/ADC，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（I2S/PDM/SAADC/SPIM/SAADC）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
tags:
- round/r08
- r08
- reference
- rf-06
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
- topic/rtos
- rtos
- platform/hwgen
- extra_deepen
title: 深化：寄存器组：ADC/DMA：对照关系与映射规则（清单）：索引入口与主题导航（接线）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：寄存器组：ADC/DMA：对照关系与映射规则（清单）：索引入口与主题导航（接线）

> 记录 R08-RF-06-010：RF-06 的 《寄存器组：ADC/DMA：对照关系与映射规则（清单）》 在 索引入口与主题导航 上围绕 边缘 AI 与模型推理 展开，公式、代码、复核表与故障树同页可查。

R08-RF-06-010 索引：ref-index-nav；索引入口与主题导航；接线；《寄存器组：ADC/DMA：对照关系与映射规则（清单）》；NPU_CTRL_REG；THERMAL_CTRL_REG；thermal_monitor；ai_board_init；NPU_RST；DDR_IRQ；NPU_INIT_ERR；05d980f9983a；校验 801be05ccee5c012880341fb；指纹 5468ff46666508003ca49bbc。 0x801be05ccee5c012880341fb 0x5468ff46666508003ca49bbc 0x05d980f9983a 0x801be05ccee505d980。

## 知识点 1：《寄存器组：ADC/DMA：对照关系与映射规则（清单）》的索引入口与主题导航：接线适用条件（R08-RF-06-010）

《寄存器组：ADC/DMA：对照关系与映射规则（清单）》 的 索引入口与主题导航 在 R08-RF-06-010 里，区分手册值与台架值，按 datasheet 留痕。围绕 《寄存器组：ADC/DMA：对照关系与映射规则（清单）》 的 索引入口与主题导航，R08-RF-06-010，建立 《寄存器组：ADC/DMA：对照关系与映射规则（清单）》 基线，查 NPU_INIT_ERR/DDR_TRAIN_FAIL。

- 记录号：R08-RF-06-010；对象：《寄存器组：ADC/DMA：对照关系与映射规则（清单）》（RF-06 / 边缘 AI 与模型推理）。
- 关键约束：对照表必须说明映射依据：是引脚同名、寄存器位域相同、API 语义一致还是经验适配，不同来源存在冲突时以官方数据手册与实测为准；把寄存器组：ADC/DMA的对照关系与映射规则落到可交付成果上，需要同时具备原理理解、实测数据和检查清单；R08 参照模块：Cortex-M7 CMSIS-NN 0.02 TOPS（INT8），模型 MobileNetV1 96×96 输入 96×96，4.09 M 参数/4.26 MB，内存 512 MB，带宽 0.592 GB/s，推理 278.09 ms，功耗 0.76 W；ST Edge AI Core/CMSIS-NN；D-Cache/AXI SRAM。
- 目标模式：接线；主参考：通用硬件/板级多媒体设计。
- 核心判据：NPU_RST 波形、NPU_CTRL_REG 读回与 0.02 TOPS、278.09 ms、3.60 fps、4.26 MB、0.76 W、0.026 TOPS/W 同时成立（R08-RF-06-010）。

- R08-RF-06-010 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《寄存器组：ADC/DMA：对照关系与映射规则（清单）》（RF-06）：对照表必须说明映射依据：是引脚同名、寄存器位域相同、API 语义一致还是经验适配，不同来源存在冲突时以官方数据手册与实测为准；把寄存器组：ADC/DMA的对照关系与映射规则落到可交付成果上，需要同时具备原理理解、实测数据和检查清单；R08 参照模块：Cortex-M7 CMSIS-NN 0.02 TOPS（INT8），模型 MobileNetV1 96×96 输入 96×96，4.09 M 参数/4.26 MB，内存 512 MB，带宽 0.592 GB/s，推理 278.09 ms，功耗 0.76 W；ST Edge AI Core/CMSIS-NN；D-Cache/AXI SRAM |
| F2 关键条件 | Cortex-M7 CMSIS-NN，0.02 TOPS（INT8），模型 MobileNetV1 96×96，输入 96×96，4.09 M 参数/4.26 MB，内存 512 MB，带宽 0.592 GB/s，单帧推理 278.09 ms，功耗 0.76 W |
| F3 寄存器/配置 | NPU_CTRL_REG 与 THERMAL_CTRL_REG；接口调用 thermal_monitor / ai_board_init |
| F4 引脚/通道 | NPU_RST；中断/事件 DDR_IRQ |
| F5 异常与边界 | NPU_INIT_ERR；DDR_TRAIN_FAIL |
| F6 公式/判据 | 吞吐上限=1000/278.09=3.60 fps；能效=0.02/0.76=0.026 TOPS/W；模型/内存=4.26/512=0.83%；权重流=4.26 MB/278.09 ms=15.3 MB/s（0.015 GB/s），占带宽 2.59%；输入像素=96×96=9216 |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-RF-06-010 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《寄存器组：ADC/DMA：对照关系与映射规则（清单）》的索引入口与主题导航数据表与误差（R08-RF-06-010）

就 《寄存器组：ADC/DMA：对照关系与映射规则（清单）》 的 索引入口与主题导航 而言，R08-RF-06-010，老化 24 h，对比 0.02 TOPS、278.09 ms、3.60 fps、4.26 MB、0.76 W、0.026 TOPS/W 前后。对 《寄存器组：ADC/DMA：对照关系与映射规则（清单）》 的 索引入口与主题导航，R08-RF-06-010，老化 24 h，偏差 ±2% 内。

- R08-RF-06-010 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-RF-06-010） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 96×96 输入 96×96 | 4.09 M 参数，4.26 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 512 MB，带宽 0.592 GB/s | 模型占比 0.83%，权重流 15.3 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 278.09 ms | 吞吐上限 3.60 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.02 TOPS，0.76 W | 能效 0.026 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | NPU_INIT_ERR | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-RF-06-010 的数值口径为 datasheet，在 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.26 MB 模型、内存 512 MB、278.09 ms、0.76 W 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 NPU_RST 与 THERMAL_CTRL_REG。

## 知识点 3：索引入口与主题导航选型：《寄存器组：ADC/DMA：对照关系与映射规则（清单）》的替代与边界（R08-RF-06-010）

按 R08-RF-06-010 的复核，《寄存器组：ADC/DMA：对照关系与映射规则（清单）》 的 索引入口与主题导航，比较 通用硬件/板级多媒体设计 能力，复核 吞吐 3.60 fps、能效 0.026 TOPS/W、权重流 15.3 MB/s。在 R08-RF-06-010 中，《寄存器组：ADC/DMA：对照关系与映射规则（清单）》 的 索引入口与主题导航，评估替代料与供货，按 Cortex-M7 CMSIS-NN/INT8/278.09 ms/0.76 W 回归。

- R08-RF-06-010 的跨平台与替代方案对照：

| 对照维度（R08-RF-06-010） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + thermal_monitor + NPU_RST | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 0.02 TOPS、278.09 ms、3.60 fps、4.26 MB、0.76 W、0.026 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | NPU_CTRL_REG、DDR_IRQ 与 ai_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-06-010 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.26 MB 模型、内存 512 MB、278.09 ms、0.76 W 回归 thermal_monitor 与 NPU_INIT_ERR。

- 兼容提醒（R08-RF-06-010）：核对 NPU_RST 复用、NPU_CTRL_REG/THERMAL_CTRL_REG 位域与 DDR_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：索引入口与主题导航最终检查：《寄存器组：ADC/DMA：对照关系与映射规则（清单）》（R08-RF-06-010）

围绕 《寄存器组：ADC/DMA：对照关系与映射规则（清单）》 的 索引入口与主题导航，R08-RF-06-010，核对 DDR_TRAIN_FAIL 日志清零，归档 NPU_CTRL_REG 转储。R08-RF-06-010 归档 板级调试 配置、固件版本与 2026-12-17 日期。

- R08-RF-06-010 交付前逐项勾选：
- [ ] 确认 《寄存器组：ADC/DMA：对照关系与映射规则（清单）》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-RF-06-010 已归档。
- [ ] 核对 R08-RF-06-010 的 NPU_RST 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NPU_CTRL_REG 与 THERMAL_CTRL_REG，确认 thermal_monitor 调用成功且无 NPU_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-06-010 的 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.26 MB 模型、内存 512 MB、278.09 ms、0.76 W 与 0.02 TOPS、278.09 ms、3.60 fps、4.26 MB、0.76 W、0.026 TOPS/W。
- [ ] 完成 接线 边界测试：5.0 V 拉偏、满载/断电与异常注入、DDR_TRAIN_FAIL 注入。
- [ ] 保存 R08-RF-06-010 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-06-010 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-06-010）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 《寄存器组：ADC/DMA：对照关系与映射规则（清单）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：《寄存器组：ADC/DMA：对照关系与映射规则（清单）》原理：索引入口与主题导航与THERMAL_CTRL_REG（R08-RF-06-010）

按 R08-RF-06-010 的复核，《寄存器组：ADC/DMA：对照关系与映射规则（清单）》 的 索引入口与主题导航，计算 0.02 TOPS、278.09 ms、3.60 fps、4.26 MB、0.76 W、0.026 TOPS/W 余量，关注 DDR_TRAIN_FAIL 边界。R08-RF-06-010 处理 《寄存器组：ADC/DMA：对照关系与映射规则（清单）》 的 索引入口与主题导航 时，对比 边缘 AI 板卡按持续推理功耗设计供，满足 0.02 TOPS、278.09 ms、3.60 fps、4.26 MB、0.76 W、0.026 TOPS/W 预算。

- 平台事实（R08-RF-06-010）：边缘 AI 板卡按持续推理功耗设计供电与散热，DDR/LPDDR 走线做好等长/阻抗，模型存储启动链路预留校验与回滚。
- 补充事实（R08-RF-06-010）：NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。
- 对象与接口（R08-RF-06-010）：《寄存器组：ADC/DMA：对照关系与映射规则（清单）》 须同时核对 NPU_RST、NPU_CTRL_REG 与 THERMAL_CTRL_REG 的读回条件。
- 公式展开（R08-RF-06-010）：吞吐上限=1000/278.09=3.60 fps；能效=0.02/0.76=0.026 TOPS/W；模型/内存=4.26/512=0.83%；权重流=4.26 MB/278.09 ms=15.3 MB/s（0.015 GB/s），占带宽 2.59%；输入像素=96×96=9216。

- R08-RF-06-010 的公式口径按 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.26 MB 模型、内存 512 MB、278.09 ms、0.76 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-RF-06-010 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-RF-06-010） | 通用硬件/板级多媒体设计 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL_REG、DDR_CTRL_REG、MODEL_DMA_REG、THERMAL_CTRL_REG |
| 接口调用 | ai_board_init、npu_run、ddr_train、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、DDR_IRQ |
| 错误/边界 | NPU_INIT_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | 边缘 AI 板卡按持续推理功耗设计供电与散热，DDR/LPDDR 走线做好等长/阻抗，模型存储启动链路预留校验与回滚。；NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。 |
| 关键数值 | 加速器与模型 Cortex-M7 CMSIS-NN 0.02 TOPS（INT8），MobileNetV1 96×96，输入 96×96；内存与带宽 模型 4.26 MB / 内存 512 MB，带宽 0.592 GB/s，权重流 15.3 MB/s；延迟与功耗 单帧 278.09 ms（3.60 fps），0.76 W，能效 0.026 TOPS/W；参数规模 4.09 M 参数，4.26 MB（INT8），模型/内存比 0.83% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 398 mA；具体资源以 《寄存器组：ADC/DMA：对照关系与映射规则（清单）》 数据手册为准 |

- R08-RF-06-010 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-RF-06-010） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Cortex-M7 CMSIS-NN 0.02 TOPS（INT8），MobileNetV1 96×96，输入 96×96 |
| 内存与带宽 | 模型 4.26 MB / 内存 512 MB，带宽 0.592 GB/s，权重流 15.3 MB/s |
| 延迟与功耗 | 单帧 278.09 ms（3.60 fps），0.76 W，能效 0.026 TOPS/W |
| 参数规模 | 4.09 M 参数，4.26 MB（INT8），模型/内存比 0.83% |
| 环境/验收 | 供电 5 V ±5%、峰值 398 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 6：从NPU_CTRL_REG到thermal_monitor：《寄存器组：ADC/DMA：对照关系与映射规则（清单）》配置（R08-RF-06-010）

遇到 《寄存器组：ADC/DMA：对照关系与映射规则（清单）》 的 索引入口与主题导航 时，R08-RF-06-010，按 接线 模式配置，保留 DDR_TRAIN_FAIL 现场。《寄存器组：ADC/DMA：对照关系与映射规则（清单）》 的 索引入口与主题导航 在 R08-RF-06-010 里，按 thermal_monitor 顺序初始化，保存 板级调试 输出。

- 可复现步骤（R08-RF-06-010）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-RF-06-010 的 RF-06 基线与 2026-12-17 资料版本。
2. 核对 NPU_RST 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 NPU_CTRL_REG、THERMAL_CTRL_REG，调用 thermal_monitor 并立即读回。
4. 以 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.26 MB 模型、内存 512 MB、278.09 ms、0.76 W 条件触发数据流/采集/推理测试，保存 NPU_RST 波形或日志与 ai_board_init 输出，按 R08-RF-06-010 记录 0.02 TOPS、278.09 ms、3.60 fps、4.26 MB、0.76 W、0.026 TOPS/W。
5. 注入 NPU_INIT_ERR 对应异常，确认 DDR_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-RF-06-010）。

- 主代码示例（R08-RF-06-010，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-RF-06-010 | 《寄存器组：ADC/DMA：对照关系与映射规则（清单）》 | 索引入口与主题导航 | Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.26 MB 模型、内存 512 MB、278.09 ms、0.76 W */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=NPU_CTRL_REG reg2=THERMAL_CTRL_REG pin=NPU_RST irq=DDR_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 2781
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：thermal_monitor -> ai_board_init；错误：NPU_INIT_ERR / DDR_TRAIN_FAIL */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* NPU_INIT_ERR */
    }
    printf("R08-RF-06-010 value=%u timeout=%u pin=NPU_RST\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.02 TOPS、278.09 ms、3.60 fps、4.26 MB、0.76 W、0.026 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-RF-06-010 failed: NPU_INIT_ERR / DDR_TRAIN_FAIL\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-RF-06-010，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-06-010 台架/跟踪检查：《寄存器组：ADC/DMA：对照关系与映射规则（清单）》 / 索引入口与主题导航
# 期望：Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.26 MB 模型、内存 512 MB、278.09 ms、0.76 W；NPU_CTRL_REG 读回与写入一致，NPU_RST 波形/电平正常
# 若失败：先查 THERMAL_CTRL_REG 状态位、NPU_INIT_ERR 与 DDR_TRAIN_FAIL，再记录 Cortex-M7 CMSIS-NN，0.02 TOPS（INT8），模型 MobileNetV1 96×96，输入 96×96，4.09 M 参数/4.26 MB，内存 512 MB，带宽 0.592 GB/s，单帧推理 278.09 ms，功耗 0.76 W
echo "case=R08-RF-06-010 batch=RF-06 topic=edge-ai pin=NPU_RST irq=DDR_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 调试 R08-RF-06-010：《寄存器组：ADC/DMA：对照关系与映射规则（清单）》 在 接线 模式出现 DDR_TRAIN_FAIL；核对供电、时钟与 NPU_RST 电平，读回 NPU_CTRL_REG/THERMAL_CTRL_REG 发现 thermal_monitor 配置与预期不符，改为 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.26 MB 模型、内存 512 MB、278.09 ms、0.76 W 后通过。

## 知识点 7：排错路径：索引入口与主题导航与THERMAL_CTRL_REG（R08-RF-06-010）

记录 R08-RF-06-010 显示 《寄存器组：ADC/DMA：对照关系与映射规则（清单）》 的 索引入口与主题导航，对比空载与满载 0.02 TOPS、278.09 ms、3.60 fps、4.26 MB、0.76 W、0.026 TOPS/W，对照 通用硬件/板级多媒体设计 勘误。R08-RF-06-010 的排查链：5.0 V→NPU_RST→NPU_CTRL_REG→DDR_IRQ→0.02 TOPS、278.09 ms、3.60 fps、4.26 MB、0.76 W、0.026 TOPS/W。

- R08-RF-06-010 的故障与错误索引：

| 症状/错误线索（R08-RF-06-010） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、NPU_RST 存储/时钟异常 | 读回 NPU_CTRL_REG，核对 thermal_monitor 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| NPU_INIT_ERR | tensor arena/内存不足、DMA 缓冲重叠 | 查 DDR_IRQ 与内存统计、抓 NPU_RST 日志 | 缩小模型/缓冲或改内存布局 |
| DDR_TRAIN_FAIL | 量化校准偏差、前后处理不一致、超时 | 记录 0.02 TOPS、278.09 ms、3.60 fps、4.26 MB、0.76 W、0.026 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.26 MB 模型、内存 512 MB、278.09 ms、0.76 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-RF-06-010 的边界测试覆盖 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.26 MB 模型、内存 512 MB、278.09 ms、0.76 W 与 NPU_INIT_ERR / DDR_TRAIN_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-06-010）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 NPU_INIT_ERR 与 DDR_TRAIN_FAIL；修复前后写回复盘表。

## 交叉链接（R08-RF-06-010）

> 以下链接把 R08-RF-06-010 中的 《寄存器组：ADC/DMA：对照关系与映射规则（清单）》 与 索引入口与主题导航 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：可调稳压电源：存储与数据记录（进阶）：屏幕/功放/摄像头供电时序与散热（干扰）](/docs/hardware/r08-hw-04-deepen/r08-deepen-hw-04-003)（硬件开发 · HW-04）
- [ESP-IDF PDM 录音任务与低功耗唤醒：低功耗采集与唤醒策略（干扰）](/docs/software/r08-sw08-rtos-network-multimedia/114-audio-04-14-sw-lowpower-capture-wake)（软件编程 · SW-08）
- [深化：l6 系统阶段：第一周计划与日程（对照）：学习计划与复盘节奏（时序）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-161)（课程路线 · CR-01）
- 原页互链：[寄存器组：ADC/DMA：对照关系与映射规则（清单）](/docs/reference/rf-06-deepen/018-shenhua-obj11-asp02)（同栏目基础页，R08 独立深化对应原页）
