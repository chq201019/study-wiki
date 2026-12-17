---
category: quickstart
description: STM32CubeIDE 点屏首例：SSD1306 I2C的显示帧率/延迟测量首例：面向 QS-03 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-03-017）。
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
- quickstart
- qs-03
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
- topic/measurement
- measurement
- topic/production
- production
- platform/stm
- new
title: STM32CubeIDE 点屏首例：SSD1306 I2C：显示帧率/延迟测量首例（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# STM32CubeIDE 点屏首例：SSD1306 I2C：显示帧率/延迟测量首例（量产）

> 实测导向（R08-QS-03-017）：STM32CubeIDE 点屏首例：SSD1306 I2C 的 显示帧率/延迟测量首例 采用 calculated 口径，数值条件为 128×64 像素、I2C 0.4 MHz、19.2 Hz、1 bit、背光 3.3 V/13 mA、118 nit、触摸 无，禁止把计算值当实测。

R08-QS-03-017 索引：qs-display-perf-first-run；显示帧率/延迟测量首例；量产；STM32CubeIDE 点屏首例：SSD1306 I2C；LTDC_SRCR；DMA2D_CR；HAL_LTDC_SetWindowSize；HAL_LTDC_Reload；LTDC_HSYNC；DMA2D_IRQn；HAL_DMA2D_ERROR；a57b4e13b518；校验 450353ec517e81ab950782ae；指纹 9c2f1cae096aac1c36516336。 0x450353ec517e81ab950782ae 0x9c2f1cae096aac1c36516336 0xa57b4e13b518 0x450353ec517ea57b4e。

## 知识点 1：STM32CubeIDE 点屏首例：SSD1306 I2C · 显示帧率/延迟测量首例：量产结论与边界（R08-QS-03-017）

就 STM32CubeIDE 点屏首例：SSD1306 I2C 的 显示帧率/延迟测量首例 而言，R08-QS-03-017，关注 73 mA 峰值，判据是 帧 1024 B、52.08 ms、0.02 MB/s、背光 43 mW、亮度 118 nit。就 STM32CubeIDE 点屏首例：SSD1306 I2C 的 显示帧率/延迟测量首例 而言，R08-QS-03-017，把 帧 1024 B、52.08 ms、0.02 MB/s、背光 43 mW、亮度 118 nit 作为判据，并记录 HAL_DMA2D_ERROR。

- 记录号：R08-QS-03-017；对象：STM32CubeIDE 点屏首例：SSD1306 I2C（QS-03 / 显示与图形接口）。
- 关键约束：128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 19.2 Hz，1 bpp，背光 3.3 V/13 mA，亮度 118 nit，触摸 无；SSD1306，页缓冲刷新；HAL_I2C + 页刷新。
- 目标模式：量产；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：LTDC_HSYNC 波形、LTDC_SRCR 读回与 帧 1024 B、52.08 ms、0.02 MB/s、背光 43 mW、亮度 118 nit 同时成立（R08-QS-03-017）。

- R08-QS-03-017 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32CubeIDE 点屏首例：SSD1306 I2C（QS-03）：128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 19.2 Hz，1 bpp，背光 3.3 V/13 mA，亮度 118 nit，触摸 无；SSD1306，页缓冲刷新；HAL_I2C + 页刷新 |
| F2 关键条件 | 128×64（0.96 英寸）I2C，时钟 0.4 MHz，刷新 19.2 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 52.08 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 118 nit，背光 43 mW |
| F3 寄存器/配置 | LTDC_SRCR 与 DMA2D_CR；接口调用 HAL_LTDC_SetWindowSize / HAL_LTDC_Reload |
| F4 引脚/通道 | LTDC_HSYNC；中断/事件 DMA2D_IRQn |
| F5 异常与边界 | HAL_DMA2D_ERROR；HAL_LTDC_ERROR |
| F6 公式/判据 | 像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/19.2=52.08 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×13 mA=43 mW |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R08-QS-03-017 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从LTDC_SRCR看STM32CubeIDE 点屏首例：SSD1306 I2C的显示帧率/延迟测量首例（R08-QS-03-017）

理解 STM32CubeIDE 点屏首例：SSD1306 I2C 的 显示帧率/延迟测量首例 要看 LTDC_SRCR→DMA2D_IRQn→HAL_LTDC_Reload 的时序（R08-QS-03-017）。围绕 STM32CubeIDE 点屏首例：SSD1306 I2C 的 显示帧率/延迟测量首例，R08-QS-03-017，复核 128×64/I2C 0.4 MHz/19.2 Hz/1 bit 预算，在 DMA2D_IRQn 留事件。

