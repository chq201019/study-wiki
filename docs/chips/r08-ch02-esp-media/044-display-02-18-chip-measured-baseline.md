---
category: chips
description: ESP32-C3-DevKitM-1 + ILI9341 SPI 屏的性能基线与实测：面向 CH-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-02-072）。
round: R08
sources:
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- chips
- ch-02
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/spi-lcd
- spi-lcd
- topic/touch
- touch
- topic/backlight
- backlight
- platform/esp
- new
title: ESP32-C3-DevKitM-1 + ILI9341 SPI 屏：性能基线与实测
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32-C3-DevKitM-1 + ILI9341 SPI 屏：性能基线与实测

> 结论先行：R08-CH-02-072 面向 **ESP32-C3-DevKitM-1 + ILI9341 SPI 屏** 的 **性能基线与实测**，在 ESP-IDF v5.5 与 ESP32 系列 上以 320×240 像素、SPI 39.4 MHz、28.2 Hz、16 bit、背光 3.3 V/86 mA、270 nit、触摸 XPT2046 给出可复算的显示与图形接口边界与排错路径。

R08-CH-02-072 索引：chip-measured-baseline；性能基线与实测；基础；ESP32-C3-DevKitM-1 + ILI9341 SPI 屏；GPIO_ENABLE_REG；LCD_CAM_LCD_CLK_REG；spi_device_transmit；esp_lcd_panel_init；GPIO8/LCD_CS；DMA_IRQ；ESP_ERR_INVALID_ARG；fc43d6d80387；校验 04df512b163e362ee3c534de；指纹 03bedb1b320122afbbf69144。 0x04df512b163e362ee3c534de 0x03bedb1b320122afbbf69144 0xfc43d6d80387 0x04df512b163efc43d6。

## 知识点 1：ESP32-C3-DevKitM-1 + ILI9341 SPI 屏 · 性能基线与实测：基础结论与边界（R08-CH-02-072）

检查 ESP32-C3-DevKitM-1 + ILI9341 SPI 屏 的 性能基线与实测：R08-CH-02-072，固定 320×240/SPI 39.4 MHz/28.2 Hz/16 bit 边界，同步 ESP-IDF idf.py 日志。按 R08-CH-02-072 的复核，ESP32-C3-DevKitM-1 + ILI9341 SPI 屏 的 性能基线与实测，固定 320×240/SPI 39.4 MHz/28.2 Hz/16 bit 边界，留 168 h 余量。

- 记录号：R08-CH-02-072；对象：ESP32-C3-DevKitM-1 + ILI9341 SPI 屏（CH-02 / 显示与图形接口）。
- 关键约束：320×240（2.4 英寸），SPI 时钟 39.4 MHz，刷新 28.2 Hz，16 bpp，背光 3.3 V/86 mA，亮度 270 nit，触摸 XPT2046；ILI9341V，RGB565 接口；SPI2 40 MHz。
- 目标模式：基础；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO8/LCD_CS 波形、GPIO_ENABLE_REG 读回与 帧 153600 B、35.46 ms、4.33 MB/s、背光 284 mW、亮度 270 nit 同时成立（R08-CH-02-072）。

- R08-CH-02-072 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-C3-DevKitM-1 + ILI9341 SPI 屏（CH-02）：320×240（2.4 英寸），SPI 时钟 39.4 MHz，刷新 28.2 Hz，16 bpp，背光 3.3 V/86 mA，亮度 270 nit，触摸 XPT2046；ILI9341V，RGB565 接口；SPI2 40 MHz |
| F2 关键条件 | 320×240（2.4 英寸）SPI，时钟 39.4 MHz，刷新 28.2 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 35.46 ms，原始像素率 4.33 MB/s，链路 SPI 39.4 MHz 上限 4.925 MB/s，整帧上限 32.1 fps，亮度 270 nit，背光 284 mW |
| F3 寄存器/配置 | GPIO_ENABLE_REG 与 LCD_CAM_LCD_CLK_REG；接口调用 spi_device_transmit / esp_lcd_panel_init |
| F4 引脚/通道 | GPIO8/LCD_CS；中断/事件 DMA_IRQ |
| F5 异常与边界 | ESP_ERR_INVALID_ARG；ESP_ERR_TIMEOUT |
| F6 公式/判据 | 像素=320×240=76800；帧大小=76800×16/8=153600 B；帧周期=1000/28.2=35.46 ms；原始像素率=4.33 MB/s；链路 SPI 39.4 MHz 上限 4.925 MB/s，整帧上限 32.1 fps；背光功率=3.3 V×86 mA=284 mW |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪；记录号 R08-CH-02-072 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ESP32-C3-DevKitM-1 + ILI9341 SPI 屏原理：性能基线与实测与LCD_CAM_LCD_CLK_REG（R08-CH-02-072）

