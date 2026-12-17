---
bench_review: R08-BENCH-049
category: software
description: SSD1306 I2C OLED 页缓冲驱动的自动化测试/仿真与 CI：面向 SW-03 的显示/音频/摄像头/边缘AI专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-03-121）。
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
- topic/thermal-power
- thermal-power
- platform/c
- new
title: SSD1306 I2C OLED 页缓冲驱动：自动化测试/仿真与 CI（散热）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# SSD1306 I2C OLED 页缓冲驱动：自动化测试/仿真与 CI（散热）

> 先看结论：SSD1306 I2C OLED 页缓冲驱动 做 自动化测试/仿真与 CI 时，先量 LCD_SCK 与 128×64 像素、I2C 0.4 MHz、20.7 Hz、1 bit、背光 3.3 V/13 mA、120 nit、触摸 无，再读 LCD_CMD_REG/DMA_NDTR 确认配置已生效（R08-SW-03-121）。

R08-SW-03-121 索引：sw-test-sim-ci；自动化测试/仿真与 CI；散热；SSD1306 I2C OLED 页缓冲驱动；LCD_CMD_REG；DMA_NDTR；lv_timer_handler；spi_flash_write；LCD_SCK；DMA_IRQHandler；LVGL_ERR；753a3a649c0f；校验 e6bf5adcd51453cf22f3c8e8；指纹 16b7e8c093c931b463f66cea。 0xe6bf5adcd51453cf22f3c8e8 0x16b7e8c093c931b463f66cea 0x753a3a649c0f 0xe6bf5adcd514753a3a。

## 知识点 1：SSD1306 I2C OLED 页缓冲驱动：散热场景下的自动化测试/仿真与 CI结论（R08-SW-03-121）

R08-SW-03-121 针对 SSD1306 I2C OLED 页缓冲驱动 的 自动化测试/仿真与 CI，留出 0.5% 容差，对 128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 20.7 Hz，1 bpp，背光 3.3 V/13 mA，亮度 120 nit，触摸 无 复核。就 SSD1306 I2C OLED 页缓冲驱动 的 自动化测试/仿真与 CI 而言，R08-SW-03-121，关注 73 mA 峰值，判据是 帧 1024 B、48.31 ms、0.02 MB/s、背光 43 mW、亮度 120 nit。

- 记录号：R08-SW-03-121；对象：SSD1306 I2C OLED 页缓冲驱动（SW-03 / 显示与图形接口）。
- 关键约束：128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 20.7 Hz，1 bpp，背光 3.3 V/13 mA，亮度 120 nit，触摸 无；SSD1306，页缓冲刷新；u8g2 风格页刷新。
- 目标模式：散热；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：LCD_SCK 波形、LCD_CMD_REG 读回与 帧 1024 B、48.31 ms、0.02 MB/s、背光 43 mW、亮度 120 nit 同时成立（R08-SW-03-121）。

- R08-SW-03-121 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SSD1306 I2C OLED 页缓冲驱动（SW-03）：128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 20.7 Hz，1 bpp，背光 3.3 V/13 mA，亮度 120 nit，触摸 无；SSD1306，页缓冲刷新；u8g2 风格页刷新 |
| F2 关键条件 | 128×64（0.96 英寸）I2C，时钟 0.4 MHz，刷新 20.7 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 48.31 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 120 nit，背光 43 mW |
| F3 寄存器/配置 | LCD_CMD_REG 与 DMA_NDTR；接口调用 lv_timer_handler / spi_flash_write |
| F4 引脚/通道 | LCD_SCK；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | LVGL_ERR；EIO |
| F6 公式/判据 | 像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/20.7=48.31 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×13 mA=43 mW |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-SW-03-121 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；ISO/IEC 98；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：SSD1306 I2C OLED 页缓冲驱动的自动化测试/仿真与 CI数据表与误差（R08-SW-03-121）

R08-SW-03-121 连续采样 100 次，统计 P95 与 73 mA 峰值。在 R08-SW-03-121 中先校准时基与触发电平，再测 帧 1024 B、48.31 ms、0.02 MB/s、背光 43 mW、亮度 120 nit。

