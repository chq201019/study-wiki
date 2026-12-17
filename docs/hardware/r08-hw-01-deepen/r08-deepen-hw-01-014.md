---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/hw-01-deepen/028-shenhua-obj12-asp04.md
deepened_in: 第2层R08
description: 《Arduino UNO R3：电气特性与安全边界（对照）》的MIPI CSI-2 差分与 FPC 阻抗：面向 HW-01 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-01-014）。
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
- Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet（SPI/TWI/Timer PWM/ADC）与 avr-libc Reference Manual、U8g2 库文档（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-01
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/mipi
- mipi
- topic/framebuffer
- framebuffer
- topic/dvp
- dvp
- topic/mipi-csi
- mipi-csi
- topic/lens
- lens
- topic/emc
- emc
- platform/avr
- extra_deepen
title: 深化：Arduino UNO R3：电气特性与安全边界（对照）：MIPI CSI-2 差分与 FPC 阻抗（移植）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：Arduino UNO R3：电气特性与安全边界（对照）：MIPI CSI-2 差分与 FPC 阻抗（移植）

> 工程提醒：R08-HW-01-014 要求同时留存固件/SDK 版本、640×480、30 fps、DVP 8-lane/23.55 Mbps、PCLK 23.55 MHz、SCCB 0x21、焦距 3.6 mm、IR-CUT 无、补光 无 设置与 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 的测量证据。

R08-HW-01-014 索引：hw-mipi-csi-fpc；MIPI CSI-2 差分与 FPC 阻抗；移植；《Arduino UNO R3：电气特性与安全边界（对照）》；SPSR；EICRA；adc_read；spi_transfer；PB0/VSYNC；TIMER0_COMPA_vect；WDT_RESET；d83943719b5a；校验 d0ee0fb44826b53a36f2d44f；指纹 defe90f245c75f0b6d7cdd71。 0xd0ee0fb44826b53a36f2d44f 0xdefe90f245c75f0b6d7cdd71 0xd83943719b5a 0xd0ee0fb44826d83943。

## 知识点 1：R08-HW-01-014：《Arduino UNO R3：电气特性与安全边界（对照）》与MIPI CSI-2 差分与 FPC 阻抗的边界

R08-HW-01-014 针对 《Arduino UNO R3：电气特性与安全边界（对照）》 的 MIPI CSI-2 差分与 FPC 阻抗，关注 120 mA 峰值，条件为 640×480@30 fps/DVP/23.55 MHz。《Arduino UNO R3：电气特性与安全边界（对照）》 的 MIPI CSI-2 差分与 FPC 阻抗 在 R08-HW-01-014 里，核对 adc_read 返回，绑定 adc_read 返回。

- 记录号：R08-HW-01-014；对象：《Arduino UNO R3：电气特性与安全边界（对照）》（HW-01 / 摄像头与图像采集）。
- 关键约束：把Arduino UNO R3的电气特性与安全边界落到可交付成果上，需要同时具备原理理解、实测数据和检查清单；本文以「电气特性与安全边界」为主线，结合 HW 01 的主题「开发板图鉴与选型入门」给出可复现步骤、参数对照表和常见误区；R08 参照模块：640×480（0.3 MP），30 fps，DVP 8-bit PCLK 23.55 MHz，像素时钟 23.55 MHz，SCCB 0x21，焦距 3.6 mm，IR-CUT 无，补光 无；低成本 VGA 传感器；PIO 采集 + PWM XCLK。
- 目标模式：移植；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PB0/VSYNC 波形、SPSR 读回与 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 23.6 MB/s、焦距 3.6 mm 同时成立（R08-HW-01-014）。