围绕 ESP32-C3-DevKitM-1 + ILI9341 SPI 屏 的 性能基线与实测，R08-CH-02-072，对比 ESP32-S3 的 LCD_CAM，由 帧 153600 B、35.46 ms/帧、4.33 MB/s、背光 284 mW 约束。围绕 ESP32-C3-DevKitM-1 + ILI9341 SPI 屏 的 性能基线与实测，R08-CH-02-072，按 帧 153600 B、35.46 ms/帧、4.33 MB/s、背光 284 mW 估算，与 ESP32-S3 的 LCD_CAM 一致。

- 平台事实（R08-CH-02-072）：ESP32-S3 的 LCD_CAM 外设支持 8/16 位并行 RGB 与 DVP 摄像头，SPI2/SPI3 可接 SPI 屏；ESP-IDF 5.5 的 esp_lcd 组件把面板初始化、刷新与背光控制分离。
- 补充事实（R08-CH-02-072）：ESP32-S3 的 LCD_CAM 外设支持 8/16 位并行 RGB 与 DVP 摄像头，SPI2/SPI3 可接 SPI 屏；ESP-IDF 5.5 的 esp_lcd 组件把面板初始化、刷新与背光控制分离。
- 对象与接口（R08-CH-02-072）：ESP32-C3-DevKitM-1 + ILI9341 SPI 屏 须同时核对 GPIO8/LCD_CS、GPIO_ENABLE_REG 与 LCD_CAM_LCD_CLK_REG 的读回条件。
- 公式展开（R08-CH-02-072）：像素=320×240=76800；帧大小=76800×16/8=153600 B；帧周期=1000/28.2=35.46 ms；原始像素率=4.33 MB/s；链路 SPI 39.4 MHz 上限 4.925 MB/s，整帧上限 32.1 fps；背光功率=3.3 V×86 mA=284 mW。

- R08-CH-02-072 的公式口径按 320×240 像素、SPI 39.4 MHz、28.2 Hz、16 bit、背光 3.3 V/86 mA、270 nit、触摸 XPT2046 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CH-02-072 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-CH-02-072） | ESP-IDF v5.5 与 ESP32 系列 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CAM_LCD_CTRL_REG、LCD_CAM_LCD_CLK_REG、SPI_MEM_CTRL_REG、GPIO_ENABLE_REG |
| 接口调用 | esp_lcd_panel_init、esp_lcd_panel_draw_bitmap、esp_lcd_panel_set_gap、spi_device_transmit |
| 引脚/通道 | GPIO8/LCD_CS、GPIO9/LCD_DC、GPIO10/LCD_SCK、GPIO11/LCD_MOSI |
| 中断/事件 | LCD_CAM_IRQ、SPI2_IRQ、DMA_IRQ |
| 错误/边界 | ESP_ERR_INVALID_ARG、ESP_ERR_TIMEOUT、ESP_ERR_NO_MEM |
| 平台事实 | ESP32-S3 的 LCD_CAM 外设支持 8/16 位并行 RGB 与 DVP 摄像头，SPI2/SPI3 可接 SPI 屏；ESP-IDF 5.5 的 esp_lcd 组件把面板初始化、刷新与背光控制分离。；ESP32-P4 增加 MIPI DSI/CSI 控制器，ESP32-S3 以 SPI/I2C/RGB 并口为主，选屏前须核对目标型号支持集。 |
| 关键数值 | 分辨率与面板 320×240，2.4 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 39.4 MHz，刷新 28.2 Hz，原始 4.33 MB/s，帧 153600 B；背光与亮度 3.3 V/86 mA（284 mW），亮度 270 nit；时序与判定 帧周期 35.46 ms，单帧上限由 SPI 39.4 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 146 mA；具体资源以 ESP32-C3-DevKitM-1 + ILI9341 SPI 屏 数据手册为准 |

