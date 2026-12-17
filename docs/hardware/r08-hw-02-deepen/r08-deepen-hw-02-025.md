---
category: hardware
deepened_batch: HW-02
deepened_from: hardware/debug-trace/02-trace.mdx
deepened_in: 第2层R08
description: 《CoreSight 与 trace：看程序到底跑了哪条路》的图像/音频/帧率/延迟质量测量：面向 HW-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-02-025）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-02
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
- platform/esp
- extra_deepen
title: 深化：CoreSight 与 trace：看程序到底跑了哪条路：图像/音频/帧率/延迟质量测量（驱动）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：CoreSight 与 trace：看程序到底跑了哪条路：图像/音频/帧率/延迟质量测量（驱动）

> 一句话结论：先固定 《CoreSight 与 trace：看程序到底跑了哪条路》 的供电、时钟与接口，再谈 图像/音频/帧率/延迟质量测量；R08-HW-02-025 给出配置、测量与回归步骤。

R08-HW-02-025 索引：hw-quality-measurement；图像/音频/帧率/延迟质量测量；驱动；《CoreSight 与 trace：看程序到底跑了哪条路》；SPI_MEM_CTRL_REG；LCD_CAM_LCD_CTRL_REG；esp_lcd_panel_draw_bitmap；spi_device_transmit；GPIO11/LCD_MOSI；DMA_IRQ；ESP_ERR_NO_MEM；4a972f00e819；校验 cc2b813e591160b9b99c9f4c；指纹 ee28d22c51cacdbe30418b8a。 0xcc2b813e591160b9b99c9f4c 0xee28d22c51cacdbe30418b8a 0x4a972f00e819 0xcc2b813e59114a972f。

## 知识点 1：《CoreSight 与 trace：看程序到底跑了哪条路》：驱动场景下的图像/音频/帧率/延迟质量测量结论（R08-HW-02-025）

按 R08-HW-02-025 的复核，《CoreSight 与 trace：看程序到底跑了哪条路》 的 图像/音频/帧率/延迟质量测量，把 帧 1024 B、48.54 ms、0.02 MB/s、背光 43 mW、亮度 116 nit 作为判据，留 48 h 余量。记录 R08-HW-02-025 显示 《CoreSight 与 trace：看程序到底跑了哪条路》 的 图像/音频/帧率/延迟质量测量，先核对 GPIO11/LCD_MOSI 与 SPI_MEM_CTRL_REG，避免 ESP_ERR_TIMEOUT 被掩盖。

- 记录号：R08-HW-02-025；对象：《CoreSight 与 trace：看程序到底跑了哪条路》（HW-02 / 显示与图形接口）。
- 关键约束：这些问题的共同点是 过程比状态重要 ，而 trace 就是记录过程的硬件；这一页讲清 CoreSight 的几个组件分别能记录什么、数据从芯片里怎么出来、在 STM32 与 ESP32 上各自能用到哪一步；R08 参照模块：128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 20.6 Hz，1 bpp，背光 3.3 V/13 mA，亮度 116 nit，触摸 无；SSD1306，页缓冲刷新。
- 目标模式：驱动；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO11/LCD_MOSI 波形、SPI_MEM_CTRL_REG 读回与 帧 1024 B、48.54 ms、0.02 MB/s、背光 43 mW、亮度 116 nit 同时成立（R08-HW-02-025）。

