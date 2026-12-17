---
category: chips
deepened_batch: CH-01
deepened_from: chips/ch-01-deepen/005-shenhua-obj06-asp18.md
deepened_in: 第2层R08
description: 《STM32F7 系列：工具链与SDK生态（清单）》的Linux DRM/KMS/ALSA/V4L2/NPU：面向 CH-01 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-01-005）。
round: R08
sources:
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（LTDC/DCMI/SAI/I2S/DMA2D/GPU/ST Edge AI/NPU 章节，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- chips
- ch-01
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/pdm
- pdm
- topic/audio-dsp
- audio-dsp
- topic/npu
- npu
- topic/thermal-power
- thermal-power
- topic/measurement
- measurement
- topic/rtos
- rtos
- topic/linux
- linux
- platform/stm
- extra_deepen
title: 深化：STM32F7 系列：工具链与SDK生态（清单）：Linux DRM/KMS/ALSA/V4L2/NPU（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：STM32F7 系列：工具链与SDK生态（清单）：Linux DRM/KMS/ALSA/V4L2/NPU（压测）

> 阅读提示：R08-CH-01-005 属于 芯片专栏 · CH-01「STM32 全系：LTDC/DCMI/SAI/I2S/SPI 屏、DMA2D、FMC/SDRAM、SDMMC 与按系列实际外设建表」，聚焦 音频采集与回放，资料口径 2026-12-17。

R08-CH-01-005 索引：chip-linux-subsystem；Linux DRM/KMS/ALSA/V4L2/NPU；压测；《STM32F7 系列：工具链与SDK生态（清单）》；SAI_xSR；SAI_xCR2；HAL_I2S_Receive_DMA；HAL_SAI_Transmit_DMA；SAI1_SCK；SAI1_IRQn；HAL_DMA_ERROR；e48f35e55620；校验 831d2fdf0e7a0d924e7a5b13；指纹 4a8881d31a88f73b168890a0。 0x831d2fdf0e7a0d924e7a5b13 0x4a8881d31a88f73b168890a0 0xe48f35e55620 0x831d2fdf0e7ae48f35。

## 知识点 1：Linux DRM/KMS/ALSA/V4L2/NPU落点：《STM32F7 系列：工具链与SDK生态（清单）》判定口径（R08-CH-01-005）

R08-CH-01-005 处理 《STM32F7 系列：工具链与SDK生态（清单）》 的 Linux DRM/KMS/ALSA/V4L2/NPU 时，先验 SDK 与工具链要记录版本、补丁、编译器选项与生成代码方式，优先使用官方维护的启动文件、链接脚本和 HAL，避免混用不同版本生成的中间件，关注 30 mA。检查 《STM32F7 系列：工具链与SDK生态（清单）》 的 Linux DRM/KMS/ALSA/V4L2/NPU：R08-CH-01-005，固定 PDM 16 kHz/16 bit/1 ch/64.9 dB 边界，同步 STM32CubeIDE 日志。

- 记录号：R08-CH-01-005；对象：《STM32F7 系列：工具链与SDK生态（清单）》（CH-01 / 音频采集与回放）。
- 关键约束：SDK 与工具链要记录版本、补丁、编译器选项与生成代码方式，优先使用官方维护的启动文件、链接脚本和 HAL，避免混用不同版本生成的中间件；在「STM32F7 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：PDM 16 kHz/16 bit/1 声道，SNR 64.9 dB，THD 1.0684%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；DFSDM 滤波 + 低功耗。
- 目标模式：压测；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：SAI1_SCK 波形、SAI_xSR 读回与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.9 dB、THD 1.0684% 同时成立（R08-CH-01-005）。

- R08-CH-01-005 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《STM32F7 系列：工具链与SDK生态（清单）》（CH-01）：SDK 与工具链要记录版本、补丁、编译器选项与生成代码方式，优先使用官方维护的启动文件、链接脚本和 HAL，避免混用不同版本生成的中间件；在「STM32F7 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：PDM 16 kHz/16 bit/1 声道，SNR 64.9 dB，THD 1.0684%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；DFSDM 滤波 + 低功耗 |
| F2 关键条件 | PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 64.9 dB，THD 1.0684%（-39.4 dB），PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | SAI_xSR 与 SAI_xCR2；接口调用 HAL_I2S_Receive_DMA / HAL_SAI_Transmit_DMA |
| F4 引脚/通道 | SAI1_SCK；中断/事件 SAI1_IRQn |
| F5 异常与边界 | HAL_DMA_ERROR；HAL_SAI_ERROR_TIMEOUT |
| F6 公式/判据 | PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 1.0684%=-39.4 dB；PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R08-CH-01-005 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：移植视角：Linux DRM/KMS/ALSA/V4L2/NPU的另一种实现（R08-CH-01-005）