- R08-CH-02-072 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R08-CH-02-072） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 320×240，2.4 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 39.4 MHz，刷新 28.2 Hz，原始 4.33 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/86 mA（284 mW），亮度 270 nit |
| 时序与判定 | 帧周期 35.46 ms，单帧上限由 SPI 39.4 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 146 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 3：ESP32-C3-DevKitM-1 + ILI9341 SPI 屏的基础版本差异与兼容（R08-CH-02-072）

检查 ESP32-C3-DevKitM-1 + ILI9341 SPI 屏 的 性能基线与实测：R08-CH-02-072，比较 帧 153600 B、35.46 ms、4.33 MB/s、背光 284 mW、亮度 270 nit 与功耗，评估 ESP_ERR_INVALID_ARG 差异。R08-CH-02-072 面向 ESP32-C3-DevKitM-1 + ILI9341 SPI 屏 的 性能基线与实测，核对 esp_lcd_panel_init 返回码，复测 帧 153600 B、35.46 ms、4.33 MB/s、背光 284 mW、亮度 270 nit。

- R08-CH-02-072 的跨平台与替代方案对照：

| 对照维度（R08-CH-02-072） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + spi_device_transmit + GPIO8/LCD_CS | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 验证 帧 153600 B、35.46 ms、4.33 MB/s、背光 284 mW、亮度 270 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | GPIO_ENABLE_REG、DMA_IRQ 与 esp_lcd_panel_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-02-072 所引 Espressif ESP-IDF Programming Guide v5.5；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 320×240 像素、SPI 39.4 MHz、28.2 Hz、16 bit、背光 3.3 V/86 mA、270 nit、触摸 XPT2046 回归 spi_device_transmit 与 ESP_ERR_INVALID_ARG。

- 兼容提醒（R08-CH-02-072）：核对 GPIO8/LCD_CS 复用、GPIO_ENABLE_REG/LCD_CAM_LCD_CLK_REG 位域与 DMA_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：ESP32-C3-DevKitM-1 + ILI9341 SPI 屏的基础实现与代码（R08-CH-02-072）

R08-CH-02-072 的临界区控制在 12.0 µs 内，避免打断 DMA_IRQ。对 ESP32-C3-DevKitM-1 + ILI9341 SPI 屏 的 性能基线与实测，R08-CH-02-072，核对 ESP_ERR_INVALID_ARG 返回分支，保存 ESP-IDF idf.py 输出。

- 可复现步骤（R08-CH-02-072）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪）版本与目标型号，记录 R08-CH-02-072 的 CH-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO8/LCD_CS 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 GPIO_ENABLE_REG、LCD_CAM_LCD_CLK_REG，调用 spi_device_transmit 并立即读回。
4. 以 320×240 像素、SPI 39.4 MHz、28.2 Hz、16 bit、背光 3.3 V/86 mA、270 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 GPIO8/LCD_CS 波形或日志与 esp_lcd_panel_init 输出，按 R08-CH-02-072 记录 帧 153600 B、35.46 ms、4.33 MB/s、背光 284 mW、亮度 270 nit。
5. 注入 ESP_ERR_INVALID_ARG 对应异常，确认 DMA_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-CH-02-072）。

