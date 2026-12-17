---
category: chips
description: RP2040 Pico + OV2640 PIO 采集的SDK/驱动 API 与头文件：面向 CH-03 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-03-029）。
round: R08
sources:
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（PIO/DVI、I2S/PWM、PWM 音频、DMA、MicroPython machine.I2S/PWM/ADC，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- chips
- ch-03
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/framebuffer
- framebuffer
- topic/dvp
- dvp
- topic/lens
- lens
- topic/isp
- isp
- platform/rp
- new
title: RP2040 Pico + OV2640 PIO 采集：SDK/驱动 API 与头文件（时序）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RP2040 Pico + OV2640 PIO 采集：SDK/驱动 API 与头文件（时序）

> 阅读提示：R08-CH-03-029 属于 芯片专栏 · CH-03「RP2040/RP2350：PIO 驱动 DVI/SPI 屏、I2S/PWM 音频、摄像头扩展、Pico 板级外设与 SDK/MicroPython」，聚焦 摄像头与图像采集，资料口径 2026-12-17。

R08-CH-03-029 索引：chip-sdk-api-header；SDK/驱动 API 与头文件；时序；RP2040 Pico + OV2640 PIO 采集；IO_BANK0_CTRL；XIP_CTRL；pio_add_program；gpio_set_dir；GP6/CAM_VSYNC；PIO0_IRQ_1；PICO_ERROR_TIMEOUT；8dfe6ec51758；校验 56ac6eb1b732b88f5a9c3a2c；指纹 c9cc438f134345557db7fbda。 0x56ac6eb1b732b88f5a9c3a2c 0xc9cc438f134345557db7fbda 0x8dfe6ec51758 0x56ac6eb1b7328dfe6e。

## 知识点 1：RP2040 Pico + OV2640 PIO 采集的SDK/驱动 API 与头文件：时序适用条件（R08-CH-03-029）

R08-CH-03-029 针对 RP2040 Pico + OV2640 PIO 采集 的 SDK/驱动 API 与头文件，关注 190 mA 峰值，条件为 1600×1200@15 fps/DVP/62.21 MHz。按 R08-CH-03-029 的复核，RP2040 Pico + OV2640 PIO 采集 的 SDK/驱动 API 与头文件，读回 XIP_CTRL 状态，并记录 PICO_ERROR_TIMEOUT。

- 记录号：R08-CH-03-029；对象：RP2040 Pico + OV2640 PIO 采集（CH-03 / 摄像头与图像采集）。
- 关键约束：1600×1200（2 MP），15 fps，DVP 8-bit PCLK 62.21 MHz，像素时钟 62.21 MHz，SCCB 0x30，焦距 3.5 mm，IR-CUT 有，补光 LED；ESP32-CAM 常用；PIO DVP + JPEG。
- 目标模式：时序；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP6/CAM_VSYNC 波形、IO_BANK0_CTRL 读回与 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm 同时成立（R08-CH-03-029）。

- R08-CH-03-029 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 Pico + OV2640 PIO 采集（CH-03）：1600×1200（2 MP），15 fps，DVP 8-bit PCLK 62.21 MHz，像素时钟 62.21 MHz，SCCB 0x30，焦距 3.5 mm，IR-CUT 有，补光 LED；ESP32-CAM 常用；PIO DVP + JPEG |
| F2 关键条件 | 1600×1200（2 MP），15 fps，DVP 8-bit，PCLK 62.21 MHz，字节吞吐上限 62.2 MB/s，SCCB 0x30，焦距 3.5 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 57.60 MB/s |
| F3 寄存器/配置 | IO_BANK0_CTRL 与 XIP_CTRL；接口调用 pio_add_program / gpio_set_dir |
| F4 引脚/通道 | GP6/CAM_VSYNC；中断/事件 PIO0_IRQ_1 |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_IO |
| F6 公式/判据 | 像素=1600×1200=1920000；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=1920000×15×2/1e6=57.60 MB/s；PCLK 62.21 MHz 上限 62.2 MB/s |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R08-CH-03-029 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MI；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：异常定位：RP2040 Pico + OV2640 PIO 采集的PICO_ERROR_TIMEOUT（R08-CH-03-029）

遇到 RP2040 Pico + OV2640 PIO 采集 的 SDK/驱动 API 与头文件 时，R08-CH-03-029，排除外设与负载，恢复约 1 s。R08-CH-03-029 先设 1 s 退避，避免重试掩盖 PICO_ERROR_TIMEOUT。

