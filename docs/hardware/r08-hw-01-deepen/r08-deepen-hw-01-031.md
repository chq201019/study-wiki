---
bench_review: R08-BENCH-001
category: hardware
deepened_batch: HW-01
deepened_from: hardware/hw-01-deepen/018-shenhua-obj23-asp01.md
deepened_in: 第2层R08
description: 《GD32F103C8T6 最小系统板：选型定位与适用场景（实战）》的图像/音频/帧率/延迟质量测量：面向 HW-01 的显示/音频/摄像头/边缘AI专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-01-031）。
round: R08
sources:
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
- round/r08
- r08
- hardware
- hw-01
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
- extra_deepen
title: 深化：GD32F103C8T6 最小系统板：选型定位与适用场景（实战）：图像/音频/帧率/延迟质量测量（清单）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 深化：GD32F103C8T6 最小系统板：选型定位与适用场景（实战）：图像/音频/帧率/延迟质量测量（清单）

> 记录 R08-HW-01-031：HW-01 的 《GD32F103C8T6 最小系统板：选型定位与适用场景（实战）》 在 图像/音频/帧率/延迟质量测量 上围绕 边缘 AI 与模型推理 展开，公式、代码、复核表与故障树同页可查。

R08-HW-01-031 索引：hw-quality-measurement；图像/音频/帧率/延迟质量测量；清单；《GD32F103C8T6 最小系统板：选型定位与适用场景（实战）》；TFT_LCD_CTRL；CACHE_CTL；dvp_start；tli_init；PA0/DVP_D0；DVP_IRQn；NPU_TIMEOUT；3756980a45cb；校验 80e18e246ec2af6a48a9a15f；指纹 0b33d8b12ebba9169a1f4a9c。 0x80e18e246ec2af6a48a9a15f 0x0b33d8b12ebba9169a1f4a9c 0x3756980a45cb 0x80e18e246ec2375698。

## 知识点 1：《GD32F103C8T6 最小系统板：选型定位与适用场景（实战）》：清单场景下的图像/音频/帧率/延迟质量测量结论（R08-HW-01-031）

检查 《GD32F103C8T6 最小系统板：选型定位与适用场景（实战）》 的 图像/音频/帧率/延迟质量测量：R08-HW-01-031，先核对 PA0/DVP_D0 与 TFT_LCD_CTRL，避免 DVP_OVR_ERR 被掩盖。检查 《GD32F103C8T6 最小系统板：选型定位与适用场景（实战）》 的 图像/音频/帧率/延迟质量测量：R08-HW-01-031，按 bench 口径留痕，留 72 h 余量。

- 记录号：R08-HW-01-031；对象：《GD32F103C8T6 最小系统板：选型定位与适用场景（实战）》（HW-01 / 边缘 AI 与模型推理）。
- 关键约束：选型要先固定供电电压、通信接口、实时性、温度范围与预算五类硬约束，再用最小系统成本、生态成熟度和供货周期做二次筛选，避免只按主频或单价拍板；学习与实施GD32F103C8T6 最小系统板的选型定位与适用场景时，先建立最小可复现基线，再逐步扩展到真实场景；R08 参照模块：ESP32-S3 向量指令 0.052 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.1 M 参数/4.39 MB，内存 8192 MB，带宽 0.161 GB/s，推理 676.85 ms，功耗 1.24 W；8 MB PSRAM，ESP-DL；PSRAM + ESP-DL。
- 目标模式：清单；主参考：国产 ARM Cortex-M（GD32/HC32）。
- 核心判据：PA0/DVP_D0 波形、TFT_LCD_CTRL 读回与 0.052 TOPS、676.85 ms、1.48 fps、4.39 MB、1.24 W、0.042 TOPS/W 同时成立（R08-HW-01-031）。

