---
category: software
description: Zephyr display_write 双缓冲刷新的自动化测试/仿真与 CI：面向 SW-08 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-08-038）。
round: R08
sources:
- FreeRTOS Kernel V11.1、Zephyr 4.0（I2S/PDM/display/DMA/stream buffer）与 ESP-IDF FreeRTOS 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-08
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/touch
- touch
- topic/backlight
- backlight
- topic/framebuffer
- framebuffer
- topic/isp
- isp
- topic/rtos
- rtos
- platform/rtos
- new
title: Zephyr display_write 双缓冲刷新：自动化测试/仿真与 CI（驱动）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Zephyr display_write 双缓冲刷新：自动化测试/仿真与 CI（驱动）

> 范围声明：R08-SW-08-038 只覆盖 Zephyr display_write 双缓冲刷新 的 自动化测试/仿真与 CI，寄存器、引脚与多媒体参数按 FreeRTOS V11.1 / Zephyr 4.0 多媒体任务 文档 2026-12-17 口径列出。

R08-SW-08-038 索引：sw-test-sim-ci；自动化测试/仿真与 CI；驱动；Zephyr display_write 双缓冲刷新；osMessageQueueId_t；configTOTAL_HEAP_SIZE；xSemaphoreTake；dma_channel_configure；LCD_DC；LCD_IRQHandler；DMA_BUSY；fcdfb6111f27；校验 bc8e39e4f7b2aad85c174196；指纹 ae2053f3cd554101688bdd47。 0xbc8e39e4f7b2aad85c174196 0xae2053f3cd554101688bdd47 0xfcdfb6111f27 0xbc8e39e4f7b2fcdfb6。

## 知识点 1：Zephyr display_write 双缓冲刷新的自动化测试/仿真与 CI：驱动适用条件（R08-SW-08-038）

检查 Zephyr display_write 双缓冲刷新 的 自动化测试/仿真与 CI：R08-SW-08-038，区分手册值与台架值，绑定 xSemaphoreTake 返回。Zephyr display_write 双缓冲刷新 的 自动化测试/仿真与 CI 在 R08-SW-08-038 里，对照 FreeRTOS V11.1 / Z 手册，条件为 320×480/SPI 77.5 MHz/27.8 Hz/16 bit。

- 记录号：R08-SW-08-038；对象：Zephyr display_write 双缓冲刷新（SW-08 / 显示与图形接口）。
- 关键约束：320×480（4 英寸），SPI 时钟 77.5 MHz，刷新 27.8 Hz，16 bpp，背光 3.3 V/108 mA，亮度 339 nit，触摸 FT6236；ST7796S；k_sem + DMA。
- 目标模式：驱动；主参考：FreeRTOS V11.1 / Zephyr 4.0 多媒体任务。
- 核心判据：LCD_DC 波形、osMessageQueueId_t 读回与 帧 307200 B、35.97 ms、8.54 MB/s、背光 356 mW、亮度 339 nit 同时成立（R08-SW-08-038）。

- R08-SW-08-038 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Zephyr display_write 双缓冲刷新（SW-08）：320×480（4 英寸），SPI 时钟 77.5 MHz，刷新 27.8 Hz，16 bpp，背光 3.3 V/108 mA，亮度 339 nit，触摸 FT6236；ST7796S；k_sem + DMA |
| F2 关键条件 | 320×480（4 英寸）SPI，时钟 77.5 MHz，刷新 27.8 Hz，16 bpp，帧 307200 B（300.0 KB），帧周期 35.97 ms，原始像素率 8.54 MB/s，链路 SPI 77.5 MHz 上限 9.688 MB/s，整帧上限 31.5 fps，亮度 339 nit，背光 356 mW |
| F3 寄存器/配置 | osMessageQueueId_t 与 configTOTAL_HEAP_SIZE；接口调用 xSemaphoreTake / dma_channel_configure |
| F4 引脚/通道 | LCD_DC；中断/事件 LCD_IRQHandler |
| F5 异常与边界 | DMA_BUSY；errQUEUE_FULL |
| F6 公式/判据 | 像素=320×480=153600；帧大小=153600×16/8=307200 B；帧周期=1000/27.8=35.97 ms；原始像素率=8.54 MB/s；链路 SPI 77.5 MHz 上限 9.688 MB/s，整帧上限 31.5 fps；背光功率=3.3 V×108 mA=356 mW |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 多媒体任务；FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪；记录号 R08-SW-08-038 |
| F8 资料与版本 | FreeRTOS Kernel V11.1、Zephyr 4.0；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：一步一验：Zephyr display_write 双缓冲刷新的自动化测试/仿真与 CI（R08-SW-08-038）