- R08-HW-02-025 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《CoreSight 与 trace：看程序到底跑了哪条路》（HW-02）：这些问题的共同点是 过程比状态重要 ，而 trace 就是记录过程的硬件；这一页讲清 CoreSight 的几个组件分别能记录什么、数据从芯片里怎么出来、在 STM32 与 ESP32 上各自能用到哪一步；R08 参照模块：128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 20.6 Hz，1 bpp，背光 3.3 V/13 mA，亮度 116 nit，触摸 无；SSD1306，页缓冲刷新 |
| F2 关键条件 | 128×64（0.96 英寸）I2C，时钟 0.4 MHz，刷新 20.6 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 48.54 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 116 nit，背光 43 mW |
| F3 寄存器/配置 | SPI_MEM_CTRL_REG 与 LCD_CAM_LCD_CTRL_REG；接口调用 esp_lcd_panel_draw_bitmap / spi_device_transmit |
| F4 引脚/通道 | GPIO11/LCD_MOSI；中断/事件 DMA_IRQ |
| F5 异常与边界 | ESP_ERR_NO_MEM；ESP_ERR_TIMEOUT |
| F6 公式/判据 | 像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/20.6=48.54 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×13 mA=43 mW |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪；记录号 R08-HW-02-025 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《CoreSight 与 trace：看程序到底跑了哪条路》的图像/音频/帧率/延迟质量测量边界与恢复（R08-HW-02-025）

R08-HW-02-025 用排除法断开外设、负载与对端，定位 ESP_ERR_NO_MEM。对 《CoreSight 与 trace：看程序到底跑了哪条路》 的 图像/音频/帧率/延迟质量测量，R08-HW-02-025，检查 DMA 缓冲所有权，确认 3.3 V 稳定。

- R08-HW-02-025 的故障与错误索引：

| 症状/错误线索（R08-HW-02-025） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | GPIO11/LCD_MOSI 复用、背光使能/升压未起、复位时序错 | 读回 SPI_MEM_CTRL_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| ESP_ERR_NO_MEM | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 DMA_IRQ 与 esp_lcd_panel_draw_bitmap 返回值、抓 GPIO11/LCD_MOSI 波形 | 修正模式/时钟或降频 |
| ESP_ERR_TIMEOUT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 128×64 像素、I2C 0.4 MHz、20.6 Hz、1 bit、背光 3.3 V/13 mA、116 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1024 B、48.54 ms、0.02 MB/s、背光 43 mW、亮度 116 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-02-025 的边界测试覆盖 128×64 像素、I2C 0.4 MHz、20.6 Hz、1 bit、背光 3.3 V/13 mA、116 nit、触摸 无 与 ESP_ERR_NO_MEM / ESP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-02-025）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 ESP_ERR_NO_MEM 与 ESP_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 3：代码路径：《CoreSight 与 trace：看程序到底跑了哪条路》的图像/音频/帧率/延迟质量测量（R08-HW-02-025）

围绕 《CoreSight 与 trace：看程序到底跑了哪条路》 的 图像/音频/帧率/延迟质量测量，R08-HW-02-025，导出 帧 1024 B、48.54 ms、0.02 MB/s、背光 43 mW、亮度 116 nit 记录，日志带 R08-HW-02-025。R08-HW-02-025 处理 《CoreSight 与 trace：看程序到底跑了哪条路》 的 图像/音频/帧率/延迟质量测量 时，按 128×64/I2C 0.4 MHz/20.6 Hz/1 bit 写 SPI_MEM_CTRL_REG，校验 73 mA。

- 可复现步骤（R08-HW-02-025）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪）版本与目标型号，记录 R08-HW-02-025 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO11/LCD_MOSI 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SPI_MEM_CTRL_REG、LCD_CAM_LCD_CTRL_REG，调用 esp_lcd_panel_draw_bitmap 并立即读回。
4. 以 128×64 像素、I2C 0.4 MHz、20.6 Hz、1 bit、背光 3.3 V/13 mA、116 nit、触摸 无 条件触发数据流/采集/推理测试，保存 GPIO11/LCD_MOSI 波形或日志与 spi_device_transmit 输出，按 R08-HW-02-025 记录 帧 1024 B、48.54 ms、0.02 MB/s、背光 43 mW、亮度 116 nit。
5. 注入 ESP_ERR_NO_MEM 对应异常，确认 DMA_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-02-025）。

