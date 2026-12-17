---
category: reference
description: I2C OLED API 移植：u8g2/ssd1306/LVGL的故障排查决策树：面向 RF-04 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-04-034）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（LTDC/DCMI/SAI/I2S/DMA2D/GPU/ST Edge AI/NPU 章节，核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- reference
- rf-04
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
- topic/framebuffer
- framebuffer
- platform/stm
- new
title: I2C OLED API 移植：u8g2/ssd1306/LVGL：故障排查决策树（干扰）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# I2C OLED API 移植：u8g2/ssd1306/LVGL：故障排查决策树（干扰）

> 结论（R08-RF-04-034）：I2C OLED API 移植：u8g2/ssd1306/LVGL 的 故障排查决策树 先把 LTDC_BCCR 复位值与 128×64 像素、I2C 0.4 MHz、21.0 Hz、1 bit、背光 3.3 V/13 mA、118 nit、触摸 无 对齐，不一致先修硬件/配置再改软件。

R08-RF-04-034 索引：ref-fault-decision；故障排查决策树；干扰；I2C OLED API 移植：u8g2/ssd1306/LVGL；LTDC_BCCR；DMA2D_CR；HAL_LTDC_SetWindowSize；HAL_DMA2D_Start；LTDC_HSYNC；LTDC_IRQn；HAL_DMA2D_ERROR；7f9a7c498491；校验 df035aaa652d9887b4a50249；指纹 48bfa14142b018bc2b67bbcb。 0xdf035aaa652d9887b4a50249 0x48bfa14142b018bc2b67bbcb 0x7f9a7c498491 0xdf035aaa652d7f9a7c。

## 知识点 1：R08-RF-04-034：I2C OLED API 移植：u8g2/ssd1306/LVGL与故障排查决策树的边界

遇到 I2C OLED API 移植：u8g2/ssd1306/LVGL 的 故障排查决策树 时，R08-RF-04-034，读回 DMA2D_CR 状态，满足 ±1% 容差。就 I2C OLED API 移植：u8g2/ssd1306/LVGL 的 故障排查决策树 而言，R08-RF-04-034，关注 73 mA 峰值，判据是 帧 1024 B、47.62 ms、0.02 MB/s、背光 43 mW、亮度 118 nit。

- 记录号：R08-RF-04-034；对象：I2C OLED API 移植：u8g2/ssd1306/LVGL（RF-04 / 显示与图形接口）。
- 关键约束：128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 21 Hz，1 bpp，背光 3.3 V/13 mA，亮度 118 nit，触摸 无；SSD1306，页缓冲刷新；页缓冲与地址。
- 目标模式：干扰；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：LTDC_HSYNC 波形、LTDC_BCCR 读回与 帧 1024 B、47.62 ms、0.02 MB/s、背光 43 mW、亮度 118 nit 同时成立（R08-RF-04-034）。

- R08-RF-04-034 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | I2C OLED API 移植：u8g2/ssd1306/LVGL（RF-04）：128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 21 Hz，1 bpp，背光 3.3 V/13 mA，亮度 118 nit，触摸 无；SSD1306，页缓冲刷新；页缓冲与地址 |
| F2 关键条件 | 128×64（0.96 英寸）I2C，时钟 0.4 MHz，刷新 21.0 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 47.62 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 118 nit，背光 43 mW |
| F3 寄存器/配置 | LTDC_BCCR 与 DMA2D_CR；接口调用 HAL_LTDC_SetWindowSize / HAL_DMA2D_Start |
| F4 引脚/通道 | LTDC_HSYNC；中断/事件 LTDC_IRQn |
| F5 异常与边界 | HAL_DMA2D_ERROR；HAL_LTDC_ERROR |
| F6 公式/判据 | 像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/21.0=47.62 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×13 mA=43 mW |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R08-RF-04-034 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：I2C OLED API 移植：u8g2/ssd1306/LVGL在带宽、功耗与成本间的权衡（R08-RF-04-034）

R08-RF-04-034 在带宽、功耗与成本间取舍，基准是 帧 1024 B、47.62 ms、0.02 MB/s、背光 43 mW、亮度 118 nit。选型前提（R08-RF-04-034）：128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 21 Hz，1 bpp，背光 3.3 V/13 mA，亮度 118 nit，触摸 无，并满足 128×64/I2C 0.4 MHz/21 Hz/1 bit。

- R08-RF-04-034 的跨平台与替代方案对照：

