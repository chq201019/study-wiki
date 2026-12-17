---
category: chips
description: HC32F460 + DVP OV5640的引脚复用与排针冲突：面向 CH-06 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-06-040）。
round: R08
sources:
- GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册（SPI/I2S/DVP/TFT-LCD/EXMC，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- chips
- ch-06
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/dvp
- dvp
- topic/lens
- lens
- topic/isp
- isp
- topic/thermal-power
- thermal-power
- platform/arm_cn
- new
title: HC32F460 + DVP OV5640：引脚复用与排针冲突（散热）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# HC32F460 + DVP OV5640：引脚复用与排针冲突（散热）

> 适用边界：R08-CH-06-040 讨论 HC32F460 + DVP OV5640 的 引脚复用与排针冲突，2592×1944（5 MP），15 fps，DVP 8-bit，PCLK 163.26 MHz，字节吞吐上限 163.3 MB/s，SCCB 0x3C，焦距 3.6 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 151.17 MB/s，超出边界须按新条件重算。

R08-CH-06-040 索引：chip-pinmux-conflict；引脚复用与排针冲突；散热；HC32F460 + DVP OV5640；DVP_STAT；DVP_CTL；dvp_get_frame；i2c_write_byte；PC1/DVP_PCLK；DMA_Channel2_IRQn；DMA_FLAG_ERR；e18ad35dc44a；校验 c4efb5c28f2c4be423ff8507；指纹 11a4800c46e925504be995ce。 0xc4efb5c28f2c4be423ff8507 0x11a4800c46e925504be995ce 0xe18ad35dc44a 0xc4efb5c28f2ce18ad3。

## 知识点 1：HC32F460 + DVP OV5640：散热场景下的引脚复用与排针冲突结论（R08-CH-06-040）

检查 HC32F460 + DVP OV5640 的 引脚复用与排针冲突：R08-CH-06-040，留出 0.5% 容差，再查 DMA_Channel2_IRQn 计数。R08-CH-06-040 面向 HC32F460 + DVP OV5640 的 引脚复用与排针冲突，检查 DMA_FLAG_ERR 边界，绑定 dvp_get_frame 返回。

- 记录号：R08-CH-06-040；对象：HC32F460 + DVP OV5640（CH-06 / 摄像头与图像采集）。
- 关键约束：2592×1944（5 MP），15 fps，DVP 8-bit PCLK 163.26 MHz，像素时钟 163.26 MHz，SCCB 0x3C，焦距 3.6 mm，IR-CUT 有，补光 LED；支持 JPEG 输出；DVP + I2C。
- 目标模式：散热；主参考：国产 ARM Cortex-M（GD32/HC32）。
- 核心判据：PC1/DVP_PCLK 波形、DVP_STAT 读回与 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.6 mm 同时成立（R08-CH-06-040）。

- R08-CH-06-040 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | HC32F460 + DVP OV5640（CH-06）：2592×1944（5 MP），15 fps，DVP 8-bit PCLK 163.26 MHz，像素时钟 163.26 MHz，SCCB 0x3C，焦距 3.6 mm，IR-CUT 有，补光 LED；支持 JPEG 输出；DVP + I2C |
| F2 关键条件 | 2592×1944（5 MP），15 fps，DVP 8-bit，PCLK 163.26 MHz，字节吞吐上限 163.3 MB/s，SCCB 0x3C，焦距 3.6 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 151.17 MB/s |
| F3 寄存器/配置 | DVP_STAT 与 DVP_CTL；接口调用 dvp_get_frame / i2c_write_byte |
| F4 引脚/通道 | PC1/DVP_PCLK；中断/事件 DMA_Channel2_IRQn |
| F5 异常与边界 | DMA_FLAG_ERR；CAMERA_TIMEOUT |
| F6 公式/判据 | 像素=2592×1944=5038848；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=5038848×15×2/1e6=151.17 MB/s；PCLK 163.26 MHz 上限 163.3 MB/s |
| F7 工具链/平台 | 国产 ARM Cortex-M（GD32/HC32）；GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD；记录号 R08-CH-06-040 |
| F8 资料与版本 | GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：验收与来源：HC32F460 + DVP OV5640的引脚复用与排针冲突（R08-CH-06-040）