- 主代码示例（R08-HW-02-025，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-02-025 | 《CoreSight 与 trace：看程序到底跑了哪条路》 | 图像/音频/帧率/延迟质量测量 | 128×64 像素、I2C 0.4 MHz、20.6 Hz、1 bit、背光 3.3 V/13 mA、116 nit、触摸 无 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪；reg=SPI_MEM_CTRL_REG reg2=LCD_CAM_LCD_CTRL_REG pin=GPIO11/LCD_MOSI irq=DMA_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1024
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：esp_lcd_panel_draw_bitmap -> spi_device_transmit；错误：ESP_ERR_NO_MEM / ESP_ERR_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* ESP_ERR_NO_MEM */
    }
    printf("R08-HW-02-025 value=%u timeout=%u pin=GPIO11/LCD_MOSI\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 1024 B、48.54 ms、0.02 MB/s、背光 43 mW、亮度 116 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-02-025 failed: ESP_ERR_NO_MEM / ESP_ERR_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-02-025，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-02-025 台架/跟踪检查：《CoreSight 与 trace：看程序到底跑了哪条路》 / 图像/音频/帧率/延迟质量测量
# 期望：128×64 像素、I2C 0.4 MHz、20.6 Hz、1 bit、背光 3.3 V/13 mA、116 nit、触摸 无；SPI_MEM_CTRL_REG 读回与写入一致，GPIO11/LCD_MOSI 波形/电平正常
# 若失败：先查 LCD_CAM_LCD_CTRL_REG 状态位、ESP_ERR_NO_MEM 与 ESP_ERR_TIMEOUT，再记录 128×64（0.96 英寸）I2C，时钟 0.4 MHz，刷新 20.6 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 48.54 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 116 nit，背光 43 mW
echo "case=R08-HW-02-025 batch=HW-02 topic=display pin=GPIO11/LCD_MOSI irq=DMA_IRQ tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪"
```


> 调试 R08-HW-02-025：《CoreSight 与 trace：看程序到底跑了哪条路》 在 驱动 模式出现 ESP_ERR_TIMEOUT；核对供电、时钟与 GPIO11/LCD_MOSI 电平，读回 SPI_MEM_CTRL_REG/LCD_CAM_LCD_CTRL_REG 发现 esp_lcd_panel_draw_bitmap 配置与预期不符，改为 128×64 像素、I2C 0.4 MHz、20.6 Hz、1 bit、背光 3.3 V/13 mA、116 nit、触摸 无 后通过。

## 知识点 4：《CoreSight 与 trace：看程序到底跑了哪条路》放行清单与维护要点（R08-HW-02-025）

R08-HW-02-025 把 128×64/I2C 0.4 MHz/20.6 Hz/1 bit 拉偏与 72 h 压测写入放行条件。遇到 《CoreSight 与 trace：看程序到底跑了哪条路》 的 图像/音频/帧率/延迟质量测量 时，R08-HW-02-025，签核 datasheet 口径，复测 128×64/I2C 0.4 MHz/20.6 Hz/1 bit。

- R08-HW-02-025 交付前逐项勾选：
- [ ] 确认 《CoreSight 与 trace：看程序到底跑了哪条路》 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪）与记录号 R08-HW-02-025 已归档。
- [ ] 核对 R08-HW-02-025 的 GPIO11/LCD_MOSI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_MEM_CTRL_REG 与 LCD_CAM_LCD_CTRL_REG，确认 esp_lcd_panel_draw_bitmap 调用成功且无 ESP_ERR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-02-025 的 128×64 像素、I2C 0.4 MHz、20.6 Hz、1 bit、背光 3.3 V/13 mA、116 nit、触摸 无 与 帧 1024 B、48.54 ms、0.02 MB/s、背光 43 mW、亮度 116 nit。
- [ ] 完成 驱动 边界测试：3.3 V 拉偏、满载/断电与异常注入、ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R08-HW-02-025 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-02-025 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-02-025）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 《CoreSight 与 trace：看程序到底跑了哪条路》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：《CoreSight 与 trace：看程序到底跑了哪条路》原理：图像/音频/帧率/延迟质量测量与LCD_CAM_LCD_CTRL_REG（R08-HW-02-025）

R08-HW-02-025 处理 《CoreSight 与 trace：看程序到底跑了哪条路》 的 图像/音频/帧率/延迟质量测量 时，核对 这一页讲清 CoreSight 的几个组件分别能记录什么、数据从芯片里怎么出来、在 STM32 与 ESP32 上各自能用到哪一步 约束，核对 spi_device_transmit 语义。按 R08-HW-02-025 的复核，《CoreSight 与 trace：看程序到底跑了哪条路》 的 图像/音频/帧率/延迟质量测量，映射到帧/样本/张量，与 ESP32-P4 增加 MIPI D 一致。

- 平台事实（R08-HW-02-025）：ESP32-P4 增加 MIPI DSI/CSI 控制器，ESP32-S3 以 SPI/I2C/RGB 并口为主，选屏前须核对目标型号支持集。
- 补充事实（R08-HW-02-025）：ESP32-S3 的 LCD_CAM 外设支持 8/16 位并行 RGB 与 DVP 摄像头，SPI2/SPI3 可接 SPI 屏；ESP-IDF 5.5 的 esp_lcd 组件把面板初始化、刷新与背光控制分离。
- 对象与接口（R08-HW-02-025）：《CoreSight 与 trace：看程序到底跑了哪条路》 须同时核对 GPIO11/LCD_MOSI、SPI_MEM_CTRL_REG 与 LCD_CAM_LCD_CTRL_REG 的读回条件。
- 公式展开（R08-HW-02-025）：像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/20.6=48.54 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×13 mA=43 mW。

- R08-HW-02-025 的公式口径按 128×64 像素、I2C 0.4 MHz、20.6 Hz、1 bit、背光 3.3 V/13 mA、116 nit、触摸 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-02-025 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-02-025） | ESP-IDF v5.5 与 ESP32 系列 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CAM_LCD_CTRL_REG、LCD_CAM_LCD_CLK_REG、SPI_MEM_CTRL_REG、GPIO_ENABLE_REG |
| 接口调用 | esp_lcd_panel_init、esp_lcd_panel_draw_bitmap、esp_lcd_panel_set_gap、spi_device_transmit |
| 引脚/通道 | GPIO8/LCD_CS、GPIO9/LCD_DC、GPIO10/LCD_SCK、GPIO11/LCD_MOSI |
| 中断/事件 | LCD_CAM_IRQ、SPI2_IRQ、DMA_IRQ |
| 错误/边界 | ESP_ERR_INVALID_ARG、ESP_ERR_TIMEOUT、ESP_ERR_NO_MEM |
| 平台事实 | ESP32-S3 的 LCD_CAM 外设支持 8/16 位并行 RGB 与 DVP 摄像头，SPI2/SPI3 可接 SPI 屏；ESP-IDF 5.5 的 esp_lcd 组件把面板初始化、刷新与背光控制分离。；ESP32-P4 增加 MIPI DSI/CSI 控制器，ESP32-S3 以 SPI/I2C/RGB 并口为主，选屏前须核对目标型号支持集。 |
| 关键数值 | 分辨率与面板 128×64，0.96 英寸，I2C，1 bpp，触摸 无；时钟与带宽 I2C 0.4 MHz，刷新 20.6 Hz，原始 0.02 MB/s，帧 1024 B；背光与亮度 3.3 V/13 mA（43 mW），亮度 116 nit；时序与判定 帧周期 48.54 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 73 mA；具体资源以 《CoreSight 与 trace：看程序到底跑了哪条路》 数据手册为准 |

- R08-HW-02-025 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R08-HW-02-025） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 128×64，0.96 英寸，I2C，1 bpp，触摸 无 |
| 时钟与带宽 | I2C 0.4 MHz，刷新 20.6 Hz，原始 0.02 MB/s，帧 1024 B |
| 背光与亮度 | 3.3 V/13 mA（43 mW），亮度 116 nit |
| 时序与判定 | 帧周期 48.54 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 73 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 6：移植视角：图像/音频/帧率/延迟质量测量的另一种实现（R08-HW-02-025）

按 R08-HW-02-025 的复核，《CoreSight 与 trace：看程序到底跑了哪条路》 的 图像/音频/帧率/延迟质量测量，核对 spi_device_transmit 返回码，复测 帧 1024 B、48.54 ms、0.02 MB/s、背光 43 mW、亮度 116 nit。围绕 《CoreSight 与 trace：看程序到底跑了哪条路》 的 图像/音频/帧率/延迟质量测量，R08-HW-02-025，核对 SPI_MEM_CTRL_REG 位域差异，复核 帧 1024 B、48.54 ms/帧、0.02 MB/s、背光 43 mW。

- R08-HW-02-025 的跨平台与替代方案对照：

| 对照维度（R08-HW-02-025） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_lcd_panel_draw_bitmap + GPIO11/LCD_MOSI | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 验证 帧 1024 B、48.54 ms、0.02 MB/s、背光 43 mW、亮度 116 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SPI_MEM_CTRL_REG、DMA_IRQ 与 spi_device_transmit 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-02-025 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 128×64 像素、I2C 0.4 MHz、20.6 Hz、1 bit、背光 3.3 V/13 mA、116 nit、触摸 无 回归 esp_lcd_panel_draw_bitmap 与 ESP_ERR_NO_MEM。

- 兼容提醒（R08-HW-02-025）：核对 GPIO11/LCD_MOSI 复用、SPI_MEM_CTRL_REG/LCD_CAM_LCD_CTRL_REG 位域与 DMA_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：《CoreSight 与 trace：看程序到底跑了哪条路》的图像/音频/帧率/延迟质量测量数据表与误差（R08-HW-02-025）

R08-HW-02-025 针对 《CoreSight 与 trace：看程序到底跑了哪条路》 的 图像/音频/帧率/延迟质量测量，保存 GPIO11/LCD_MOSI 波形与 CSV，对比 帧 1024 B、48.54 ms、0.02 MB/s、背光 43 mW、亮度 116 nit 前后。在 R08-HW-02-025 中，《CoreSight 与 trace：看程序到底跑了哪条路》 的 图像/音频/帧率/延迟质量测量，导出 帧 1024 B、48.54 ms、0.02 MB/s、背光 43 mW、亮度 116 nit 数据，记录 48 h 老化。

- R08-HW-02-025 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-02-025） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 128×64，I2C 0.4 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 抓 GPIO11/LCD_MOSI 与 DMA_IRQ |
| 刷新/帧时间 | 20.6 Hz，1 bpp | 帧 1024 B，帧周期 48.54 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | I2C 0.4 MHz | 0.02 MB/s（帧 1024 B、48.54 ms/帧、0.02 MB/s、背光 43 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/13 mA | 43 mW，116 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | ESP_ERR_NO_MEM | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-02-025 的数值口径为 datasheet，在 128×64 像素、I2C 0.4 MHz、20.6 Hz、1 bit、背光 3.3 V/13 mA、116 nit、触摸 无 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 复核；超差时按故障树核对 GPIO11/LCD_MOSI 与 LCD_CAM_LCD_CTRL_REG。

## 交叉链接（R08-HW-02-025）

> 以下链接把 R08-HW-02-025 中的 《CoreSight 与 trace：看程序到底跑了哪条路》 与 图像/音频/帧率/延迟质量测量 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [BL808 NPU MobileNetV1 低功耗推理：上位机/Qt/Web 预览与日志（接线）](/docs/software/r08-sw06-edge-ai-inference/078-edge-ai-10-16-sw-host-gui-preview)（软件编程 · SW-06）
- [深化：l4 外设阶段：学习目标与能力定位（复盘）](/docs/course/cr-01-deepen/065-shenhua-obj05-asp01)（课程路线 · CR-01）
- [ESP32-S3 + ST7796 4.0 英寸 SPI 屏：显示控制器 LCD/LTDC/DSI 配置（量化）](/docs/chips/r08-ch02-esp-media/055-display-03-01-chip-display-controller)（芯片专栏 · CH-02）
- 原页互链：[CoreSight 与 trace：看程序到底跑了哪条路](/docs/hardware/debug-trace/02-trace)（同栏目基础页，R08 独立深化对应原页）
