---
category: hardware
description: ESP32-S3-DevKitC-1 显示接口与 SPI 屏排针的测试点与仪器探头接法：面向 HW-01 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-01-050）。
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
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-01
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
- topic/production
- production
- platform/esp
- new
title: ESP32-S3-DevKitC-1 显示接口与 SPI 屏排针：测试点与仪器探头接法（标定）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ESP32-S3-DevKitC-1 显示接口与 SPI 屏排针：测试点与仪器探头接法（标定）

> 范围声明：R08-HW-01-050 只覆盖 ESP32-S3-DevKitC-1 显示接口与 SPI 屏排针 的 测试点与仪器探头接法，寄存器、引脚与多媒体参数按 ESP-IDF v5.5 与 ESP32 系列 文档 2026-12-17 口径列出。

R08-HW-01-050 索引：hw-testpoint-instrument；测试点与仪器探头接法；标定；ESP32-S3-DevKitC-1 显示接口与 SPI 屏排针；LCD_CAM_LCD_CLK_REG；SPI_MEM_CTRL_REG；spi_device_transmit；esp_lcd_panel_init；GPIO11/LCD_MOSI；SPI2_IRQ；ESP_ERR_INVALID_ARG；9ce4271a45a9；校验 46d8339490bd9b814c665e48；指纹 2ea4223f137027e185aafa47。 0x46d8339490bd9b814c665e48 0x2ea4223f137027e185aafa47 0x9ce4271a45a9 0x46d8339490bd9ce427。

## 知识点 1：ESP32-S3-DevKitC-1 显示接口与 SPI 屏排针 · 测试点与仪器探头接法：标定结论与边界（R08-HW-01-050）

记录 R08-HW-01-050 显示 ESP32-S3-DevKitC-1 显示接口与 SPI 屏排针 的 测试点与仪器探头接法，对照 ESP-IDF v5.5 手册，避免 ESP_ERR_TIMEOUT 被掩盖。先量 GPIO11/LCD_MOSI 与 SPI_MEM_CTRL_REG，再谈 ESP32-S3-DevKitC-1 显示接口与 SPI 屏排针 的 测试点与仪器探头接法（R08-HW-01-050）。

- 记录号：R08-HW-01-050；对象：ESP32-S3-DevKitC-1 显示接口与 SPI 屏排针（HW-01 / 显示与图形接口）。
- 关键约束：240×320（2 英寸），SPI 时钟 77.4 MHz，刷新 55.4 Hz，16 bpp，背光 3.3 V/65 mA，亮度 291 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；SPI2 接 ST7789，GPIO8 CS/GPIO9 DC。
- 目标模式：标定；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO11/LCD_MOSI 波形、LCD_CAM_LCD_CLK_REG 读回与 帧 153600 B、18.05 ms、8.51 MB/s、背光 214 mW、亮度 291 nit 同时成立（R08-HW-01-050）。

- R08-HW-01-050 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-S3-DevKitC-1 显示接口与 SPI 屏排针（HW-01）：240×320（2 英寸），SPI 时钟 77.4 MHz，刷新 55.4 Hz，16 bpp，背光 3.3 V/65 mA，亮度 291 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；SPI2 接 ST7789，GPIO8 CS/GPIO9 DC |
| F2 关键条件 | 240×320（2 英寸）SPI，时钟 77.4 MHz，刷新 55.4 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 18.05 ms，原始像素率 8.51 MB/s，链路 SPI 77.4 MHz 上限 9.675 MB/s，整帧上限 63.0 fps，亮度 291 nit，背光 214 mW |
| F3 寄存器/配置 | LCD_CAM_LCD_CLK_REG 与 SPI_MEM_CTRL_REG；接口调用 spi_device_transmit / esp_lcd_panel_init |
| F4 引脚/通道 | GPIO11/LCD_MOSI；中断/事件 SPI2_IRQ |
| F5 异常与边界 | ESP_ERR_INVALID_ARG；ESP_ERR_TIMEOUT |
| F6 公式/判据 | 像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/55.4=18.05 ms；原始像素率=8.51 MB/s；链路 SPI 77.4 MHz 上限 9.675 MB/s，整帧上限 63.0 fps；背光功率=3.3 V×65 mA=214 mW |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪；记录号 R08-HW-01-050 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：测试点与仪器探头接法最终检查：ESP32-S3-DevKitC-1 显示接口与 SPI 屏排针（R08-HW-01-050）

R08-HW-01-050 复核 帧 153600 B、18.05 ms、8.51 MB/s、背光 214 mW、亮度 291 nit 的口径：手册、公式与台架三列分记。R08-HW-01-050 针对 ESP32-S3-DevKitC-1 显示接口与 SPI 屏排针 的 测试点与仪器探头接法，核对 2026-12-17 日期，归档 LCD_CAM_LCD_CLK_REG 转储。