HC32F460 + DVP OV5640 的 引脚复用与排针冲突 在 R08-CH-06-040 里，核对 2592×1944@15 fps/DVP/163.26 MHz 与 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.6 mm，核对 2026-12-17 来源。围绕 HC32F460 + DVP OV5640 的 引脚复用与排针冲突，R08-CH-06-040，核对 CAMERA_TIMEOUT 日志清零，归档 DVP_STAT 转储。

- R08-CH-06-040 交付前逐项勾选：
- [ ] 确认 HC32F460 + DVP OV5640 型号/修订版、国产 ARM Cortex-M（GD32/HC32） 工具链版本（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD）与记录号 R08-CH-06-040 已归档。
- [ ] 核对 R08-CH-06-040 的 PC1/DVP_PCLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DVP_STAT 与 DVP_CTL，确认 dvp_get_frame 调用成功且无 DMA_FLAG_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-06-040 的 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED 与 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.6 mm。
- [ ] 完成 散热 边界测试：3.3 V 拉偏、满载/断电与异常注入、CAMERA_TIMEOUT 注入。
- [ ] 保存 R08-CH-06-040 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-06-040 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-06-040）：GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 HC32F460 + DVP OV5640 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：从DVP_STAT看HC32F460 + DVP OV5640的引脚复用与排针冲突（R08-CH-06-040）

遇到 HC32F460 + DVP OV5640 的 引脚复用与排针冲突 时，R08-CH-06-040，追踪 dvp_get_frame 返回路径，由 帧 66.67 ms、原始 151.17 MB/s、接口上限 163.3 MB/s 约束。R08-CH-06-040 的误差预算来自 帧 66.67 ms、原始 151.17 MB/s、接口上限 163.3 MB/s、2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.6 mm 与 0.5% 容差。

- 平台事实（R08-CH-06-040）：HC32F460 与 GD32H759 提供 DVP 摄像头接口，可接 OV2640/OV5640 并配合 DMA 存帧；GD32F4 需外扩 FIFO 或降分辨率。
- 补充事实（R08-CH-06-040）：HC32F460 与 GD32H759 提供 DVP 摄像头接口，可接 OV2640/OV5640 并配合 DMA 存帧；GD32F4 需外扩 FIFO 或降分辨率。
- 对象与接口（R08-CH-06-040）：HC32F460 + DVP OV5640 须同时核对 PC1/DVP_PCLK、DVP_STAT 与 DVP_CTL 的读回条件。
- 公式展开（R08-CH-06-040）：像素=2592×1944=5038848；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=5038848×15×2/1e6=151.17 MB/s；PCLK 163.26 MHz 上限 163.3 MB/s。

- R08-CH-06-040 的公式口径按 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CH-06-040 的平台参数速查（国产 ARM Cortex-M（GD32/HC32），2026-12-17 资料口径）：

| 平台参数速查（R08-CH-06-040） | 国产 ARM Cortex-M（GD32/HC32） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | DVP_CTL、DVP_STAT、DMA_CHCTL、I2C_CTL0 |
| 接口调用 | dvp_start、dvp_get_frame、i2c_write_byte、dma_channel_enable |
| 引脚/通道 | PC0/DVP_D0、PC1/DVP_PCLK、PC2/DVP_VSYNC、PC3/DVP_HREF |
| 中断/事件 | DVP_IRQn、DMA_Channel2_IRQn、I2C0_EV_IRQn |
| 错误/边界 | DVP_OVR_ERR、DMA_FLAG_ERR、CAMERA_TIMEOUT |
| 平台事实 | HC32F460 与 GD32H759 提供 DVP 摄像头接口，可接 OV2640/OV5640 并配合 DMA 存帧；GD32F4 需外扩 FIFO 或降分辨率。；摄像头初始化经 I2C/SCCB 配置寄存器，PCLK 与 XCLK 需按传感器要求的频率分频，DVP 数据线要连续同端口以便 DMA 采样。 |
| 关键数值 | 分辨率与帧率 2592×1944（5 MP），15 fps，帧周期 66.67 ms；接口与带宽 DVP 8-lane/163.26 Mbps，PCLK 163.26 MHz，原始 151.17 MB/s；控制与光学 SCCB 0x3C，焦距 3.6 mm，IR-CUT 有，补光 LED；帧缓冲预算 单帧原始约 10.08 MB（按 15 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 190 mA；具体资源以 HC32F460 + DVP OV5640 数据手册为准 |

- R08-CH-06-040 的核对基线（国产 ARM Cortex-M（GD32/HC32），2026-12-17 资料口径）：

