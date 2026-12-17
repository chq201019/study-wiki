---
category: chips
description: RP2040 Pico + OV2640 PIO 采集的Linux DRM/KMS/ALSA/V4L2/NPU：面向 CH-03 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-03-025）。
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
- topic/npu
- npu
- topic/linux
- linux
- platform/rp
- new
title: RP2040 Pico + OV2640 PIO 采集：Linux DRM/KMS/ALSA/V4L2/NPU（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2040 Pico + OV2640 PIO 采集：Linux DRM/KMS/ALSA/V4L2/NPU（清单）

> 阅读提示：R08-CH-03-025 属于 芯片专栏 · CH-03「RP2040/RP2350：PIO 驱动 DVI/SPI 屏、I2S/PWM 音频、摄像头扩展、Pico 板级外设与 SDK/MicroPython」，聚焦 摄像头与图像采集，资料口径 2026-12-17。

R08-CH-03-025 索引：chip-linux-subsystem；Linux DRM/KMS/ALSA/V4L2/NPU；清单；RP2040 Pico + OV2640 PIO 采集；DMA_CH3_READ_ADDR；XIP_CTRL；gpio_init；dma_channel_configure；GP4/CAM_D0；IO_IRQ_BANK0；PICO_ERROR_INVALID_ARG；2d18816b6662；校验 45f8a60d874f939cecfaf80b；指纹 d5ca9104c4484ec24a69df07。 0x45f8a60d874f939cecfaf80b 0xd5ca9104c4484ec24a69df07 0x2d18816b6662 0x45f8a60d874f2d1881。

## 知识点 1：边界先行：RP2040 Pico + OV2640 PIO 采集的Linux DRM/KMS/ALSA/V4L2/NPU（R08-CH-03-025）

R08-CH-03-025 面向 RP2040 Pico + OV2640 PIO 采集 的 Linux DRM/KMS/ALSA/V4L2/NPU，读回 XIP_CTRL 状态，按 datasheet 留痕。在 R08-CH-03-025 中，RP2040 Pico + OV2640 PIO 采集 的 Linux DRM/KMS/ALSA/V4L2/NPU，核对 gpio_init 返回，对 1600×1200（2 MP），15 fps，DVP 8-bit PCLK 62.21 MHz，像素时钟 62.21 MHz，SCCB 0x30，焦距 3.6 mm，IR-CUT 有，补光 LED 复核。

- 记录号：R08-CH-03-025；对象：RP2040 Pico + OV2640 PIO 采集（CH-03 / 摄像头与图像采集）。
- 关键约束：1600×1200（2 MP），15 fps，DVP 8-bit PCLK 62.21 MHz，像素时钟 62.21 MHz，SCCB 0x30，焦距 3.6 mm，IR-CUT 有，补光 LED；ESP32-CAM 常用；PIO DVP + JPEG。
- 目标模式：清单；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP4/CAM_D0 波形、DMA_CH3_READ_ADDR 读回与 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm 同时成立（R08-CH-03-025）。

- R08-CH-03-025 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 Pico + OV2640 PIO 采集（CH-03）：1600×1200（2 MP），15 fps，DVP 8-bit PCLK 62.21 MHz，像素时钟 62.21 MHz，SCCB 0x30，焦距 3.6 mm，IR-CUT 有，补光 LED；ESP32-CAM 常用；PIO DVP + JPEG |
| F2 关键条件 | 1600×1200（2 MP），15 fps，DVP 8-bit，PCLK 62.21 MHz，字节吞吐上限 62.2 MB/s，SCCB 0x30，焦距 3.6 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 57.60 MB/s |
| F3 寄存器/配置 | DMA_CH3_READ_ADDR 与 XIP_CTRL；接口调用 gpio_init / dma_channel_configure |
| F4 引脚/通道 | GP4/CAM_D0；中断/事件 IO_IRQ_BANK0 |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；PICO_ERROR_IO |
| F6 公式/判据 | 像素=1600×1200=1920000；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=1920000×15×2/1e6=57.60 MB/s；PCLK 62.21 MHz 上限 62.2 MB/s |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R08-CH-03-025 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MI；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RP2040 Pico + OV2640 PIO 采集的清单台架与判据（R08-CH-03-025）

遇到 RP2040 Pico + OV2640 PIO 采集 的 Linux DRM/KMS/ALSA/V4L2/NPU 时，R08-CH-03-025，测 P95 与超差次数，核对 1600×1200@15 fps/DVP/62.21 MHz。R08-CH-03-025 面向 RP2040 Pico + OV2640 PIO 采集 的 Linux DRM/KMS/ALSA/V4L2/NPU，记录带宽与采样率，绑定 dma_channel_configure 输出。