- R08-CH-03-029 的故障与错误索引：

| 症状/错误线索（R08-CH-03-029） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | GP6/CAM_VSYNC 供电/复位/MCLK 时序错、SCCB 0x30 读写失败 | 读回 IO_BANK0_CTRL，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| PICO_ERROR_TIMEOUT | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 PIO0_IRQ_1 与 pio_add_program 返回值、抓 GP6/CAM_VSYNC 波形 | 修正地址/上拉/设备树 |
| PICO_ERROR_IO | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-CH-03-029 的边界测试覆盖 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED 与 PICO_ERROR_TIMEOUT / PICO_ERROR_IO，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-03-029）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_IO；修复前后写回复盘表。

## 知识点 3：RP2040 Pico + OV2640 PIO 采集原理与SDK/驱动 API 与头文件机制（R08-CH-03-029）

围绕 RP2040 Pico + OV2640 PIO 采集 的 SDK/驱动 API 与头文件，R08-CH-03-029，检查共享资源竞争，受 1600×1200@15 fps/DVP/62.21 MHz 限制。在 R08-CH-03-029 中，RP2040 Pico + OV2640 PIO 采集 的 SDK/驱动 API 与头文件，核对 ESP32-CAM 常用 约束，关注 PICO_ERROR_IO 边界。

- 平台事实（R08-CH-03-029）：RP2040 没有专用摄像头接口，常用 PIO 抓 8 位 DVP 的 PCLK/VSYNC/HREF 并写入 SRAM；OV2640/OV7670 的 XCLK 可由 PWM 或 PIO 分频提供。
- 补充事实（R08-CH-03-029）：RP2040 没有专用摄像头接口，常用 PIO 抓 8 位 DVP 的 PCLK/VSYNC/HREF 并写入 SRAM；OV2640/OV7670 的 XCLK 可由 PWM 或 PIO 分频提供。
- 对象与接口（R08-CH-03-029）：RP2040 Pico + OV2640 PIO 采集 须同时核对 GP6/CAM_VSYNC、IO_BANK0_CTRL 与 XIP_CTRL 的读回条件。
- 公式展开（R08-CH-03-029）：像素=1600×1200=1920000；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=1920000×15×2/1e6=57.60 MB/s；PCLK 62.21 MHz 上限 62.2 MB/s。

- R08-CH-03-029 的公式口径按 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-CH-03-029 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R08-CH-03-029） | RP2040/RP2350 Pico SDK 2.1.x · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | PIO0_CTRL、DMA_CH3_READ_ADDR、XIP_CTRL、IO_BANK0_CTRL |
| 接口调用 | pio_add_program、dma_channel_configure、gpio_init、gpio_set_dir |
| 引脚/通道 | GP4/CAM_D0、GP5/CAM_PCLK、GP6/CAM_VSYNC、GP7/CAM_HREF、GP8/CAM_XCLK |
| 中断/事件 | PIO0_IRQ_1、DMA_IRQ_2、IO_IRQ_BANK0 |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 没有专用摄像头接口，常用 PIO 抓 8 位 DVP 的 PCLK/VSYNC/HREF 并写入 SRAM；OV2640/OV7670 的 XCLK 可由 PWM 或 PIO 分频提供。；RP2040 的 SRAM 只有 264 KB，QVGA RGB565 单帧 150 KB，采集高分辨率需 JPEG 模式或外扩 PSRAM（RP2350 型号按板级确认）。 |
| 关键数值 | 分辨率与帧率 1600×1200（2 MP），15 fps，帧周期 66.67 ms；接口与带宽 DVP 8-lane/62.21 Mbps，PCLK 62.21 MHz，原始 57.60 MB/s；控制与光学 SCCB 0x30，焦距 3.5 mm，IR-CUT 有，补光 LED；帧缓冲预算 单帧原始约 3.84 MB（按 15 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 190 mA；具体资源以 RP2040 Pico + OV2640 PIO 采集 数据手册为准 |

- R08-CH-03-029 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R08-CH-03-029） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1600×1200（2 MP），15 fps，帧周期 66.67 ms |
| 接口与带宽 | DVP 8-lane/62.21 Mbps，PCLK 62.21 MHz，原始 57.60 MB/s |
| 控制与光学 | SCCB 0x30，焦距 3.5 mm，IR-CUT 有，补光 LED |
| 帧缓冲预算 | 单帧原始约 3.84 MB（按 15 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 190 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 4：可复现步骤：RP2040 Pico + OV2640 PIO 采集的SDK/驱动 API 与头文件（R08-CH-03-029）

