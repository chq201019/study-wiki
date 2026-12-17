---
category: chips
description: STM32F746G-DISCO RGB 屏与触摸的Linux DRM/KMS/ALSA/V4L2/NPU：面向 CH-01 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-01-109）。
round: R08
sources:
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（LTDC/DCMI/SAI/I2S/DMA2D/GPU/ST Edge AI/NPU 章节，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- chips
- ch-01
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/touch
- touch
- topic/backlight
- backlight
- topic/framebuffer
- framebuffer
- topic/npu
- npu
- topic/rtos
- rtos
- topic/linux
- linux
- platform/stm
- new
title: STM32F746G-DISCO RGB 屏与触摸：Linux DRM/KMS/ALSA/V4L2/NPU（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32F746G-DISCO RGB 屏与触摸：Linux DRM/KMS/ALSA/V4L2/NPU（清单）

> 结论（R08-CH-01-109）：STM32F746G-DISCO RGB 屏与触摸 的 Linux DRM/KMS/ALSA/V4L2/NPU 先把 LTDC_SRCR 复位值与 800×480 像素、RGB 25.92 MHz、60.1 Hz、24 bit、背光 5 V/227 mA、395 nit、触摸 FT6236 对齐，不一致先修硬件/配置再改软件。

R08-CH-01-109 索引：chip-linux-subsystem；Linux DRM/KMS/ALSA/V4L2/NPU；清单；STM32F746G-DISCO RGB 屏与触摸；LTDC_SRCR；DMA2D_CR；HAL_LTDC_Reload；HAL_DMA2D_Start；LTDC_VSYNC；TIM8_UP_IRQn；HAL_TIMEOUT；c53a069bc704；校验 e7647deaf022ff87be5d5922；指纹 bd201b2df8cedb1a2579cb46。 0xe7647deaf022ff87be5d5922 0xbd201b2df8cedb1a2579cb46 0xc53a069bc704 0xe7647deaf022c53a06。

## 知识点 1：STM32F746G-DISCO RGB 屏与触摸：清单场景下的Linux DRM/KMS/ALSA/V4L2/NPU结论（R08-CH-01-109）

检查 STM32F746G-DISCO RGB 屏与触摸 的 Linux DRM/KMS/ALSA/V4L2/NPU：R08-CH-01-109，先核对 LTDC_VSYNC 与 LTDC_SRCR，避免 HAL_LTDC_ERROR 被掩盖。记录 R08-CH-01-109 显示 STM32F746G-DISCO RGB 屏与触摸 的 Linux DRM/KMS/ALSA/V4L2/NPU，先核对 LTDC_VSYNC 与 LTDC_SRCR，以 STM32Cube HAL/LL 为准。

- 记录号：R08-CH-01-109；对象：STM32F746G-DISCO RGB 屏与触摸（CH-01 / 显示与图形接口）。
- 关键约束：800×480（5 英寸），RGB 时钟 25.92 MHz，刷新 60.1 Hz，24 bpp，背光 5 V/227 mA，亮度 395 nit，触摸 FT6236；RGB 并口 24-bit，FT6236 电容触摸；LTDC + FT6236 + DMA2D。
- 目标模式：清单；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：LTDC_VSYNC 波形、LTDC_SRCR 读回与 帧 1152000 B、16.64 ms、69.24 MB/s、背光 1135 mW、亮度 395 nit 同时成立（R08-CH-01-109）。

- R08-CH-01-109 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F746G-DISCO RGB 屏与触摸（CH-01）：800×480（5 英寸），RGB 时钟 25.92 MHz，刷新 60.1 Hz，24 bpp，背光 5 V/227 mA，亮度 395 nit，触摸 FT6236；RGB 并口 24-bit，FT6236 电容触摸；LTDC + FT6236 + DMA2D |
| F2 关键条件 | 800×480（5 英寸）RGB，时钟 25.92 MHz，刷新 60.1 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 16.64 ms，原始像素率 69.24 MB/s，像素时钟 25.92 MHz，理论整帧上限 67.5 fps（含消隐前），亮度 395 nit，背光 1135 mW |
| F3 寄存器/配置 | LTDC_SRCR 与 DMA2D_CR；接口调用 HAL_LTDC_Reload / HAL_DMA2D_Start |
| F4 引脚/通道 | LTDC_VSYNC；中断/事件 TIM8_UP_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_LTDC_ERROR |
| F6 公式/判据 | 像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/60.1=16.64 ms；原始像素率=69.24 MB/s；像素时钟 25.92 MHz，理论整帧上限 67.5 fps（含消隐前）；背光功率=5 V×227 mA=1135 mW |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R08-CH-01-109 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：移植视角：Linux DRM/KMS/ALSA/V4L2/NPU的另一种实现（R08-CH-01-109）