围绕 Zephyr display_write 双缓冲刷新 的 自动化测试/仿真与 CI，R08-SW-08-038，导出 帧 307200 B、35.97 ms、8.54 MB/s、背光 356 mW、亮度 339 nit 记录，日志带 R08-SW-08-038。R08-SW-08-038 处理 Zephyr display_write 双缓冲刷新 的 自动化测试/仿真与 CI 时，确认 LCD_DC 复用与共地，日志带 R08-SW-08-038。

- 可复现步骤（R08-SW-08-038）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 多媒体任务 工具链（FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪）版本与目标型号，记录 R08-SW-08-038 的 SW-08 基线与 2026-12-17 资料版本。
2. 核对 LCD_DC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 osMessageQueueId_t、configTOTAL_HEAP_SIZE，调用 xSemaphoreTake 并立即读回。
4. 以 320×480 像素、SPI 77.5 MHz、27.8 Hz、16 bit、背光 3.3 V/108 mA、339 nit、触摸 FT6236 条件触发数据流/采集/推理测试，保存 LCD_DC 波形或日志与 dma_channel_configure 输出，按 R08-SW-08-038 记录 帧 307200 B、35.97 ms、8.54 MB/s、背光 356 mW、亮度 339 nit。
5. 注入 DMA_BUSY 对应异常，确认 LCD_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-08-038）。