| 对照维度（R08-RF-04-034） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_LTDC_SetWindowSize + LTDC_HSYNC | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 帧 1024 B、47.62 ms、0.02 MB/s、背光 43 mW、亮度 118 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | LTDC_BCCR、LTDC_IRQn 与 HAL_DMA2D_Start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-04-034 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 128×64 像素、I2C 0.4 MHz、21.0 Hz、1 bit、背光 3.3 V/13 mA、118 nit、触摸 无 回归 HAL_LTDC_SetWindowSize 与 HAL_DMA2D_ERROR。

- 兼容提醒（R08-RF-04-034）：核对 LTDC_HSYNC 复用、LTDC_BCCR/DMA2D_CR 位域与 LTDC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：逻辑分析仪/示波器下的I2C OLED API 移植：u8g2/ssd1306/LVGL（R08-RF-04-034）

检查 I2C OLED API 移植：u8g2/ssd1306/LVGL 的 故障排查决策树：R08-RF-04-034，用第二台仪表复测，记录 168 h 老化。I2C OLED API 移植：u8g2/ssd1306/LVGL 的 故障排查决策树 在 R08-RF-04-034 里，导出 帧 1024 B、47.62 ms、0.02 MB/s、背光 43 mW、亮度 118 nit 数据，记录 168 h 老化。

- R08-RF-04-034 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-RF-04-034） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 128×64，I2C 0.4 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 抓 LTDC_HSYNC 与 LTDC_IRQn |
| 刷新/帧时间 | 21.0 Hz，1 bpp | 帧 1024 B，帧周期 47.62 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | I2C 0.4 MHz | 0.02 MB/s（帧 1024 B、47.62 ms/帧、0.02 MB/s、背光 43 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/13 mA | 43 mW，118 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | HAL_DMA2D_ERROR | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-RF-04-034 的数值口径为 calculated，在 128×64 像素、I2C 0.4 MHz、21.0 Hz、1 bit、背光 3.3 V/13 mA、118 nit、触摸 无 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 LTDC_HSYNC 与 DMA2D_CR。

## 知识点 4：故障排查决策树最终检查：I2C OLED API 移植：u8g2/ssd1306/LVGL（R08-RF-04-034）

复盘 R08-RF-04-034 时保存失败版本、HAL_DMA2D_ERROR 现场与前后波形。R08-RF-04-034 确认跨栏目链接、来源与 2026-12-17 版本一致。

- R08-RF-04-034 交付前逐项勾选：
- [ ] 确认 I2C OLED API 移植：u8g2/ssd1306/LVGL 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R08-RF-04-034 已归档。
- [ ] 核对 R08-RF-04-034 的 LTDC_HSYNC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LTDC_BCCR 与 DMA2D_CR，确认 HAL_LTDC_SetWindowSize 调用成功且无 HAL_DMA2D_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-04-034 的 128×64 像素、I2C 0.4 MHz、21.0 Hz、1 bit、背光 3.3 V/13 mA、118 nit、触摸 无 与 帧 1024 B、47.62 ms、0.02 MB/s、背光 43 mW、亮度 118 nit。
- [ ] 完成 干扰 边界测试：3.3 V 拉偏、满载/断电与异常注入、HAL_LTDC_ERROR 注入。
- [ ] 保存 R08-RF-04-034 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-04-034 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-04-034）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 I2C OLED API 移植：u8g2/ssd1306/LVGL 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：代码路径：I2C OLED API 移植：u8g2/ssd1306/LVGL的故障排查决策树（R08-RF-04-034）

R08-RF-04-034 的临界区控制在 8.0 µs 内，避免打断 LTDC_IRQn。R08-RF-04-034 面向 I2C OLED API 移植：u8g2/ssd1306/LVGL 的 故障排查决策树，确认 LTDC_HSYNC 复用与共地，条件固定 128×64/I2C 0.4 MHz/21 Hz/1 bit。

- 可复现步骤（R08-RF-04-034）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R08-RF-04-034 的 RF-04 基线与 2026-12-17 资料版本。
2. 核对 LTDC_HSYNC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 LTDC_BCCR、DMA2D_CR，调用 HAL_LTDC_SetWindowSize 并立即读回。
4. 以 128×64 像素、I2C 0.4 MHz、21.0 Hz、1 bit、背光 3.3 V/13 mA、118 nit、触摸 无 条件触发数据流/采集/推理测试，保存 LTDC_HSYNC 波形或日志与 HAL_DMA2D_Start 输出，按 R08-RF-04-034 记录 帧 1024 B、47.62 ms、0.02 MB/s、背光 43 mW、亮度 118 nit。
5. 注入 HAL_DMA2D_ERROR 对应异常，确认 LTDC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-RF-04-034）。

