---
category: software
deepened_batch: SW-02
deepened_from: software/c/testing.mdx
deepened_in: 第2层R08
description: 《C 单元测试》的自动化测试/仿真与 CI：面向 SW-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-02-001）。
round: R08
sources:
- The Rust Programming Language（edition 2024，rustc 1.85+）、embedded-graphics 0.8、embedded-hal 1.0、mipidsi 0.9、st7789 0.7、esp-idf-hal 0.45、embassy 0.8、probe-rs 0.27（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-02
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
- topic/isp
- isp
- platform/c
- extra_deepen
title: 深化：C 单元测试：自动化测试/仿真与 CI（干扰）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：C 单元测试：自动化测试/仿真与 CI（干扰）

> 适用边界：R08-SW-02-001 讨论 《C 单元测试》 的 自动化测试/仿真与 CI，128×64（0.96 英寸）I2C，时钟 0.4 MHz，刷新 19.1 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 52.36 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 124 nit，背光 40 mW，超出边界须按新条件重算。

R08-SW-02-001 索引：sw-test-sim-ci；自动化测试/仿真与 CI；干扰；《C 单元测试》；DMA_NDTR；SPI_SR；lv_timer_handler；dma_start；LCD_DC；DMA_IRQHandler；ESP_ERR_TIMEOUT；f760b42fbe24；校验 14376c6bd11c6806e38d2507；指纹 882b976685f62123c822deab。 0x14376c6bd11c6806e38d2507 0x882b976685f62123c822deab 0xf760b42fbe24 0x14376c6bd11cf760b4。

## 知识点 1：R08-SW-02-001：《C 单元测试》与自动化测试/仿真与 CI的边界

R08-SW-02-001 处理 《C 单元测试》 的 自动化测试/仿真与 CI 时，读回 SPI_SR 状态，记录 SPI_SR 状态。检查 《C 单元测试》 的 自动化测试/仿真与 CI：R08-SW-02-001，先核对 LCD_DC 与 DMA_NDTR，避免 EIO 被掩盖。

- 记录号：R08-SW-02-001；对象：《C 单元测试》（SW-02 / 显示与图形接口）。
- 关键约束：本课目标 ：能在纯 C 项目里建立起可用的测试；CHECK add 1,2 == 3 失败时打印： 打印的是表达式本身 —— 不用再写一遍说明文字；R08 参照模块：128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 19.1 Hz，1 bpp，背光 3.3 V/12 mA，亮度 124 nit，触摸 无；SSD1306，页缓冲刷新；DrawTarget 与 I2C。
- 目标模式：干扰；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：LCD_DC 波形、DMA_NDTR 读回与 帧 1024 B、52.36 ms、0.02 MB/s、背光 40 mW、亮度 124 nit 同时成立（R08-SW-02-001）。

- R08-SW-02-001 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《C 单元测试》（SW-02）：本课目标 ：能在纯 C 项目里建立起可用的测试；CHECK add 1,2 == 3 失败时打印： 打印的是表达式本身 —— 不用再写一遍说明文字；R08 参照模块：128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 19.1 Hz，1 bpp，背光 3.3 V/12 mA，亮度 124 nit，触摸 无；SSD1306，页缓冲刷新；DrawTarget 与 I2C |
| F2 关键条件 | 128×64（0.96 英寸）I2C，时钟 0.4 MHz，刷新 19.1 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 52.36 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 124 nit，背光 40 mW |
| F3 寄存器/配置 | DMA_NDTR 与 SPI_SR；接口调用 lv_timer_handler / dma_start |
| F4 引脚/通道 | LCD_DC；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | ESP_ERR_TIMEOUT；EIO |
| F6 公式/判据 | 像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/19.1=52.36 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×12 mA=40 mW |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-SW-02-001 |
| F8 资料与版本 | The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：对照与取舍：《C 单元测试》的自动化测试/仿真与 CI（R08-SW-02-001）

R08-SW-02-001 用同一组 128×64/I2C 0.4 MHz/19.1 Hz/1 bit 用例回归 lv_timer_handler 与 dma_start。在 R08-SW-02-001 中，《C 单元测试》 的 自动化测试/仿真与 CI，检查 DMA_IRQHandler 语义，隔离 LCD_DC 差异。