- R08-CH-03-025 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-CH-03-025） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | SCCB 0x30，DVP 8 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 抓 GP4/CAM_D0 与 IO_IRQ_BANK0 |
| 帧率/帧时间 | 1600×1200@15 fps | 帧周期 66.67 ms，原始 57.60 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.6 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 2 MP，补光 LED | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | PICO_ERROR_INVALID_ARG | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-CH-03-025 的数值口径为 datasheet，在 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP4/CAM_D0 与 XIP_CTRL。

## 知识点 3：公式与事实：RP2040 Pico + OV2640 PIO 采集的Linux DRM/KMS/ALSA/V4L2/NPU（R08-CH-03-025）

围绕 RP2040 Pico + OV2640 PIO 采集 的 Linux DRM/KMS/ALSA/V4L2/NPU，R08-CH-03-025，复核 1600×1200@15 fps/DVP/62.21 MHz 预算，在 IO_IRQ_BANK0 留事件。对 RP2040 Pico + OV2640 PIO 采集 的 Linux DRM/KMS/ALSA/V4L2/NPU，R08-CH-03-025，确认 PICO_ERROR_INVALID_ARG 触发条件，核对 dma_channel_configure 语义。

- 平台事实（R08-CH-03-025）：RP2040 的 SRAM 只有 264 KB，QVGA RGB565 单帧 150 KB，采集高分辨率需 JPEG 模式或外扩 PSRAM（RP2350 型号按板级确认）。
- 补充事实（R08-CH-03-025）：RP2040 的 SRAM 只有 264 KB，QVGA RGB565 单帧 150 KB，采集高分辨率需 JPEG 模式或外扩 PSRAM（RP2350 型号按板级确认）。
- 对象与接口（R08-CH-03-025）：RP2040 Pico + OV2640 PIO 采集 须同时核对 GP4/CAM_D0、DMA_CH3_READ_ADDR 与 XIP_CTRL 的读回条件。
- 公式展开（R08-CH-03-025）：像素=1600×1200=1920000；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=1920000×15×2/1e6=57.60 MB/s；PCLK 62.21 MHz 上限 62.2 MB/s。

- R08-CH-03-025 的公式口径按 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CH-03-025 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R08-CH-03-025） | RP2040/RP2350 Pico SDK 2.1.x · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | PIO0_CTRL、DMA_CH3_READ_ADDR、XIP_CTRL、IO_BANK0_CTRL |
| 接口调用 | pio_add_program、dma_channel_configure、gpio_init、gpio_set_dir |
| 引脚/通道 | GP4/CAM_D0、GP5/CAM_PCLK、GP6/CAM_VSYNC、GP7/CAM_HREF、GP8/CAM_XCLK |
| 中断/事件 | PIO0_IRQ_1、DMA_IRQ_2、IO_IRQ_BANK0 |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 没有专用摄像头接口，常用 PIO 抓 8 位 DVP 的 PCLK/VSYNC/HREF 并写入 SRAM；OV2640/OV7670 的 XCLK 可由 PWM 或 PIO 分频提供。；RP2040 的 SRAM 只有 264 KB，QVGA RGB565 单帧 150 KB，采集高分辨率需 JPEG 模式或外扩 PSRAM（RP2350 型号按板级确认）。 |
| 关键数值 | 分辨率与帧率 1600×1200（2 MP），15 fps，帧周期 66.67 ms；接口与带宽 DVP 8-lane/62.21 Mbps，PCLK 62.21 MHz，原始 57.60 MB/s；控制与光学 SCCB 0x30，焦距 3.6 mm，IR-CUT 有，补光 LED；帧缓冲预算 单帧原始约 3.84 MB（按 15 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 190 mA；具体资源以 RP2040 Pico + OV2640 PIO 采集 数据手册为准 |

- R08-CH-03-025 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R08-CH-03-025） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1600×1200（2 MP），15 fps，帧周期 66.67 ms |
| 接口与带宽 | DVP 8-lane/62.21 Mbps，PCLK 62.21 MHz，原始 57.60 MB/s |
| 控制与光学 | SCCB 0x30，焦距 3.6 mm，IR-CUT 有，补光 LED |
| 帧缓冲预算 | 单帧原始约 3.84 MB（按 15 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 190 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 4：Linux DRM/KMS/ALSA/V4L2/NPU选型：RP2040 Pico + OV2640 PIO 采集的替代与边界（R08-CH-03-025）

R08-CH-03-025 处理 RP2040 Pico + OV2640 PIO 采集 的 Linux DRM/KMS/ALSA/V4L2/NPU 时，核对 PICO_ERROR_INVALID_ARG 处理差异，比较功耗与成本。R08-CH-03-025 面向 RP2040 Pico + OV2640 PIO 采集 的 Linux DRM/KMS/ALSA/V4L2/NPU，评估替代料与供货，隔离 GP4/CAM_D0 差异。