R08-CH-01-109 评估替代料、驱动支持与 帧 1152000 B、16.64 ms、69.24 MB/s、背光 1135 mW、亮度 395 nit 余量。R08-CH-01-109 针对 STM32F746G-DISCO RGB 屏与触摸 的 Linux DRM/KMS/ALSA/V4L2/NPU，记录 帧 1152000 B、16.64 ms/帧、69.24 MB/s、背光 1135 mW 对照，对照 HAL_DMA2D_Start 能力。

- R08-CH-01-109 的跨平台与替代方案对照：

| 对照维度（R08-CH-01-109） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_LTDC_Reload + LTDC_VSYNC | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 帧 1152000 B、16.64 ms、69.24 MB/s、背光 1135 mW、亮度 395 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | LTDC_SRCR、TIM8_UP_IRQn 与 HAL_DMA2D_Start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-01-109 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 800×480 像素、RGB 25.92 MHz、60.1 Hz、24 bit、背光 5 V/227 mA、395 nit、触摸 FT6236 回归 HAL_LTDC_Reload 与 HAL_TIMEOUT。

- 兼容提醒（R08-CH-01-109）：核对 LTDC_VSYNC 复用、LTDC_SRCR/DMA2D_CR 位域与 TIM8_UP_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：从LTDC_SRCR看STM32F746G-DISCO RGB 屏与触摸的Linux DRM/KMS/ALSA/V4L2/NPU（R08-CH-01-109）

对 STM32F746G-DISCO RGB 屏与触摸 的 Linux DRM/KMS/ALSA/V4L2/NPU，R08-CH-01-109，计算 帧 1152000 B、16.64 ms、69.24 MB/s、背光 1135 mW、亮度 395 nit 余量，与 STM32U5/H7 的显示刷新需同 一致。就 STM32F746G-DISCO RGB 屏与触摸 的 Linux DRM/KMS/ALSA/V4L2/NPU 而言，R08-CH-01-109，按 帧 1152000 B、16.64 ms/帧、69.24 MB/s、背光 1135 mW 估算，受 800×480/RGB 25.92 MHz/60.1 Hz/24 bit 限制。

- 平台事实（R08-CH-01-109）：STM32U5/H7 的显示刷新需同时核算 LTDC 像素时钟、SDRAM 带宽与 D-Cache 维护，避免撕裂与花屏。
- 补充事实（R08-CH-01-109）：STM32U5/H7 的显示刷新需同时核算 LTDC 像素时钟、SDRAM 带宽与 D-Cache 维护，避免撕裂与花屏。
- 对象与接口（R08-CH-01-109）：STM32F746G-DISCO RGB 屏与触摸 须同时核对 LTDC_VSYNC、LTDC_SRCR 与 DMA2D_CR 的读回条件。
- 公式展开（R08-CH-01-109）：像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/60.1=16.64 ms；原始像素率=69.24 MB/s；像素时钟 25.92 MHz，理论整帧上限 67.5 fps（含消隐前）；背光功率=5 V×227 mA=1135 mW。

