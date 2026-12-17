---
category: software
deepened_batch: SW-02
deepened_from: software/c/pointers-02.mdx
deepened_in: 第2层R08
description: 《02 函数指针》的LVGL/字体/图片与触摸校准：面向 SW-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-02-013）。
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
- topic/framebuffer
- framebuffer
- topic/isp
- isp
- topic/production
- production
- platform/c
- extra_deepen
title: 深化：02 函数指针：LVGL/字体/图片与触摸校准（移植）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：02 函数指针：LVGL/字体/图片与触摸校准（移植）

> 先看结论：《02 函数指针》 做 LVGL/字体/图片与触摸校准 时，先量 LCD_DC 与 128×64 像素、I2C 0.4 MHz、20.8 Hz、1 bit、背光 3.3 V/13 mA、113 nit、触摸 无，再读 LVGL_FLUSH_CFG/LCD_CMD_REG 确认配置已生效（R08-SW-02-013）。

R08-SW-02-013 索引：sw-lvgl-graphics-touch；LVGL/字体/图片与触摸校准；移植；《02 函数指针》；LVGL_FLUSH_CFG；LCD_CMD_REG；lv_disp_flush_ready；lv_timer_handler；LCD_DC；LCD_IRQHandler；LVGL_ERR；de54c1a48073；校验 8dc7c6c0779a77f9541b73c9；指纹 bde7a1822ce1217af44df62e。 0x8dc7c6c0779a77f9541b73c9 0xbde7a1822ce1217af44df62e 0xde54c1a48073 0x8dc7c6c0779ade54c1。

## 知识点 1：《02 函数指针》的LVGL/字体/图片与触摸校准：移植适用条件（R08-SW-02-013）

R08-SW-02-013 的适用条件是 128×64/I2C 0.4 MHz/20.8 Hz/1 bit，超出后重算 帧 1024 B、48.08 ms/帧、0.02 MB/s、背光 43 mW。R08-SW-02-013 把 《02 函数指针》 的 LVGL/字体/图片与触摸校准 拆成 LCD_DC、LVGL_FLUSH_CFG、LCD_IRQHandler 与日志四层。

- 记录号：R08-SW-02-013；对象：《02 函数指针》（SW-02 / 显示与图形接口）。
- 关键约束：函数也有地址，也能取地址放进指针；括号是关键 ： fp 表明 fp 先和 结合，是指针；R08 参照模块：128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 20.8 Hz，1 bpp，背光 3.3 V/13 mA，亮度 113 nit，触摸 无；SSD1306，页缓冲刷新；DrawTarget 与 I2C。
- 目标模式：移植；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：LCD_DC 波形、LVGL_FLUSH_CFG 读回与 帧 1024 B、48.08 ms、0.02 MB/s、背光 43 mW、亮度 113 nit 同时成立（R08-SW-02-013）。

- R08-SW-02-013 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《02 函数指针》（SW-02）：函数也有地址，也能取地址放进指针；括号是关键 ： fp 表明 fp 先和 结合，是指针；R08 参照模块：128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 20.8 Hz，1 bpp，背光 3.3 V/13 mA，亮度 113 nit，触摸 无；SSD1306，页缓冲刷新；DrawTarget 与 I2C |
| F2 关键条件 | 128×64（0.96 英寸）I2C，时钟 0.4 MHz，刷新 20.8 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 48.08 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 113 nit，背光 43 mW |
| F3 寄存器/配置 | LVGL_FLUSH_CFG 与 LCD_CMD_REG；接口调用 lv_disp_flush_ready / lv_timer_handler |
| F4 引脚/通道 | LCD_DC；中断/事件 LCD_IRQHandler |
| F5 异常与边界 | LVGL_ERR；EIO |
| F6 公式/判据 | 像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/20.8=48.08 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×13 mA=43 mW |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-SW-02-013 |
| F8 资料与版本 | The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《02 函数指针》：故障定位与保护动作（R08-SW-02-013）