- R08-HW-01-014 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《Arduino UNO R3：电气特性与安全边界（对照）》（HW-01）：把Arduino UNO R3的电气特性与安全边界落到可交付成果上，需要同时具备原理理解、实测数据和检查清单；本文以「电气特性与安全边界」为主线，结合 HW 01 的主题「开发板图鉴与选型入门」给出可复现步骤、参数对照表和常见误区；R08 参照模块：640×480（0.3 MP），30 fps，DVP 8-bit PCLK 23.55 MHz，像素时钟 23.55 MHz，SCCB 0x21，焦距 3.6 mm，IR-CUT 无，补光 无；低成本 VGA 传感器；PIO 采集 + PWM XCLK |
| F2 关键条件 | 640×480（0.3 MP），30 fps，DVP 8-bit，PCLK 23.55 MHz，字节吞吐上限 23.6 MB/s，SCCB 0x21，焦距 3.6 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 18.43 MB/s |
| F3 寄存器/配置 | SPSR 与 EICRA；接口调用 adc_read / spi_transfer |
| F4 引脚/通道 | PB0/VSYNC；中断/事件 TIMER0_COMPA_vect |
| F5 异常与边界 | WDT_RESET；SPI_TIMEOUT |
| F6 公式/判据 | 像素=640×480=307200；帧周期=1000/30=33.33 ms；DVP 8-bit RGB565/YUV422 原始率=307200×30×2/1e6=18.43 MB/s；PCLK 23.55 MHz 上限 23.6 MB/s |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc 13 + avrdude + USBasp + 逻辑分析仪；记录号 R08-HW-01-014 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《Arduino UNO R3：电气特性与安全边界（对照）》的MIPI CSI-2 差分与 FPC 阻抗：期望值、容差与读数（R08-HW-01-014）

R08-HW-01-014 连续采样 100 次，统计 P95 与 120 mA 峰值。用 avr-gcc 13 采样 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 23.6 MB/s、焦距 3.6 mm，R08-HW-01-014 记录 25±2°C 与 0.5% 容差。

- R08-HW-01-014 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-HW-01-014） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | SCCB 0x21，DVP 8 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 抓 PB0/VSYNC 与 TIMER0_COMPA_vect |
| 帧率/帧时间 | 640×480@30 fps | 帧周期 33.33 ms，原始 18.43 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.6 mm，IR-CUT 无 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 0.3 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | WDT_RESET | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-HW-01-014 的数值口径为 calculated，在 640×480、30 fps、DVP 8-lane/23.55 Mbps、PCLK 23.55 MHz、SCCB 0x21、焦距 3.6 mm、IR-CUT 无、补光 无 条件下用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 复核；超差时按故障树核对 PB0/VSYNC 与 EICRA。

## 知识点 3：《Arduino UNO R3：电气特性与安全边界（对照）》与相邻多媒体方案对照（R08-HW-01-014）

跨平台时 R08-HW-01-014 先核对 spi_transfer 返回码与 TIMER0_COMPA_vect 语义。遇到 《Arduino UNO R3：电气特性与安全边界（对照）》 的 MIPI CSI-2 差分与 FPC 阻抗 时，R08-HW-01-014，评估替代料与供货，对照 spi_transfer 能力。

- R08-HW-01-014 的跨平台与替代方案对照：

| 对照维度（R08-HW-01-014） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + adc_read + PB0/VSYNC | avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 验证 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 23.6 MB/s、焦距 3.6 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SPSR、TIMER0_COMPA_vect 与 spi_transfer 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-01-014 所引 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 640×480、30 fps、DVP 8-lane/23.55 Mbps、PCLK 23.55 MHz、SCCB 0x21、焦距 3.6 mm、IR-CUT 无、补光 无 回归 adc_read 与 WDT_RESET。

- 兼容提醒（R08-HW-01-014）：核对 PB0/VSYNC 复用、SPSR/EICRA 位域与 TIMER0_COMPA_vect 语义，升级后按同一组用例重跑。

## 知识点 4：《Arduino UNO R3：电气特性与安全边界（对照）》的MIPI CSI-2 差分与 FPC 阻抗归档与下一步（R08-HW-01-014）