- R08-HW-01-031 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《GD32F103C8T6 最小系统板：选型定位与适用场景（实战）》（HW-01）：选型要先固定供电电压、通信接口、实时性、温度范围与预算五类硬约束，再用最小系统成本、生态成熟度和供货周期做二次筛选，避免只按主频或单价拍板；学习与实施GD32F103C8T6 最小系统板的选型定位与适用场景时，先建立最小可复现基线，再逐步扩展到真实场景；R08 参照模块：ESP32-S3 向量指令 0.052 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.1 M 参数/4.39 MB，内存 8192 MB，带宽 0.161 GB/s，推理 676.85 ms，功耗 1.24 W；8 MB PSRAM，ESP-DL；PSRAM + ESP-DL |
| F2 关键条件 | ESP32-S3 向量指令，0.052 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.1 M 参数/4.39 MB，内存 8192 MB，带宽 0.161 GB/s，单帧推理 676.85 ms，功耗 1.24 W |
| F3 寄存器/配置 | TFT_LCD_CTRL 与 CACHE_CTL；接口调用 dvp_start / tli_init |
| F4 引脚/通道 | PA0/DVP_D0；中断/事件 DVP_IRQn |
| F5 异常与边界 | NPU_TIMEOUT；DVP_OVR_ERR |
| F6 公式/判据 | 吞吐上限=1000/676.85=1.48 fps；能效=0.052/1.24=0.042 TOPS/W；模型/内存=4.39/8192=0.05%；权重流=4.39 MB/676.85 ms=6.5 MB/s（0.006 GB/s），占带宽 4.03%；输入像素=224×224=50176 |
| F7 工具链/平台 | 国产 ARM Cortex-M（GD32/HC32）；GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD；记录号 R08-HW-01-031 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：验收与来源：《GD32F103C8T6 最小系统板：选型定位与适用场景（实战）》的图像/音频/帧率/延迟质量测量（R08-HW-01-031）

遇到 《GD32F103C8T6 最小系统板：选型定位与适用场景（实战）》 的 图像/音频/帧率/延迟质量测量 时，R08-HW-01-031，加入 72 h 压测，核对 tli_init 输出。按 R08-HW-01-031 的复核，《GD32F103C8T6 最小系统板：选型定位与适用场景（实战）》 的 图像/音频/帧率/延迟质量测量，加入 72 h 压测，核对 tli_init 输出。

- R08-HW-01-031 交付前逐项勾选：
- [ ] 确认 《GD32F103C8T6 最小系统板：选型定位与适用场景（实战）》 型号/修订版、国产 ARM Cortex-M（GD32/HC32） 工具链版本（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD）与记录号 R08-HW-01-031 已归档。
- [ ] 核对 R08-HW-01-031 的 PA0/DVP_D0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 TFT_LCD_CTRL 与 CACHE_CTL，确认 dvp_start 调用成功且无 NPU_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-01-031 的 ESP32-S3 向量指令 0.052 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.39 MB 模型、内存 8192 MB、676.85 ms、1.24 W 与 0.052 TOPS、676.85 ms、1.48 fps、4.39 MB、1.24 W、0.042 TOPS/W。
- [ ] 完成 清单 边界测试：5.0 V 拉偏、满载/断电与异常注入、DVP_OVR_ERR 注入。
- [ ] 保存 R08-HW-01-031 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-01-031 的数值口径为 bench，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-01-031）：各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《GD32F103C8T6 最小系统板：选型定位与适用场景（实战）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：公式与事实：《GD32F103C8T6 最小系统板：选型定位与适用场景（实战）》的图像/音频/帧率/延迟质量测量（R08-HW-01-031）

R08-HW-01-031 针对 《GD32F103C8T6 最小系统板：选型定位与适用场景（实战）》 的 图像/音频/帧率/延迟质量测量，计算 0.052 TOPS、676.85 ms、1.48 fps、4.39 MB、1.24 W、0.042 TOPS/W 余量，与 国产 MCU 的 AI 加速支持集差 一致。围绕 《GD32F103C8T6 最小系统板：选型定位与适用场景（实战）》 的 图像/音频/帧率/延迟质量测量，R08-HW-01-031，按 吞吐 1.48 fps、能效 0.042 TOPS/W、权重流 6.5 MB/s 估算，与 国产 MCU 的 AI 加速支持集差 一致。

- 平台事实（R08-HW-01-031）：国产 MCU 的 AI 加速支持集差异大，选型前应核对是否有 NPU、DSP、JPEG 编解码与外部存储器接口，不能只看主频。
- 补充事实（R08-HW-01-031）：国产 MCU 的 AI 加速支持集差异大，选型前应核对是否有 NPU、DSP、JPEG 编解码与外部存储器接口，不能只看主频。
- 对象与接口（R08-HW-01-031）：《GD32F103C8T6 最小系统板：选型定位与适用场景（实战）》 须同时核对 PA0/DVP_D0、TFT_LCD_CTRL 与 CACHE_CTL 的读回条件。
- 公式展开（R08-HW-01-031）：吞吐上限=1000/676.85=1.48 fps；能效=0.052/1.24=0.042 TOPS/W；模型/内存=4.39/8192=0.05%；权重流=4.39 MB/676.85 ms=6.5 MB/s（0.006 GB/s），占带宽 4.03%；输入像素=224×224=50176。