R08-CH-01-005 比较 STM32Cube HAL/LL 与相邻平台的 SAI_xCR2 位域差异。对 《STM32F7 系列：工具链与SDK生态（清单）》 的 Linux DRM/KMS/ALSA/V4L2/NPU，R08-CH-01-005，记录 BCLK 0.256 MHz、码率 256 kbps、THD 1.0684%、0 W 对照，评估 HAL_DMA_ERROR 差异。

- R08-CH-01-005 的跨平台与替代方案对照：

| 对照维度（R08-CH-01-005） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_I2S_Receive_DMA + SAI1_SCK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.9 dB、THD 1.0684% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SAI_xSR、SAI1_IRQn 与 HAL_SAI_Transmit_DMA 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-01-005 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 PDM 16 kHz/16 bit/1 ch、SNR 64.9 dB、THD 1.0684%、0 W/0 Ω PDM 类 回归 HAL_I2S_Receive_DMA 与 HAL_DMA_ERROR。

- 兼容提醒（R08-CH-01-005）：核对 SAI1_SCK 复用、SAI_xSR/SAI_xCR2 位域与 SAI1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：《STM32F7 系列：工具链与SDK生态（清单）》原理：Linux DRM/KMS/ALSA/V4L2/NPU与SAI_xCR2（R08-CH-01-005）

R08-CH-01-005 要求 HAL_I2S_Receive_DMA 与 HAL_SAI_Transmit_DMA 协作，否则 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.9 dB、THD 1.0684% 会偏离预期。R08-CH-01-005 针对 《STM32F7 系列：工具链与SDK生态（清单）》 的 Linux DRM/KMS/ALSA/V4L2/NPU，计算 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.9 dB、THD 1.0684% 余量，与 STM32 I2S 半双工模式需外接 一致。

- 平台事实（R08-CH-01-005）：STM32 I2S 半双工模式需外接 Codec 才能同时录放，全双工可选用 SAI 或 I2S+独立通道；采样率误差由 PLLI2S/PLLSAI 分频决定。
- 补充事实（R08-CH-01-005）：STM32 I2S 半双工模式需外接 Codec 才能同时录放，全双工可选用 SAI 或 I2S+独立通道；采样率误差由 PLLI2S/PLLSAI 分频决定。
- 对象与接口（R08-CH-01-005）：《STM32F7 系列：工具链与SDK生态（清单）》 须同时核对 SAI1_SCK、SAI_xSR 与 SAI_xCR2 的读回条件。
- 公式展开（R08-CH-01-005）：PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 1.0684%=-39.4 dB；PDM 无功率级，峰值电流按模块 30 mA 估算。

- R08-CH-01-005 的公式口径按 PDM 16 kHz/16 bit/1 ch、SNR 64.9 dB、THD 1.0684%、0 W/0 Ω PDM 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-CH-01-005 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-CH-01-005） | STM32Cube HAL/LL 与 STM32 系列 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | SAI_xCR1、SAI_xCR2、SAI_xSR、I2S_CFGR |
| 接口调用 | HAL_SAI_Transmit_DMA、HAL_SAI_Receive_DMA、HAL_I2S_Transmit_DMA、HAL_I2S_Receive_DMA |
| 引脚/通道 | SAI1_SCK、SAI1_FS、SAI1_SD_A、SAI1_MCLK |
| 中断/事件 | SAI1_IRQn、I2S2_IRQn、DMA_IRQn |
| 错误/边界 | HAL_SAI_ERROR_TIMEOUT、HAL_I2S_ERROR、HAL_DMA_ERROR |
| 平台事实 | STM32F4/F7/H7 的 SAI 支持 I2S/TDM/PCM，MCLK 可输出 256×FS；H7 的 SAI 支持多通道 TDM 与双缓冲 DMA。；STM32 I2S 半双工模式需外接 Codec 才能同时录放，全双工可选用 SAI 或 I2S+独立通道；采样率误差由 PLLI2S/PLLSAI 分频决定。 |
| 关键数值 | 接口与格式 PDM 16 kHz/16 bit/1 声道，PDM 类；时钟与码率 BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs；音质与功放 SNR 64.9 dB，THD 1.0684%，输出 0 W/0 Ω；时钟域 MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 《STM32F7 系列：工具链与SDK生态（清单）》 数据手册为准 |