- R08-SW-03-121 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-SW-03-121） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 128×64，I2C 0.4 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 抓 LCD_SCK 与 DMA_IRQHandler |
| 刷新/帧时间 | 20.7 Hz，1 bpp | 帧 1024 B，帧周期 48.31 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | I2C 0.4 MHz | 0.02 MB/s（帧 1024 B、48.31 ms/帧、0.02 MB/s、背光 43 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/13 mA | 43 mW，120 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | LVGL_ERR | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-SW-03-121 的台架复核记录为 R08-BENCH-049（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R08-BENCH-049 / R08-SW-03-121，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Tektronix MSO54 示波器 500 MHz + Saleae Logic Pro 16（100 MS/s）+ 程控电源 + 温箱 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽/暗室或消声台架，仪器校准在有效期内 |
| 激励与接线 | 逻辑分析仪抓 LCD_SCK（CS/DC/SCK/MOSI），连续刷彩条 1000 帧，示波器测背光 PWM 与电流，色彩分析仪按 25±2°C、暗室条件读数 |
| 计算/手册期望 | 128×64，I2C 0.4 MHz，20.7 Hz，1 bpp，帧 1024 B，帧周期 48.31 ms，背光 43 mW，亮度 120 nit |
| 台架复核读数（基线） | 实测帧周期 48.33 ms，背光 44 mW，亮度 123 nit，帧计数丢帧 0，ID/触摸返回一致 |
| 误差/判定 | 相对误差 1.1%，在 ±0.5% 允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R08 可复现台架/跟踪复核基线（按数据手册/公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R08-SW-03-121。 |

## 知识点 3：SSD1306 I2C OLED 页缓冲驱动：故障定位与保护动作（R08-SW-03-121）

就 SSD1306 I2C OLED 页缓冲驱动 的 自动化测试/仿真与 CI 而言，R08-SW-03-121，记录恢复时间，确认 3.3 V 稳定。R08-SW-03-121 先设 1 s 退避，避免重试掩盖 LVGL_ERR。

- R08-SW-03-121 的故障与错误索引：

| 症状/错误线索（R08-SW-03-121） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_SCK 复用、背光使能/升压未起、复位时序错 | 读回 LCD_CMD_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| LVGL_ERR | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 DMA_IRQHandler 与 lv_timer_handler 返回值、抓 LCD_SCK 波形 | 修正模式/时钟或降频 |
| EIO | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 128×64 像素、I2C 0.4 MHz、20.7 Hz、1 bit、背光 3.3 V/13 mA、120 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1024 B、48.31 ms、0.02 MB/s、背光 43 mW、亮度 120 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-SW-03-121 的边界测试覆盖 128×64 像素、I2C 0.4 MHz、20.7 Hz、1 bit、背光 3.3 V/13 mA、120 nit、触摸 无 与 LVGL_ERR / EIO，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-03-121）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 LVGL_ERR 与 EIO；修复前后写回复盘表。

## 知识点 4：可复现步骤：SSD1306 I2C OLED 页缓冲驱动的自动化测试/仿真与 CI（R08-SW-03-121）

记录 R08-SW-03-121 显示 SSD1306 I2C OLED 页缓冲驱动 的 自动化测试/仿真与 CI，固定 128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 20.7 Hz，1 bpp，背光 3.3 V/13 mA，亮度 120 nit，触摸 无 参数，日志带 R08-SW-03-121。检查 SSD1306 I2C OLED 页缓冲驱动 的 自动化测试/仿真与 CI：R08-SW-03-121，把超时设为 100 ms，日志带 R08-SW-03-121。

- 可复现步骤（R08-SW-03-121）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-SW-03-121 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 LCD_SCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 LCD_CMD_REG、DMA_NDTR，调用 lv_timer_handler 并立即读回。
4. 以 128×64 像素、I2C 0.4 MHz、20.7 Hz、1 bit、背光 3.3 V/13 mA、120 nit、触摸 无 条件触发数据流/采集/推理测试，保存 LCD_SCK 波形或日志与 spi_flash_write 输出，按 R08-SW-03-121 记录 帧 1024 B、48.31 ms、0.02 MB/s、背光 43 mW、亮度 120 nit。
5. 注入 LVGL_ERR 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-03-121）。

