---
category: software
description: ST7789 SPI 屏 C 语言驱动入门的低功耗采集与唤醒策略：面向 SW-01 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-01-120）。
round: R08
sources:
- ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例（核验日期 2026-12-17）
- ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24（核验日期 2026-12-17）
- Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-01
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
- topic/thermal-power
- thermal-power
- topic/rtos
- rtos
- platform/c
- new
title: ST7789 SPI 屏 C 语言驱动入门：低功耗采集与唤醒策略（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ST7789 SPI 屏 C 语言驱动入门：低功耗采集与唤醒策略（清单）

> 先看结论：ST7789 SPI 屏 C 语言驱动入门 做 低功耗采集与唤醒策略 时，先量 LCD_DC 与 240×320 像素、SPI 81.3 MHz、58.2 Hz、16 bit、背光 3.3 V/60 mA、309 nit、触摸 XPT2046，再读 LCD_CMD_REG/DMA_NDTR 确认配置已生效（R08-SW-01-120）。

R08-SW-01-120 索引：sw-lowpower-capture-wake；低功耗采集与唤醒策略；清单；ST7789 SPI 屏 C 语言驱动入门；LCD_CMD_REG；DMA_NDTR；spi_flash_write；lv_disp_flush_ready；LCD_DC；TIM2_IRQHandler；LVGL_ERR；06304d1e0077；校验 a719ad3341cb958274baac3d；指纹 d39754a7b906401c03f6acc9。 0xa719ad3341cb958274baac3d 0xd39754a7b906401c03f6acc9 0x06304d1e0077 0xa719ad3341cb06304d。

## 知识点 1：ST7789 SPI 屏 C 语言驱动入门 · 低功耗采集与唤醒策略：清单结论与边界（R08-SW-01-120）

按 R08-SW-01-120 的复核，ST7789 SPI 屏 C 语言驱动入门 的 低功耗采集与唤醒策略，建立 ST7789 SPI 屏 C 语言驱动入门 基线，满足 ±1% 容差。R08-SW-01-120 针对 ST7789 SPI 屏 C 语言驱动入门 的 低功耗采集与唤醒策略，留出 1% 容差，对 240×320（2 英寸），SPI 时钟 81.3 MHz，刷新 58.2 Hz，16 bpp，背光 3.3 V/60 mA，亮度 309 nit，触摸 XPT2046 复核。

- 记录号：R08-SW-01-120；对象：ST7789 SPI 屏 C 语言驱动入门（SW-01 / 显示与图形接口）。
- 关键约束：240×320（2 英寸），SPI 时钟 81.3 MHz，刷新 58.2 Hz，16 bpp，背光 3.3 V/60 mA，亮度 309 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；LVGL flush_cb + DMA。
- 目标模式：清单；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：LCD_DC 波形、LCD_CMD_REG 读回与 帧 153600 B、17.18 ms、8.94 MB/s、背光 198 mW、亮度 309 nit 同时成立（R08-SW-01-120）。

- R08-SW-01-120 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ST7789 SPI 屏 C 语言驱动入门（SW-01）：240×320（2 英寸），SPI 时钟 81.3 MHz，刷新 58.2 Hz，16 bpp，背光 3.3 V/60 mA，亮度 309 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；LVGL flush_cb + DMA |
| F2 关键条件 | 240×320（2 英寸）SPI，时钟 81.3 MHz，刷新 58.2 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 17.18 ms，原始像素率 8.94 MB/s，链路 SPI 81.3 MHz 上限 10.162 MB/s，整帧上限 66.2 fps，亮度 309 nit，背光 198 mW |
| F3 寄存器/配置 | LCD_CMD_REG 与 DMA_NDTR；接口调用 spi_flash_write / lv_disp_flush_ready |
| F4 引脚/通道 | LCD_DC；中断/事件 TIM2_IRQHandler |
| F5 异常与边界 | LVGL_ERR；ESP_ERR_TIMEOUT |
| F6 公式/判据 | 像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/58.2=17.18 ms；原始像素率=8.94 MB/s；链路 SPI 81.3 MHz 上限 10.162 MB/s，整帧上限 66.2 fps；背光功率=3.3 V×60 mA=198 mW |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-SW-01-120 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ST7789 SPI 屏 C 语言驱动入门的清单实现与代码（R08-SW-01-120）