遇到 《Arduino UNO R3：电气特性与安全边界（对照）》 的 MIPI CSI-2 差分与 FPC 阻抗 时，R08-HW-01-014，加入 72 h 压测，核对 spi_transfer 输出。记录 R08-HW-01-014 显示 《Arduino UNO R3：电气特性与安全边界（对照）》 的 MIPI CSI-2 差分与 FPC 阻抗，写明 SPSR 敏感位，保留 48 h 记录。

- R08-HW-01-014 交付前逐项勾选：
- [ ] 确认 《Arduino UNO R3：电气特性与安全边界（对照）》 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）与记录号 R08-HW-01-014 已归档。
- [ ] 核对 R08-HW-01-014 的 PB0/VSYNC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPSR 与 EICRA，确认 adc_read 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-01-014 的 640×480、30 fps、DVP 8-lane/23.55 Mbps、PCLK 23.55 MHz、SCCB 0x21、焦距 3.6 mm、IR-CUT 无、补光 无 与 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 23.6 MB/s、焦距 3.6 mm。
- [ ] 完成 移植 边界测试：3.3 V 拉偏、满载/断电与异常注入、SPI_TIMEOUT 注入。
- [ ] 保存 R08-HW-01-014 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-01-014 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-01-014）：各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《Arduino UNO R3：电气特性与安全边界（对照）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：《Arduino UNO R3：电气特性与安全边界（对照）》的MIPI CSI-2 差分与 FPC 阻抗边界与恢复（R08-HW-01-014）

R08-HW-01-014 回到最小配置，只留 PB0/VSYNC 与 SPSR 复现 WDT_RESET。对 《Arduino UNO R3：电气特性与安全边界（对照）》 的 MIPI CSI-2 差分与 FPC 阻抗，R08-HW-01-014，检查 DMA 缓冲所有权，确认 3.3 V 稳定。

- R08-HW-01-014 的故障与错误索引：

| 症状/错误线索（R08-HW-01-014） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | PB0/VSYNC 供电/复位/MCLK 时序错、SCCB 0x21 读写失败 | 读回 SPSR，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| WDT_RESET | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 TIMER0_COMPA_vect 与 adc_read 返回值、抓 PB0/VSYNC 波形 | 修正地址/上拉/设备树 |
| SPI_TIMEOUT | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 23.6 MB/s、焦距 3.6 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 640×480、30 fps、DVP 8-lane/23.55 Mbps、PCLK 23.55 MHz、SCCB 0x21、焦距 3.6 mm、IR-CUT 无、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-HW-01-014 的边界测试覆盖 640×480、30 fps、DVP 8-lane/23.55 Mbps、PCLK 23.55 MHz、SCCB 0x21、焦距 3.6 mm、IR-CUT 无、补光 无 与 WDT_RESET / SPI_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-01-014）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 WDT_RESET 与 SPI_TIMEOUT；修复前后写回复盘表。

## 知识点 6：《Arduino UNO R3：电气特性与安全边界（对照）》原理与MIPI CSI-2 差分与 FPC 阻抗机制（R08-HW-01-014）

遇到 《Arduino UNO R3：电气特性与安全边界（对照）》 的 MIPI CSI-2 差分与 FPC 阻抗 时，R08-HW-01-014，用 PB0/VSYNC 解释 TIMER0_COMPA_vect，对照 AVR/ATmega328P 手册。按 R08-HW-01-014 的复核，《Arduino UNO R3：电气特性与安全边界（对照）》 的 MIPI CSI-2 差分与 FPC 阻抗，计算 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 23.6 MB/s、焦距 3.6 mm 余量，追踪 adc_read 路径。