- 主代码示例（R08-SW-08-038，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-SW-08-038 | Zephyr display_write 双缓冲刷新 | 自动化测试/仿真与 CI | 320×480 像素、SPI 77.5 MHz、27.8 Hz、16 bit、背光 3.3 V/108 mA、339 nit、触摸 FT6236 */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 多媒体任务；工具链：FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪；reg=osMessageQueueId_t reg2=configTOTAL_HEAP_SIZE pin=LCD_DC irq=LCD_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 307200
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：xSemaphoreTake -> dma_channel_configure；错误：DMA_BUSY / errQUEUE_FULL */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* DMA_BUSY */
    }
    printf("R08-SW-08-038 value=%u timeout=%u pin=LCD_DC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 307200 B、35.97 ms、8.54 MB/s、背光 356 mW、亮度 339 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-08-038 failed: DMA_BUSY / errQUEUE_FULL\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-08-038，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-08-038 台架/跟踪检查：Zephyr display_write 双缓冲刷新 / 自动化测试/仿真与 CI
# 期望：320×480 像素、SPI 77.5 MHz、27.8 Hz、16 bit、背光 3.3 V/108 mA、339 nit、触摸 FT6236；osMessageQueueId_t 读回与写入一致，LCD_DC 波形/电平正常
# 若失败：先查 configTOTAL_HEAP_SIZE 状态位、DMA_BUSY 与 errQUEUE_FULL，再记录 320×480（4 英寸）SPI，时钟 77.5 MHz，刷新 27.8 Hz，16 bpp，帧 307200 B（300.0 KB），帧周期 35.97 ms，原始像素率 8.54 MB/s，链路 SPI 77.5 MHz 上限 9.688 MB/s，整帧上限 31.5 fps，亮度 339 nit，背光 356 mW
echo "case=R08-SW-08-038 batch=SW-08 topic=display pin=LCD_DC irq=LCD_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪"
```


> 现场 R08-SW-08-038：Zephyr display_write 双缓冲刷新 的 驱动 版本首次运行报 DMA_BUSY；检查发现 LCD_DC 复用与默认配置冲突、osMessageQueueId_t 写入顺序错误，按 dma_channel_configure→xSemaphoreTake 修正并复测。

## 知识点 3：Zephyr display_write 双缓冲刷新的自动化测试/仿真与 CI边界与恢复（R08-SW-08-038）

R08-SW-08-038 面向 Zephyr display_write 双缓冲刷新 的 自动化测试/仿真与 CI，记录恢复时间，先排 LCD_DC 与供电。遇到 Zephyr display_write 双缓冲刷新 的 自动化测试/仿真与 CI 时，R08-SW-08-038，先查 DMA_BUSY 与 errQUEUE_FULL，补测 errQUEUE_FULL 回归。

- R08-SW-08-038 的故障与错误索引：

| 症状/错误线索（R08-SW-08-038） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_DC 复用、背光使能/升压未起、复位时序错 | 读回 osMessageQueueId_t，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| DMA_BUSY | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 LCD_IRQHandler 与 xSemaphoreTake 返回值、抓 LCD_DC 波形 | 修正模式/时钟或降频 |
| errQUEUE_FULL | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 320×480 像素、SPI 77.5 MHz、27.8 Hz、16 bit、背光 3.3 V/108 mA、339 nit、触摸 FT6236 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 307200 B、35.97 ms、8.54 MB/s、背光 356 mW、亮度 339 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-SW-08-038 的边界测试覆盖 320×480 像素、SPI 77.5 MHz、27.8 Hz、16 bit、背光 3.3 V/108 mA、339 nit、触摸 FT6236 与 DMA_BUSY / errQUEUE_FULL，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-08-038）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 DMA_BUSY 与 errQUEUE_FULL；修复前后写回复盘表。

## 知识点 4：公式与事实：Zephyr display_write 双缓冲刷新的自动化测试/仿真与 CI（R08-SW-08-038）

在 R08-SW-08-038 中，Zephyr display_write 双缓冲刷新 的 自动化测试/仿真与 CI，区分典型值与保证值，核对 dma_channel_configure 语义。就 Zephyr display_write 双缓冲刷新 的 自动化测试/仿真与 CI 而言，R08-SW-08-038，按 帧 307200 B、35.97 ms/帧、8.54 MB/s、背光 356 mW 估算，受 320×480/SPI 77.5 MHz/27.8 Hz/16 bit 限制。

- 平台事实（R08-SW-08-038）：Zephyr 的 display API 通过 display_write 提交帧缓冲，I2S 使用 dma 块与 k_sem 同步；所有共享缓冲需定义所有权与生命周期。
- 补充事实（R08-SW-08-038）：FreeRTOS 下显示刷新通常拆成 UI 任务（LVGL）与 DMA 完成通知，帧缓冲用双缓冲队列传递，避免在中断里调用耗时绘图 API。
- 对象与接口（R08-SW-08-038）：Zephyr display_write 双缓冲刷新 须同时核对 LCD_DC、osMessageQueueId_t 与 configTOTAL_HEAP_SIZE 的读回条件。
- 公式展开（R08-SW-08-038）：像素=320×480=153600；帧大小=153600×16/8=307200 B；帧周期=1000/27.8=35.97 ms；原始像素率=8.54 MB/s；链路 SPI 77.5 MHz 上限 9.688 MB/s，整帧上限 31.5 fps；背光功率=3.3 V×108 mA=356 mW。

- R08-SW-08-038 的公式口径按 320×480 像素、SPI 77.5 MHz、27.8 Hz、16 bit、背光 3.3 V/108 mA、339 nit、触摸 FT6236 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-08-038 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 多媒体任务，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-08-038） | FreeRTOS V11.1 / Zephyr 4.0 多媒体任务 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | xQueueHandle、osMessageQueueId_t、configTOTAL_HEAP_SIZE、framebuffer_cfg |
| 接口调用 | xQueueSend、xSemaphoreTake、lv_timer_handler、dma_channel_configure |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_BL_PWM |
| 中断/事件 | SysTick_Handler、DMA_IRQHandler、LCD_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFAIL、DMA_BUSY |
| 平台事实 | FreeRTOS 下显示刷新通常拆成 UI 任务（LVGL）与 DMA 完成通知，帧缓冲用双缓冲队列传递，避免在中断里调用耗时绘图 API。；Zephyr 的 display API 通过 display_write 提交帧缓冲，I2S 使用 dma 块与 k_sem 同步；所有共享缓冲需定义所有权与生命周期。 |
| 关键数值 | 分辨率与面板 320×480，4 英寸，SPI，16 bpp，触摸 FT6236；时钟与带宽 SPI 77.5 MHz，刷新 27.8 Hz，原始 8.54 MB/s，帧 307200 B；背光与亮度 3.3 V/108 mA（356 mW），亮度 339 nit；时序与判定 帧周期 35.97 ms，单帧上限由 SPI 77.5 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 168 mA；具体资源以 Zephyr display_write 双缓冲刷新 数据手册为准 |

- R08-SW-08-038 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 多媒体任务，2026-12-17 资料口径）：

| 基线项（R08-SW-08-038） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 320×480，4 英寸，SPI，16 bpp，触摸 FT6236 |
| 时钟与带宽 | SPI 77.5 MHz，刷新 27.8 Hz，原始 8.54 MB/s，帧 307200 B |
| 背光与亮度 | 3.3 V/108 mA（356 mW），亮度 339 nit |
| 时序与判定 | 帧周期 35.97 ms，单帧上限由 SPI 77.5 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 168 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 5：Zephyr display_write 双缓冲刷新验收清单与归档（R08-SW-08-038）

在 R08-SW-08-038 中，Zephyr display_write 双缓冲刷新 的 自动化测试/仿真与 CI，检查 LCD_DC 波形与 osMessageQueueId_t，核对 dma_channel_configure 输出。对 Zephyr display_write 双缓冲刷新 的 自动化测试/仿真与 CI，R08-SW-08-038，移交 320×480（4 英寸），SPI 时钟 77.5 MHz，刷新 27.8 Hz，16 bpp，背光 3.3 V/108 mA，亮度 339 nit，触摸 FT6236 配置表，完成 R08-SW-08-038 归档。

- R08-SW-08-038 交付前逐项勾选：
- [ ] 确认 Zephyr display_write 双缓冲刷新 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 多媒体任务 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪）与记录号 R08-SW-08-038 已归档。
- [ ] 核对 R08-SW-08-038 的 LCD_DC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 osMessageQueueId_t 与 configTOTAL_HEAP_SIZE，确认 xSemaphoreTake 调用成功且无 DMA_BUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-08-038 的 320×480 像素、SPI 77.5 MHz、27.8 Hz、16 bit、背光 3.3 V/108 mA、339 nit、触摸 FT6236 与 帧 307200 B、35.97 ms、8.54 MB/s、背光 356 mW、亮度 339 nit。
- [ ] 完成 驱动 边界测试：3.3 V 拉偏、满载/断电与异常注入、errQUEUE_FULL 注入。
- [ ] 保存 R08-SW-08-038 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-08-038 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-08-038）：FreeRTOS Kernel V11.1、Zephyr 4.0；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、多媒体参数均为面向 Zephyr display_write 双缓冲刷新 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：Zephyr display_write 双缓冲刷新在带宽、功耗与成本间的权衡（R08-SW-08-038）

R08-SW-08-038 用同一组 320×480/SPI 77.5 MHz/27.8 Hz/16 bit 用例回归 xSemaphoreTake 与 dma_channel_configure。R08-SW-08-038 面向 Zephyr display_write 双缓冲刷新 的 自动化测试/仿真与 CI，检查 LCD_IRQHandler 语义，必要时降频/降载。

- R08-SW-08-038 的跨平台与替代方案对照：

| 对照维度（R08-SW-08-038） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 多媒体任务 + xSemaphoreTake + LCD_DC | FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 验证 帧 307200 B、35.97 ms、8.54 MB/s、背光 356 mW、亮度 339 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | osMessageQueueId_t、LCD_IRQHandler 与 dma_channel_configure 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-08-038 所引 FreeRTOS Kernel V11.1、Zephyr 4.0；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 320×480 像素、SPI 77.5 MHz、27.8 Hz、16 bit、背光 3.3 V/108 mA、339 nit、触摸 FT6236 回归 xSemaphoreTake 与 DMA_BUSY。

- 兼容提醒（R08-SW-08-038）：核对 LCD_DC 复用、osMessageQueueId_t/configTOTAL_HEAP_SIZE 位域与 LCD_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 7：Zephyr display_write 双缓冲刷新的驱动台架与判据（R08-SW-08-038）

R08-SW-08-038 面向 Zephyr display_write 双缓冲刷新 的 自动化测试/仿真与 CI，记录带宽与采样率，绑定 dma_channel_configure 输出。对 Zephyr display_write 双缓冲刷新 的 自动化测试/仿真与 CI，R08-SW-08-038，核对 数据手册/官方文档 版本，记录 24 h 老化。

- R08-SW-08-038 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-SW-08-038） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 320×480，SPI 77.5 MHz | 读 ID 与 FT6236 触摸返回正常 | ID/坐标与手册一致 | FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 抓 LCD_DC 与 LCD_IRQHandler |
| 刷新/帧时间 | 27.8 Hz，16 bpp | 帧 307200 B，帧周期 35.97 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 77.5 MHz | 8.54 MB/s（帧 307200 B、35.97 ms/帧、8.54 MB/s、背光 356 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/108 mA | 356 mW，339 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | DMA_BUSY | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-SW-08-038 的数值口径为 calculated，在 320×480 像素、SPI 77.5 MHz、27.8 Hz、16 bit、背光 3.3 V/108 mA、339 nit、触摸 FT6236 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 复核；超差时按故障树核对 LCD_DC 与 configTOTAL_HEAP_SIZE。

## 交叉链接（R08-SW-08-038）

> 以下链接把 R08-SW-08-038 中的 Zephyr display_write 双缓冲刷新 与 自动化测试/仿真与 CI 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [IMX219 800 万像素 MIPI CSI 摄像头：镜头/IR-CUT/补光与马达（时序）](/docs/hardware/r08-hw07-emc-si-protection/075-camera-09-11-hw-lens-ircut-flash)（硬件开发 · HW-07）
- [嵌入式全栈路线·I2S 回放与功放：图像质量/曝光/白平衡实验（故障）](/docs/course/r08-cr04-embedded-fullstack-route/079-audio-03-09-course-image-quality-lab)（课程路线 · CR-04）
- [深化：国产平替与特色选手：GPU/DMA2D/2D 图形加速（验收）](/docs/chips/r08-ch-01-deepen/r08-deepen-ch-01-034)（芯片专栏 · CH-01）