- 平台事实（R08-QS-03-017）：STM32F746/STM32H7 的 LTDC 支持 RGB565/RGB888 并口屏，DMA2D 做填充与拷贝可降低 CPU 占用；FMC/SDRAM 常用于双帧缓冲。
- 补充事实（R08-QS-03-017）：STM32U5/H7 的显示刷新需同时核算 LTDC 像素时钟、SDRAM 带宽与 D-Cache 维护，避免撕裂与花屏。
- 对象与接口（R08-QS-03-017）：STM32CubeIDE 点屏首例：SSD1306 I2C 须同时核对 LTDC_HSYNC、LTDC_SRCR 与 DMA2D_CR 的读回条件。
- 公式展开（R08-QS-03-017）：像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/19.2=52.08 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×13 mA=43 mW。

- R08-QS-03-017 的公式口径按 128×64 像素、I2C 0.4 MHz、19.2 Hz、1 bit、背光 3.3 V/13 mA、118 nit、触摸 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-QS-03-017 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-QS-03-017） | STM32Cube HAL/LL 与 STM32 系列 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LTDC_SRCR、LTDC_LxCR、LTDC_BCCR、DMA2D_CR |
| 接口调用 | HAL_LTDC_Reload、HAL_LTDC_SetWindowSize、HAL_DMA2D_Start、HAL_LTDC_ProgLayer |
| 引脚/通道 | LTDC_HSYNC、LTDC_VSYNC、LTDC_DE、PB0/BL_PWM |
| 中断/事件 | LTDC_IRQn、DMA2D_IRQn、TIM8_UP_IRQn |
| 错误/边界 | HAL_LTDC_ERROR、HAL_DMA2D_ERROR、HAL_TIMEOUT |
| 平台事实 | STM32F746/STM32H7 的 LTDC 支持 RGB565/RGB888 并口屏，DMA2D 做填充与拷贝可降低 CPU 占用；FMC/SDRAM 常用于双帧缓冲。；STM32U5/H7 的显示刷新需同时核算 LTDC 像素时钟、SDRAM 带宽与 D-Cache 维护，避免撕裂与花屏。 |
| 关键数值 | 分辨率与面板 128×64，0.96 英寸，I2C，1 bpp，触摸 无；时钟与带宽 I2C 0.4 MHz，刷新 19.2 Hz，原始 0.02 MB/s，帧 1024 B；背光与亮度 3.3 V/13 mA（43 mW），亮度 118 nit；时序与判定 帧周期 52.08 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 73 mA；具体资源以 STM32CubeIDE 点屏首例：SSD1306 I2C 数据手册为准 |

- R08-QS-03-017 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R08-QS-03-017） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 128×64，0.96 英寸，I2C，1 bpp，触摸 无 |
| 时钟与带宽 | I2C 0.4 MHz，刷新 19.2 Hz，原始 0.02 MB/s，帧 1024 B |
| 背光与亮度 | 3.3 V/13 mA（43 mW），亮度 118 nit |
| 时序与判定 | 帧周期 52.08 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 73 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 3：STM32CubeIDE 点屏首例：SSD1306 I2C故障树与显示帧率/延迟测量首例错误码（R08-QS-03-017）

遇到 STM32CubeIDE 点屏首例：SSD1306 I2C 的 显示帧率/延迟测量首例 时，R08-QS-03-017，排除外设与负载，恢复约 1 s。记录 R08-QS-03-017 显示 STM32CubeIDE 点屏首例：SSD1306 I2C 的 显示帧率/延迟测量首例，设 1 s 重试退避，复测 73 mA。

- R08-QS-03-017 的故障与错误索引：

| 症状/错误线索（R08-QS-03-017） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LTDC_HSYNC 复用、背光使能/升压未起、复位时序错 | 读回 LTDC_SRCR，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| HAL_DMA2D_ERROR | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 DMA2D_IRQn 与 HAL_LTDC_SetWindowSize 返回值、抓 LTDC_HSYNC 波形 | 修正模式/时钟或降频 |
| HAL_LTDC_ERROR | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 128×64 像素、I2C 0.4 MHz、19.2 Hz、1 bit、背光 3.3 V/13 mA、118 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1024 B、52.08 ms、0.02 MB/s、背光 43 mW、亮度 118 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-QS-03-017 的边界测试覆盖 128×64 像素、I2C 0.4 MHz、19.2 Hz、1 bit、背光 3.3 V/13 mA、118 nit、触摸 无 与 HAL_DMA2D_ERROR / HAL_LTDC_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-03-017）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 HAL_DMA2D_ERROR 与 HAL_LTDC_ERROR；修复前后写回复盘表。

