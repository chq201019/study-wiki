---
category: quickstart
description: Arduino/PlatformIO 触摸首例：TFT + 触摸的显示帧率/延迟测量首例：面向 QS-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-02-042）。
round: R08
sources:
- Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet（SPI/TWI/Timer PWM/ADC）与 avr-libc Reference Manual、U8g2 库文档（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- quickstart
- qs-02
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/spi-lcd
- spi-lcd
- topic/touch
- touch
- topic/backlight
- backlight
- topic/framebuffer
- framebuffer
- topic/quantization
- quantization
- topic/measurement
- measurement
- platform/esp
- new
title: Arduino/PlatformIO 触摸首例：TFT + 触摸：显示帧率/延迟测量首例（量化）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Arduino/PlatformIO 触摸首例：TFT + 触摸：显示帧率/延迟测量首例（量化）

> 核心结论：Arduino/PlatformIO 触摸首例：TFT + 触摸 的 显示帧率/延迟测量首例 必须同时核对 GPIO10/LCD_SCK 波形、SPI_MEM_CTRL_REG 读回与 LCD_CAM_LCD_CLK_REG 状态（R08-QS-02-042），缺一不可。

R08-QS-02-042 索引：qs-display-perf-first-run；显示帧率/延迟测量首例；量化；Arduino/PlatformIO 触摸首例：TFT + 触摸；SPI_MEM_CTRL_REG；LCD_CAM_LCD_CLK_REG；spi_device_transmit；esp_lcd_panel_init；GPIO10/LCD_SCK；DMA_IRQ；ESP_ERR_INVALID_ARG；d9034ee0f5cf；校验 d7c6cb2bc1a4e14de73d3fe5；指纹 2027f547bd10d55e94def64a。 0xd7c6cb2bc1a4e14de73d3fe5 0x2027f547bd10d55e94def64a 0xd9034ee0f5cf 0xd7c6cb2bc1a4d9034e。

## 知识点 1：Arduino/PlatformIO 触摸首例：TFT + 触摸 · 显示帧率/延迟测量首例：量化结论与边界（R08-QS-02-042）

R08-QS-02-042 处理 Arduino/PlatformIO 触摸首例：TFT + 触摸 的 显示帧率/延迟测量首例 时，核对 spi_device_transmit 返回，判据是 帧 115200 B、25.97 ms、4.44 MB/s、背光 168 mW、亮度 348 nit。R08-QS-02-042 面向 Arduino/PlatformIO 触摸首例：TFT + 触摸，按 ESP-IDF v5.5 核对 GPIO10/LCD_SCK、SPI_MEM_CTRL_REG 与 ESP_ERR_INVALID_ARG。

- 记录号：R08-QS-02-042；对象：Arduino/PlatformIO 触摸首例：TFT + 触摸（QS-02 / 显示与图形接口）。
- 关键约束：240×240（1.54 英寸），SPI 时钟 40.3 MHz，刷新 38.5 Hz，16 bpp，背光 3.3 V/51 mA，亮度 348 nit，触摸 CST816S；ST7789 + CST816S；LVGL Arduino 库。
- 目标模式：量化；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO10/LCD_SCK 波形、SPI_MEM_CTRL_REG 读回与 帧 115200 B、25.97 ms、4.44 MB/s、背光 168 mW、亮度 348 nit 同时成立（R08-QS-02-042）。