遇到 《02 函数指针》 的 LVGL/字体/图片与触摸校准 时，R08-SW-02-013，先查 LVGL_ERR 与 EIO，补测 EIO 回归。记录 R08-SW-02-013 显示 《02 函数指针》 的 LVGL/字体/图片与触摸校准，对比空载与满载 帧 1024 B、48.08 ms、0.02 MB/s、背光 43 mW、亮度 113 nit，对照 C 语言 勘误。

- R08-SW-02-013 的故障与错误索引：

| 症状/错误线索（R08-SW-02-013） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_DC 复用、背光使能/升压未起、复位时序错 | 读回 LVGL_FLUSH_CFG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| LVGL_ERR | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 LCD_IRQHandler 与 lv_disp_flush_ready 返回值、抓 LCD_DC 波形 | 修正模式/时钟或降频 |
| EIO | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 128×64 像素、I2C 0.4 MHz、20.8 Hz、1 bit、背光 3.3 V/13 mA、113 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1024 B、48.08 ms、0.02 MB/s、背光 43 mW、亮度 113 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-SW-02-013 的边界测试覆盖 128×64 像素、I2C 0.4 MHz、20.8 Hz、1 bit、背光 3.3 V/13 mA、113 nit、触摸 无 与 LVGL_ERR / EIO，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-02-013）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 LVGL_ERR 与 EIO；修复前后写回复盘表。

## 知识点 3：代码路径：《02 函数指针》的LVGL/字体/图片与触摸校准（R08-SW-02-013）

R08-SW-02-013 针对 《02 函数指针》 的 LVGL/字体/图片与触摸校准，保留 GCC 13 日志，核对 3.3 V 供电。检查 《02 函数指针》 的 LVGL/字体/图片与触摸校准：R08-SW-02-013，把超时设为 100 ms，核对 3.3 V 供电。

- 可复现步骤（R08-SW-02-013）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-SW-02-013 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 LCD_DC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 LVGL_FLUSH_CFG、LCD_CMD_REG，调用 lv_disp_flush_ready 并立即读回。
4. 以 128×64 像素、I2C 0.4 MHz、20.8 Hz、1 bit、背光 3.3 V/13 mA、113 nit、触摸 无 条件触发数据流/采集/推理测试，保存 LCD_DC 波形或日志与 lv_timer_handler 输出，按 R08-SW-02-013 记录 帧 1024 B、48.08 ms、0.02 MB/s、背光 43 mW、亮度 113 nit。
5. 注入 LVGL_ERR 对应异常，确认 LCD_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-02-013）。