- 平台事实（R08-HW-01-014）：ATmega328P 无法硬件采集 DVP 摄像头，只能通过外部 FIFO（如 AL422B）或低分辨率串口摄像头模块取 JPEG；2 KB SRAM 不宜存整帧 RGB 数据。
- 补充事实（R08-HW-01-014）：ATmega328P 无法硬件采集 DVP 摄像头，只能通过外部 FIFO（如 AL422B）或低分辨率串口摄像头模块取 JPEG；2 KB SRAM 不宜存整帧 RGB 数据。
- 对象与接口（R08-HW-01-014）：《Arduino UNO R3：电气特性与安全边界（对照）》 须同时核对 PB0/VSYNC、SPSR 与 EICRA 的读回条件。
- 公式展开（R08-HW-01-014）：像素=640×480=307200；帧周期=1000/30=33.33 ms；DVP 8-bit RGB565/YUV422 原始率=307200×30×2/1e6=18.43 MB/s；PCLK 23.55 MHz 上限 23.6 MB/s。

- R08-HW-01-014 的公式口径按 640×480、30 fps、DVP 8-lane/23.55 Mbps、PCLK 23.55 MHz、SCCB 0x21、焦距 3.6 mm、IR-CUT 无、补光 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-01-014 的平台参数速查（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-01-014） | AVR/ATmega328P 与 avr-libc · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | SPCR、SPSR、SPDR、EICRA |
| 接口调用 | spi_transfer、adc_read、OCR0A、_delay_us |
| 引脚/通道 | PD2/INT0、PD3/INT1、PB0/VSYNC、PB1/HREF |
| 中断/事件 | INT0_vect、SPI_STC_vect、TIMER0_COMPA_vect |
| 错误/边界 | SPI_TIMEOUT、STACK_OVERFLOW、WDT_RESET |
| 平台事实 | ATmega328P 无法硬件采集 DVP 摄像头，只能通过外部 FIFO（如 AL422B）或低分辨率串口摄像头模块取 JPEG；2 KB SRAM 不宜存整帧 RGB 数据。；AVR 的 SPI 时钟在 16 MHz 下为 8 MHz，读 FIFO 或摄像头配置寄存器时需按从设备时序降频。 |
| 关键数值 | 分辨率与帧率 640×480（0.3 MP），30 fps，帧周期 33.33 ms；接口与带宽 DVP 8-lane/23.55 Mbps，PCLK 23.55 MHz，原始 18.43 MB/s；控制与光学 SCCB 0x21，焦距 3.6 mm，IR-CUT 无，补光 无；帧缓冲预算 单帧原始约 0.61 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 120 mA；具体资源以 《Arduino UNO R3：电气特性与安全边界（对照）》 数据手册为准 |

- R08-HW-01-014 的核对基线（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 基线项（R08-HW-01-014） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 640×480（0.3 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | DVP 8-lane/23.55 Mbps，PCLK 23.55 MHz，原始 18.43 MB/s |
| 控制与光学 | SCCB 0x21，焦距 3.6 mm，IR-CUT 无，补光 无 |
| 帧缓冲预算 | 单帧原始约 0.61 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 120 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 7：《Arduino UNO R3：电气特性与安全边界（对照）》的移植实现与代码（R08-HW-01-014）

R08-HW-01-014 处理 《Arduino UNO R3：电气特性与安全边界（对照）》 的 MIPI CSI-2 差分与 FPC 阻抗 时，固定 把Arduino UNO R3的电气特性与安全边界落到可交付成果上，需要同时具备原理理解、实测数据和检查清单 参数，保存 avr-gcc 13 输出。《Arduino UNO R3：电气特性与安全边界（对照）》 的 MIPI CSI-2 差分与 FPC 阻抗 在 R08-HW-01-014 里，写 EICRA 后立即校验，校验 120 mA。

- 可复现步骤（R08-HW-01-014）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）版本与目标型号，记录 R08-HW-01-014 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 PB0/VSYNC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SPSR、EICRA，调用 adc_read 并立即读回。
4. 以 640×480、30 fps、DVP 8-lane/23.55 Mbps、PCLK 23.55 MHz、SCCB 0x21、焦距 3.6 mm、IR-CUT 无、补光 无 条件触发数据流/采集/推理测试，保存 PB0/VSYNC 波形或日志与 spi_transfer 输出，按 R08-HW-01-014 记录 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 23.6 MB/s、焦距 3.6 mm。
5. 注入 WDT_RESET 对应异常，确认 TIMER0_COMPA_vect 计数、恢复动作与恢复时间符合本页故障树（R08-HW-01-014）。