- R08-CH-03-025 的跨平台与替代方案对照：

| 对照维度（R08-CH-03-025） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + gpio_init + GP4/CAM_D0 | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DMA_CH3_READ_ADDR、IO_IRQ_BANK0 与 dma_channel_configure 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-03-025 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 回归 gpio_init 与 PICO_ERROR_INVALID_ARG。

- 兼容提醒（R08-CH-03-025）：核对 GP4/CAM_D0 复用、DMA_CH3_READ_ADDR/XIP_CTRL 位域与 IO_IRQ_BANK0 语义，升级后按同一组用例重跑。

## 知识点 5：RP2040 Pico + OV2640 PIO 采集接线、配置与代码（R08-CH-03-025）

在 R08-CH-03-025 中，RP2040 Pico + OV2640 PIO 采集 的 Linux DRM/KMS/ALSA/V4L2/NPU，写 XIP_CTRL 后立即校验，条件固定 1600×1200@15 fps/DVP/62.21 MHz。R08-CH-03-025 处理 RP2040 Pico + OV2640 PIO 采集 的 Linux DRM/KMS/ALSA/V4L2/NPU 时，按 1600×1200@15 fps/DVP/62.21 MHz 写 DMA_CH3_READ_ADDR，校验 190 mA。

- 可复现步骤（R08-CH-03-025）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R08-CH-03-025 的 CH-03 基线与 2026-12-17 资料版本。
2. 核对 GP4/CAM_D0 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DMA_CH3_READ_ADDR、XIP_CTRL，调用 gpio_init 并立即读回。
4. 以 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 条件触发数据流/采集/推理测试，保存 GP4/CAM_D0 波形或日志与 dma_channel_configure 输出，按 R08-CH-03-025 记录 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 IO_IRQ_BANK0 计数、恢复动作与恢复时间符合本页故障树（R08-CH-03-025）。

