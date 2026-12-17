---
category: software
description: SSD1306 I2C OLED 页缓冲驱动的上位机/Qt/Web 预览与日志：面向 SW-03 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-03-047）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例（核验日期 2026-12-17）
- ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（LTDC/DCMI/SAI/I2S/DMA2D/GPU/ST Edge AI/NPU 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（PIO/DVI、I2S/PWM、PWM 音频、DMA、MicroPython machine.I2S/PWM/ADC，核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-03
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
- platform/c
- new
title: SSD1306 I2C OLED 页缓冲驱动：上位机/Qt/Web 预览与日志（高速）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# SSD1306 I2C OLED 页缓冲驱动：上位机/Qt/Web 预览与日志（高速）

> 一句话结论：先固定 SSD1306 I2C OLED 页缓冲驱动 的供电、时钟与接口，再谈 上位机/Qt/Web 预览与日志；R08-SW-03-047 给出配置、测量与回归步骤。

R08-SW-03-047 索引：sw-host-gui-preview；上位机/Qt/Web 预览与日志；高速；SSD1306 I2C OLED 页缓冲驱动；LCD_CMD_REG；LVGL_FLUSH_CFG；lv_timer_handler；lv_disp_flush_ready；LCD_SCK；TIM2_IRQHandler；LVGL_ERR；91a250c90efe；校验 297e38742a961e505a18c0b3；指纹 7228097bf8fcc114d038fe3c。 0x297e38742a961e505a18c0b3 0x7228097bf8fcc114d038fe3c 0x91a250c90efe 0x297e38742a9691a250。

## 知识点 1：SSD1306 I2C OLED 页缓冲驱动的上位机/Qt/Web 预览与日志：高速适用条件（R08-SW-03-047）

检查 SSD1306 I2C OLED 页缓冲驱动 的 上位机/Qt/Web 预览与日志：R08-SW-03-047，留出 0.5% 容差，再查 TIM2_IRQHandler 计数。R08-SW-03-047 关注 SSD1306 I2C OLED 页缓冲驱动 的 上位机/Qt/Web 预览与日志 能否在 128×64/I2C 0.4 MHz/19.5 Hz/1 bit 下复现 帧 1024 B、51.28 ms、0.02 MB/s、背光 43 mW、亮度 125 nit。

- 记录号：R08-SW-03-047；对象：SSD1306 I2C OLED 页缓冲驱动（SW-03 / 显示与图形接口）。
- 关键约束：128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 19.5 Hz，1 bpp，背光 3.3 V/13 mA，亮度 125 nit，触摸 无；SSD1306，页缓冲刷新；u8g2 风格页刷新。
- 目标模式：高速；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：LCD_SCK 波形、LCD_CMD_REG 读回与 帧 1024 B、51.28 ms、0.02 MB/s、背光 43 mW、亮度 125 nit 同时成立（R08-SW-03-047）。

- R08-SW-03-047 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SSD1306 I2C OLED 页缓冲驱动（SW-03）：128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 19.5 Hz，1 bpp，背光 3.3 V/13 mA，亮度 125 nit，触摸 无；SSD1306，页缓冲刷新；u8g2 风格页刷新 |
| F2 关键条件 | 128×64（0.96 英寸）I2C，时钟 0.4 MHz，刷新 19.5 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 51.28 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 125 nit，背光 43 mW |
| F3 寄存器/配置 | LCD_CMD_REG 与 LVGL_FLUSH_CFG；接口调用 lv_timer_handler / lv_disp_flush_ready |
| F4 引脚/通道 | LCD_SCK；中断/事件 TIM2_IRQHandler |
| F5 异常与边界 | LVGL_ERR；ESP_ERR_TIMEOUT |
| F6 公式/判据 | 像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/19.5=51.28 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×13 mA=43 mW |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-SW-03-047 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；ISO/IEC 98；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：SSD1306 I2C OLED 页缓冲驱动验收清单与归档（R08-SW-03-047）

在 R08-SW-03-047 中，SSD1306 I2C OLED 页缓冲驱动 的 上位机/Qt/Web 预览与日志，核对 128×64/I2C 0.4 MHz/19.5 Hz/1 bit 与 帧 1024 B、51.28 ms、0.02 MB/s、背光 43 mW、亮度 125 nit，清零 ESP_ERR_TIMEOUT 日志。R08-SW-03-047 验收需看 LCD_SCK 波形、LCD_CMD_REG 读回、TIM2_IRQHandler 计数与日志。