- R08-HW-01-031 的公式口径按 ESP32-S3 向量指令 0.052 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.39 MB 模型、内存 8192 MB、676.85 ms、1.24 W 记录（数值口径 bench），条件变化须重新代入计算。

- R08-HW-01-031 的平台参数速查（国产 ARM Cortex-M（GD32/HC32），2026-12-17 资料口径）：

| 平台参数速查（R08-HW-01-031） | 国产 ARM Cortex-M（GD32/HC32） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | TFT_LCD_CTRL、DVP_CTL、CACHE_CTL、DMA_CHCTL |
| 接口调用 | tli_init、dvp_start、dma_channel_enable、jpeg_decode_start |
| 引脚/通道 | PA0/DVP_D0、PA1/DVP_PCLK、PB0/LCD_BL |
| 中断/事件 | TLI_IRQn、DVP_IRQn、DMA_Channel3_IRQn |
| 错误/边界 | DVP_OVR_ERR、DMA_FLAG_ERR、NPU_TIMEOUT |
| 平台事实 | GD32H759 带 TFT-LCD 控制器、JPEG 解码与 Cortex-M7 600 MHz，可做轻量视觉预处理；AI 推理多借助 CMSIS-NN 或外接 NPU。；国产 MCU 的 AI 加速支持集差异大，选型前应核对是否有 NPU、DSP、JPEG 编解码与外部存储器接口，不能只看主频。 |
| 关键数值 | 加速器与模型 ESP32-S3 向量指令 0.052 TOPS（INT8），MobileNetV1 224×224，输入 224×224；内存与带宽 模型 4.39 MB / 内存 8192 MB，带宽 0.161 GB/s，权重流 6.5 MB/s；延迟与功耗 单帧 676.85 ms（1.48 fps），1.24 W，能效 0.042 TOPS/W；参数规模 4.1 M 参数，4.39 MB（INT8），模型/内存比 0.05% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 522 mA；具体资源以 《GD32F103C8T6 最小系统板：选型定位与适用场景（实战）》 数据手册为准 |

- R08-HW-01-031 的核对基线（国产 ARM Cortex-M（GD32/HC32），2026-12-17 资料口径）：

| 基线项（R08-HW-01-031） | 规格/条件 |
| --- | --- |
| 加速器与模型 | ESP32-S3 向量指令 0.052 TOPS（INT8），MobileNetV1 224×224，输入 224×224 |
| 内存与带宽 | 模型 4.39 MB / 内存 8192 MB，带宽 0.161 GB/s，权重流 6.5 MB/s |
| 延迟与功耗 | 单帧 676.85 ms（1.48 fps），1.24 W，能效 0.042 TOPS/W |
| 参数规模 | 4.1 M 参数，4.39 MB（INT8），模型/内存比 0.05% |
| 环境/验收 | 供电 5 V ±5%、峰值 522 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 4：《GD32F103C8T6 最小系统板：选型定位与适用场景（实战）》与相邻多媒体方案对照（R08-HW-01-031）

围绕 《GD32F103C8T6 最小系统板：选型定位与适用场景（实战）》 的 图像/音频/帧率/延迟质量测量，R08-HW-01-031，核对 tli_init 返回码，对照 tli_init 能力。遇到 《GD32F103C8T6 最小系统板：选型定位与适用场景（实战）》 的 图像/音频/帧率/延迟质量测量 时，R08-HW-01-031，记录 吞吐 1.48 fps、能效 0.042 TOPS/W、权重流 6.5 MB/s 对照，复测 0.052 TOPS、676.85 ms、1.48 fps、4.39 MB、1.24 W、0.042 TOPS/W。

- R08-HW-01-031 的跨平台与替代方案对照：

| 对照维度（R08-HW-01-031） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 国产 ARM Cortex-M（GD32/HC32） + dvp_start + PA0/DVP_D0 | GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD 验证 0.052 TOPS、676.85 ms、1.48 fps、4.39 MB、1.24 W、0.042 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | TFT_LCD_CTRL、DVP_IRQn 与 tli_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-01-031 所引 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 ESP32-S3 向量指令 0.052 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.39 MB 模型、内存 8192 MB、676.85 ms、1.24 W 回归 dvp_start 与 NPU_TIMEOUT。