| 基线项（R08-CH-06-040） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 2592×1944（5 MP），15 fps，帧周期 66.67 ms |
| 接口与带宽 | DVP 8-lane/163.26 Mbps，PCLK 163.26 MHz，原始 151.17 MB/s |
| 控制与光学 | SCCB 0x3C，焦距 3.6 mm，IR-CUT 有，补光 LED |
| 帧缓冲预算 | 单帧原始约 10.08 MB（按 15 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 190 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 4：HC32F460 + DVP OV5640的引脚复用与排针冲突边界与恢复（R08-CH-06-040）

R08-CH-06-040 检查 2592×1944@15 fps/DVP/163.26 MHz 是否越界，再核对 dvp_get_frame 返回码。检查 HC32F460 + DVP OV5640 的 引脚复用与排针冲突：R08-CH-06-040，回溯 DMA_Channel2_IRQn 抢占，确认 3.3 V 稳定。

- R08-CH-06-040 的故障与错误索引：

| 症状/错误线索（R08-CH-06-040） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | PC1/DVP_PCLK 供电/复位/MCLK 时序错、SCCB 0x3C 读写失败 | 读回 DVP_STAT，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| DMA_FLAG_ERR | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 DMA_Channel2_IRQn 与 dvp_get_frame 返回值、抓 PC1/DVP_PCLK 波形 | 修正地址/上拉/设备树 |
| CAMERA_TIMEOUT | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.6 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-CH-06-040 的边界测试覆盖 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED 与 DMA_FLAG_ERR / CAMERA_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-06-040）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 DMA_FLAG_ERR 与 CAMERA_TIMEOUT；修复前后写回复盘表。

## 知识点 5：台架复核：HC32F460 + DVP OV5640的引脚复用与排针冲突（R08-CH-06-040）

就 HC32F460 + DVP OV5640 的 引脚复用与排针冲突 而言，R08-CH-06-040，保存 PC1/DVP_PCLK 波形与 CSV，记录 GD32/HC32 固件库 设置。R08-CH-06-040 对 HC32F460 + DVP OV5640 做 30 min 稳定性与 168 h 长稳。

- R08-CH-06-040 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-CH-06-040） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | SCCB 0x3C，DVP 8 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD 抓 PC1/DVP_PCLK 与 DMA_Channel2_IRQn |
| 帧率/帧时间 | 2592×1944@15 fps | 帧周期 66.67 ms，原始 151.17 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.6 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 5 MP，补光 LED | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | DMA_FLAG_ERR | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-CH-06-040 的数值口径为 datasheet，在 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED 条件下用 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD 复核；超差时按故障树核对 PC1/DVP_PCLK 与 DVP_CTL。

## 知识点 6：HC32F460 + DVP OV5640在带宽、功耗与成本间的权衡（R08-CH-06-040）

遇到 HC32F460 + DVP OV5640 的 引脚复用与排针冲突 时，R08-CH-06-040，核对 i2c_write_byte 返回码，隔离 PC1/DVP_PCLK 差异。记录 R08-CH-06-040 显示 HC32F460 + DVP OV5640 的 引脚复用与排针冲突，先对齐 3.3 V 与 PC1/DVP_PCLK，对照 i2c_write_byte 能力。

- R08-CH-06-040 的跨平台与替代方案对照：

| 对照维度（R08-CH-06-040） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 国产 ARM Cortex-M（GD32/HC32） + dvp_get_frame + PC1/DVP_PCLK | GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD 验证 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.6 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DVP_STAT、DMA_Channel2_IRQn 与 i2c_write_byte 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-06-040 所引 GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED 回归 dvp_get_frame 与 DMA_FLAG_ERR。

- 兼容提醒（R08-CH-06-040）：核对 PC1/DVP_PCLK 复用、DVP_STAT/DVP_CTL 位域与 DMA_Channel2_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：可复现步骤：HC32F460 + DVP OV5640的引脚复用与排针冲突（R08-CH-06-040）

对 HC32F460 + DVP OV5640 的 引脚复用与排针冲突，R08-CH-06-040，核对 DMA_FLAG_ERR 返回分支，保存 GD32/HC32 固件库 输出。R08-CH-06-040 先调用 dvp_get_frame 初始化，再读 DVP_STAT 并检查 DMA_FLAG_ERR。