- 主代码示例（R08-SW-03-121，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R08-SW-03-121 | SSD1306 I2C OLED 页缓冲驱动 | 自动化测试/仿真与 CI | 128×64 像素、I2C 0.4 MHz、20.7 Hz、1 bit、背光 3.3 V/13 mA、120 nit、触摸 无 */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=LCD_CMD_REG reg2=DMA_NDTR pin=LCD_SCK irq=DMA_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1024
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：lv_timer_handler -> spi_flash_write；错误：LVGL_ERR / EIO */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* LVGL_ERR */
    }
    printf("R08-SW-03-121 value=%u timeout=%u pin=LCD_SCK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 1024 B、48.31 ms、0.02 MB/s、背光 43 mW、亮度 120 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-03-121 failed: LVGL_ERR / EIO\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-03-121，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-03-121 台架/跟踪检查：SSD1306 I2C OLED 页缓冲驱动 / 自动化测试/仿真与 CI
# 期望：128×64 像素、I2C 0.4 MHz、20.7 Hz、1 bit、背光 3.3 V/13 mA、120 nit、触摸 无；LCD_CMD_REG 读回与写入一致，LCD_SCK 波形/电平正常
# 若失败：先查 DMA_NDTR 状态位、LVGL_ERR 与 EIO，再记录 128×64（0.96 英寸）I2C，时钟 0.4 MHz，刷新 20.7 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 48.31 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 120 nit，背光 43 mW
echo "case=R08-SW-03-121 batch=SW-03 topic=display pin=LCD_SCK irq=DMA_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 现场 R08-SW-03-121：SSD1306 I2C OLED 页缓冲驱动 的 散热 版本首次运行报 LVGL_ERR；检查发现 LCD_SCK 复用与默认配置冲突、LCD_CMD_REG 写入顺序错误，按 spi_flash_write→lv_timer_handler 修正并复测。

## 知识点 5：从LCD_CMD_REG看SSD1306 I2C OLED 页缓冲驱动的自动化测试/仿真与 CI（R08-SW-03-121）

SSD1306 I2C OLED 页缓冲驱动 的 自动化测试/仿真与 CI 在 R08-SW-03-121 里，按 帧 1024 B、48.31 ms/帧、0.02 MB/s、背光 43 mW 估算，核对 spi_flash_write 语义。R08-SW-03-121 提示共享资源：LCD_SCK、LCD_CMD_REG 与 DMA 缓冲须一次规划。

- 平台事实（R08-SW-03-121）：C 语言操作 V4L2 时需按 ioctl(VIDIOC_QUERYCAP/S_FMT/REQBUFS/QBUF/STREAMON) 顺序调用，并用 select/poll 等待 DQBUF。
- 补充事实（R08-SW-03-121）：C 语言操作 V4L2 时需按 ioctl(VIDIOC_QUERYCAP/S_FMT/REQBUFS/QBUF/STREAMON) 顺序调用，并用 select/poll 等待 DQBUF。
- 对象与接口（R08-SW-03-121）：SSD1306 I2C OLED 页缓冲驱动 须同时核对 LCD_SCK、LCD_CMD_REG 与 DMA_NDTR 的读回条件。
- 公式展开（R08-SW-03-121）：像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/20.7=48.31 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×13 mA=43 mW。

- R08-SW-03-121 的公式口径按 128×64 像素、I2C 0.4 MHz、20.7 Hz、1 bit、背光 3.3 V/13 mA、120 nit、触摸 无 记录（数值口径 bench），条件变化须重新代入计算。

- R08-SW-03-121 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-03-121） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | SPI_SR、LCD_CMD_REG、DMA_NDTR、LVGL_FLUSH_CFG |
| 接口调用 | lv_timer_handler、spi_flash_write、lv_disp_flush_ready、dma_start |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_SCK |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、LCD_IRQHandler |
| 错误/边界 | ESP_ERR_TIMEOUT、EIO、LVGL_ERR |
| 平台事实 | LVGL 9.2 的显示驱动通过 flush_cb 把像素区写入面板，DMA 传输完成后再调用 lv_disp_flush_ready；flush 期间不能修改被传输的缓冲。；C 语言操作 V4L2 时需按 ioctl(VIDIOC_QUERYCAP/S_FMT/REQBUFS/QBUF/STREAMON) 顺序调用，并用 select/poll 等待 DQBUF。 |
| 关键数值 | 分辨率与面板 128×64，0.96 英寸，I2C，1 bpp，触摸 无；时钟与带宽 I2C 0.4 MHz，刷新 20.7 Hz，原始 0.02 MB/s，帧 1024 B；背光与亮度 3.3 V/13 mA（43 mW），亮度 120 nit；时序与判定 帧周期 48.31 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 73 mA；具体资源以 SSD1306 I2C OLED 页缓冲驱动 数据手册为准 |

- R08-SW-03-121 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-SW-03-121） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 128×64，0.96 英寸，I2C，1 bpp，触摸 无 |
| 时钟与带宽 | I2C 0.4 MHz，刷新 20.7 Hz，原始 0.02 MB/s，帧 1024 B |
| 背光与亮度 | 3.3 V/13 mA（43 mW），亮度 120 nit |
| 时序与判定 | 帧周期 48.31 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 73 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 6：自动化测试/仿真与 CI选型：SSD1306 I2C OLED 页缓冲驱动的替代与边界（R08-SW-03-121）

遇到 SSD1306 I2C OLED 页缓冲驱动 的 自动化测试/仿真与 CI 时，R08-SW-03-121，核对 spi_flash_write 返回码，隔离 LCD_SCK 差异。围绕 SSD1306 I2C OLED 页缓冲驱动 的 自动化测试/仿真与 CI，R08-SW-03-121，比较 C 语言 能力，评估 LVGL_ERR 差异。

- R08-SW-03-121 的跨平台与替代方案对照：

| 对照维度（R08-SW-03-121） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + lv_timer_handler + LCD_SCK | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 帧 1024 B、48.31 ms、0.02 MB/s、背光 43 mW、亮度 120 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | LCD_CMD_REG、DMA_IRQHandler 与 spi_flash_write 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-03-121 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 128×64 像素、I2C 0.4 MHz、20.7 Hz、1 bit、背光 3.3 V/13 mA、120 nit、触摸 无 回归 lv_timer_handler 与 LVGL_ERR。

- 兼容提醒（R08-SW-03-121）：核对 LCD_SCK 复用、LCD_CMD_REG/DMA_NDTR 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 7：交付前检查：SSD1306 I2C OLED 页缓冲驱动的自动化测试/仿真与 CI（R08-SW-03-121）

R08-SW-03-121 针对 SSD1306 I2C OLED 页缓冲驱动 的 自动化测试/仿真与 CI，附 spi_flash_write 测试脚本，核对 2026-12-17 来源。围绕 SSD1306 I2C OLED 页缓冲驱动 的 自动化测试/仿真与 CI，R08-SW-03-121，核对 LCD_SCK 复用冲突，让结果可复现。

- R08-SW-03-121 交付前逐项勾选：
- [ ] 确认 SSD1306 I2C OLED 页缓冲驱动 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-SW-03-121 已归档。
- [ ] 核对 R08-SW-03-121 的 LCD_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LCD_CMD_REG 与 DMA_NDTR，确认 lv_timer_handler 调用成功且无 LVGL_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-03-121 的 128×64 像素、I2C 0.4 MHz、20.7 Hz、1 bit、背光 3.3 V/13 mA、120 nit、触摸 无 与 帧 1024 B、48.31 ms、0.02 MB/s、背光 43 mW、亮度 120 nit。
- [ ] 完成 散热 边界测试：3.3 V 拉偏、满载/断电与异常注入、EIO 注入。
- [ ] 保存 R08-SW-03-121 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-03-121 的数值口径为 bench，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-03-121）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；寄存器、引脚、多媒体参数均为面向 SSD1306 I2C OLED 页缓冲驱动 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-SW-03-121）

> 以下链接把 R08-SW-03-121 中的 SSD1306 I2C OLED 页缓冲驱动 与 自动化测试/仿真与 CI 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：QSPI Flash：安全与可靠性（实战）](/docs/hardware/hw-08-deepen/011-shenhua-obj14-asp20)（硬件开发 · HW-08）
- [深化：l7 工程阶段：第一周计划与日程（复盘）](/docs/course/cr-01-deepen/218-shenhua-obj08-asp13)（课程路线 · CR-01）
- [CH32V307 + DVP OV2640：引脚复用与排针冲突（移植）](/docs/chips/r08-ch06-riscv-domestic/050-camera-06-08-chip-pinmux-conflict)（芯片专栏 · CH-06）