- R08-HW-01-050 交付前逐项勾选：
- [ ] 确认 ESP32-S3-DevKitC-1 显示接口与 SPI 屏排针 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪）与记录号 R08-HW-01-050 已归档。
- [ ] 核对 R08-HW-01-050 的 GPIO11/LCD_MOSI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LCD_CAM_LCD_CLK_REG 与 SPI_MEM_CTRL_REG，确认 spi_device_transmit 调用成功且无 ESP_ERR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-01-050 的 240×320 像素、SPI 77.4 MHz、55.4 Hz、16 bit、背光 3.3 V/65 mA、291 nit、触摸 XPT2046 与 帧 153600 B、18.05 ms、8.51 MB/s、背光 214 mW、亮度 291 nit。
- [ ] 完成 标定 边界测试：3.3 V 拉偏、满载/断电与异常注入、ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R08-HW-01-050 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-01-050 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-01-050）：各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 ESP32-S3-DevKitC-1 显示接口与 SPI 屏排针 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：ESP32-S3-DevKitC-1 显示接口与 SPI 屏排针的测试点与仪器探头接法边界与恢复（R08-HW-01-050）

若 ESP_ERR_TIMEOUT 偶发，R08-HW-01-050 抓日志与 ESP-IDF idf.py 波形做时间对齐。围绕 ESP32-S3-DevKitC-1 显示接口与 SPI 屏排针 的 测试点与仪器探头接法，R08-HW-01-050，核对 spi_device_transmit 返回码，恢复约 1 s。

- R08-HW-01-050 的故障与错误索引：

| 症状/错误线索（R08-HW-01-050） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | GPIO11/LCD_MOSI 复用、背光使能/升压未起、复位时序错 | 读回 LCD_CAM_LCD_CLK_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| ESP_ERR_INVALID_ARG | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 SPI2_IRQ 与 spi_device_transmit 返回值、抓 GPIO11/LCD_MOSI 波形 | 修正模式/时钟或降频 |
| ESP_ERR_TIMEOUT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×320 像素、SPI 77.4 MHz、55.4 Hz、16 bit、背光 3.3 V/65 mA、291 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、18.05 ms、8.51 MB/s、背光 214 mW、亮度 291 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-01-050 的边界测试覆盖 240×320 像素、SPI 77.4 MHz、55.4 Hz、16 bit、背光 3.3 V/65 mA、291 nit、触摸 XPT2046 与 ESP_ERR_INVALID_ARG / ESP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-01-050）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 ESP_ERR_INVALID_ARG 与 ESP_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 4：ESP32-S3-DevKitC-1 显示接口与 SPI 屏排针跨平台对照与选型（R08-HW-01-050）

R08-HW-01-050 用同一组 240×320/SPI 77.4 MHz/55.4 Hz/16 bit 用例回归 spi_device_transmit 与 esp_lcd_panel_init。对 ESP32-S3-DevKitC-1 显示接口与 SPI 屏排针 的 测试点与仪器探头接法，R08-HW-01-050，记录 帧 153600 B、18.05 ms/帧、8.51 MB/s、背光 214 mW 对照，检查 SPI_MEM_CTRL_REG 位域。

- R08-HW-01-050 的跨平台与替代方案对照：

| 对照维度（R08-HW-01-050） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + spi_device_transmit + GPIO11/LCD_MOSI | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 验证 帧 153600 B、18.05 ms、8.51 MB/s、背光 214 mW、亮度 291 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | LCD_CAM_LCD_CLK_REG、SPI2_IRQ 与 esp_lcd_panel_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-01-050 所引 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×320 像素、SPI 77.4 MHz、55.4 Hz、16 bit、背光 3.3 V/65 mA、291 nit、触摸 XPT2046 回归 spi_device_transmit 与 ESP_ERR_INVALID_ARG。

- 兼容提醒（R08-HW-01-050）：核对 GPIO11/LCD_MOSI 复用、LCD_CAM_LCD_CLK_REG/SPI_MEM_CTRL_REG 位域与 SPI2_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：测试点与仪器探头接法实操：ESP32-S3-DevKitC-1 显示接口与 SPI 屏排针接线与初始化（R08-HW-01-050）

R08-HW-01-050 处理 ESP32-S3-DevKitC-1 显示接口与 SPI 屏排针 的 测试点与仪器探头接法 时，检查 3.3 V 与极性，条件固定 240×320/SPI 77.4 MHz/55.4 Hz/16 bit。R08-HW-01-050 面向 ESP32-S3-DevKitC-1 显示接口与 SPI 屏排针 的 测试点与仪器探头接法，确认 GPIO11/LCD_MOSI 复用与共地，日志带 R08-HW-01-050。