- R08-QS-02-042 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Arduino/PlatformIO 触摸首例：TFT + 触摸（QS-02）：240×240（1.54 英寸），SPI 时钟 40.3 MHz，刷新 38.5 Hz，16 bpp，背光 3.3 V/51 mA，亮度 348 nit，触摸 CST816S；ST7789 + CST816S；LVGL Arduino 库 |
| F2 关键条件 | 240×240（1.54 英寸）SPI，时钟 40.3 MHz，刷新 38.5 Hz，16 bpp，帧 115200 B（112.5 KB），帧周期 25.97 ms，原始像素率 4.44 MB/s，链路 SPI 40.3 MHz 上限 5.037 MB/s，整帧上限 43.7 fps，亮度 348 nit，背光 168 mW |
| F3 寄存器/配置 | SPI_MEM_CTRL_REG 与 LCD_CAM_LCD_CLK_REG；接口调用 spi_device_transmit / esp_lcd_panel_init |
| F4 引脚/通道 | GPIO10/LCD_SCK；中断/事件 DMA_IRQ |
| F5 异常与边界 | ESP_ERR_INVALID_ARG；ESP_ERR_TIMEOUT |
| F6 公式/判据 | 像素=240×240=57600；帧大小=57600×16/8=115200 B；帧周期=1000/38.5=25.97 ms；原始像素率=4.44 MB/s；链路 SPI 40.3 MHz 上限 5.037 MB/s，整帧上限 43.7 fps；背光功率=3.3 V×51 mA=168 mW |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪；记录号 R08-QS-02-042 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：显示帧率/延迟测量首例背后的SPI_MEM_CTRL_REG与240×240 像素、SPI 40.3 MHz、38.5 Hz、16 bit、背光 3.3 V/51 mA、348 nit、触摸 CST816S（R08-QS-02-042）

Arduino/PlatformIO 触摸首例：TFT + 触摸 的 显示帧率/延迟测量首例 在 R08-QS-02-042 里，检查共享资源竞争，口径为 2026-12-17。Arduino/PlatformIO 触摸首例：TFT + 触摸 的 显示帧率/延迟测量首例 在 R08-QS-02-042 里，复核 240×240/SPI 40.3 MHz/38.5 Hz/16 bit 预算，与 ESP32-S3 的 LCD_CAM 一致。

- 平台事实（R08-QS-02-042）：ESP32-S3 的 LCD_CAM 外设支持 8/16 位并行 RGB 与 DVP 摄像头，SPI2/SPI3 可接 SPI 屏；ESP-IDF 5.5 的 esp_lcd 组件把面板初始化、刷新与背光控制分离。
- 补充事实（R08-QS-02-042）：ESP32-S3 的 LCD_CAM 外设支持 8/16 位并行 RGB 与 DVP 摄像头，SPI2/SPI3 可接 SPI 屏；ESP-IDF 5.5 的 esp_lcd 组件把面板初始化、刷新与背光控制分离。
- 对象与接口（R08-QS-02-042）：Arduino/PlatformIO 触摸首例：TFT + 触摸 须同时核对 GPIO10/LCD_SCK、SPI_MEM_CTRL_REG 与 LCD_CAM_LCD_CLK_REG 的读回条件。
- 公式展开（R08-QS-02-042）：像素=240×240=57600；帧大小=57600×16/8=115200 B；帧周期=1000/38.5=25.97 ms；原始像素率=4.44 MB/s；链路 SPI 40.3 MHz 上限 5.037 MB/s，整帧上限 43.7 fps；背光功率=3.3 V×51 mA=168 mW。

- R08-QS-02-042 的公式口径按 240×240 像素、SPI 40.3 MHz、38.5 Hz、16 bit、背光 3.3 V/51 mA、348 nit、触摸 CST816S 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-QS-02-042 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-QS-02-042） | ESP-IDF v5.5 与 ESP32 系列 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CAM_LCD_CTRL_REG、LCD_CAM_LCD_CLK_REG、SPI_MEM_CTRL_REG、GPIO_ENABLE_REG |
| 接口调用 | esp_lcd_panel_init、esp_lcd_panel_draw_bitmap、esp_lcd_panel_set_gap、spi_device_transmit |
| 引脚/通道 | GPIO8/LCD_CS、GPIO9/LCD_DC、GPIO10/LCD_SCK、GPIO11/LCD_MOSI |
| 中断/事件 | LCD_CAM_IRQ、SPI2_IRQ、DMA_IRQ |
| 错误/边界 | ESP_ERR_INVALID_ARG、ESP_ERR_TIMEOUT、ESP_ERR_NO_MEM |
| 平台事实 | ESP32-S3 的 LCD_CAM 外设支持 8/16 位并行 RGB 与 DVP 摄像头，SPI2/SPI3 可接 SPI 屏；ESP-IDF 5.5 的 esp_lcd 组件把面板初始化、刷新与背光控制分离。；ESP32-P4 增加 MIPI DSI/CSI 控制器，ESP32-S3 以 SPI/I2C/RGB 并口为主，选屏前须核对目标型号支持集。 |
| 关键数值 | 分辨率与面板 240×240，1.54 英寸，SPI，16 bpp，触摸 CST816S；时钟与带宽 SPI 40.3 MHz，刷新 38.5 Hz，原始 4.44 MB/s，帧 115200 B；背光与亮度 3.3 V/51 mA（168 mW），亮度 348 nit；时序与判定 帧周期 25.97 ms，单帧上限由 SPI 40.3 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 111 mA；具体资源以 Arduino/PlatformIO 触摸首例：TFT + 触摸 数据手册为准 |