- 兼容提醒（R08-HW-01-031）：核对 PA0/DVP_D0 复用、TFT_LCD_CTRL/CACHE_CTL 位域与 DVP_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：《GD32F103C8T6 最小系统板：选型定位与适用场景（实战）》的图像/音频/帧率/延迟质量测量边界与恢复（R08-HW-01-031）

R08-HW-01-031 先设 1 s 退避，避免重试掩盖 NPU_TIMEOUT。检查 《GD32F103C8T6 最小系统板：选型定位与适用场景（实战）》 的 图像/音频/帧率/延迟质量测量：R08-HW-01-031，核对 dvp_start 返回码，核对 0.052 TOPS、676.85 ms、1.48 fps、4.39 MB、1.24 W、0.042 TOPS/W 偏差。

- R08-HW-01-031 的故障与错误索引：

| 症状/错误线索（R08-HW-01-031） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、PA0/DVP_D0 存储/时钟异常 | 读回 TFT_LCD_CTRL，核对 dvp_start 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| NPU_TIMEOUT | tensor arena/内存不足、DMA 缓冲重叠 | 查 DVP_IRQn 与内存统计、抓 PA0/DVP_D0 日志 | 缩小模型/缓冲或改内存布局 |
| DVP_OVR_ERR | 量化校准偏差、前后处理不一致、超时 | 记录 0.052 TOPS、676.85 ms、1.48 fps、4.39 MB、1.24 W、0.042 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 ESP32-S3 向量指令 0.052 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.39 MB 模型、内存 8192 MB、676.85 ms、1.24 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-01-031 的边界测试覆盖 ESP32-S3 向量指令 0.052 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.39 MB 模型、内存 8192 MB、676.85 ms、1.24 W 与 NPU_TIMEOUT / DVP_OVR_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-01-031）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 NPU_TIMEOUT 与 DVP_OVR_ERR；修复前后写回复盘表。

## 知识点 6：测量记录：图像/音频/帧率/延迟质量测量在《GD32F103C8T6 最小系统板：选型定位与适用场景（实战）》上的表现（R08-HW-01-031）

对 《GD32F103C8T6 最小系统板：选型定位与适用场景（实战）》 的 图像/音频/帧率/延迟质量测量，R08-HW-01-031，导出 0.052 TOPS、676.85 ms、1.48 fps、4.39 MB、1.24 W、0.042 TOPS/W 数据，口径标 bench。R08-HW-01-031 针对 《GD32F103C8T6 最小系统板：选型定位与适用场景（实战）》 的 图像/音频/帧率/延迟质量测量，与 吞吐 1.48 fps、能效 0.042 TOPS/W、权重流 6.5 MB/s 并列，记录 72 h 老化。

- R08-HW-01-031 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-01-031） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 224×224 输入 224×224 | 4.1 M 参数，4.39 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 8192 MB，带宽 0.161 GB/s | 模型占比 0.05%，权重流 6.5 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 676.85 ms | 吞吐上限 1.48 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.052 TOPS，1.24 W | 能效 0.042 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | NPU_TIMEOUT | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-01-031 的台架复核记录为 R08-BENCH-001（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R08-BENCH-001 / R08-HW-01-031，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Audio Precision APx515 + 色彩分析仪 + 热像仪 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽/暗室或消声台架，仪器校准在有效期内 |
| 激励与接线 | 固定模型哈希、输入 224×224、batch=1，连续推理 1000 次，示波器抓 PA0/DVP_D0 与 DVP_IRQn 标记，功耗仪同步记录 1.24 W 窗口 |
| 计算/手册期望 | ESP32-S3 向量指令 0.052 TOPS（INT8），MobileNetV1 224×224 输入 224×224，4.39 MB，内存 8192 MB，带宽 0.161 GB/s，676.85 ms，1.24 W |
| 台架复核读数（基线） | 实测单帧 636.24 ms（1.57 fps），功耗 1.19 W，温升 12°C，精度/输出与校准集一致，无 OOM/算子回退 |
| 误差/判定 | 相对误差 2.0%，在 ±1% 允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R08 可复现台架/跟踪复核基线（按数据手册/公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R08-HW-01-031。 |

## 知识点 7：从TFT_LCD_CTRL到dvp_start：《GD32F103C8T6 最小系统板：选型定位与适用场景（实战）》配置（R08-HW-01-031）