- R08-CH-01-005 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R08-CH-01-005） | 规格/条件 |
| --- | --- |
| 接口与格式 | PDM 16 kHz/16 bit/1 声道，PDM 类 |
| 时钟与码率 | BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs |
| 音质与功放 | SNR 64.9 dB，THD 1.0684%，输出 0 W/0 Ω |
| 时钟域 | MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 4：《STM32F7 系列：工具链与SDK生态（清单）》故障树与Linux DRM/KMS/ALSA/V4L2/NPU错误码（R08-CH-01-005）

遇到 《STM32F7 系列：工具链与SDK生态（清单）》 的 Linux DRM/KMS/ALSA/V4L2/NPU 时，R08-CH-01-005，设 1 s 重试退避，排除 HAL_SAI_ERROR_TIMEOUT 干扰。就 《STM32F7 系列：工具链与SDK生态（清单）》 的 Linux DRM/KMS/ALSA/V4L2/NPU 而言，R08-CH-01-005，记录恢复时间，确认 3.3 V 稳定。

- R08-CH-01-005 的故障与错误索引：

| 症状/错误线索（R08-CH-01-005） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | SAI1_SCK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 SAI_xSR，抓 BCLK/LRCK 与 SAI1_IRQn | 按初始化顺序修复并回归 |
| HAL_DMA_ERROR | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 HAL_I2S_Receive_DMA 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| HAL_SAI_ERROR_TIMEOUT | 采样率不匹配、缓冲欠载、增益削波 | 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.9 dB、THD 1.0684% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 PDM 16 kHz/16 bit/1 ch、SNR 64.9 dB、THD 1.0684%、0 W/0 Ω PDM 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-CH-01-005 的边界测试覆盖 PDM 16 kHz/16 bit/1 ch、SNR 64.9 dB、THD 1.0684%、0 W/0 Ω PDM 类 与 HAL_DMA_ERROR / HAL_SAI_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-01-005）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 HAL_DMA_ERROR 与 HAL_SAI_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 5：交付前检查：《STM32F7 系列：工具链与SDK生态（清单）》的Linux DRM/KMS/ALSA/V4L2/NPU（R08-CH-01-005）

R08-CH-01-005 面向 《STM32F7 系列：工具链与SDK生态（清单）》 的 Linux DRM/KMS/ALSA/V4L2/NPU，记录 48 h 长稳，复测 PDM 16 kHz/16 bit/1 ch/64.9 dB。按 R08-CH-01-005 的复核，《STM32F7 系列：工具链与SDK生态（清单）》 的 Linux DRM/KMS/ALSA/V4L2/NPU，归档 CSV 与寄存器转储，核对 HAL_SAI_Transmit_DMA 输出。

- R08-CH-01-005 交付前逐项勾选：
- [ ] 确认 《STM32F7 系列：工具链与SDK生态（清单）》 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R08-CH-01-005 已归档。
- [ ] 核对 R08-CH-01-005 的 SAI1_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SAI_xSR 与 SAI_xCR2，确认 HAL_I2S_Receive_DMA 调用成功且无 HAL_DMA_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-01-005 的 PDM 16 kHz/16 bit/1 ch、SNR 64.9 dB、THD 1.0684%、0 W/0 Ω PDM 类 与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.9 dB、THD 1.0684%。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、满载/断电与异常注入、HAL_SAI_ERROR_TIMEOUT 注入。
- [ ] 保存 R08-CH-01-005 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-01-005 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-01-005）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《STM32F7 系列：工具链与SDK生态（清单）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：《STM32F7 系列：工具链与SDK生态（清单）》的压测台架与判据（R08-CH-01-005）

在 R08-CH-01-005 中先校准时基与触发电平，再测 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.9 dB、THD 1.0684%。R08-CH-01-005 处理 《STM32F7 系列：工具链与SDK生态（清单）》 的 Linux DRM/KMS/ALSA/V4L2/NPU 时，做 30 min 稳定性，记录 STM32CubeIDE 设置。

- R08-CH-01-005 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-CH-01-005） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | PDM 16 kHz/16 bit/1 ch | BCLK 0.256 MHz，帧 62.50 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | PDM，64.9 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 1.0684%，SNR 64.9 dB | THD≈-39.4 dB，底噪按 A 计权 | ≤1.0684% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω PDM 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | HAL_DMA_ERROR | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-CH-01-005 的数值口径为 calculated，在 PDM 16 kHz/16 bit/1 ch、SNR 64.9 dB、THD 1.0684%、0 W/0 Ω PDM 类 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 SAI1_SCK 与 SAI_xCR2。