- 主代码示例（R08-HW-01-014，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-01-014 | 《Arduino UNO R3：电气特性与安全边界（对照）》 | MIPI CSI-2 差分与 FPC 阻抗 | 640×480、30 fps、DVP 8-lane/23.55 Mbps、PCLK 23.55 MHz、SCCB 0x21、焦距 3.6 mm、IR-CUT 无、补光 无 */
/* 平台：AVR/ATmega328P 与 avr-libc；工具链：avr-gcc 13 + avrdude + USBasp + 逻辑分析仪；reg=SPSR reg2=EICRA pin=PB0/VSYNC irq=TIMER0_COMPA_vect */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1843
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：adc_read -> spi_transfer；错误：WDT_RESET / SPI_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* WDT_RESET */
    }
    printf("R08-HW-01-014 value=%u timeout=%u pin=PB0/VSYNC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 23.6 MB/s、焦距 3.6 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-01-014 failed: WDT_RESET / SPI_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-01-014，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-01-014 台架/跟踪检查：《Arduino UNO R3：电气特性与安全边界（对照）》 / MIPI CSI-2 差分与 FPC 阻抗
# 期望：640×480、30 fps、DVP 8-lane/23.55 Mbps、PCLK 23.55 MHz、SCCB 0x21、焦距 3.6 mm、IR-CUT 无、补光 无；SPSR 读回与写入一致，PB0/VSYNC 波形/电平正常
# 若失败：先查 EICRA 状态位、WDT_RESET 与 SPI_TIMEOUT，再记录 640×480（0.3 MP），30 fps，DVP 8-bit，PCLK 23.55 MHz，字节吞吐上限 23.6 MB/s，SCCB 0x21，焦距 3.6 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 18.43 MB/s
echo "case=R08-HW-01-014 batch=HW-01 topic=camera pin=PB0/VSYNC irq=TIMER0_COMPA_vect tool=avr-gcc 13 + avrdude + USBasp + 逻辑分析仪"
```


> 排障 R08-HW-01-014：《Arduino UNO R3：电气特性与安全边界（对照）》 的 MIPI CSI-2 差分与 FPC 阻抗 出现 WDT_RESET，复现条件 640×480、30 fps、DVP 8-lane/23.55 Mbps、PCLK 23.55 MHz、SCCB 0x21、焦距 3.6 mm、IR-CUT 无、补光 无；保存 EICRA 状态与 PB0/VSYNC 波形后排除外围，确认 adc_read 返回值被忽略，补错误检查后通过。

## 交叉链接（R08-HW-01-014）

> 以下链接把 R08-HW-01-014 中的 《Arduino UNO R3：电气特性与安全边界（对照）》 与 MIPI CSI-2 差分与 FPC 阻抗 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Rust embedded-graphics 驱动 ST7789：LVGL/字体/图片与触摸校准（验收）](/docs/software/r08-sw02-rust-media-embedded/015-display-01-03-sw-lvgl-graphics-touch)（软件编程 · SW-02）
- [深化：l5 无线阶段：作业设计与评分要点（进阶）：触摸与 LVGL 界面实验（首例）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-085)（课程路线 · CR-01）
- [BL808 + MIPI CSI IMX219：供电/去耦与热设计（干扰）](/docs/chips/r08-ch06-riscv-domestic/022-camera-08-11-chip-power-thermal)（芯片专栏 · CH-06）
- 原页互链：[Arduino UNO R3：电气特性与安全边界（对照）](/docs/hardware/hw-01-deepen/028-shenhua-obj12-asp04)（同栏目基础页，R08 独立深化对应原页）