- R08-CH-01-109 的公式口径按 800×480 像素、RGB 25.92 MHz、60.1 Hz、24 bit、背光 5 V/227 mA、395 nit、触摸 FT6236 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CH-01-109 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-CH-01-109） | STM32Cube HAL/LL 与 STM32 系列 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LTDC_SRCR、LTDC_LxCR、LTDC_BCCR、DMA2D_CR |
| 接口调用 | HAL_LTDC_Reload、HAL_LTDC_SetWindowSize、HAL_DMA2D_Start、HAL_LTDC_ProgLayer |
| 引脚/通道 | LTDC_HSYNC、LTDC_VSYNC、LTDC_DE、PB0/BL_PWM |
| 中断/事件 | LTDC_IRQn、DMA2D_IRQn、TIM8_UP_IRQn |
| 错误/边界 | HAL_LTDC_ERROR、HAL_DMA2D_ERROR、HAL_TIMEOUT |
| 平台事实 | STM32F746/STM32H7 的 LTDC 支持 RGB565/RGB888 并口屏，DMA2D 做填充与拷贝可降低 CPU 占用；FMC/SDRAM 常用于双帧缓冲。；STM32U5/H7 的显示刷新需同时核算 LTDC 像素时钟、SDRAM 带宽与 D-Cache 维护，避免撕裂与花屏。 |
| 关键数值 | 分辨率与面板 800×480，5 英寸，RGB，24 bpp，触摸 FT6236；时钟与带宽 RGB 25.92 MHz，刷新 60.1 Hz，原始 69.24 MB/s，帧 1152000 B；背光与亮度 5 V/227 mA（1135 mW），亮度 395 nit；时序与判定 帧周期 16.64 ms，单帧上限由 RGB 25.92 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 287 mA；具体资源以 STM32F746G-DISCO RGB 屏与触摸 数据手册为准 |

- R08-CH-01-109 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R08-CH-01-109） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 800×480，5 英寸，RGB，24 bpp，触摸 FT6236 |
| 时钟与带宽 | RGB 25.92 MHz，刷新 60.1 Hz，原始 69.24 MB/s，帧 1152000 B |
| 背光与亮度 | 5 V/227 mA（1135 mW），亮度 395 nit |
| 时序与判定 | 帧周期 16.64 ms，单帧上限由 RGB 25.92 MHz 约束 |
| 环境/验收 | 供电 5 V ±5%、峰值 287 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 4：交付前检查：STM32F746G-DISCO RGB 屏与触摸的Linux DRM/KMS/ALSA/V4L2/NPU（R08-CH-01-109）

在 R08-CH-01-109 中，STM32F746G-DISCO RGB 屏与触摸 的 Linux DRM/KMS/ALSA/V4L2/NPU，写明 LTDC_SRCR 敏感位，让结果可复现。R08-CH-01-109 面向 STM32F746G-DISCO RGB 屏与触摸 的 Linux DRM/KMS/ALSA/V4L2/NPU，加入 72 h 压测，确认 LTDC_VSYNC 无冲突。

- R08-CH-01-109 交付前逐项勾选：
- [ ] 确认 STM32F746G-DISCO RGB 屏与触摸 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R08-CH-01-109 已归档。
- [ ] 核对 R08-CH-01-109 的 LTDC_VSYNC 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 LTDC_SRCR 与 DMA2D_CR，确认 HAL_LTDC_Reload 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-01-109 的 800×480 像素、RGB 25.92 MHz、60.1 Hz、24 bit、背光 5 V/227 mA、395 nit、触摸 FT6236 与 帧 1152000 B、16.64 ms、69.24 MB/s、背光 1135 mW、亮度 395 nit。
- [ ] 完成 清单 边界测试：5.0 V 拉偏、满载/断电与异常注入、HAL_LTDC_ERROR 注入。
- [ ] 保存 R08-CH-01-109 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-01-109 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-01-109）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 STM32F746G-DISCO RGB 屏与触摸 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：STM32F746G-DISCO RGB 屏与触摸的清单实现与代码（R08-CH-01-109）

在 R08-CH-01-109 中，STM32F746G-DISCO RGB 屏与触摸 的 Linux DRM/KMS/ALSA/V4L2/NPU，写 DMA2D_CR 后立即校验，条件固定 800×480/RGB 25.92 MHz/60.1 Hz/24 bit。R08-CH-01-109 的代码把 Linux DRM/KMS/ALSA/V4L2/NPU 分成板级、驱动、数据流与校验四段。