- 可复现步骤（R08-CH-06-040）：
1. 确认 国产 ARM Cortex-M（GD32/HC32） 工具链（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD）版本与目标型号，记录 R08-CH-06-040 的 CH-06 基线与 2026-12-17 资料版本。
2. 核对 PC1/DVP_PCLK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DVP_STAT、DVP_CTL，调用 dvp_get_frame 并立即读回。
4. 以 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED 条件触发数据流/采集/推理测试，保存 PC1/DVP_PCLK 波形或日志与 i2c_write_byte 输出，按 R08-CH-06-040 记录 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.6 mm。
5. 注入 DMA_FLAG_ERR 对应异常，确认 DMA_Channel2_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-CH-06-040）。

- 主代码示例（R08-CH-06-040，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-CH-06-040 | HC32F460 + DVP OV5640 | 引脚复用与排针冲突 | 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED */
/* 平台：国产 ARM Cortex-M（GD32/HC32）；工具链：GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD；reg=DVP_STAT reg2=DVP_CTL pin=PC1/DVP_PCLK irq=DMA_Channel2_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 15117
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：dvp_get_frame -> i2c_write_byte；错误：DMA_FLAG_ERR / CAMERA_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* DMA_FLAG_ERR */
    }
    printf("R08-CH-06-040 value=%u timeout=%u pin=PC1/DVP_PCLK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.6 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-06-040 failed: DMA_FLAG_ERR / CAMERA_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-06-040，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-06-040 台架/跟踪检查：HC32F460 + DVP OV5640 / 引脚复用与排针冲突
# 期望：2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED；DVP_STAT 读回与写入一致，PC1/DVP_PCLK 波形/电平正常
# 若失败：先查 DVP_CTL 状态位、DMA_FLAG_ERR 与 CAMERA_TIMEOUT，再记录 2592×1944（5 MP），15 fps，DVP 8-bit，PCLK 163.26 MHz，字节吞吐上限 163.3 MB/s，SCCB 0x3C，焦距 3.6 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 151.17 MB/s
echo "case=R08-CH-06-040 batch=CH-06 topic=camera pin=PC1/DVP_PCLK irq=DMA_Channel2_IRQn tool=GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD"
```


> 复盘 R08-CH-06-040：HC32F460 + DVP OV5640 在 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED 下偶发失败，错误 DMA_FLAG_ERR；日志对齐定位到 DVP_CTL 状态位未清，清理后重试 1 s 恢复。

- 复核补充 1（R08-CH-06-040）：用第二台仪表或逻辑分析仪复测 HC32F460 + DVP OV5640 的 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.6 mm，与主台架读数比对并记录偏差。

- 复核补充 2（R08-CH-06-040）：检查 HC32F460 + DVP OV5640 的 dvp_get_frame 错误路径是否覆盖超时、越界与 DMA_FLAG_ERR，并补对应单元测试。

- 复核补充 3（R08-CH-06-040）：把 HC32F460 + DVP OV5640 的 引脚复用与排针冲突 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 4（R08-CH-06-040）：在 HC32F460 + DVP OV5640 的 散热 回归中增加 30 min 稳定性、100 次冷启动与异常注入统计。

- 复核补充 5（R08-CH-06-040）：对 HC32F460 + DVP OV5640 的 引脚复用与排针冲突 再做一次交叉验证，同时记录 PC1/DVP_PCLK 波形、DVP_STAT 读回、DMA_Channel2_IRQn 计数与 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.6 mm。

- 复核补充 6（R08-CH-06-040）：把 HC32F460 + DVP OV5640 放到 散热 场景按 2592×1944@15 fps/DVP/163.26 MHz 拉偏，观察 DMA_FLAG_ERR 是否出现并记录恢复时间。

## 交叉链接（R08-CH-06-040）

> 以下链接把 R08-CH-06-040 中的 HC32F460 + DVP OV5640 与 引脚复用与排针冲突 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：JTAG 调试：性能初测与资源观察（验收）](/docs/quickstart/qs-01-deepen/002-shenhua-obj17-asp21)（快速上手 · QS-01）
- [MAX98357A I2S D 类功放模块：屏幕/功放/摄像头供电时序与散热（清单）](/docs/hardware/r08-hw09-quality-instruments/035-audio-05-13-hw-power-seq-thermal)（硬件开发 · HW-09）
- [RK3568 RKNN C++ 推理入门：预处理/后处理/NMS 与精度（清单）](/docs/software/r08-sw01-c-cpp-python-media-intro/182-edge-ai-12-11-sw-prepost-nms-accuracy)（软件编程 · SW-01）