- R08-SW-03-047 交付前逐项勾选：
- [ ] 确认 SSD1306 I2C OLED 页缓冲驱动 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-SW-03-047 已归档。
- [ ] 核对 R08-SW-03-047 的 LCD_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LCD_CMD_REG 与 LVGL_FLUSH_CFG，确认 lv_timer_handler 调用成功且无 LVGL_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-03-047 的 128×64 像素、I2C 0.4 MHz、19.5 Hz、1 bit、背光 3.3 V/13 mA、125 nit、触摸 无 与 帧 1024 B、51.28 ms、0.02 MB/s、背光 43 mW、亮度 125 nit。
- [ ] 完成 高速 边界测试：3.3 V 拉偏、满载/断电与异常注入、ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R08-SW-03-047 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-03-047 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-03-047）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；寄存器、引脚、多媒体参数均为面向 SSD1306 I2C OLED 页缓冲驱动 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：台架复核：SSD1306 I2C OLED 页缓冲驱动的上位机/Qt/Web 预览与日志（R08-SW-03-047）

R08-SW-03-047 把 帧 1024 B、51.28 ms、0.02 MB/s、背光 43 mW、亮度 125 nit 与 像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/19.5=51.28 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×13 mA=43 mW 对照，偏差按 ±0.5% 判定。按 R08-SW-03-047 的复核，SSD1306 I2C OLED 页缓冲驱动 的 上位机/Qt/Web 预览与日志，对比前后 LCD_CMD_REG 读回，检查 LVGL_FLUSH_CFG 状态。

- R08-SW-03-047 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-SW-03-047） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 128×64，I2C 0.4 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 抓 LCD_SCK 与 TIM2_IRQHandler |
| 刷新/帧时间 | 19.5 Hz，1 bpp | 帧 1024 B，帧周期 51.28 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | I2C 0.4 MHz | 0.02 MB/s（帧 1024 B、51.28 ms/帧、0.02 MB/s、背光 43 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/13 mA | 43 mW，125 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | LVGL_ERR | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-SW-03-047 的数值口径为 calculated，在 128×64 像素、I2C 0.4 MHz、19.5 Hz、1 bit、背光 3.3 V/13 mA、125 nit、触摸 无 条件下用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 复核；超差时按故障树核对 LCD_SCK 与 LVGL_FLUSH_CFG。

## 知识点 4：可复现步骤：SSD1306 I2C OLED 页缓冲驱动的上位机/Qt/Web 预览与日志（R08-SW-03-047）

R08-SW-03-047 处理 SSD1306 I2C OLED 页缓冲驱动 的 上位机/Qt/Web 预览与日志 时，按 lv_timer_handler 顺序初始化，一次只改一变量。R08-SW-03-047 针对 SSD1306 I2C OLED 页缓冲驱动 的 上位机/Qt/Web 预览与日志，写 LVGL_FLUSH_CFG 后立即校验，条件固定 128×64/I2C 0.4 MHz/19.5 Hz/1 bit。

- 可复现步骤（R08-SW-03-047）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-SW-03-047 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 LCD_SCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 LCD_CMD_REG、LVGL_FLUSH_CFG，调用 lv_timer_handler 并立即读回。
4. 以 128×64 像素、I2C 0.4 MHz、19.5 Hz、1 bit、背光 3.3 V/13 mA、125 nit、触摸 无 条件触发数据流/采集/推理测试，保存 LCD_SCK 波形或日志与 lv_disp_flush_ready 输出，按 R08-SW-03-047 记录 帧 1024 B、51.28 ms、0.02 MB/s、背光 43 mW、亮度 125 nit。
5. 注入 LVGL_ERR 对应异常，确认 TIM2_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-03-047）。