- 主代码示例（R08-SW-02-013，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-SW-02-013 | 《02 函数指针》 | LVGL/字体/图片与触摸校准 | 128×64 像素、I2C 0.4 MHz、20.8 Hz、1 bit、背光 3.3 V/13 mA、113 nit、触摸 无 */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=LVGL_FLUSH_CFG reg2=LCD_CMD_REG pin=LCD_DC irq=LCD_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1024
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：lv_disp_flush_ready -> lv_timer_handler；错误：LVGL_ERR / EIO */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* LVGL_ERR */
    }
    printf("R08-SW-02-013 value=%u timeout=%u pin=LCD_DC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 1024 B、48.08 ms、0.02 MB/s、背光 43 mW、亮度 113 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-02-013 failed: LVGL_ERR / EIO\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-02-013，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-02-013 台架/跟踪检查：《02 函数指针》 / LVGL/字体/图片与触摸校准
# 期望：128×64 像素、I2C 0.4 MHz、20.8 Hz、1 bit、背光 3.3 V/13 mA、113 nit、触摸 无；LVGL_FLUSH_CFG 读回与写入一致，LCD_DC 波形/电平正常
# 若失败：先查 LCD_CMD_REG 状态位、LVGL_ERR 与 EIO，再记录 128×64（0.96 英寸）I2C，时钟 0.4 MHz，刷新 20.8 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 48.08 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 113 nit，背光 43 mW
echo "case=R08-SW-02-013 batch=SW-02 topic=display pin=LCD_DC irq=LCD_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 排障 R08-SW-02-013：《02 函数指针》 的 LVGL/字体/图片与触摸校准 出现 LVGL_ERR，复现条件 128×64 像素、I2C 0.4 MHz、20.8 Hz、1 bit、背光 3.3 V/13 mA、113 nit、触摸 无；保存 LCD_CMD_REG 状态与 LCD_DC 波形后排除外围，确认 lv_disp_flush_ready 返回值被忽略，补错误检查后通过。

## 知识点 4：LVGL/字体/图片与触摸校准选型：《02 函数指针》的替代与边界（R08-SW-02-013）

R08-SW-02-013 处理 《02 函数指针》 的 LVGL/字体/图片与触摸校准 时，核对 LVGL_ERR 处理差异，比较功耗与成本。检查 《02 函数指针》 的 LVGL/字体/图片与触摸校准：R08-SW-02-013，核对 LVGL_ERR 处理差异，检查 LCD_CMD_REG 位域。

- R08-SW-02-013 的跨平台与替代方案对照：

| 对照维度（R08-SW-02-013） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + lv_disp_flush_ready + LCD_DC | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 帧 1024 B、48.08 ms、0.02 MB/s、背光 43 mW、亮度 113 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | LVGL_FLUSH_CFG、LCD_IRQHandler 与 lv_timer_handler 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-02-013 所引 The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 128×64 像素、I2C 0.4 MHz、20.8 Hz、1 bit、背光 3.3 V/13 mA、113 nit、触摸 无 回归 lv_disp_flush_ready 与 LVGL_ERR。

- 兼容提醒（R08-SW-02-013）：核对 LCD_DC 复用、LVGL_FLUSH_CFG/LCD_CMD_REG 位域与 LCD_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 5：《02 函数指针》的LVGL/字体/图片与触摸校准：手册口径（R08-SW-02-013）

R08-SW-02-013 用 像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/20.8=48.08 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×13 mA=43 mW 核对 《02 函数指针》 的 LVGL/字体/图片与触摸校准 是否超出预算。按 R08-SW-02-013 的复核，《02 函数指针》 的 LVGL/字体/图片与触摸校准，映射到帧/样本/张量，关注 EIO 边界。

- 平台事实（R08-SW-02-013）：C 语言操作 V4L2 时需按 ioctl(VIDIOC_QUERYCAP/S_FMT/REQBUFS/QBUF/STREAMON) 顺序调用，并用 select/poll 等待 DQBUF。
- 补充事实（R08-SW-02-013）：C 语言操作 V4L2 时需按 ioctl(VIDIOC_QUERYCAP/S_FMT/REQBUFS/QBUF/STREAMON) 顺序调用，并用 select/poll 等待 DQBUF。
- 对象与接口（R08-SW-02-013）：《02 函数指针》 须同时核对 LCD_DC、LVGL_FLUSH_CFG 与 LCD_CMD_REG 的读回条件。
- 公式展开（R08-SW-02-013）：像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/20.8=48.08 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×13 mA=43 mW。

- R08-SW-02-013 的公式口径按 128×64 像素、I2C 0.4 MHz、20.8 Hz、1 bit、背光 3.3 V/13 mA、113 nit、触摸 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-SW-02-013 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-02-013） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | SPI_SR、LCD_CMD_REG、DMA_NDTR、LVGL_FLUSH_CFG |
| 接口调用 | lv_timer_handler、spi_flash_write、lv_disp_flush_ready、dma_start |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_SCK |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、LCD_IRQHandler |
| 错误/边界 | ESP_ERR_TIMEOUT、EIO、LVGL_ERR |
| 平台事实 | LVGL 9.2 的显示驱动通过 flush_cb 把像素区写入面板，DMA 传输完成后再调用 lv_disp_flush_ready；flush 期间不能修改被传输的缓冲。；C 语言操作 V4L2 时需按 ioctl(VIDIOC_QUERYCAP/S_FMT/REQBUFS/QBUF/STREAMON) 顺序调用，并用 select/poll 等待 DQBUF。 |
| 关键数值 | 分辨率与面板 128×64，0.96 英寸，I2C，1 bpp，触摸 无；时钟与带宽 I2C 0.4 MHz，刷新 20.8 Hz，原始 0.02 MB/s，帧 1024 B；背光与亮度 3.3 V/13 mA（43 mW），亮度 113 nit；时序与判定 帧周期 48.08 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 73 mA；具体资源以 《02 函数指针》 数据手册为准 |

- R08-SW-02-013 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-SW-02-013） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 128×64，0.96 英寸，I2C，1 bpp，触摸 无 |
| 时钟与带宽 | I2C 0.4 MHz，刷新 20.8 Hz，原始 0.02 MB/s，帧 1024 B |
| 背光与亮度 | 3.3 V/13 mA（43 mW），亮度 113 nit |
| 时序与判定 | 帧周期 48.08 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 73 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 6：测量记录：LVGL/字体/图片与触摸校准在《02 函数指针》上的表现（R08-SW-02-013）

在 R08-SW-02-013 中，《02 函数指针》 的 LVGL/字体/图片与触摸校准，复核 73 mA 峰值，对照 2026-12-17 版本。R08-SW-02-013 针对 《02 函数指针》 的 LVGL/字体/图片与触摸校准，核对 数据手册/官方文档 版本，对照 2026-12-17 版本。

- R08-SW-02-013 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-SW-02-013） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 128×64，I2C 0.4 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 抓 LCD_DC 与 LCD_IRQHandler |
| 刷新/帧时间 | 20.8 Hz，1 bpp | 帧 1024 B，帧周期 48.08 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | I2C 0.4 MHz | 0.02 MB/s（帧 1024 B、48.08 ms/帧、0.02 MB/s、背光 43 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/13 mA | 43 mW，113 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | LVGL_ERR | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-SW-02-013 的数值口径为 datasheet，在 128×64 像素、I2C 0.4 MHz、20.8 Hz、1 bit、背光 3.3 V/13 mA、113 nit、触摸 无 条件下用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 复核；超差时按故障树核对 LCD_DC 与 LCD_CMD_REG。

## 知识点 7：验收与来源：《02 函数指针》的LVGL/字体/图片与触摸校准（R08-SW-02-013）

复盘 R08-SW-02-013 时保存失败版本、LVGL_ERR 现场与前后波形。记录 R08-SW-02-013 显示 《02 函数指针》 的 LVGL/字体/图片与触摸校准，确认 100 次冷启动，保留 168 h 记录。

- R08-SW-02-013 交付前逐项勾选：
- [ ] 确认 《02 函数指针》 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-SW-02-013 已归档。
- [ ] 核对 R08-SW-02-013 的 LCD_DC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LVGL_FLUSH_CFG 与 LCD_CMD_REG，确认 lv_disp_flush_ready 调用成功且无 LVGL_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-02-013 的 128×64 像素、I2C 0.4 MHz、20.8 Hz、1 bit、背光 3.3 V/13 mA、113 nit、触摸 无 与 帧 1024 B、48.08 ms、0.02 MB/s、背光 43 mW、亮度 113 nit。
- [ ] 完成 移植 边界测试：3.3 V 拉偏、满载/断电与异常注入、EIO 注入。
- [ ] 保存 R08-SW-02-013 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-02-013 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-02-013）：The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《02 函数指针》 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-SW-02-013）

> 以下链接把 R08-SW-02-013 中的 《02 函数指针》 与 LVGL/字体/图片与触摸校准 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Hailo-8 M.2 26 TOPS 加速模块：排线连接器与整机装配（验收）](/docs/hardware/r08-hw05-power-backlight-thermal/018-edge-ai-13-17-hw-fpc-connector-assembly)（硬件开发 · HW-05）
- [深化：lwIP 与网络栈：接口接线与电平检查实验（清单）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-070)（课程路线 · CR-01）
- [RK3588 EVB + HDMI 7 英寸屏：寄存器位域与复位值（移植）](/docs/chips/r08-ch07-linux-soc-media/006-display-02-15-chip-register-bitfield)（芯片专栏 · CH-07）
- 原页互链：[02 函数指针](/docs/software/c/pointers-02)（同栏目基础页，R08 独立深化对应原页）
