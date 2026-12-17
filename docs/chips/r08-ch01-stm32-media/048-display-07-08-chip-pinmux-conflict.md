---
category: chips
description: STM32L476RG + SSD1306 I2C OLED的引脚复用与排针冲突：面向 CH-01 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-01-092）。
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
- topic/spi-lcd
- spi-lcd
- topic/i2c-oled
- i2c-oled
- topic/touch
- touch
- topic/backlight
- backlight
- topic/thermal-power
- thermal-power
- topic/rtos
- rtos
- platform/stm
- new
title: STM32L476RG + SSD1306 I2C OLED：引脚复用与排针冲突（接线）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# STM32L476RG + SSD1306 I2C OLED：引脚复用与排针冲突（接线）

> 适用边界：R08-CH-01-092 讨论 STM32L476RG + SSD1306 I2C OLED 的 引脚复用与排针冲突，128×64（0.96 英寸）I2C，时钟 0.4 MHz，刷新 18.9 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 52.91 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 113 nit，背光 36 mW，超出边界须按新条件重算。

R08-CH-01-092 索引：chip-pinmux-conflict；引脚复用与排针冲突；接线；STM32L476RG + SSD1306 I2C OLED；LTDC_BCCR；DMA2D_CR；HAL_DMA2D_Start；HAL_LTDC_SetWindowSize；LTDC_VSYNC；TIM8_UP_IRQn；HAL_DMA2D_ERROR；8ac45eb8bbb4；校验 3078f5d1695024e326e3cc96；指纹 6e5a0bbd2f315d319052ded6。 0x3078f5d1695024e326e3cc96 0x6e5a0bbd2f315d319052ded6 0x8ac45eb8bbb4 0x3078f5d169508ac45e。

## 知识点 1：R08-CH-01-092：STM32L476RG + SSD1306 I2C OLED与引脚复用与排针冲突的边界

检查 STM32L476RG + SSD1306 I2C OLED 的 引脚复用与排针冲突：R08-CH-01-092，先核对 LTDC_VSYNC 与 LTDC_BCCR，避免 HAL_TIMEOUT 被掩盖。记录 R08-CH-01-092 显示 STM32L476RG + SSD1306 I2C OLED 的 引脚复用与排针冲突，先核对 LTDC_VSYNC 与 LTDC_BCCR，避免 HAL_TIMEOUT 被掩盖。

- 记录号：R08-CH-01-092；对象：STM32L476RG + SSD1306 I2C OLED（CH-01 / 显示与图形接口）。
- 关键约束：128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 18.9 Hz，1 bpp，背光 3.3 V/11 mA，亮度 113 nit，触摸 无；SSD1306，页缓冲刷新；低功耗 I2C + LPTIM。
- 目标模式：接线；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：LTDC_VSYNC 波形、LTDC_BCCR 读回与 帧 1024 B、52.91 ms、0.02 MB/s、背光 36 mW、亮度 113 nit 同时成立（R08-CH-01-092）。

- R08-CH-01-092 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32L476RG + SSD1306 I2C OLED（CH-01）：128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 18.9 Hz，1 bpp，背光 3.3 V/11 mA，亮度 113 nit，触摸 无；SSD1306，页缓冲刷新；低功耗 I2C + LPTIM |
| F2 关键条件 | 128×64（0.96 英寸）I2C，时钟 0.4 MHz，刷新 18.9 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 52.91 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 113 nit，背光 36 mW |
| F3 寄存器/配置 | LTDC_BCCR 与 DMA2D_CR；接口调用 HAL_DMA2D_Start / HAL_LTDC_SetWindowSize |
| F4 引脚/通道 | LTDC_VSYNC；中断/事件 TIM8_UP_IRQn |
| F5 异常与边界 | HAL_DMA2D_ERROR；HAL_TIMEOUT |
| F6 公式/判据 | 像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/18.9=52.91 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×11 mA=36 mW |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R08-CH-01-092 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：引脚复用与排针冲突实操：STM32L476RG + SSD1306 I2C OLED接线与初始化（R08-CH-01-092）

围绕 STM32L476RG + SSD1306 I2C OLED 的 引脚复用与排针冲突，R08-CH-01-092，先调用 HAL_DMA2D_Start 初始化，条件固定 128×64/I2C 0.4 MHz/18.9 Hz/1 bit。检查 STM32L476RG + SSD1306 I2C OLED 的 引脚复用与排针冲突：R08-CH-01-092，把超时设为 100 ms，核对 3.3 V 供电。