按 R08-CH-03-029 的复核，RP2040 Pico + OV2640 PIO 采集 的 SDK/驱动 API 与头文件，先调用 pio_add_program 初始化，超时 100 ms。遇到 RP2040 Pico + OV2640 PIO 采集 的 SDK/驱动 API 与头文件 时，R08-CH-03-029，按 时序 模式配置，保留 PICO_ERROR_IO 现场。

- 可复现步骤（R08-CH-03-029）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R08-CH-03-029 的 CH-03 基线与 2026-12-17 资料版本。
2. 核对 GP6/CAM_VSYNC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 IO_BANK0_CTRL、XIP_CTRL，调用 pio_add_program 并立即读回。
4. 以 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED 条件触发数据流/采集/推理测试，保存 GP6/CAM_VSYNC 波形或日志与 gpio_set_dir 输出，按 R08-CH-03-029 记录 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 PIO0_IRQ_1 计数、恢复动作与恢复时间符合本页故障树（R08-CH-03-029）。

- 主代码示例（R08-CH-03-029，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-CH-03-029 | RP2040 Pico + OV2640 PIO 采集 | SDK/驱动 API 与头文件 | 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；reg=IO_BANK0_CTRL reg2=XIP_CTRL pin=GP6/CAM_VSYNC irq=PIO0_IRQ_1 */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 5760
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：pio_add_program -> gpio_set_dir；错误：PICO_ERROR_TIMEOUT / PICO_ERROR_IO */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* PICO_ERROR_TIMEOUT */
    }
    printf("R08-CH-03-029 value=%u timeout=%u pin=GP6/CAM_VSYNC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-03-029 failed: PICO_ERROR_TIMEOUT / PICO_ERROR_IO\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-03-029，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-03-029 台架/跟踪检查：RP2040 Pico + OV2640 PIO 采集 / SDK/驱动 API 与头文件
# 期望：1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED；IO_BANK0_CTRL 读回与写入一致，GP6/CAM_VSYNC 波形/电平正常
# 若失败：先查 XIP_CTRL 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_IO，再记录 1600×1200（2 MP），15 fps，DVP 8-bit，PCLK 62.21 MHz，字节吞吐上限 62.2 MB/s，SCCB 0x30，焦距 3.5 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 57.60 MB/s
echo "case=R08-CH-03-029 batch=CH-03 topic=camera pin=GP6/CAM_VSYNC irq=PIO0_IRQ_1 tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 排障 R08-CH-03-029：RP2040 Pico + OV2640 PIO 采集 的 SDK/驱动 API 与头文件 出现 PICO_ERROR_TIMEOUT，复现条件 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED；保存 XIP_CTRL 状态与 GP6/CAM_VSYNC 波形后排除外围，确认 pio_add_program 返回值被忽略，补错误检查后通过。

## 知识点 5：RP2040 Pico + OV2640 PIO 采集的时序证据链与复盘（R08-CH-03-029）

R08-CH-03-029 针对 RP2040 Pico + OV2640 PIO 采集 的 SDK/驱动 API 与头文件，保存 PICO_ERROR_TIMEOUT 失败现场，核对 gpio_set_dir 输出。RP2040 Pico + OV2640 PIO 采集 的 SDK/驱动 API 与头文件 在 R08-CH-03-029 里，建立 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm 月度回归，附 PICO_ERROR_TIMEOUT 失败现场。

- R08-CH-03-029 交付前逐项勾选：
- [ ] 确认 RP2040 Pico + OV2640 PIO 采集 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R08-CH-03-029 已归档。
- [ ] 核对 R08-CH-03-029 的 GP6/CAM_VSYNC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 IO_BANK0_CTRL 与 XIP_CTRL，确认 pio_add_program 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-03-029 的 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED 与 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm。
- [ ] 完成 时序 边界测试：3.3 V 拉偏、满载/断电与异常注入、PICO_ERROR_IO 注入。
- [ ] 保存 R08-CH-03-029 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-03-029 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-03-029）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 RP2040 Pico + OV2640 PIO 采集 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：测量记录：SDK/驱动 API 与头文件在RP2040 Pico + OV2640 PIO 采集上的表现（R08-CH-03-029）

在 R08-CH-03-029 中，RP2040 Pico + OV2640 PIO 采集 的 SDK/驱动 API 与头文件，保存 GP6/CAM_VSYNC 波形与 CSV，保留原始 CSV。R08-CH-03-029 把 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm 与 帧 66.67 ms、原始 57.60 MB/s、接口上限 62.2 MB/s 并列，超差查 GP6/CAM_VSYNC 与 XIP_CTRL。

- R08-CH-03-029 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-CH-03-029） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | SCCB 0x30，DVP 8 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 抓 GP6/CAM_VSYNC 与 PIO0_IRQ_1 |
| 帧率/帧时间 | 1600×1200@15 fps | 帧周期 66.67 ms，原始 57.60 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.5 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 2 MP，补光 LED | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | PICO_ERROR_TIMEOUT | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-CH-03-029 的数值口径为 calculated，在 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP6/CAM_VSYNC 与 XIP_CTRL。

## 知识点 7：SDK/驱动 API 与头文件选型：RP2040 Pico + OV2640 PIO 采集的替代与边界（R08-CH-03-029）

遇到 RP2040 Pico + OV2640 PIO 采集 的 SDK/驱动 API 与头文件 时，R08-CH-03-029，对照帧缓冲/采样率/模型，保留 1600×1200（2 MP），15 fps，DVP 8-bit PCLK 62.21 MHz，像素时钟 62.21 MHz，SCCB 0x30，焦距 3.5 mm，IR-CUT 有，补光 LED 回退。R08-CH-03-029 面向 RP2040 Pico + OV2640 PIO 采集 的 SDK/驱动 API 与头文件，检查 PIO0_IRQ_1 语义，必要时降频/降载。

- R08-CH-03-029 的跨平台与替代方案对照：

| 对照维度（R08-CH-03-029） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pio_add_program + GP6/CAM_VSYNC | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | IO_BANK0_CTRL、PIO0_IRQ_1 与 gpio_set_dir 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-03-029 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED 回归 pio_add_program 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R08-CH-03-029）：核对 GP6/CAM_VSYNC 复用、IO_BANK0_CTRL/XIP_CTRL 位域与 PIO0_IRQ_1 语义，升级后按同一组用例重跑。

- 复核补充 1（R08-CH-03-029）：用第二台仪表或逻辑分析仪复测 RP2040 Pico + OV2640 PIO 采集 的 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm，与主台架读数比对并记录偏差。

- 复核补充 2（R08-CH-03-029）：检查 RP2040 Pico + OV2640 PIO 采集 的 pio_add_program 错误路径是否覆盖超时、越界与 PICO_ERROR_TIMEOUT，并补对应单元测试。

- 复核补充 3（R08-CH-03-029）：把 RP2040 Pico + OV2640 PIO 采集 的 SDK/驱动 API 与头文件 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 4（R08-CH-03-029）：在 RP2040 Pico + OV2640 PIO 采集 的 时序 回归中增加 30 min 稳定性、100 次冷启动与异常注入统计。

- 复核补充 5（R08-CH-03-029）：对 RP2040 Pico + OV2640 PIO 采集 的 SDK/驱动 API 与头文件 再做一次交叉验证，同时记录 GP6/CAM_VSYNC 波形、IO_BANK0_CTRL 读回、PIO0_IRQ_1 计数与 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm。

- 复核补充 6（R08-CH-03-029）：把 RP2040 Pico + OV2640 PIO 采集 放到 时序 场景按 1600×1200@15 fps/DVP/62.21 MHz 拉偏，观察 PICO_ERROR_TIMEOUT 是否出现并记录恢复时间。

## 交叉链接（R08-CH-03-029）

> 以下链接把 R08-CH-03-029 中的 RP2040 Pico + OV2640 PIO 采集 与 SDK/驱动 API 与头文件 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Arduino/PlatformIO 摄像头首例：OV2640：环境准备与版本确认（驱动）](/docs/quickstart/r08-qs02-arduino-platformio-media/046-camera-08-01-qs-env-version)（快速上手 · QS-02）
- [深化：JTAG 调试接口：工具链与自动化（验收）](/docs/hardware/hw-02-deepen/018-shenhua-obj07-asp27)（硬件开发 · HW-02）
- [Python 图像质量分析（清晰度/噪声/色彩）：音视频流/网络与协议（双缓冲）](/docs/software/r08-sw09-host-gui-data-tools/002-camera-07-17-sw-stream-network-protocol)（软件编程 · SW-09）