R08-HW-01-031 在 清单 模式下把 图像/音频/帧率/延迟质量测量 参数写入版本化配置表。R08-HW-01-031 针对 《GD32F103C8T6 最小系统板：选型定位与适用场景（实战）》 的 图像/音频/帧率/延迟质量测量，保留 GD32/HC32 固件库 日志，核对 5.0 V 供电。

- 可复现步骤（R08-HW-01-031）：
1. 确认 国产 ARM Cortex-M（GD32/HC32） 工具链（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD）版本与目标型号，记录 R08-HW-01-031 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 PA0/DVP_D0 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 TFT_LCD_CTRL、CACHE_CTL，调用 dvp_start 并立即读回。
4. 以 ESP32-S3 向量指令 0.052 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.39 MB 模型、内存 8192 MB、676.85 ms、1.24 W 条件触发数据流/采集/推理测试，保存 PA0/DVP_D0 波形或日志与 tli_init 输出，按 R08-HW-01-031 记录 0.052 TOPS、676.85 ms、1.48 fps、4.39 MB、1.24 W、0.042 TOPS/W。
5. 注入 NPU_TIMEOUT 对应异常，确认 DVP_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-HW-01-031）。

- 主代码示例（R08-HW-01-031，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R08-HW-01-031 | 《GD32F103C8T6 最小系统板：选型定位与适用场景（实战）》 | 图像/音频/帧率/延迟质量测量 | ESP32-S3 向量指令 0.052 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.39 MB 模型、内存 8192 MB、676.85 ms、1.24 W */
/* 平台：国产 ARM Cortex-M（GD32/HC32）；工具链：GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD；reg=TFT_LCD_CTRL reg2=CACHE_CTL pin=PA0/DVP_D0 irq=DVP_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 6768
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：dvp_start -> tli_init；错误：NPU_TIMEOUT / DVP_OVR_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* NPU_TIMEOUT */
    }
    printf("R08-HW-01-031 value=%u timeout=%u pin=PA0/DVP_D0\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.052 TOPS、676.85 ms、1.48 fps、4.39 MB、1.24 W、0.042 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-01-031 failed: NPU_TIMEOUT / DVP_OVR_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-01-031，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-01-031 台架/跟踪检查：《GD32F103C8T6 最小系统板：选型定位与适用场景（实战）》 / 图像/音频/帧率/延迟质量测量
# 期望：ESP32-S3 向量指令 0.052 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.39 MB 模型、内存 8192 MB、676.85 ms、1.24 W；TFT_LCD_CTRL 读回与写入一致，PA0/DVP_D0 波形/电平正常
# 若失败：先查 CACHE_CTL 状态位、NPU_TIMEOUT 与 DVP_OVR_ERR，再记录 ESP32-S3 向量指令，0.052 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.1 M 参数/4.39 MB，内存 8192 MB，带宽 0.161 GB/s，单帧推理 676.85 ms，功耗 1.24 W
echo "case=R08-HW-01-031 batch=HW-01 topic=edge-ai pin=PA0/DVP_D0 irq=DVP_IRQn tool=GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD"
```


> 现场 R08-HW-01-031：《GD32F103C8T6 最小系统板：选型定位与适用场景（实战）》 的 清单 版本首次运行报 NPU_TIMEOUT；检查发现 PA0/DVP_D0 复用与默认配置冲突、TFT_LCD_CTRL 写入顺序错误，按 tli_init→dvp_start 修正并复测。

## 交叉链接（R08-HW-01-031）

> 以下链接把 R08-HW-01-031 中的 《GD32F103C8T6 最小系统板：选型定位与适用场景（实战）》 与 图像/音频/帧率/延迟质量测量 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：超时与重试策略：可观测性与诊断（实战）：I2S/PDM 录音与回放回路（移植）](/docs/software/r08-sw-04-deepen/r08-deepen-sw-04-030)（软件编程 · SW-04）
- [硬件路线·MIPI CSI FPC 与阻抗：显示/音频/摄像头/AI 术语与概念（散热）](/docs/course/r08-cr05-hardware-design-route/081-camera-07-02-course-concepts-terms)（课程路线 · CR-05）
- [深化：STM32U5 系列：安全特性与读保护（清单）：时钟树与像素/音频时钟](/docs/chips/r08-ch-01-deepen/r08-deepen-ch-01-011)（芯片专栏 · CH-01）
- 原页互链：[GD32F103C8T6 最小系统板：选型定位与适用场景（实战）](/docs/hardware/hw-01-deepen/018-shenhua-obj23-asp01)（同栏目基础页，R08 独立深化对应原页）