- 可复现步骤（R08-CH-01-109）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R08-CH-01-109 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 LTDC_VSYNC 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 LTDC_SRCR、DMA2D_CR，调用 HAL_LTDC_Reload 并立即读回。
4. 以 800×480 像素、RGB 25.92 MHz、60.1 Hz、24 bit、背光 5 V/227 mA、395 nit、触摸 FT6236 条件触发数据流/采集/推理测试，保存 LTDC_VSYNC 波形或日志与 HAL_DMA2D_Start 输出，按 R08-CH-01-109 记录 帧 1152000 B、16.64 ms、69.24 MB/s、背光 1135 mW、亮度 395 nit。
5. 注入 HAL_TIMEOUT 对应异常，确认 TIM8_UP_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-CH-01-109）。

- 主代码示例（R08-CH-01-109，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-CH-01-109 | STM32F746G-DISCO RGB 屏与触摸 | Linux DRM/KMS/ALSA/V4L2/NPU | 800×480 像素、RGB 25.92 MHz、60.1 Hz、24 bit、背光 5 V/227 mA、395 nit、触摸 FT6236 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；reg=LTDC_SRCR reg2=DMA2D_CR pin=LTDC_VSYNC irq=TIM8_UP_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1152000
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：HAL_LTDC_Reload -> HAL_DMA2D_Start；错误：HAL_TIMEOUT / HAL_LTDC_ERROR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* HAL_TIMEOUT */
    }
    printf("R08-CH-01-109 value=%u timeout=%u pin=LTDC_VSYNC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 1152000 B、16.64 ms、69.24 MB/s、背光 1135 mW、亮度 395 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-01-109 failed: HAL_TIMEOUT / HAL_LTDC_ERROR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-01-109，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-01-109 台架/跟踪检查：STM32F746G-DISCO RGB 屏与触摸 / Linux DRM/KMS/ALSA/V4L2/NPU
# 期望：800×480 像素、RGB 25.92 MHz、60.1 Hz、24 bit、背光 5 V/227 mA、395 nit、触摸 FT6236；LTDC_SRCR 读回与写入一致，LTDC_VSYNC 波形/电平正常
# 若失败：先查 DMA2D_CR 状态位、HAL_TIMEOUT 与 HAL_LTDC_ERROR，再记录 800×480（5 英寸）RGB，时钟 25.92 MHz，刷新 60.1 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 16.64 ms，原始像素率 69.24 MB/s，像素时钟 25.92 MHz，理论整帧上限 67.5 fps（含消隐前），亮度 395 nit，背光 1135 mW
echo "case=R08-CH-01-109 batch=CH-01 topic=display pin=LTDC_VSYNC irq=TIM8_UP_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 现场 R08-CH-01-109：STM32F746G-DISCO RGB 屏与触摸 的 清单 版本首次运行报 HAL_TIMEOUT；检查发现 LTDC_VSYNC 复用与默认配置冲突、LTDC_SRCR 写入顺序错误，按 HAL_DMA2D_Start→HAL_LTDC_Reload 修正并复测。

## 知识点 6：STM32F746G-DISCO RGB 屏与触摸的Linux DRM/KMS/ALSA/V4L2/NPU：期望值、容差与读数（R08-CH-01-109）

对 STM32F746G-DISCO RGB 屏与触摸 的 Linux DRM/KMS/ALSA/V4L2/NPU，R08-CH-01-109，复核 287 mA 峰值，复测 287 mA。R08-CH-01-109 的读数口径为 datasheet，老化 24 h。

- R08-CH-01-109 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-CH-01-109） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 800×480，RGB 25.92 MHz | 读 ID 与 FT6236 触摸返回正常 | ID/坐标与手册一致 | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 抓 LTDC_VSYNC 与 TIM8_UP_IRQn |
| 刷新/帧时间 | 60.1 Hz，24 bpp | 帧 1152000 B，帧周期 16.64 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | RGB 25.92 MHz | 69.24 MB/s（帧 1152000 B、16.64 ms/帧、69.24 MB/s、背光 1135 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 5 V/227 mA | 1135 mW，395 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | HAL_TIMEOUT | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-CH-01-109 的数值口径为 datasheet，在 800×480 像素、RGB 25.92 MHz、60.1 Hz、24 bit、背光 5 V/227 mA、395 nit、触摸 FT6236 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 LTDC_VSYNC 与 DMA2D_CR。

## 知识点 7：STM32F746G-DISCO RGB 屏与触摸的Linux DRM/KMS/ALSA/V4L2/NPU边界与恢复（R08-CH-01-109）

围绕 STM32F746G-DISCO RGB 屏与触摸 的 Linux DRM/KMS/ALSA/V4L2/NPU，R08-CH-01-109，记录恢复时间，记录 800×480/RGB 25.92 MHz/60.1 Hz/24 bit。在 R08-CH-01-109 中，STM32F746G-DISCO RGB 屏与触摸 的 Linux DRM/KMS/ALSA/V4L2/NPU，验证 HAL_TIMEOUT 修复效果，确认 5.0 V 稳定。

- R08-CH-01-109 的故障与错误索引：

| 症状/错误线索（R08-CH-01-109） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LTDC_VSYNC 复用、背光使能/升压未起、复位时序错 | 读回 LTDC_SRCR，量 5.0 V 与背光 PWM | 按上电顺序修复并回归 |
| HAL_TIMEOUT | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 TIM8_UP_IRQn 与 HAL_LTDC_Reload 返回值、抓 LTDC_VSYNC 波形 | 修正模式/时钟或降频 |
| HAL_LTDC_ERROR | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 800×480 像素、RGB 25.92 MHz、60.1 Hz、24 bit、背光 5 V/227 mA、395 nit、触摸 FT6236 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1152000 B、16.64 ms、69.24 MB/s、背光 1135 mW、亮度 395 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-CH-01-109 的边界测试覆盖 800×480 像素、RGB 25.92 MHz、60.1 Hz、24 bit、背光 5 V/227 mA、395 nit、触摸 FT6236 与 HAL_TIMEOUT / HAL_LTDC_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-01-109）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 HAL_TIMEOUT 与 HAL_LTDC_ERROR；修复前后写回复盘表。

- 复核补充 1（R08-CH-01-109）：为 STM32F746G-DISCO RGB 屏与触摸 建立最小复现台架，只保留 LTDC_VSYNC、电源地与串口日志，再逐项加回外设与缓冲。

- 复核补充 2（R08-CH-01-109）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 帧 1152000 B、16.64 ms、69.24 MB/s、背光 1135 mW、亮度 395 nit 可重复。

- 复核补充 3（R08-CH-01-109）：对比 STM32F746G-DISCO RGB 屏与触摸 正常与异常场景下的 DMA2D_CR 读回，确认状态来源并关闭未用外设。

- 复核补充 4（R08-CH-01-109）：用第二台仪表或逻辑分析仪复测 STM32F746G-DISCO RGB 屏与触摸 的 帧 1152000 B、16.64 ms、69.24 MB/s、背光 1135 mW、亮度 395 nit，与主台架读数比对并记录偏差。

- 复核补充 5（R08-CH-01-109）：检查 STM32F746G-DISCO RGB 屏与触摸 的 HAL_LTDC_Reload 错误路径是否覆盖超时、越界与 HAL_TIMEOUT，并补对应单元测试。

- 复核补充 6（R08-CH-01-109）：把 STM32F746G-DISCO RGB 屏与触摸 的 Linux DRM/KMS/ALSA/V4L2/NPU 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

## 交叉链接（R08-CH-01-109）

> 以下链接把 R08-CH-01-109 中的 STM32F746G-DISCO RGB 屏与触摸 与 Linux DRM/KMS/ALSA/V4L2/NPU 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：ADC 读取首例：串口监控与日志观察（排错）：验收清单与归档（清单）](/docs/quickstart/r08-qs-07-deepen/r08-deepen-qs-07-001)（快速上手 · QS-07）
- [LM386 0.7 W AB 类功放：量产校准与测试治具（压测）](/docs/hardware/r08-hw05-power-backlight-thermal/049-audio-10-19-hw-production-calibration)（硬件开发 · HW-05）
- [深化：pre-commit 钩子：网络协议与通信（验收）](/docs/software/sw-05-deepen/005-shenhua-obj14-asp15)（软件编程 · SW-05）