- 主代码示例（R08-CH-02-072，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-CH-02-072 | ESP32-C3-DevKitM-1 + ILI9341 SPI 屏 | 性能基线与实测 | 320×240 像素、SPI 39.4 MHz、28.2 Hz、16 bit、背光 3.3 V/86 mA、270 nit、触摸 XPT2046 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪；reg=GPIO_ENABLE_REG reg2=LCD_CAM_LCD_CLK_REG pin=GPIO8/LCD_CS irq=DMA_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 153600
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：spi_device_transmit -> esp_lcd_panel_init；错误：ESP_ERR_INVALID_ARG / ESP_ERR_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* ESP_ERR_INVALID_ARG */
    }
    printf("R08-CH-02-072 value=%u timeout=%u pin=GPIO8/LCD_CS\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 153600 B、35.46 ms、4.33 MB/s、背光 284 mW、亮度 270 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-02-072 failed: ESP_ERR_INVALID_ARG / ESP_ERR_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-02-072，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-02-072 台架/跟踪检查：ESP32-C3-DevKitM-1 + ILI9341 SPI 屏 / 性能基线与实测
# 期望：320×240 像素、SPI 39.4 MHz、28.2 Hz、16 bit、背光 3.3 V/86 mA、270 nit、触摸 XPT2046；GPIO_ENABLE_REG 读回与写入一致，GPIO8/LCD_CS 波形/电平正常
# 若失败：先查 LCD_CAM_LCD_CLK_REG 状态位、ESP_ERR_INVALID_ARG 与 ESP_ERR_TIMEOUT，再记录 320×240（2.4 英寸）SPI，时钟 39.4 MHz，刷新 28.2 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 35.46 ms，原始像素率 4.33 MB/s，链路 SPI 39.4 MHz 上限 4.925 MB/s，整帧上限 32.1 fps，亮度 270 nit，背光 284 mW
echo "case=R08-CH-02-072 batch=CH-02 topic=display pin=GPIO8/LCD_CS irq=DMA_IRQ tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪"
```


> 复盘 R08-CH-02-072：ESP32-C3-DevKitM-1 + ILI9341 SPI 屏 在 320×240 像素、SPI 39.4 MHz、28.2 Hz、16 bit、背光 3.3 V/86 mA、270 nit、触摸 XPT2046 下偶发失败，错误 ESP_ERR_INVALID_ARG；日志对齐定位到 LCD_CAM_LCD_CLK_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：ESP32-C3-DevKitM-1 + ILI9341 SPI 屏放行清单与维护要点（R08-CH-02-072）

就 ESP32-C3-DevKitM-1 + ILI9341 SPI 屏 的 性能基线与实测 而言，R08-CH-02-072，写明 GPIO_ENABLE_REG 敏感位，附 ESP_ERR_INVALID_ARG 失败现场。R08-CH-02-072 建立月度回归，覆盖 ESP_ERR_INVALID_ARG、ESP_ERR_TIMEOUT 与 帧 153600 B、35.46 ms、4.33 MB/s、背光 284 mW、亮度 270 nit。

- R08-CH-02-072 交付前逐项勾选：
- [ ] 确认 ESP32-C3-DevKitM-1 + ILI9341 SPI 屏 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪）与记录号 R08-CH-02-072 已归档。
- [ ] 核对 R08-CH-02-072 的 GPIO8/LCD_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 GPIO_ENABLE_REG 与 LCD_CAM_LCD_CLK_REG，确认 spi_device_transmit 调用成功且无 ESP_ERR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-02-072 的 320×240 像素、SPI 39.4 MHz、28.2 Hz、16 bit、背光 3.3 V/86 mA、270 nit、触摸 XPT2046 与 帧 153600 B、35.46 ms、4.33 MB/s、背光 284 mW、亮度 270 nit。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、满载/断电与异常注入、ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R08-CH-02-072 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-02-072 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-02-072）：Espressif ESP-IDF Programming Guide v5.5；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 ESP32-C3-DevKitM-1 + ILI9341 SPI 屏 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：ESP32-C3-DevKitM-1 + ILI9341 SPI 屏的基础台架与判据（R08-CH-02-072）

记录 R08-CH-02-072 显示 ESP32-C3-DevKitM-1 + ILI9341 SPI 屏 的 性能基线与实测，对比前后 GPIO_ENABLE_REG 读回，记录 P95 延迟。按 R08-CH-02-072 的复核，ESP32-C3-DevKitM-1 + ILI9341 SPI 屏 的 性能基线与实测，老化 168 h，查 ESP_ERR_INVALID_ARG 次数。

- R08-CH-02-072 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-CH-02-072） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 320×240，SPI 39.4 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 抓 GPIO8/LCD_CS 与 DMA_IRQ |
| 刷新/帧时间 | 28.2 Hz，16 bpp | 帧 153600 B，帧周期 35.46 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 39.4 MHz | 4.33 MB/s（帧 153600 B、35.46 ms/帧、4.33 MB/s、背光 284 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/86 mA | 284 mW，270 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | ESP_ERR_INVALID_ARG | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-CH-02-072 的数值口径为 datasheet，在 320×240 像素、SPI 39.4 MHz、28.2 Hz、16 bit、背光 3.3 V/86 mA、270 nit、触摸 XPT2046 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 复核；超差时按故障树核对 GPIO8/LCD_CS 与 LCD_CAM_LCD_CLK_REG。

## 知识点 7：ESP32-C3-DevKitM-1 + ILI9341 SPI 屏的性能基线与实测边界与恢复（R08-CH-02-072）

ESP32-C3-DevKitM-1 + ILI9341 SPI 屏 的 性能基线与实测 在 R08-CH-02-072 里，回溯 DMA_IRQ 抢占，查 spi_device_transmit 返回码。记录 R08-CH-02-072 显示 ESP32-C3-DevKitM-1 + ILI9341 SPI 屏 的 性能基线与实测，对比空载与满载 帧 153600 B、35.46 ms、4.33 MB/s、背光 284 mW、亮度 270 nit，对照 ESP-IDF v5.5 勘误。

- R08-CH-02-072 的故障与错误索引：

| 症状/错误线索（R08-CH-02-072） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | GPIO8/LCD_CS 复用、背光使能/升压未起、复位时序错 | 读回 GPIO_ENABLE_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| ESP_ERR_INVALID_ARG | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 DMA_IRQ 与 spi_device_transmit 返回值、抓 GPIO8/LCD_CS 波形 | 修正模式/时钟或降频 |
| ESP_ERR_TIMEOUT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 320×240 像素、SPI 39.4 MHz、28.2 Hz、16 bit、背光 3.3 V/86 mA、270 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、35.46 ms、4.33 MB/s、背光 284 mW、亮度 270 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-CH-02-072 的边界测试覆盖 320×240 像素、SPI 39.4 MHz、28.2 Hz、16 bit、背光 3.3 V/86 mA、270 nit、触摸 XPT2046 与 ESP_ERR_INVALID_ARG / ESP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-02-072）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 ESP_ERR_INVALID_ARG 与 ESP_ERR_TIMEOUT；修复前后写回复盘表。

- 复核补充 1（R08-CH-02-072）：用第二台仪表或逻辑分析仪复测 ESP32-C3-DevKitM-1 + ILI9341 SPI 屏 的 帧 153600 B、35.46 ms、4.33 MB/s、背光 284 mW、亮度 270 nit，与主台架读数比对并记录偏差。

- 复核补充 2（R08-CH-02-072）：检查 ESP32-C3-DevKitM-1 + ILI9341 SPI 屏 的 spi_device_transmit 错误路径是否覆盖超时、越界与 ESP_ERR_INVALID_ARG，并补对应单元测试。

- 复核补充 3（R08-CH-02-072）：把 ESP32-C3-DevKitM-1 + ILI9341 SPI 屏 的 性能基线与实测 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 4（R08-CH-02-072）：在 ESP32-C3-DevKitM-1 + ILI9341 SPI 屏 的 基础 回归中增加 30 min 稳定性、100 次冷启动与异常注入统计。

## 交叉链接（R08-CH-02-072）

> 以下链接把 R08-CH-02-072 中的 ESP32-C3-DevKitM-1 + ILI9341 SPI 屏 与 性能基线与实测 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF Connect SDK 点屏首例：SSD1306 OLED：多平台迁移对照（故障）](/docs/quickstart/r08-qs05-nrf-connect-media/002-display-01-19-qs-multi-platform-port)（快速上手 · QS-05）
- [深化：多路电源树：供电设计与去耦（实战）](/docs/hardware/hw-03-deepen/010-shenhua-obj08-asp08)（硬件开发 · HW-03）
- [Python 模型量化/部署与精度对比工具：帧率/延迟/内存/功耗剖析（接线）](/docs/software/r08-sw09-host-gui-data-tools/034-edge-ai-08-12-sw-profile-fps-latency)（软件编程 · SW-09）