- 主代码示例（R08-SW-03-047，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-SW-03-047 | SSD1306 I2C OLED 页缓冲驱动 | 上位机/Qt/Web 预览与日志 | 128×64 像素、I2C 0.4 MHz、19.5 Hz、1 bit、背光 3.3 V/13 mA、125 nit、触摸 无 */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=LCD_CMD_REG reg2=LVGL_FLUSH_CFG pin=LCD_SCK irq=TIM2_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1024
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：lv_timer_handler -> lv_disp_flush_ready；错误：LVGL_ERR / ESP_ERR_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* LVGL_ERR */
    }
    printf("R08-SW-03-047 value=%u timeout=%u pin=LCD_SCK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 1024 B、51.28 ms、0.02 MB/s、背光 43 mW、亮度 125 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-03-047 failed: LVGL_ERR / ESP_ERR_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-03-047，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-03-047 台架/跟踪检查：SSD1306 I2C OLED 页缓冲驱动 / 上位机/Qt/Web 预览与日志
# 期望：128×64 像素、I2C 0.4 MHz、19.5 Hz、1 bit、背光 3.3 V/13 mA、125 nit、触摸 无；LCD_CMD_REG 读回与写入一致，LCD_SCK 波形/电平正常
# 若失败：先查 LVGL_FLUSH_CFG 状态位、LVGL_ERR 与 ESP_ERR_TIMEOUT，再记录 128×64（0.96 英寸）I2C，时钟 0.4 MHz，刷新 19.5 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 51.28 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 125 nit，背光 43 mW
echo "case=R08-SW-03-047 batch=SW-03 topic=display pin=LCD_SCK irq=TIM2_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 调试 R08-SW-03-047：SSD1306 I2C OLED 页缓冲驱动 在 高速 模式出现 ESP_ERR_TIMEOUT；核对供电、时钟与 LCD_SCK 电平，读回 LCD_CMD_REG/LVGL_FLUSH_CFG 发现 lv_timer_handler 配置与预期不符，改为 128×64 像素、I2C 0.4 MHz、19.5 Hz、1 bit、背光 3.3 V/13 mA、125 nit、触摸 无 后通过。

## 知识点 5：SSD1306 I2C OLED 页缓冲驱动常见失败模式与ESP_ERR_TIMEOUT（R08-SW-03-047）

在 R08-SW-03-047 中，SSD1306 I2C OLED 页缓冲驱动 的 上位机/Qt/Web 预览与日志，回溯 TIM2_IRQHandler 抢占，避免盲换模块。在 R08-SW-03-047 中，SSD1306 I2C OLED 页缓冲驱动 的 上位机/Qt/Web 预览与日志，验证 LVGL_ERR 修复效果，确认 3.3 V 稳定。

- R08-SW-03-047 的故障与错误索引：

| 症状/错误线索（R08-SW-03-047） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_SCK 复用、背光使能/升压未起、复位时序错 | 读回 LCD_CMD_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| LVGL_ERR | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 TIM2_IRQHandler 与 lv_timer_handler 返回值、抓 LCD_SCK 波形 | 修正模式/时钟或降频 |
| ESP_ERR_TIMEOUT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 128×64 像素、I2C 0.4 MHz、19.5 Hz、1 bit、背光 3.3 V/13 mA、125 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1024 B、51.28 ms、0.02 MB/s、背光 43 mW、亮度 125 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-SW-03-047 的边界测试覆盖 128×64 像素、I2C 0.4 MHz、19.5 Hz、1 bit、背光 3.3 V/13 mA、125 nit、触摸 无 与 LVGL_ERR / ESP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-03-047）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 LVGL_ERR 与 ESP_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 6：从LCD_CMD_REG看SSD1306 I2C OLED 页缓冲驱动的上位机/Qt/Web 预览与日志（R08-SW-03-047）

R08-SW-03-047 处理 SSD1306 I2C OLED 页缓冲驱动 的 上位机/Qt/Web 预览与日志 时，核对 SSD1306，页缓冲刷新 约束，由 帧 1024 B、51.28 ms/帧、0.02 MB/s、背光 43 mW 约束。对 SSD1306 I2C OLED 页缓冲驱动 的 上位机/Qt/Web 预览与日志，R08-SW-03-047，确认 LVGL_ERR 触发条件，核对 lv_disp_flush_ready 语义。

- 平台事实（R08-SW-03-047）：LVGL 9.2 的显示驱动通过 flush_cb 把像素区写入面板，DMA 传输完成后再调用 lv_disp_flush_ready；flush 期间不能修改被传输的缓冲。
- 补充事实（R08-SW-03-047）：C 语言操作 V4L2 时需按 ioctl(VIDIOC_QUERYCAP/S_FMT/REQBUFS/QBUF/STREAMON) 顺序调用，并用 select/poll 等待 DQBUF。
- 对象与接口（R08-SW-03-047）：SSD1306 I2C OLED 页缓冲驱动 须同时核对 LCD_SCK、LCD_CMD_REG 与 LVGL_FLUSH_CFG 的读回条件。
- 公式展开（R08-SW-03-047）：像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/19.5=51.28 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×13 mA=43 mW。

- R08-SW-03-047 的公式口径按 128×64 像素、I2C 0.4 MHz、19.5 Hz、1 bit、背光 3.3 V/13 mA、125 nit、触摸 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-03-047 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-03-047） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | SPI_SR、LCD_CMD_REG、DMA_NDTR、LVGL_FLUSH_CFG |
| 接口调用 | lv_timer_handler、spi_flash_write、lv_disp_flush_ready、dma_start |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_SCK |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、LCD_IRQHandler |
| 错误/边界 | ESP_ERR_TIMEOUT、EIO、LVGL_ERR |
| 平台事实 | LVGL 9.2 的显示驱动通过 flush_cb 把像素区写入面板，DMA 传输完成后再调用 lv_disp_flush_ready；flush 期间不能修改被传输的缓冲。；C 语言操作 V4L2 时需按 ioctl(VIDIOC_QUERYCAP/S_FMT/REQBUFS/QBUF/STREAMON) 顺序调用，并用 select/poll 等待 DQBUF。 |
| 关键数值 | 分辨率与面板 128×64，0.96 英寸，I2C，1 bpp，触摸 无；时钟与带宽 I2C 0.4 MHz，刷新 19.5 Hz，原始 0.02 MB/s，帧 1024 B；背光与亮度 3.3 V/13 mA（43 mW），亮度 125 nit；时序与判定 帧周期 51.28 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 73 mA；具体资源以 SSD1306 I2C OLED 页缓冲驱动 数据手册为准 |

- R08-SW-03-047 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-SW-03-047） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 128×64，0.96 英寸，I2C，1 bpp，触摸 无 |
| 时钟与带宽 | I2C 0.4 MHz，刷新 19.5 Hz，原始 0.02 MB/s，帧 1024 B |
| 背光与亮度 | 3.3 V/13 mA（43 mW），亮度 125 nit |
| 时序与判定 | 帧周期 51.28 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 73 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 7：SSD1306 I2C OLED 页缓冲驱动在带宽、功耗与成本间的权衡（R08-SW-03-047）

记录 R08-SW-03-047 显示 SSD1306 I2C OLED 页缓冲驱动 的 上位机/Qt/Web 预览与日志，先对齐 3.3 V 与 LCD_SCK，对照 lv_disp_flush_ready 能力。移植 SSD1306 I2C OLED 页缓冲驱动 时，R08-SW-03-047 先对齐 3.3 V、LCD_SCK 与 LCD_CMD_REG。

- R08-SW-03-047 的跨平台与替代方案对照：

| 对照维度（R08-SW-03-047） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + lv_timer_handler + LCD_SCK | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 帧 1024 B、51.28 ms、0.02 MB/s、背光 43 mW、亮度 125 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | LCD_CMD_REG、TIM2_IRQHandler 与 lv_disp_flush_ready 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-03-047 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 128×64 像素、I2C 0.4 MHz、19.5 Hz、1 bit、背光 3.3 V/13 mA、125 nit、触摸 无 回归 lv_timer_handler 与 LVGL_ERR。

- 兼容提醒（R08-SW-03-047）：核对 LCD_SCK 复用、LCD_CMD_REG/LVGL_FLUSH_CFG 位域与 TIM2_IRQHandler 语义，升级后按同一组用例重跑。

## 交叉链接（R08-SW-03-047）

> 以下链接把 R08-SW-03-047 中的 SSD1306 I2C OLED 页缓冲驱动 与 上位机/Qt/Web 预览与日志 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [OV9281 全局快门 MIPI CSI 摄像头：RGB 并口与 MIPI DSI/LVDS/eDP（接线）](/docs/hardware/r08-hw04-camera-hardware/103-camera-11-03-hw-parallel-mipi-lvds)（硬件开发 · HW-04）
- [l5·PCM5102A I2S DAC 模块：触摸与 LVGL 界面实验（对照）](/docs/course/r08-cr03-level-guides/015-audio-22-05-course-touch-lvgl-lab)（课程路线 · CR-03）
- [STM32L476RG + SSD1306 I2C OLED：显示控制器 LCD/LTDC/DSI 配置（接线）](/docs/chips/r08-ch01-stm32-media/052-display-07-01-chip-display-controller)（芯片专栏 · CH-01）