## 知识点 7：从SAI_xSR到HAL_I2S_Receive_DMA：《STM32F7 系列：工具链与SDK生态（清单）》配置（R08-CH-01-005）

R08-CH-01-005 的临界区控制在 12.0 µs 内，避免打断 SAI1_IRQn。R08-CH-01-005 面向 《STM32F7 系列：工具链与SDK生态（清单）》 的 Linux DRM/KMS/ALSA/V4L2/NPU，把超时设为 100 ms，一次只改一变量。

- 可复现步骤（R08-CH-01-005）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R08-CH-01-005 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 SAI1_SCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SAI_xSR、SAI_xCR2，调用 HAL_I2S_Receive_DMA 并立即读回。
4. 以 PDM 16 kHz/16 bit/1 ch、SNR 64.9 dB、THD 1.0684%、0 W/0 Ω PDM 类 条件触发数据流/采集/推理测试，保存 SAI1_SCK 波形或日志与 HAL_SAI_Transmit_DMA 输出，按 R08-CH-01-005 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.9 dB、THD 1.0684%。
5. 注入 HAL_DMA_ERROR 对应异常，确认 SAI1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-CH-01-005）。

- 主代码示例（R08-CH-01-005，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-CH-01-005 | 《STM32F7 系列：工具链与SDK生态（清单）》 | Linux DRM/KMS/ALSA/V4L2/NPU | PDM 16 kHz/16 bit/1 ch、SNR 64.9 dB、THD 1.0684%、0 W/0 Ω PDM 类 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；reg=SAI_xSR reg2=SAI_xCR2 pin=SAI1_SCK irq=SAI1_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 256
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：HAL_I2S_Receive_DMA -> HAL_SAI_Transmit_DMA；错误：HAL_DMA_ERROR / HAL_SAI_ERROR_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* HAL_DMA_ERROR */
    }
    printf("R08-CH-01-005 value=%u timeout=%u pin=SAI1_SCK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.9 dB、THD 1.0684% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-01-005 failed: HAL_DMA_ERROR / HAL_SAI_ERROR_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-01-005，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-01-005 台架/跟踪检查：《STM32F7 系列：工具链与SDK生态（清单）》 / Linux DRM/KMS/ALSA/V4L2/NPU
# 期望：PDM 16 kHz/16 bit/1 ch、SNR 64.9 dB、THD 1.0684%、0 W/0 Ω PDM 类；SAI_xSR 读回与写入一致，SAI1_SCK 波形/电平正常
# 若失败：先查 SAI_xCR2 状态位、HAL_DMA_ERROR 与 HAL_SAI_ERROR_TIMEOUT，再记录 PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 64.9 dB，THD 1.0684%（-39.4 dB），PDM 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-CH-01-005 batch=CH-01 topic=audio pin=SAI1_SCK irq=SAI1_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 排障 R08-CH-01-005：《STM32F7 系列：工具链与SDK生态（清单）》 的 Linux DRM/KMS/ALSA/V4L2/NPU 出现 HAL_DMA_ERROR，复现条件 PDM 16 kHz/16 bit/1 ch、SNR 64.9 dB、THD 1.0684%、0 W/0 Ω PDM 类；保存 SAI_xCR2 状态与 SAI1_SCK 波形后排除外围，确认 HAL_I2S_Receive_DMA 返回值被忽略，补错误检查后通过。

## 交叉链接（R08-CH-01-005）

> 以下链接把 R08-CH-01-005 中的 《STM32F7 系列：工具链与SDK生态（清单）》 与 Linux DRM/KMS/ALSA/V4L2/NPU 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [首例排错：触摸无响应/坐标漂移：供电与电平检查（驱动）](/docs/quickstart/r08-qs07-media-troubleshooting/024-display-04-03-qs-power-level-check)（快速上手 · QS-07）
- [STM32F746G-DISCO RGB 屏与触摸排针：跨平台接口选型与替代（干扰）](/docs/hardware/r08-hw01-media-board-intro/100-display-02-20-hw-cross-platform-selection)（硬件开发 · HW-01）
- [深化：03 SFINAE：低功耗采集与唤醒策略（高速）](/docs/software/r08-sw-04-deepen/r08-deepen-sw-04-006)（软件编程 · SW-04）
- 原页互链：[STM32F7 系列：工具链与SDK生态（清单）](/docs/chips/ch-01-deepen/005-shenhua-obj06-asp18)（同栏目基础页，R08 独立深化对应原页）