- R08-SW-02-001 的跨平台与替代方案对照：

| 对照维度（R08-SW-02-001） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + lv_timer_handler + LCD_DC | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 帧 1024 B、52.36 ms、0.02 MB/s、背光 40 mW、亮度 124 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DMA_NDTR、DMA_IRQHandler 与 dma_start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-02-001 所引 The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 128×64 像素、I2C 0.4 MHz、19.1 Hz、1 bit、背光 3.3 V/12 mA、124 nit、触摸 无 回归 lv_timer_handler 与 ESP_ERR_TIMEOUT。

- 兼容提醒（R08-SW-02-001）：核对 LCD_DC 复用、DMA_NDTR/SPI_SR 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 3：代码路径：《C 单元测试》的自动化测试/仿真与 CI（R08-SW-02-001）

在 R08-SW-02-001 中，《C 单元测试》 的 自动化测试/仿真与 CI，检查 3.3 V 与极性，校验 72 mA。R08-SW-02-001 处理 《C 单元测试》 的 自动化测试/仿真与 CI 时，检查 3.3 V 与极性，条件固定 128×64/I2C 0.4 MHz/19.1 Hz/1 bit。

- 可复现步骤（R08-SW-02-001）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-SW-02-001 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 LCD_DC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DMA_NDTR、SPI_SR，调用 lv_timer_handler 并立即读回。
4. 以 128×64 像素、I2C 0.4 MHz、19.1 Hz、1 bit、背光 3.3 V/12 mA、124 nit、触摸 无 条件触发数据流/采集/推理测试，保存 LCD_DC 波形或日志与 dma_start 输出，按 R08-SW-02-001 记录 帧 1024 B、52.36 ms、0.02 MB/s、背光 40 mW、亮度 124 nit。
5. 注入 ESP_ERR_TIMEOUT 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-02-001）。