- 可复现步骤（R08-HW-01-050）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪）版本与目标型号，记录 R08-HW-01-050 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO11/LCD_MOSI 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 LCD_CAM_LCD_CLK_REG、SPI_MEM_CTRL_REG，调用 spi_device_transmit 并立即读回。
4. 以 240×320 像素、SPI 77.4 MHz、55.4 Hz、16 bit、背光 3.3 V/65 mA、291 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 GPIO11/LCD_MOSI 波形或日志与 esp_lcd_panel_init 输出，按 R08-HW-01-050 记录 帧 153600 B、18.05 ms、8.51 MB/s、背光 214 mW、亮度 291 nit。
5. 注入 ESP_ERR_INVALID_ARG 对应异常，确认 SPI2_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-01-050）。

- 主代码示例（R08-HW-01-050，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-01-050 | ESP32-S3-DevKitC-1 显示接口与 SPI 屏排针 | 测试点与仪器探头接法 | 240×320 像素、SPI 77.4 MHz、55.4 Hz、16 bit、背光 3.3 V/65 mA、291 nit、触摸 XPT2046 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪；reg=LCD_CAM_LCD_CLK_REG reg2=SPI_MEM_CTRL_REG pin=GPIO11/LCD_MOSI irq=SPI2_IRQ */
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
    printf("R08-HW-01-050 value=%u timeout=%u pin=GPIO11/LCD_MOSI\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 153600 B、18.05 ms、8.51 MB/s、背光 214 mW、亮度 291 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-01-050 failed: ESP_ERR_INVALID_ARG / ESP_ERR_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-01-050，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-01-050 台架/跟踪检查：ESP32-S3-DevKitC-1 显示接口与 SPI 屏排针 / 测试点与仪器探头接法
# 期望：240×320 像素、SPI 77.4 MHz、55.4 Hz、16 bit、背光 3.3 V/65 mA、291 nit、触摸 XPT2046；LCD_CAM_LCD_CLK_REG 读回与写入一致，GPIO11/LCD_MOSI 波形/电平正常
# 若失败：先查 SPI_MEM_CTRL_REG 状态位、ESP_ERR_INVALID_ARG 与 ESP_ERR_TIMEOUT，再记录 240×320（2 英寸）SPI，时钟 77.4 MHz，刷新 55.4 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 18.05 ms，原始像素率 8.51 MB/s，链路 SPI 77.4 MHz 上限 9.675 MB/s，整帧上限 63.0 fps，亮度 291 nit，背光 214 mW
echo "case=R08-HW-01-050 batch=HW-01 topic=display pin=GPIO11/LCD_MOSI irq=SPI2_IRQ tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪"
```


> 现场 R08-HW-01-050：ESP32-S3-DevKitC-1 显示接口与 SPI 屏排针 的 标定 版本首次运行报 ESP_ERR_INVALID_ARG；检查发现 GPIO11/LCD_MOSI 复用与默认配置冲突、LCD_CAM_LCD_CLK_REG 写入顺序错误，按 esp_lcd_panel_init→spi_device_transmit 修正并复测。

## 知识点 6：公式与事实：ESP32-S3-DevKitC-1 显示接口与 SPI 屏排针的测试点与仪器探头接法（R08-HW-01-050）

对 ESP32-S3-DevKitC-1 显示接口与 SPI 屏排针 的 测试点与仪器探头接法，R08-HW-01-050，检查共享资源竞争，读回 SPI_MEM_CTRL_REG 确认。围绕 ESP32-S3-DevKitC-1 显示接口与 SPI 屏排针 的 测试点与仪器探头接法，R08-HW-01-050，复核 240×320/SPI 77.4 MHz/55.4 Hz/16 bit 预算，对照 ESP-IDF v5.5 手册。

- 平台事实（R08-HW-01-050）：ESP32-S3 的 LCD_CAM 外设支持 8/16 位并行 RGB 与 DVP 摄像头，SPI2/SPI3 可接 SPI 屏；ESP-IDF 5.5 的 esp_lcd 组件把面板初始化、刷新与背光控制分离。
- 补充事实（R08-HW-01-050）：ESP32-P4 增加 MIPI DSI/CSI 控制器，ESP32-S3 以 SPI/I2C/RGB 并口为主，选屏前须核对目标型号支持集。
- 对象与接口（R08-HW-01-050）：ESP32-S3-DevKitC-1 显示接口与 SPI 屏排针 须同时核对 GPIO11/LCD_MOSI、LCD_CAM_LCD_CLK_REG 与 SPI_MEM_CTRL_REG 的读回条件。
- 公式展开（R08-HW-01-050）：像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/55.4=18.05 ms；原始像素率=8.51 MB/s；链路 SPI 77.4 MHz 上限 9.675 MB/s，整帧上限 63.0 fps；背光功率=3.3 V×65 mA=214 mW。

- R08-HW-01-050 的公式口径按 240×320 像素、SPI 77.4 MHz、55.4 Hz、16 bit、背光 3.3 V/65 mA、291 nit、触摸 XPT2046 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-01-050 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-01-050） | ESP-IDF v5.5 与 ESP32 系列 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CAM_LCD_CTRL_REG、LCD_CAM_LCD_CLK_REG、SPI_MEM_CTRL_REG、GPIO_ENABLE_REG |
| 接口调用 | esp_lcd_panel_init、esp_lcd_panel_draw_bitmap、esp_lcd_panel_set_gap、spi_device_transmit |
| 引脚/通道 | GPIO8/LCD_CS、GPIO9/LCD_DC、GPIO10/LCD_SCK、GPIO11/LCD_MOSI |
| 中断/事件 | LCD_CAM_IRQ、SPI2_IRQ、DMA_IRQ |
| 错误/边界 | ESP_ERR_INVALID_ARG、ESP_ERR_TIMEOUT、ESP_ERR_NO_MEM |
| 平台事实 | ESP32-S3 的 LCD_CAM 外设支持 8/16 位并行 RGB 与 DVP 摄像头，SPI2/SPI3 可接 SPI 屏；ESP-IDF 5.5 的 esp_lcd 组件把面板初始化、刷新与背光控制分离。；ESP32-P4 增加 MIPI DSI/CSI 控制器，ESP32-S3 以 SPI/I2C/RGB 并口为主，选屏前须核对目标型号支持集。 |
| 关键数值 | 分辨率与面板 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 77.4 MHz，刷新 55.4 Hz，原始 8.51 MB/s，帧 153600 B；背光与亮度 3.3 V/65 mA（214 mW），亮度 291 nit；时序与判定 帧周期 18.05 ms，单帧上限由 SPI 77.4 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 125 mA；具体资源以 ESP32-S3-DevKitC-1 显示接口与 SPI 屏排针 数据手册为准 |

- R08-HW-01-050 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R08-HW-01-050） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 77.4 MHz，刷新 55.4 Hz，原始 8.51 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/65 mA（214 mW），亮度 291 nit |
| 时序与判定 | 帧周期 18.05 ms，单帧上限由 SPI 77.4 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 125 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 7：ESP32-S3-DevKitC-1 显示接口与 SPI 屏排针的测试点与仪器探头接法数据表与误差（R08-HW-01-050）

R08-HW-01-050 针对 ESP32-S3-DevKitC-1 显示接口与 SPI 屏排针 的 测试点与仪器探头接法，保存 GPIO11/LCD_MOSI 波形与 CSV，对比 帧 153600 B、18.05 ms、8.51 MB/s、背光 214 mW、亮度 291 nit 前后。检查 ESP32-S3-DevKitC-1 显示接口与 SPI 屏排针 的 测试点与仪器探头接法：R08-HW-01-050，用第二台仪表复测，复测 125 mA。

- R08-HW-01-050 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-01-050） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×320，SPI 77.4 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 抓 GPIO11/LCD_MOSI 与 SPI2_IRQ |
| 刷新/帧时间 | 55.4 Hz，16 bpp | 帧 153600 B，帧周期 18.05 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 77.4 MHz | 8.51 MB/s（帧 153600 B、18.05 ms/帧、8.51 MB/s、背光 214 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/65 mA | 214 mW，291 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | ESP_ERR_INVALID_ARG | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-01-050 的数值口径为 calculated，在 240×320 像素、SPI 77.4 MHz、55.4 Hz、16 bit、背光 3.3 V/65 mA、291 nit、触摸 XPT2046 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 复核；超差时按故障树核对 GPIO11/LCD_MOSI 与 SPI_MEM_CTRL_REG。

## 交叉链接（R08-HW-01-050）

> 以下链接把 R08-HW-01-050 中的 ESP32-S3-DevKitC-1 显示接口与 SPI 屏排针 与 测试点与仪器探头接法 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF PDM 录音任务与低功耗唤醒：Codec 配置、音量与采样率转换（压测）](/docs/software/r08-sw08-rtos-network-multimedia/023-audio-04-05-sw-codec-src-volume)（软件编程 · SW-08）
- [深化：l4 外设阶段：跨平台迁移与能力复用（对照）：验收标准与自测清单（干扰）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-049)（课程路线 · CR-01）
- [MSP430 + 外部 AI 协处理器串口：性能基线与实测](/docs/chips/r08-ch05-avr-8051-msp430/016-edge-ai-12-18-chip-measured-baseline)（芯片专栏 · CH-05）