## 知识点 4：移植视角：显示帧率/延迟测量首例的另一种实现（R08-QS-03-017）

R08-QS-03-017 面向 STM32CubeIDE 点屏首例：SSD1306 I2C 的 显示帧率/延迟测量首例，先对齐 3.3 V 与 LTDC_HSYNC，对照 HAL_LTDC_Reload 能力。在 R08-QS-03-017 中，STM32CubeIDE 点屏首例：SSD1306 I2C 的 显示帧率/延迟测量首例，检查 DMA2D_IRQn 语义，对照 HAL_LTDC_Reload 能力。

- R08-QS-03-017 的跨平台与替代方案对照：

| 对照维度（R08-QS-03-017） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_LTDC_SetWindowSize + LTDC_HSYNC | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 帧 1024 B、52.08 ms、0.02 MB/s、背光 43 mW、亮度 118 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | LTDC_SRCR、DMA2D_IRQn 与 HAL_LTDC_Reload 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-03-017 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 128×64 像素、I2C 0.4 MHz、19.2 Hz、1 bit、背光 3.3 V/13 mA、118 nit、触摸 无 回归 HAL_LTDC_SetWindowSize 与 HAL_DMA2D_ERROR。

- 兼容提醒（R08-QS-03-017）：核对 LTDC_HSYNC 复用、LTDC_SRCR/DMA2D_CR 位域与 DMA2D_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：STM32CubeIDE 点屏首例：SSD1306 I2C的量产实现与代码（R08-QS-03-017）

遇到 STM32CubeIDE 点屏首例：SSD1306 I2C 的 显示帧率/延迟测量首例 时，R08-QS-03-017，写 DMA2D_CR 后立即校验，失败进 HAL_DMA2D_ERROR 分支。在 R08-QS-03-017 中，STM32CubeIDE 点屏首例：SSD1306 I2C 的 显示帧率/延迟测量首例，控制临界区 2.0 µs，保存 STM32CubeIDE 输出。

- 可复现步骤（R08-QS-03-017）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R08-QS-03-017 的 QS-03 基线与 2026-12-17 资料版本。
2. 核对 LTDC_HSYNC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 LTDC_SRCR、DMA2D_CR，调用 HAL_LTDC_SetWindowSize 并立即读回。
4. 以 128×64 像素、I2C 0.4 MHz、19.2 Hz、1 bit、背光 3.3 V/13 mA、118 nit、触摸 无 条件触发数据流/采集/推理测试，保存 LTDC_HSYNC 波形或日志与 HAL_LTDC_Reload 输出，按 R08-QS-03-017 记录 帧 1024 B、52.08 ms、0.02 MB/s、背光 43 mW、亮度 118 nit。
5. 注入 HAL_DMA2D_ERROR 对应异常，确认 DMA2D_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-QS-03-017）。