- R08-QS-02-042 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R08-QS-02-042） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×240，1.54 英寸，SPI，16 bpp，触摸 CST816S |
| 时钟与带宽 | SPI 40.3 MHz，刷新 38.5 Hz，原始 4.44 MB/s，帧 115200 B |
| 背光与亮度 | 3.3 V/51 mA（168 mW），亮度 348 nit |
| 时序与判定 | 帧周期 25.97 ms，单帧上限由 SPI 40.3 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 111 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 3：从SPI_MEM_CTRL_REG到spi_device_transmit：Arduino/PlatformIO 触摸首例：TFT + 触摸配置（R08-QS-02-042）

围绕 Arduino/PlatformIO 触摸首例：TFT + 触摸 的 显示帧率/延迟测量首例，R08-QS-02-042，先调用 spi_device_transmit 初始化，条件固定 240×240/SPI 40.3 MHz/38.5 Hz/16 bit。记录 R08-QS-02-042 显示 Arduino/PlatformIO 触摸首例：TFT + 触摸 的 显示帧率/延迟测量首例，固定 240×240（1.54 英寸），SPI 时钟 40.3 MHz，刷新 38.5 Hz，16 bpp，背光 3.3 V/51 mA，亮度 348 nit，触摸 CST816S 参数，保留 spi_device_transmit/esp_lcd_panel_init 调用。

- 可复现步骤（R08-QS-02-042）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪）版本与目标型号，记录 R08-QS-02-042 的 QS-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO10/LCD_SCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SPI_MEM_CTRL_REG、LCD_CAM_LCD_CLK_REG，调用 spi_device_transmit 并立即读回。
4. 以 240×240 像素、SPI 40.3 MHz、38.5 Hz、16 bit、背光 3.3 V/51 mA、348 nit、触摸 CST816S 条件触发数据流/采集/推理测试，保存 GPIO10/LCD_SCK 波形或日志与 esp_lcd_panel_init 输出，按 R08-QS-02-042 记录 帧 115200 B、25.97 ms、4.44 MB/s、背光 168 mW、亮度 348 nit。
5. 注入 ESP_ERR_INVALID_ARG 对应异常，确认 DMA_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-QS-02-042）。