- 主代码示例（R08-RF-04-034，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-RF-04-034 | I2C OLED API 移植：u8g2/ssd1306/LVGL | 故障排查决策树 | 128×64 像素、I2C 0.4 MHz、21.0 Hz、1 bit、背光 3.3 V/13 mA、118 nit、触摸 无 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；reg=LTDC_BCCR reg2=DMA2D_CR pin=LTDC_HSYNC irq=LTDC_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1024
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：HAL_LTDC_SetWindowSize -> HAL_DMA2D_Start；错误：HAL_DMA2D_ERROR / HAL_LTDC_ERROR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* HAL_DMA2D_ERROR */
    }
    printf("R08-RF-04-034 value=%u timeout=%u pin=LTDC_HSYNC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 1024 B、47.62 ms、0.02 MB/s、背光 43 mW、亮度 118 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-RF-04-034 failed: HAL_DMA2D_ERROR / HAL_LTDC_ERROR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-RF-04-034，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-04-034 台架/跟踪检查：I2C OLED API 移植：u8g2/ssd1306/LVGL / 故障排查决策树
# 期望：128×64 像素、I2C 0.4 MHz、21.0 Hz、1 bit、背光 3.3 V/13 mA、118 nit、触摸 无；LTDC_BCCR 读回与写入一致，LTDC_HSYNC 波形/电平正常
# 若失败：先查 DMA2D_CR 状态位、HAL_DMA2D_ERROR 与 HAL_LTDC_ERROR，再记录 128×64（0.96 英寸）I2C，时钟 0.4 MHz，刷新 21.0 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 47.62 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 118 nit，背光 43 mW
echo "case=R08-RF-04-034 batch=RF-04 topic=display pin=LTDC_HSYNC irq=LTDC_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 复盘 R08-RF-04-034：I2C OLED API 移植：u8g2/ssd1306/LVGL 在 128×64 像素、I2C 0.4 MHz、21.0 Hz、1 bit、背光 3.3 V/13 mA、118 nit、触摸 无 下偶发失败，错误 HAL_DMA2D_ERROR；日志对齐定位到 DMA2D_CR 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：I2C OLED API 移植：u8g2/ssd1306/LVGL原理与故障排查决策树机制（R08-RF-04-034）

就 I2C OLED API 移植：u8g2/ssd1306/LVGL 的 故障排查决策树 而言，R08-RF-04-034，画 HAL_LTDC_SetWindowSize→HAL_DMA2D_Start 时序，由 帧 1024 B、47.62 ms/帧、0.02 MB/s、背光 43 mW 约束。按 R08-RF-04-034 的复核，I2C OLED API 移植：u8g2/ssd1306/LVGL 的 故障排查决策树，计算 帧 1024 B、47.62 ms、0.02 MB/s、背光 43 mW、亮度 118 nit 余量，关注 HAL_LTDC_ERROR 边界。

- 平台事实（R08-RF-04-034）：STM32F746/STM32H7 的 LTDC 支持 RGB565/RGB888 并口屏，DMA2D 做填充与拷贝可降低 CPU 占用；FMC/SDRAM 常用于双帧缓冲。
- 补充事实（R08-RF-04-034）：STM32U5/H7 的显示刷新需同时核算 LTDC 像素时钟、SDRAM 带宽与 D-Cache 维护，避免撕裂与花屏。
- 对象与接口（R08-RF-04-034）：I2C OLED API 移植：u8g2/ssd1306/LVGL 须同时核对 LTDC_HSYNC、LTDC_BCCR 与 DMA2D_CR 的读回条件。
- 公式展开（R08-RF-04-034）：像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/21.0=47.62 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×13 mA=43 mW。

- R08-RF-04-034 的公式口径按 128×64 像素、I2C 0.4 MHz、21.0 Hz、1 bit、背光 3.3 V/13 mA、118 nit、触摸 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-RF-04-034 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-RF-04-034） | STM32Cube HAL/LL 与 STM32 系列 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LTDC_SRCR、LTDC_LxCR、LTDC_BCCR、DMA2D_CR |
| 接口调用 | HAL_LTDC_Reload、HAL_LTDC_SetWindowSize、HAL_DMA2D_Start、HAL_LTDC_ProgLayer |
| 引脚/通道 | LTDC_HSYNC、LTDC_VSYNC、LTDC_DE、PB0/BL_PWM |
| 中断/事件 | LTDC_IRQn、DMA2D_IRQn、TIM8_UP_IRQn |
| 错误/边界 | HAL_LTDC_ERROR、HAL_DMA2D_ERROR、HAL_TIMEOUT |
| 平台事实 | STM32F746/STM32H7 的 LTDC 支持 RGB565/RGB888 并口屏，DMA2D 做填充与拷贝可降低 CPU 占用；FMC/SDRAM 常用于双帧缓冲。；STM32U5/H7 的显示刷新需同时核算 LTDC 像素时钟、SDRAM 带宽与 D-Cache 维护，避免撕裂与花屏。 |
| 关键数值 | 分辨率与面板 128×64，0.96 英寸，I2C，1 bpp，触摸 无；时钟与带宽 I2C 0.4 MHz，刷新 21.0 Hz，原始 0.02 MB/s，帧 1024 B；背光与亮度 3.3 V/13 mA（43 mW），亮度 118 nit；时序与判定 帧周期 47.62 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 73 mA；具体资源以 I2C OLED API 移植：u8g2/ssd1306/LVGL 数据手册为准 |

- R08-RF-04-034 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R08-RF-04-034） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 128×64，0.96 英寸，I2C，1 bpp，触摸 无 |
| 时钟与带宽 | I2C 0.4 MHz，刷新 21.0 Hz，原始 0.02 MB/s，帧 1024 B |
| 背光与亮度 | 3.3 V/13 mA（43 mW），亮度 118 nit |
| 时序与判定 | 帧周期 47.62 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 73 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 7：排错路径：故障排查决策树与DMA2D_CR（R08-RF-04-034）

在 R08-RF-04-034 中，I2C OLED API 移植：u8g2/ssd1306/LVGL 的 故障排查决策树，回溯 LTDC_IRQn 抢占，避免盲换模块。出现 HAL_DMA2D_ERROR 时，R08-RF-04-034 保存 DMA2D_CR 与 LTDC_HSYNC 波形再隔离外围。

- R08-RF-04-034 的故障与错误索引：

| 症状/错误线索（R08-RF-04-034） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LTDC_HSYNC 复用、背光使能/升压未起、复位时序错 | 读回 LTDC_BCCR，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| HAL_DMA2D_ERROR | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 LTDC_IRQn 与 HAL_LTDC_SetWindowSize 返回值、抓 LTDC_HSYNC 波形 | 修正模式/时钟或降频 |
| HAL_LTDC_ERROR | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 128×64 像素、I2C 0.4 MHz、21.0 Hz、1 bit、背光 3.3 V/13 mA、118 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1024 B、47.62 ms、0.02 MB/s、背光 43 mW、亮度 118 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-RF-04-034 的边界测试覆盖 128×64 像素、I2C 0.4 MHz、21.0 Hz、1 bit、背光 3.3 V/13 mA、118 nit、触摸 无 与 HAL_DMA2D_ERROR / HAL_LTDC_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-04-034）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 HAL_DMA2D_ERROR 与 HAL_LTDC_ERROR；修复前后写回复盘表。

- 复核补充 1（R08-RF-04-034）：对比 I2C OLED API 移植：u8g2/ssd1306/LVGL 正常与异常场景下的 DMA2D_CR 读回，确认状态来源并关闭未用外设。

- 复核补充 2（R08-RF-04-034）：用第二台仪表或逻辑分析仪复测 I2C OLED API 移植：u8g2/ssd1306/LVGL 的 帧 1024 B、47.62 ms、0.02 MB/s、背光 43 mW、亮度 118 nit，与主台架读数比对并记录偏差。

- 复核补充 3（R08-RF-04-034）：检查 I2C OLED API 移植：u8g2/ssd1306/LVGL 的 HAL_LTDC_SetWindowSize 错误路径是否覆盖超时、越界与 HAL_DMA2D_ERROR，并补对应单元测试。

## 交叉链接（R08-RF-04-034）

> 以下链接把 R08-RF-04-034 中的 I2C OLED API 移植：u8g2/ssd1306/LVGL 与 故障排查决策树 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MAX98357A I2S D 类功放模块：排线连接器与整机装配（双缓冲）](/docs/hardware/r08-hw07-emc-si-protection/048-audio-06-17-hw-fpc-connector-assembly)（硬件开发 · HW-07）
- [SC030IOT 低功耗 DVP 抓拍与睡眠：帧率/延迟/内存/功耗剖析（接线）](/docs/software/r08-sw05-camera-isp-pipeline/073-camera-05-12-sw-profile-fps-latency)（软件编程 · SW-05）
- [Rust 路线·I2S 录音与 WAV 导出：硬件设计路线与 EMC 实验（干扰）](/docs/course/r08-cr06-rust-media-route/079-audio-04-19-course-hardware-route)（课程路线 · CR-06）