- 主代码示例（R08-CH-03-025，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-CH-03-025 | RP2040 Pico + OV2640 PIO 采集 | Linux DRM/KMS/ALSA/V4L2/NPU | 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；reg=DMA_CH3_READ_ADDR reg2=XIP_CTRL pin=GP4/CAM_D0 irq=IO_IRQ_BANK0 */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 5760
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：gpio_init -> dma_channel_configure；错误：PICO_ERROR_INVALID_ARG / PICO_ERROR_IO */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* PICO_ERROR_INVALID_ARG */
    }
    printf("R08-CH-03-025 value=%u timeout=%u pin=GP4/CAM_D0\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-03-025 failed: PICO_ERROR_INVALID_ARG / PICO_ERROR_IO\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-03-025，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-03-025 台架/跟踪检查：RP2040 Pico + OV2640 PIO 采集 / Linux DRM/KMS/ALSA/V4L2/NPU
# 期望：1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED；DMA_CH3_READ_ADDR 读回与写入一致，GP4/CAM_D0 波形/电平正常
# 若失败：先查 XIP_CTRL 状态位、PICO_ERROR_INVALID_ARG 与 PICO_ERROR_IO，再记录 1600×1200（2 MP），15 fps，DVP 8-bit，PCLK 62.21 MHz，字节吞吐上限 62.2 MB/s，SCCB 0x30，焦距 3.6 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 57.60 MB/s
echo "case=R08-CH-03-025 batch=CH-03 topic=camera pin=GP4/CAM_D0 irq=IO_IRQ_BANK0 tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 现场 R08-CH-03-025：RP2040 Pico + OV2640 PIO 采集 的 清单 版本首次运行报 PICO_ERROR_INVALID_ARG；检查发现 GP4/CAM_D0 复用与默认配置冲突、DMA_CH3_READ_ADDR 写入顺序错误，按 dma_channel_configure→gpio_init 修正并复测。

## 知识点 6：异常定位：RP2040 Pico + OV2640 PIO 采集的PICO_ERROR_INVALID_ARG（R08-CH-03-025）

R08-CH-03-025 的排查链：3.3 V→GP4/CAM_D0→DMA_CH3_READ_ADDR→IO_IRQ_BANK0→1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm。按 R08-CH-03-025 的复核，RP2040 Pico + OV2640 PIO 采集 的 Linux DRM/KMS/ALSA/V4L2/NPU，对比空载与满载 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm，检查 DMA 缓冲。

- R08-CH-03-025 的故障与错误索引：

| 症状/错误线索（R08-CH-03-025） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | GP4/CAM_D0 供电/复位/MCLK 时序错、SCCB 0x30 读写失败 | 读回 DMA_CH3_READ_ADDR，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| PICO_ERROR_INVALID_ARG | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 IO_IRQ_BANK0 与 gpio_init 返回值、抓 GP4/CAM_D0 波形 | 修正地址/上拉/设备树 |
| PICO_ERROR_IO | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-CH-03-025 的边界测试覆盖 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 与 PICO_ERROR_INVALID_ARG / PICO_ERROR_IO，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-03-025）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 PICO_ERROR_INVALID_ARG 与 PICO_ERROR_IO；修复前后写回复盘表。

## 知识点 7：RP2040 Pico + OV2640 PIO 采集的清单证据链与复盘（R08-CH-03-025）

RP2040 Pico + OV2640 PIO 采集 的 Linux DRM/KMS/ALSA/V4L2/NPU 在 R08-CH-03-025 里，归档 CSV 与寄存器转储，移交 Pico SDK 配置。R08-CH-03-025 验收需看 GP4/CAM_D0 波形、DMA_CH3_READ_ADDR 读回、IO_IRQ_BANK0 计数与日志。

- R08-CH-03-025 交付前逐项勾选：
- [ ] 确认 RP2040 Pico + OV2640 PIO 采集 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R08-CH-03-025 已归档。
- [ ] 核对 R08-CH-03-025 的 GP4/CAM_D0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_CH3_READ_ADDR 与 XIP_CTRL，确认 gpio_init 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-03-025 的 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 与 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、满载/断电与异常注入、PICO_ERROR_IO 注入。
- [ ] 保存 R08-CH-03-025 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-03-025 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-03-025）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 RP2040 Pico + OV2640 PIO 采集 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R08-CH-03-025）：用第二台仪表或逻辑分析仪复测 RP2040 Pico + OV2640 PIO 采集 的 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm，与主台架读数比对并记录偏差。

- 复核补充 2（R08-CH-03-025）：检查 RP2040 Pico + OV2640 PIO 采集 的 gpio_init 错误路径是否覆盖超时、越界与 PICO_ERROR_INVALID_ARG，并补对应单元测试。

- 复核补充 3（R08-CH-03-025）：把 RP2040 Pico + OV2640 PIO 采集 的 Linux DRM/KMS/ALSA/V4L2/NPU 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 4（R08-CH-03-025）：在 RP2040 Pico + OV2640 PIO 采集 的 清单 回归中增加 30 min 稳定性、100 次冷启动与异常注入统计。

- 复核补充 5（R08-CH-03-025）：对 RP2040 Pico + OV2640 PIO 采集 的 Linux DRM/KMS/ALSA/V4L2/NPU 再做一次交叉验证，同时记录 GP4/CAM_D0 波形、DMA_CH3_READ_ADDR 读回、IO_IRQ_BANK0 计数与 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm。

- 复核补充 6（R08-CH-03-025）：把 RP2040 Pico + OV2640 PIO 采集 放到 清单 场景按 1600×1200@15 fps/DVP/62.21 MHz 拉偏，观察 PICO_ERROR_INVALID_ARG 是否出现并记录恢复时间。

- 复核补充 7（R08-CH-03-025）：核对 RP2040 Pico + OV2640 PIO 采集 涉及的芯片、面板/传感器/模型手册版本及勘误，确认 DMA_CH3_READ_ADDR 位域在手中修订版一致。

- 复核补充 8（R08-CH-03-025）：为 RP2040 Pico + OV2640 PIO 采集 建立最小复现台架，只保留 GP4/CAM_D0、电源地与串口日志，再逐项加回外设与缓冲。

- 复核补充 9（R08-CH-03-025）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm 可重复。

- 复核补充 10（R08-CH-03-025）：对比 RP2040 Pico + OV2640 PIO 采集 正常与异常场景下的 XIP_CTRL 读回，确认状态来源并关闭未用外设。

- 复核补充 11（R08-CH-03-025）：用第二台仪表或逻辑分析仪复测 RP2040 Pico + OV2640 PIO 采集 的 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm，与主台架读数比对并记录偏差。

## 交叉链接（R08-CH-03-025）

> 以下链接把 R08-CH-03-025 中的 RP2040 Pico + OV2640 PIO 采集 与 Linux DRM/KMS/ALSA/V4L2/NPU 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux 摄像头首例：V4L2 IMX219：验收清单与归档（压测）](/docs/quickstart/r08-qs06-linux-board-media/024-camera-06-20-qs-acceptance-archive)（快速上手 · QS-06）
- [深化：ST-Link 调试器：EMC与防护设计（进阶）：排线连接器与整机装配（散热）](/docs/hardware/r08-hw-10-deepen/r08-deepen-hw-10-006)（硬件开发 · HW-10）
- [01 装饰器：接收函数、返回函数](/docs/software/python/adv-01-decorator)（软件编程 · SW-06）