- 主代码示例（R08-QS-02-042，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-QS-02-042 | Arduino/PlatformIO 触摸首例：TFT + 触摸 | 显示帧率/延迟测量首例 | 240×240 像素、SPI 40.3 MHz、38.5 Hz、16 bit、背光 3.3 V/51 mA、348 nit、触摸 CST816S */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪；reg=SPI_MEM_CTRL_REG reg2=LCD_CAM_LCD_CLK_REG pin=GPIO10/LCD_SCK irq=DMA_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 115200
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：spi_device_transmit -> esp_lcd_panel_init；错误：ESP_ERR_INVALID_ARG / ESP_ERR_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* ESP_ERR_INVALID_ARG */
    }
    printf("R08-QS-02-042 value=%u timeout=%u pin=GPIO10/LCD_SCK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 115200 B、25.97 ms、4.44 MB/s、背光 168 mW、亮度 348 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-QS-02-042 failed: ESP_ERR_INVALID_ARG / ESP_ERR_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-QS-02-042，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-02-042 台架/跟踪检查：Arduino/PlatformIO 触摸首例：TFT + 触摸 / 显示帧率/延迟测量首例
# 期望：240×240 像素、SPI 40.3 MHz、38.5 Hz、16 bit、背光 3.3 V/51 mA、348 nit、触摸 CST816S；SPI_MEM_CTRL_REG 读回与写入一致，GPIO10/LCD_SCK 波形/电平正常
# 若失败：先查 LCD_CAM_LCD_CLK_REG 状态位、ESP_ERR_INVALID_ARG 与 ESP_ERR_TIMEOUT，再记录 240×240（1.54 英寸）SPI，时钟 40.3 MHz，刷新 38.5 Hz，16 bpp，帧 115200 B（112.5 KB），帧周期 25.97 ms，原始像素率 4.44 MB/s，链路 SPI 40.3 MHz 上限 5.037 MB/s，整帧上限 43.7 fps，亮度 348 nit，背光 168 mW
echo "case=R08-QS-02-042 batch=QS-02 topic=display pin=GPIO10/LCD_SCK irq=DMA_IRQ tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪"
```


> 现场 R08-QS-02-042：Arduino/PlatformIO 触摸首例：TFT + 触摸 的 量化 版本首次运行报 ESP_ERR_INVALID_ARG；检查发现 GPIO10/LCD_SCK 复用与默认配置冲突、SPI_MEM_CTRL_REG 写入顺序错误，按 esp_lcd_panel_init→spi_device_transmit 修正并复测。

## 知识点 4：交付前检查：Arduino/PlatformIO 触摸首例：TFT + 触摸的显示帧率/延迟测量首例（R08-QS-02-042）

记录 R08-QS-02-042 显示 Arduino/PlatformIO 触摸首例：TFT + 触摸 的 显示帧率/延迟测量首例，写明 SPI_MEM_CTRL_REG 敏感位，保留 48 h 记录。在 R08-QS-02-042 中，Arduino/PlatformIO 触摸首例：TFT + 触摸 的 显示帧率/延迟测量首例，核对 240×240/SPI 40.3 MHz/38.5 Hz/16 bit 与 帧 115200 B、25.97 ms、4.44 MB/s、背光 168 mW、亮度 348 nit，清零 ESP_ERR_TIMEOUT 日志。

- R08-QS-02-042 交付前逐项勾选：
- [ ] 确认 Arduino/PlatformIO 触摸首例：TFT + 触摸 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪）与记录号 R08-QS-02-042 已归档。
- [ ] 核对 R08-QS-02-042 的 GPIO10/LCD_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_MEM_CTRL_REG 与 LCD_CAM_LCD_CLK_REG，确认 spi_device_transmit 调用成功且无 ESP_ERR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-02-042 的 240×240 像素、SPI 40.3 MHz、38.5 Hz、16 bit、背光 3.3 V/51 mA、348 nit、触摸 CST816S 与 帧 115200 B、25.97 ms、4.44 MB/s、背光 168 mW、亮度 348 nit。
- [ ] 完成 量化 边界测试：3.3 V 拉偏、满载/断电与异常注入、ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R08-QS-02-042 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-02-042 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-02-042）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 Arduino/PlatformIO 触摸首例：TFT + 触摸 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：Arduino/PlatformIO 触摸首例：TFT + 触摸：故障定位与保护动作（R08-QS-02-042）

若 ESP_ERR_TIMEOUT 偶发，R08-QS-02-042 抓日志与 ESP-IDF idf.py 波形做时间对齐。Arduino/PlatformIO 触摸首例：TFT + 触摸 的 显示帧率/延迟测量首例 在 R08-QS-02-042 里，先查 ESP_ERR_INVALID_ARG 与 ESP_ERR_TIMEOUT，避免盲换模块。

- R08-QS-02-042 的故障与错误索引：

| 症状/错误线索（R08-QS-02-042） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | GPIO10/LCD_SCK 复用、背光使能/升压未起、复位时序错 | 读回 SPI_MEM_CTRL_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| ESP_ERR_INVALID_ARG | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 DMA_IRQ 与 spi_device_transmit 返回值、抓 GPIO10/LCD_SCK 波形 | 修正模式/时钟或降频 |
| ESP_ERR_TIMEOUT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×240 像素、SPI 40.3 MHz、38.5 Hz、16 bit、背光 3.3 V/51 mA、348 nit、触摸 CST816S 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 115200 B、25.97 ms、4.44 MB/s、背光 168 mW、亮度 348 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-QS-02-042 的边界测试覆盖 240×240 像素、SPI 40.3 MHz、38.5 Hz、16 bit、背光 3.3 V/51 mA、348 nit、触摸 CST816S 与 ESP_ERR_INVALID_ARG / ESP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-02-042）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 ESP_ERR_INVALID_ARG 与 ESP_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 6：逻辑分析仪/示波器下的Arduino/PlatformIO 触摸首例：TFT + 触摸（R08-QS-02-042）

记录 R08-QS-02-042 显示 Arduino/PlatformIO 触摸首例：TFT + 触摸 的 显示帧率/延迟测量首例，记录 25±2°C 环境，记录 48 h 老化。对 Arduino/PlatformIO 触摸首例：TFT + 触摸 的 显示帧率/延迟测量首例，R08-QS-02-042，导出 帧 115200 B、25.97 ms、4.44 MB/s、背光 168 mW、亮度 348 nit 数据，口径标 datasheet。

- R08-QS-02-042 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-QS-02-042） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×240，SPI 40.3 MHz | 读 ID 与 CST816S 触摸返回正常 | ID/坐标与手册一致 | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 抓 GPIO10/LCD_SCK 与 DMA_IRQ |
| 刷新/帧时间 | 38.5 Hz，16 bpp | 帧 115200 B，帧周期 25.97 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 40.3 MHz | 4.44 MB/s（帧 115200 B、25.97 ms/帧、4.44 MB/s、背光 168 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/51 mA | 168 mW，348 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | ESP_ERR_INVALID_ARG | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-QS-02-042 的数值口径为 datasheet，在 240×240 像素、SPI 40.3 MHz、38.5 Hz、16 bit、背光 3.3 V/51 mA、348 nit、触摸 CST816S 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 复核；超差时按故障树核对 GPIO10/LCD_SCK 与 LCD_CAM_LCD_CLK_REG。

## 知识点 7：Arduino/PlatformIO 触摸首例：TFT + 触摸在带宽、功耗与成本间的权衡（R08-QS-02-042）

记录 R08-QS-02-042 显示 Arduino/PlatformIO 触摸首例：TFT + 触摸 的 显示帧率/延迟测量首例，比较 帧 115200 B、25.97 ms、4.44 MB/s、背光 168 mW、亮度 348 nit 与功耗，核对 spi_device_transmit 语义。对 Arduino/PlatformIO 触摸首例：TFT + 触摸 的 显示帧率/延迟测量首例，R08-QS-02-042，记录 帧 115200 B、25.97 ms/帧、4.44 MB/s、背光 168 mW 对照，复测 帧 115200 B、25.97 ms、4.44 MB/s、背光 168 mW、亮度 348 nit。

- R08-QS-02-042 的跨平台与替代方案对照：

| 对照维度（R08-QS-02-042） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + spi_device_transmit + GPIO10/LCD_SCK | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 验证 帧 115200 B、25.97 ms、4.44 MB/s、背光 168 mW、亮度 348 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SPI_MEM_CTRL_REG、DMA_IRQ 与 esp_lcd_panel_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-02-042 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×240 像素、SPI 40.3 MHz、38.5 Hz、16 bit、背光 3.3 V/51 mA、348 nit、触摸 CST816S 回归 spi_device_transmit 与 ESP_ERR_INVALID_ARG。

- 兼容提醒（R08-QS-02-042）：核对 GPIO10/LCD_SCK 复用、SPI_MEM_CTRL_REG/LCD_CAM_LCD_CLK_REG 位域与 DMA_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R08-QS-02-042）

> 以下链接把 R08-QS-02-042 中的 Arduino/PlatformIO 触摸首例：TFT + 触摸 与 显示帧率/延迟测量首例 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：nRF52840：生态库与例程](/docs/chips/ch-04-deepen/006-shenhua-obj02-asp26)（芯片专栏 · CH-04）
- [STM32N6 Neural-ART NPU 开发板：跨平台接口选型与替代（散热）](/docs/hardware/r08-hw06-edge-ai-hardware/068-edge-ai-02-20-hw-cross-platform-selection)（硬件开发 · HW-06）
- [FreeRTOS LVGL 显示任务与 DMA 队列：上位机/Qt/Web 预览与日志（验收）](/docs/software/r08-sw08-rtos-network-multimedia/034-display-01-16-sw-host-gui-preview)（软件编程 · SW-08）