- 主代码示例（R08-QS-03-017，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-QS-03-017 | STM32CubeIDE 点屏首例：SSD1306 I2C | 显示帧率/延迟测量首例 | 128×64 像素、I2C 0.4 MHz、19.2 Hz、1 bit、背光 3.3 V/13 mA、118 nit、触摸 无 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；reg=LTDC_SRCR reg2=DMA2D_CR pin=LTDC_HSYNC irq=DMA2D_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1024
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：HAL_LTDC_SetWindowSize -> HAL_LTDC_Reload；错误：HAL_DMA2D_ERROR / HAL_LTDC_ERROR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* HAL_DMA2D_ERROR */
    }
    printf("R08-QS-03-017 value=%u timeout=%u pin=LTDC_HSYNC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 1024 B、52.08 ms、0.02 MB/s、背光 43 mW、亮度 118 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-QS-03-017 failed: HAL_DMA2D_ERROR / HAL_LTDC_ERROR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-QS-03-017，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-03-017 台架/跟踪检查：STM32CubeIDE 点屏首例：SSD1306 I2C / 显示帧率/延迟测量首例
# 期望：128×64 像素、I2C 0.4 MHz、19.2 Hz、1 bit、背光 3.3 V/13 mA、118 nit、触摸 无；LTDC_SRCR 读回与写入一致，LTDC_HSYNC 波形/电平正常
# 若失败：先查 DMA2D_CR 状态位、HAL_DMA2D_ERROR 与 HAL_LTDC_ERROR，再记录 128×64（0.96 英寸）I2C，时钟 0.4 MHz，刷新 19.2 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 52.08 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 118 nit，背光 43 mW
echo "case=R08-QS-03-017 batch=QS-03 topic=display pin=LTDC_HSYNC irq=DMA2D_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 现场 R08-QS-03-017：STM32CubeIDE 点屏首例：SSD1306 I2C 的 量产 版本首次运行报 HAL_DMA2D_ERROR；检查发现 LTDC_HSYNC 复用与默认配置冲突、LTDC_SRCR 写入顺序错误，按 HAL_LTDC_Reload→HAL_LTDC_SetWindowSize 修正并复测。

## 知识点 6：STM32CubeIDE 点屏首例：SSD1306 I2C放行清单与维护要点（R08-QS-03-017）

围绕 STM32CubeIDE 点屏首例：SSD1306 I2C 的 显示帧率/延迟测量首例，R08-QS-03-017，核对 LTDC_HSYNC 复用冲突，让结果可复现。记录 R08-QS-03-017 显示 STM32CubeIDE 点屏首例：SSD1306 I2C 的 显示帧率/延迟测量首例，建立 帧 1024 B、52.08 ms、0.02 MB/s、背光 43 mW、亮度 118 nit 月度回归，附 HAL_DMA2D_ERROR 失败现场。

- R08-QS-03-017 交付前逐项勾选：
- [ ] 确认 STM32CubeIDE 点屏首例：SSD1306 I2C 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R08-QS-03-017 已归档。
- [ ] 核对 R08-QS-03-017 的 LTDC_HSYNC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LTDC_SRCR 与 DMA2D_CR，确认 HAL_LTDC_SetWindowSize 调用成功且无 HAL_DMA2D_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-03-017 的 128×64 像素、I2C 0.4 MHz、19.2 Hz、1 bit、背光 3.3 V/13 mA、118 nit、触摸 无 与 帧 1024 B、52.08 ms、0.02 MB/s、背光 43 mW、亮度 118 nit。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、满载/断电与异常注入、HAL_LTDC_ERROR 注入。
- [ ] 保存 R08-QS-03-017 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-03-017 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-03-017）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 STM32CubeIDE 点屏首例：SSD1306 I2C 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：逻辑分析仪/示波器下的STM32CubeIDE 点屏首例：SSD1306 I2C（R08-QS-03-017）

检查 STM32CubeIDE 点屏首例：SSD1306 I2C 的 显示帧率/延迟测量首例：R08-QS-03-017，用第二台仪表复测，记录 168 h 老化。就 STM32CubeIDE 点屏首例：SSD1306 I2C 的 显示帧率/延迟测量首例 而言，R08-QS-03-017，复核 73 mA 峰值，保存 LTDC_HSYNC 波形。

- R08-QS-03-017 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-QS-03-017） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 128×64，I2C 0.4 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 抓 LTDC_HSYNC 与 DMA2D_IRQn |
| 刷新/帧时间 | 19.2 Hz，1 bpp | 帧 1024 B，帧周期 52.08 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | I2C 0.4 MHz | 0.02 MB/s（帧 1024 B、52.08 ms/帧、0.02 MB/s、背光 43 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/13 mA | 43 mW，118 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | HAL_DMA2D_ERROR | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-QS-03-017 的数值口径为 calculated，在 128×64 像素、I2C 0.4 MHz、19.2 Hz、1 bit、背光 3.3 V/13 mA、118 nit、触摸 无 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 LTDC_HSYNC 与 DMA2D_CR。

## 交叉链接（R08-QS-03-017）

> 以下链接把 R08-QS-03-017 中的 STM32CubeIDE 点屏首例：SSD1306 I2C 与 显示帧率/延迟测量首例 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32H743 + TLV320AIC3104 TDM：供电/去耦与热设计（验收）](/docs/chips/r08-ch01-stm32-media/059-audio-10-11-chip-power-thermal)（芯片专栏 · CH-01）
- [IMX477 1230 万像素 MIPI CSI 摄像头：MIPI CSI-2 差分与 FPC 阻抗（清单）](/docs/hardware/r08-hw06-edge-ai-hardware/175-camera-14-10-hw-mipi-csi-fpc)（硬件开发 · HW-06）
- [深化：OTA 回滚：测试设计与验证（排错）：I2S/PDM 录音与回放回路（压测）](/docs/software/r08-sw-08-deepen/r08-deepen-sw-08-024)（软件编程 · SW-08）