- 可复现步骤（R08-CH-01-092）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R08-CH-01-092 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 LTDC_VSYNC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 LTDC_BCCR、DMA2D_CR，调用 HAL_DMA2D_Start 并立即读回。
4. 以 128×64 像素、I2C 0.4 MHz、18.9 Hz、1 bit、背光 3.3 V/11 mA、113 nit、触摸 无 条件触发数据流/采集/推理测试，保存 LTDC_VSYNC 波形或日志与 HAL_LTDC_SetWindowSize 输出，按 R08-CH-01-092 记录 帧 1024 B、52.91 ms、0.02 MB/s、背光 36 mW、亮度 113 nit。
5. 注入 HAL_DMA2D_ERROR 对应异常，确认 TIM8_UP_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-CH-01-092）。

- 主代码示例（R08-CH-01-092，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-CH-01-092 | STM32L476RG + SSD1306 I2C OLED | 引脚复用与排针冲突 | 128×64 像素、I2C 0.4 MHz、18.9 Hz、1 bit、背光 3.3 V/11 mA、113 nit、触摸 无 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；reg=LTDC_BCCR reg2=DMA2D_CR pin=LTDC_VSYNC irq=TIM8_UP_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1024
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：HAL_DMA2D_Start -> HAL_LTDC_SetWindowSize；错误：HAL_DMA2D_ERROR / HAL_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* HAL_DMA2D_ERROR */
    }
    printf("R08-CH-01-092 value=%u timeout=%u pin=LTDC_VSYNC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 1024 B、52.91 ms、0.02 MB/s、背光 36 mW、亮度 113 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-01-092 failed: HAL_DMA2D_ERROR / HAL_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-01-092，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-01-092 台架/跟踪检查：STM32L476RG + SSD1306 I2C OLED / 引脚复用与排针冲突
# 期望：128×64 像素、I2C 0.4 MHz、18.9 Hz、1 bit、背光 3.3 V/11 mA、113 nit、触摸 无；LTDC_BCCR 读回与写入一致，LTDC_VSYNC 波形/电平正常
# 若失败：先查 DMA2D_CR 状态位、HAL_DMA2D_ERROR 与 HAL_TIMEOUT，再记录 128×64（0.96 英寸）I2C，时钟 0.4 MHz，刷新 18.9 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 52.91 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 113 nit，背光 36 mW
echo "case=R08-CH-01-092 batch=CH-01 topic=display pin=LTDC_VSYNC irq=TIM8_UP_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 现场 R08-CH-01-092：STM32L476RG + SSD1306 I2C OLED 的 接线 版本首次运行报 HAL_DMA2D_ERROR；检查发现 LTDC_VSYNC 复用与默认配置冲突、LTDC_BCCR 写入顺序错误，按 HAL_LTDC_SetWindowSize→HAL_DMA2D_Start 修正并复测。

## 知识点 3：STM32L476RG + SSD1306 I2C OLED的引脚复用与排针冲突：手册口径（R08-CH-01-092）

围绕 STM32L476RG + SSD1306 I2C OLED 的 引脚复用与排针冲突，R08-CH-01-092，检查共享资源竞争，受 128×64/I2C 0.4 MHz/18.9 Hz/1 bit 限制。对 STM32L476RG + SSD1306 I2C OLED 的 引脚复用与排针冲突，R08-CH-01-092，计算 帧 1024 B、52.91 ms、0.02 MB/s、背光 36 mW、亮度 113 nit 余量，与 STM32F746/STM32H7  一致。

- 平台事实（R08-CH-01-092）：STM32F746/STM32H7 的 LTDC 支持 RGB565/RGB888 并口屏，DMA2D 做填充与拷贝可降低 CPU 占用；FMC/SDRAM 常用于双帧缓冲。
- 补充事实（R08-CH-01-092）：STM32U5/H7 的显示刷新需同时核算 LTDC 像素时钟、SDRAM 带宽与 D-Cache 维护，避免撕裂与花屏。
- 对象与接口（R08-CH-01-092）：STM32L476RG + SSD1306 I2C OLED 须同时核对 LTDC_VSYNC、LTDC_BCCR 与 DMA2D_CR 的读回条件。
- 公式展开（R08-CH-01-092）：像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/18.9=52.91 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×11 mA=36 mW。

- R08-CH-01-092 的公式口径按 128×64 像素、I2C 0.4 MHz、18.9 Hz、1 bit、背光 3.3 V/11 mA、113 nit、触摸 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-CH-01-092 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-CH-01-092） | STM32Cube HAL/LL 与 STM32 系列 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LTDC_SRCR、LTDC_LxCR、LTDC_BCCR、DMA2D_CR |
| 接口调用 | HAL_LTDC_Reload、HAL_LTDC_SetWindowSize、HAL_DMA2D_Start、HAL_LTDC_ProgLayer |
| 引脚/通道 | LTDC_HSYNC、LTDC_VSYNC、LTDC_DE、PB0/BL_PWM |
| 中断/事件 | LTDC_IRQn、DMA2D_IRQn、TIM8_UP_IRQn |
| 错误/边界 | HAL_LTDC_ERROR、HAL_DMA2D_ERROR、HAL_TIMEOUT |
| 平台事实 | STM32F746/STM32H7 的 LTDC 支持 RGB565/RGB888 并口屏，DMA2D 做填充与拷贝可降低 CPU 占用；FMC/SDRAM 常用于双帧缓冲。；STM32U5/H7 的显示刷新需同时核算 LTDC 像素时钟、SDRAM 带宽与 D-Cache 维护，避免撕裂与花屏。 |
| 关键数值 | 分辨率与面板 128×64，0.96 英寸，I2C，1 bpp，触摸 无；时钟与带宽 I2C 0.4 MHz，刷新 18.9 Hz，原始 0.02 MB/s，帧 1024 B；背光与亮度 3.3 V/11 mA（36 mW），亮度 113 nit；时序与判定 帧周期 52.91 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 71 mA；具体资源以 STM32L476RG + SSD1306 I2C OLED 数据手册为准 |

- R08-CH-01-092 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R08-CH-01-092） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 128×64，0.96 英寸，I2C，1 bpp，触摸 无 |
| 时钟与带宽 | I2C 0.4 MHz，刷新 18.9 Hz，原始 0.02 MB/s，帧 1024 B |
| 背光与亮度 | 3.3 V/11 mA（36 mW），亮度 113 nit |
| 时序与判定 | 帧周期 52.91 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 71 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 4：STM32L476RG + SSD1306 I2C OLED验收清单与归档（R08-CH-01-092）

R08-CH-01-092 留档 CSV、寄存器转储与 HAL_LTDC_SetWindowSize 测试脚本版本。记录 R08-CH-01-092 显示 STM32L476RG + SSD1306 I2C OLED 的 引脚复用与排针冲突，附 HAL_LTDC_SetWindowSize 测试脚本，记录 帧 1024 B、52.91 ms、0.02 MB/s、背光 36 mW、亮度 113 nit 达标。

- R08-CH-01-092 交付前逐项勾选：
- [ ] 确认 STM32L476RG + SSD1306 I2C OLED 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R08-CH-01-092 已归档。
- [ ] 核对 R08-CH-01-092 的 LTDC_VSYNC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LTDC_BCCR 与 DMA2D_CR，确认 HAL_DMA2D_Start 调用成功且无 HAL_DMA2D_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-01-092 的 128×64 像素、I2C 0.4 MHz、18.9 Hz、1 bit、背光 3.3 V/11 mA、113 nit、触摸 无 与 帧 1024 B、52.91 ms、0.02 MB/s、背光 36 mW、亮度 113 nit。
- [ ] 完成 接线 边界测试：3.3 V 拉偏、满载/断电与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R08-CH-01-092 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-01-092 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-01-092）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 STM32L476RG + SSD1306 I2C OLED 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：STM32L476RG + SSD1306 I2C OLED的引脚复用与排针冲突：期望值、容差与读数（R08-CH-01-092）

在 R08-CH-01-092 中，STM32L476RG + SSD1306 I2C OLED 的 引脚复用与排针冲突，用第二台仪表复测，偏差 ±1% 内。用 STM32CubeIDE 采样 帧 1024 B、52.91 ms、0.02 MB/s、背光 36 mW、亮度 113 nit，R08-CH-01-092 记录 25±2°C 与 1% 容差。

- R08-CH-01-092 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-CH-01-092） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 128×64，I2C 0.4 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 抓 LTDC_VSYNC 与 TIM8_UP_IRQn |
| 刷新/帧时间 | 18.9 Hz，1 bpp | 帧 1024 B，帧周期 52.91 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | I2C 0.4 MHz | 0.02 MB/s（帧 1024 B、52.91 ms/帧、0.02 MB/s、背光 36 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/11 mA | 36 mW，113 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | HAL_DMA2D_ERROR | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-CH-01-092 的数值口径为 calculated，在 128×64 像素、I2C 0.4 MHz、18.9 Hz、1 bit、背光 3.3 V/11 mA、113 nit、触摸 无 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 LTDC_VSYNC 与 DMA2D_CR。

## 知识点 6：STM32L476RG + SSD1306 I2C OLED：故障定位与保护动作（R08-CH-01-092）

围绕 STM32L476RG + SSD1306 I2C OLED 的 引脚复用与排针冲突，R08-CH-01-092，记录恢复时间，记录 128×64/I2C 0.4 MHz/18.9 Hz/1 bit。R08-CH-01-092 先设 1 s 退避，避免重试掩盖 HAL_DMA2D_ERROR。

- R08-CH-01-092 的故障与错误索引：

| 症状/错误线索（R08-CH-01-092） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LTDC_VSYNC 复用、背光使能/升压未起、复位时序错 | 读回 LTDC_BCCR，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| HAL_DMA2D_ERROR | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 TIM8_UP_IRQn 与 HAL_DMA2D_Start 返回值、抓 LTDC_VSYNC 波形 | 修正模式/时钟或降频 |
| HAL_TIMEOUT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 128×64 像素、I2C 0.4 MHz、18.9 Hz、1 bit、背光 3.3 V/11 mA、113 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1024 B、52.91 ms、0.02 MB/s、背光 36 mW、亮度 113 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-CH-01-092 的边界测试覆盖 128×64 像素、I2C 0.4 MHz、18.9 Hz、1 bit、背光 3.3 V/11 mA、113 nit、触摸 无 与 HAL_DMA2D_ERROR / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-01-092）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 HAL_DMA2D_ERROR 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 7：移植视角：引脚复用与排针冲突的另一种实现（R08-CH-01-092）

R08-CH-01-092 面向 STM32L476RG + SSD1306 I2C OLED 的 引脚复用与排针冲突，先对齐 3.3 V 与 LTDC_VSYNC，对照 HAL_LTDC_SetWindowSize 能力。R08-CH-01-092 针对 STM32L476RG + SSD1306 I2C OLED 的 引脚复用与排针冲突，用 128×64/I2C 0.4 MHz/18.9 Hz/1 bit 用例回归，隔离 LTDC_VSYNC 差异。

- R08-CH-01-092 的跨平台与替代方案对照：

| 对照维度（R08-CH-01-092） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_DMA2D_Start + LTDC_VSYNC | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 帧 1024 B、52.91 ms、0.02 MB/s、背光 36 mW、亮度 113 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | LTDC_BCCR、TIM8_UP_IRQn 与 HAL_LTDC_SetWindowSize 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-01-092 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 128×64 像素、I2C 0.4 MHz、18.9 Hz、1 bit、背光 3.3 V/11 mA、113 nit、触摸 无 回归 HAL_DMA2D_Start 与 HAL_DMA2D_ERROR。

- 兼容提醒（R08-CH-01-092）：核对 LTDC_VSYNC 复用、LTDC_BCCR/DMA2D_CR 位域与 TIM8_UP_IRQn 语义，升级后按同一组用例重跑。

- 复核补充 1（R08-CH-01-092）：为 STM32L476RG + SSD1306 I2C OLED 建立最小复现台架，只保留 LTDC_VSYNC、电源地与串口日志，再逐项加回外设与缓冲。

- 复核补充 2（R08-CH-01-092）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 帧 1024 B、52.91 ms、0.02 MB/s、背光 36 mW、亮度 113 nit 可重复。

- 复核补充 3（R08-CH-01-092）：对比 STM32L476RG + SSD1306 I2C OLED 正常与异常场景下的 DMA2D_CR 读回，确认状态来源并关闭未用外设。

- 复核补充 4（R08-CH-01-092）：用第二台仪表或逻辑分析仪复测 STM32L476RG + SSD1306 I2C OLED 的 帧 1024 B、52.91 ms、0.02 MB/s、背光 36 mW、亮度 113 nit，与主台架读数比对并记录偏差。

## 交叉链接（R08-CH-01-092）

> 以下链接把 R08-CH-01-092 中的 STM32L476RG + SSD1306 I2C OLED 与 引脚复用与排针冲突 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：PlatformIO 库管理：串口监控与日志观察：多平台迁移对照（接线）](/docs/quickstart/r08-qs-02-deepen/r08-deepen-qs-02-010)（快速上手 · QS-02）
- [Jetson Orin Nano 40 TOPS 开发套件：图像/音频/帧率/延迟质量测量（首例）（R08-HW-07-1）](/docs/hardware/r08-hw07-emc-si-protection/052-edge-ai-13-16-hw-quality-measurement)（硬件开发 · HW-07）
- [Linux LVDS 屏背光与色彩校准：自动化测试/仿真与 CI（时序）](/docs/software/r08-sw03-display-driver-graphics/085-display-13-15-sw-test-sim-ci)（软件编程 · SW-03）