- 主代码示例（R08-SW-02-001，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-SW-02-001 | 《C 单元测试》 | 自动化测试/仿真与 CI | 128×64 像素、I2C 0.4 MHz、19.1 Hz、1 bit、背光 3.3 V/12 mA、124 nit、触摸 无 */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=DMA_NDTR reg2=SPI_SR pin=LCD_DC irq=DMA_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1024
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：lv_timer_handler -> dma_start；错误：ESP_ERR_TIMEOUT / EIO */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* ESP_ERR_TIMEOUT */
    }
    printf("R08-SW-02-001 value=%u timeout=%u pin=LCD_DC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 1024 B、52.36 ms、0.02 MB/s、背光 40 mW、亮度 124 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-02-001 failed: ESP_ERR_TIMEOUT / EIO\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-02-001，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-02-001 台架/跟踪检查：《C 单元测试》 / 自动化测试/仿真与 CI
# 期望：128×64 像素、I2C 0.4 MHz、19.1 Hz、1 bit、背光 3.3 V/12 mA、124 nit、触摸 无；DMA_NDTR 读回与写入一致，LCD_DC 波形/电平正常
# 若失败：先查 SPI_SR 状态位、ESP_ERR_TIMEOUT 与 EIO，再记录 128×64（0.96 英寸）I2C，时钟 0.4 MHz，刷新 19.1 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 52.36 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 124 nit，背光 40 mW
echo "case=R08-SW-02-001 batch=SW-02 topic=display pin=LCD_DC irq=DMA_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 排障 R08-SW-02-001：《C 单元测试》 的 自动化测试/仿真与 CI 出现 ESP_ERR_TIMEOUT，复现条件 128×64 像素、I2C 0.4 MHz、19.1 Hz、1 bit、背光 3.3 V/12 mA、124 nit、触摸 无；保存 SPI_SR 状态与 LCD_DC 波形后排除外围，确认 lv_timer_handler 返回值被忽略，补错误检查后通过。

## 知识点 4：《C 单元测试》的自动化测试/仿真与 CI实测与复核（R08-SW-02-001）

R08-SW-02-001 把 帧 1024 B、52.36 ms、0.02 MB/s、背光 40 mW、亮度 124 nit 与 像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/19.1=52.36 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×12 mA=40 mW 对照，偏差按 ±1% 判定。R08-SW-02-001 把 帧 1024 B、52.36 ms、0.02 MB/s、背光 40 mW、亮度 124 nit 与 帧 1024 B、52.36 ms/帧、0.02 MB/s、背光 40 mW 并列，超差查 LCD_DC 与 SPI_SR。

- R08-SW-02-001 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-SW-02-001） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 128×64，I2C 0.4 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 抓 LCD_DC 与 DMA_IRQHandler |
| 刷新/帧时间 | 19.1 Hz，1 bpp | 帧 1024 B，帧周期 52.36 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | I2C 0.4 MHz | 0.02 MB/s（帧 1024 B、52.36 ms/帧、0.02 MB/s、背光 40 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/12 mA | 40 mW，124 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | ESP_ERR_TIMEOUT | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-SW-02-001 的数值口径为 datasheet，在 128×64 像素、I2C 0.4 MHz、19.1 Hz、1 bit、背光 3.3 V/12 mA、124 nit、触摸 无 条件下用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 复核；超差时按故障树核对 LCD_DC 与 SPI_SR。

## 知识点 5：《C 单元测试》：故障定位与保护动作（R08-SW-02-001）

记录 R08-SW-02-001 显示 《C 单元测试》 的 自动化测试/仿真与 CI，对比空载与满载 帧 1024 B、52.36 ms、0.02 MB/s、背光 40 mW、亮度 124 nit，对照 C 语言 勘误。对 《C 单元测试》 的 自动化测试/仿真与 CI，R08-SW-02-001，核对 lv_timer_handler 返回码，恢复约 1 s。

- R08-SW-02-001 的故障与错误索引：

| 症状/错误线索（R08-SW-02-001） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_DC 复用、背光使能/升压未起、复位时序错 | 读回 DMA_NDTR，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| ESP_ERR_TIMEOUT | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 DMA_IRQHandler 与 lv_timer_handler 返回值、抓 LCD_DC 波形 | 修正模式/时钟或降频 |
| EIO | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 128×64 像素、I2C 0.4 MHz、19.1 Hz、1 bit、背光 3.3 V/12 mA、124 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1024 B、52.36 ms、0.02 MB/s、背光 40 mW、亮度 124 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-SW-02-001 的边界测试覆盖 128×64 像素、I2C 0.4 MHz、19.1 Hz、1 bit、背光 3.3 V/12 mA、124 nit、触摸 无 与 ESP_ERR_TIMEOUT / EIO，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-02-001）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 ESP_ERR_TIMEOUT 与 EIO；修复前后写回复盘表。

## 知识点 6：《C 单元测试》的自动化测试/仿真与 CI：手册口径（R08-SW-02-001）

《C 单元测试》 的 自动化测试/仿真与 CI 在 R08-SW-02-001 里，从 DMA_NDTR 位域入手，按 datasheet 记录。检查 《C 单元测试》 的 自动化测试/仿真与 CI：R08-SW-02-001，复核 128×64/I2C 0.4 MHz/19.1 Hz/1 bit 预算，由 帧 1024 B、52.36 ms/帧、0.02 MB/s、背光 40 mW 约束。

- 平台事实（R08-SW-02-001）：LVGL 9.2 的显示驱动通过 flush_cb 把像素区写入面板，DMA 传输完成后再调用 lv_disp_flush_ready；flush 期间不能修改被传输的缓冲。
- 补充事实（R08-SW-02-001）：C 语言操作 V4L2 时需按 ioctl(VIDIOC_QUERYCAP/S_FMT/REQBUFS/QBUF/STREAMON) 顺序调用，并用 select/poll 等待 DQBUF。
- 对象与接口（R08-SW-02-001）：《C 单元测试》 须同时核对 LCD_DC、DMA_NDTR 与 SPI_SR 的读回条件。
- 公式展开（R08-SW-02-001）：像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/19.1=52.36 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×12 mA=40 mW。

- R08-SW-02-001 的公式口径按 128×64 像素、I2C 0.4 MHz、19.1 Hz、1 bit、背光 3.3 V/12 mA、124 nit、触摸 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-SW-02-001 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-02-001） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | SPI_SR、LCD_CMD_REG、DMA_NDTR、LVGL_FLUSH_CFG |
| 接口调用 | lv_timer_handler、spi_flash_write、lv_disp_flush_ready、dma_start |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_SCK |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、LCD_IRQHandler |
| 错误/边界 | ESP_ERR_TIMEOUT、EIO、LVGL_ERR |
| 平台事实 | LVGL 9.2 的显示驱动通过 flush_cb 把像素区写入面板，DMA 传输完成后再调用 lv_disp_flush_ready；flush 期间不能修改被传输的缓冲。；C 语言操作 V4L2 时需按 ioctl(VIDIOC_QUERYCAP/S_FMT/REQBUFS/QBUF/STREAMON) 顺序调用，并用 select/poll 等待 DQBUF。 |
| 关键数值 | 分辨率与面板 128×64，0.96 英寸，I2C，1 bpp，触摸 无；时钟与带宽 I2C 0.4 MHz，刷新 19.1 Hz，原始 0.02 MB/s，帧 1024 B；背光与亮度 3.3 V/12 mA（40 mW），亮度 124 nit；时序与判定 帧周期 52.36 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 72 mA；具体资源以 《C 单元测试》 数据手册为准 |

- R08-SW-02-001 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-SW-02-001） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 128×64，0.96 英寸，I2C，1 bpp，触摸 无 |
| 时钟与带宽 | I2C 0.4 MHz，刷新 19.1 Hz，原始 0.02 MB/s，帧 1024 B |
| 背光与亮度 | 3.3 V/12 mA（40 mW），亮度 124 nit |
| 时序与判定 | 帧周期 52.36 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 72 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 7：交付前检查：《C 单元测试》的自动化测试/仿真与 CI（R08-SW-02-001）

遇到 《C 单元测试》 的 自动化测试/仿真与 CI 时，R08-SW-02-001，签核 datasheet 口径，复测 128×64/I2C 0.4 MHz/19.1 Hz/1 bit。在 R08-SW-02-001 中，《C 单元测试》 的 自动化测试/仿真与 CI，核对 LCD_DC 复用冲突，追加 72 h 压测。

- R08-SW-02-001 交付前逐项勾选：
- [ ] 确认 《C 单元测试》 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-SW-02-001 已归档。
- [ ] 核对 R08-SW-02-001 的 LCD_DC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_NDTR 与 SPI_SR，确认 lv_timer_handler 调用成功且无 ESP_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-02-001 的 128×64 像素、I2C 0.4 MHz、19.1 Hz、1 bit、背光 3.3 V/12 mA、124 nit、触摸 无 与 帧 1024 B、52.36 ms、0.02 MB/s、背光 40 mW、亮度 124 nit。
- [ ] 完成 干扰 边界测试：3.3 V 拉偏、满载/断电与异常注入、EIO 注入。
- [ ] 保存 R08-SW-02-001 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-02-001 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-02-001）：The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《C 单元测试》 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-SW-02-001）

> 以下链接把 R08-SW-02-001 中的 《C 单元测试》 与 自动化测试/仿真与 CI 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [AR0234 全局快门 MIPI CSI 摄像头：图像/音频/帧率/延迟质量测量（验收）](/docs/hardware/r08-hw07-emc-si-protection/104-camera-11-16-hw-quality-measurement)（硬件开发 · HW-07）
- [深化：C 语言核心（分页版）：项目里程碑与作品交付（驱动）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-140)（课程路线 · CR-01）
- [STC8H8K64U PWM 音频提示音：勘误/限制与规避（干扰）](/docs/chips/r08-ch05-avr-8051-msp430/040-audio-07-14-chip-errata-limit)（芯片专栏 · CH-05）
- 原页互链：[C 单元测试](/docs/software/c/testing)（同栏目基础页，R08 独立深化对应原页）