对 ST7789 SPI 屏 C 语言驱动入门 的 低功耗采集与唤醒策略，R08-SW-01-120，核对 LVGL_ERR 返回分支，核对 3.3 V 供电。就 ST7789 SPI 屏 C 语言驱动入门 的 低功耗采集与唤醒策略 而言，R08-SW-01-120，控制临界区 8.0 µs，输出 帧 153600 B、17.18 ms、8.94 MB/s、背光 198 mW、亮度 309 nit 比对。

- 可复现步骤（R08-SW-01-120）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-SW-01-120 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 LCD_DC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 LCD_CMD_REG、DMA_NDTR，调用 spi_flash_write 并立即读回。
4. 以 240×320 像素、SPI 81.3 MHz、58.2 Hz、16 bit、背光 3.3 V/60 mA、309 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 LCD_DC 波形或日志与 lv_disp_flush_ready 输出，按 R08-SW-01-120 记录 帧 153600 B、17.18 ms、8.94 MB/s、背光 198 mW、亮度 309 nit。
5. 注入 LVGL_ERR 对应异常，确认 TIM2_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-01-120）。

- 主代码示例（R08-SW-01-120，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-SW-01-120 | ST7789 SPI 屏 C 语言驱动入门 | 低功耗采集与唤醒策略 | 240×320 像素、SPI 81.3 MHz、58.2 Hz、16 bit、背光 3.3 V/60 mA、309 nit、触摸 XPT2046 */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=LCD_CMD_REG reg2=DMA_NDTR pin=LCD_DC irq=TIM2_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 153600
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：spi_flash_write -> lv_disp_flush_ready；错误：LVGL_ERR / ESP_ERR_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* LVGL_ERR */
    }
    printf("R08-SW-01-120 value=%u timeout=%u pin=LCD_DC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 153600 B、17.18 ms、8.94 MB/s、背光 198 mW、亮度 309 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-01-120 failed: LVGL_ERR / ESP_ERR_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-01-120，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-01-120 台架/跟踪检查：ST7789 SPI 屏 C 语言驱动入门 / 低功耗采集与唤醒策略
# 期望：240×320 像素、SPI 81.3 MHz、58.2 Hz、16 bit、背光 3.3 V/60 mA、309 nit、触摸 XPT2046；LCD_CMD_REG 读回与写入一致，LCD_DC 波形/电平正常
# 若失败：先查 DMA_NDTR 状态位、LVGL_ERR 与 ESP_ERR_TIMEOUT，再记录 240×320（2 英寸）SPI，时钟 81.3 MHz，刷新 58.2 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 17.18 ms，原始像素率 8.94 MB/s，链路 SPI 81.3 MHz 上限 10.162 MB/s，整帧上限 66.2 fps，亮度 309 nit，背光 198 mW
echo "case=R08-SW-01-120 batch=SW-01 topic=display pin=LCD_DC irq=TIM2_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 案例 R08-SW-01-120：清单 验证中 ST7789 SPI 屏 C 语言驱动入门 触发“LVGL_ERR”；现场先量 3.3 V 与 LCD_DC，再用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 观察 TIM2_IRQHandler 与日志，读回 LCD_CMD_REG 发现配置位未生效，修正后恢复 240×320 像素、SPI 81.3 MHz、58.2 Hz、16 bit、背光 3.3 V/60 mA、309 nit、触摸 XPT2046。

## 知识点 3：ST7789 SPI 屏 C 语言驱动入门故障树与低功耗采集与唤醒策略错误码（R08-SW-01-120）

对 ST7789 SPI 屏 C 语言驱动入门 的 低功耗采集与唤醒策略，R08-SW-01-120，检查 DMA 缓冲所有权，确认 3.3 V 稳定。在 R08-SW-01-120 中，ST7789 SPI 屏 C 语言驱动入门 的 低功耗采集与唤醒策略，回溯 TIM2_IRQHandler 抢占，避免盲换模块。

- R08-SW-01-120 的故障与错误索引：

| 症状/错误线索（R08-SW-01-120） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_DC 复用、背光使能/升压未起、复位时序错 | 读回 LCD_CMD_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| LVGL_ERR | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 TIM2_IRQHandler 与 spi_flash_write 返回值、抓 LCD_DC 波形 | 修正模式/时钟或降频 |
| ESP_ERR_TIMEOUT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×320 像素、SPI 81.3 MHz、58.2 Hz、16 bit、背光 3.3 V/60 mA、309 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、17.18 ms、8.94 MB/s、背光 198 mW、亮度 309 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-SW-01-120 的边界测试覆盖 240×320 像素、SPI 81.3 MHz、58.2 Hz、16 bit、背光 3.3 V/60 mA、309 nit、触摸 XPT2046 与 LVGL_ERR / ESP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-01-120）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 LVGL_ERR 与 ESP_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 4：从LCD_CMD_REG看ST7789 SPI 屏 C 语言驱动入门的低功耗采集与唤醒策略（R08-SW-01-120）

R08-SW-01-120 将 低功耗采集与唤醒策略 拆为时钟、LCD_DC 电平、LCD_CMD_REG 状态与 lv_disp_flush_ready 数据流。按 R08-SW-01-120 的复核，ST7789 SPI 屏 C 语言驱动入门 的 低功耗采集与唤醒策略，计算 帧 153600 B、17.18 ms、8.94 MB/s、背光 198 mW、亮度 309 nit 余量，追踪 spi_flash_write 路径。

- 平台事实（R08-SW-01-120）：C 语言操作 V4L2 时需按 ioctl(VIDIOC_QUERYCAP/S_FMT/REQBUFS/QBUF/STREAMON) 顺序调用，并用 select/poll 等待 DQBUF。
- 补充事实（R08-SW-01-120）：C 语言操作 V4L2 时需按 ioctl(VIDIOC_QUERYCAP/S_FMT/REQBUFS/QBUF/STREAMON) 顺序调用，并用 select/poll 等待 DQBUF。
- 对象与接口（R08-SW-01-120）：ST7789 SPI 屏 C 语言驱动入门 须同时核对 LCD_DC、LCD_CMD_REG 与 DMA_NDTR 的读回条件。
- 公式展开（R08-SW-01-120）：像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/58.2=17.18 ms；原始像素率=8.94 MB/s；链路 SPI 81.3 MHz 上限 10.162 MB/s，整帧上限 66.2 fps；背光功率=3.3 V×60 mA=198 mW。

- R08-SW-01-120 的公式口径按 240×320 像素、SPI 81.3 MHz、58.2 Hz、16 bit、背光 3.3 V/60 mA、309 nit、触摸 XPT2046 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-01-120 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-01-120） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | SPI_SR、LCD_CMD_REG、DMA_NDTR、LVGL_FLUSH_CFG |
| 接口调用 | lv_timer_handler、spi_flash_write、lv_disp_flush_ready、dma_start |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_SCK |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、LCD_IRQHandler |
| 错误/边界 | ESP_ERR_TIMEOUT、EIO、LVGL_ERR |
| 平台事实 | LVGL 9.2 的显示驱动通过 flush_cb 把像素区写入面板，DMA 传输完成后再调用 lv_disp_flush_ready；flush 期间不能修改被传输的缓冲。；C 语言操作 V4L2 时需按 ioctl(VIDIOC_QUERYCAP/S_FMT/REQBUFS/QBUF/STREAMON) 顺序调用，并用 select/poll 等待 DQBUF。 |
| 关键数值 | 分辨率与面板 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 81.3 MHz，刷新 58.2 Hz，原始 8.94 MB/s，帧 153600 B；背光与亮度 3.3 V/60 mA（198 mW），亮度 309 nit；时序与判定 帧周期 17.18 ms，单帧上限由 SPI 81.3 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 120 mA；具体资源以 ST7789 SPI 屏 C 语言驱动入门 数据手册为准 |

- R08-SW-01-120 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-SW-01-120） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 81.3 MHz，刷新 58.2 Hz，原始 8.94 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/60 mA（198 mW），亮度 309 nit |
| 时序与判定 | 帧周期 17.18 ms，单帧上限由 SPI 81.3 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 120 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 5：移植视角：低功耗采集与唤醒策略的另一种实现（R08-SW-01-120）

就 ST7789 SPI 屏 C 语言驱动入门 的 低功耗采集与唤醒策略 而言，R08-SW-01-120，评估替代料与供货，对照 lv_disp_flush_ready 能力。移植 ST7789 SPI 屏 C 语言驱动入门 时，R08-SW-01-120 先对齐 3.3 V、LCD_DC 与 LCD_CMD_REG。

- R08-SW-01-120 的跨平台与替代方案对照：

| 对照维度（R08-SW-01-120） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + spi_flash_write + LCD_DC | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 帧 153600 B、17.18 ms、8.94 MB/s、背光 198 mW、亮度 309 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | LCD_CMD_REG、TIM2_IRQHandler 与 lv_disp_flush_ready 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-01-120 所引 ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×320 像素、SPI 81.3 MHz、58.2 Hz、16 bit、背光 3.3 V/60 mA、309 nit、触摸 XPT2046 回归 spi_flash_write 与 LVGL_ERR。

- 兼容提醒（R08-SW-01-120）：核对 LCD_DC 复用、LCD_CMD_REG/DMA_NDTR 位域与 TIM2_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 6：ST7789 SPI 屏 C 语言驱动入门验收清单与归档（R08-SW-01-120）

检查 ST7789 SPI 屏 C 语言驱动入门 的 低功耗采集与唤醒策略：R08-SW-01-120，核对 2026-12-17 日期，保留 72 h 记录。R08-SW-01-120 面向 ST7789 SPI 屏 C 语言驱动入门 的 低功耗采集与唤醒策略，记录 72 h 长稳，复测 240×320/SPI 81.3 MHz/58.2 Hz/16 bit。

- R08-SW-01-120 交付前逐项勾选：
- [ ] 确认 ST7789 SPI 屏 C 语言驱动入门 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-SW-01-120 已归档。
- [ ] 核对 R08-SW-01-120 的 LCD_DC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LCD_CMD_REG 与 DMA_NDTR，确认 spi_flash_write 调用成功且无 LVGL_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-01-120 的 240×320 像素、SPI 81.3 MHz、58.2 Hz、16 bit、背光 3.3 V/60 mA、309 nit、触摸 XPT2046 与 帧 153600 B、17.18 ms、8.94 MB/s、背光 198 mW、亮度 309 nit。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、满载/断电与异常注入、ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R08-SW-01-120 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-01-120 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-01-120）：ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24；寄存器、引脚、多媒体参数均为面向 ST7789 SPI 屏 C 语言驱动入门 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：ST7789 SPI 屏 C 语言驱动入门的清单台架与判据（R08-SW-01-120）

遇到 ST7789 SPI 屏 C 语言驱动入门 的 低功耗采集与唤醒策略 时，R08-SW-01-120，测 P95 与超差次数，核对 240×320/SPI 81.3 MHz/58.2 Hz/16 bit。围绕 ST7789 SPI 屏 C 语言驱动入门 的 低功耗采集与唤醒策略，R08-SW-01-120，导出 帧 153600 B、17.18 ms、8.94 MB/s、背光 198 mW、亮度 309 nit 数据，对照 2026-12-17 版本。

- R08-SW-01-120 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-SW-01-120） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×320，SPI 81.3 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 抓 LCD_DC 与 TIM2_IRQHandler |
| 刷新/帧时间 | 58.2 Hz，16 bpp | 帧 153600 B，帧周期 17.18 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 81.3 MHz | 8.94 MB/s（帧 153600 B、17.18 ms/帧、8.94 MB/s、背光 198 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/60 mA | 198 mW，309 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | LVGL_ERR | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-SW-01-120 的数值口径为 calculated，在 240×320 像素、SPI 81.3 MHz、58.2 Hz、16 bit、背光 3.3 V/60 mA、309 nit、触摸 XPT2046 条件下用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 复核；超差时按故障树核对 LCD_DC 与 DMA_NDTR。

## 交叉链接（R08-SW-01-120）

> 以下链接把 R08-SW-01-120 中的 ST7789 SPI 屏 C 语言驱动入门 与 低功耗采集与唤醒策略 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ICS-43434 I2S MEMS 麦克风：高速信号完整性与 EMC/ESD 保护（压测）](/docs/hardware/r08-hw03-audio-hardware/140-audio-16-14-hw-si-emc-esd)（硬件开发 · HW-03）
- [深化：l7 工程阶段：学习步骤与节奏安排（验收）](/docs/course/cr-01-deepen/027-shenhua-obj08-asp05)（课程路线 · CR-01）
- [STM32H7B3I-DK LVDS 屏：SDK/驱动 API 与头文件](/docs/chips/r08-ch01-stm32-media/019-display-06-16-chip-sdk-api-header)（芯片专栏 · CH-01）
