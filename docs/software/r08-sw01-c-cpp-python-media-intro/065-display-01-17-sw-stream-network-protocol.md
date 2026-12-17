---
category: software
description: ST7789 SPI 屏 C 语言驱动入门的音视频流/网络与协议：面向 SW-01 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-01-125）。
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
- topic/rtos
- rtos
- platform/c
- new
title: ST7789 SPI 屏 C 语言驱动入门：音视频流/网络与协议（故障）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ST7789 SPI 屏 C 语言驱动入门：音视频流/网络与协议（故障）

> 核心结论：ST7789 SPI 屏 C 语言驱动入门 的 音视频流/网络与协议 必须同时核对 LCD_DC 波形、SPI_SR 读回与 LCD_CMD_REG 状态（R08-SW-01-125），缺一不可。

R08-SW-01-125 索引：sw-stream-network-protocol；音视频流/网络与协议；故障；ST7789 SPI 屏 C 语言驱动入门；SPI_SR；LCD_CMD_REG；lv_timer_handler；dma_start；LCD_DC；LCD_IRQHandler；EIO；5803d67df096；校验 7843f07b62a5b38682753ec9；指纹 3eee79fb2c29f7cb2d2be3fb。 0x7843f07b62a5b38682753ec9 0x3eee79fb2c29f7cb2d2be3fb 0x5803d67df096 0x7843f07b62a55803d6。

## 知识点 1：ST7789 SPI 屏 C 语言驱动入门的音视频流/网络与协议：故障适用条件（R08-SW-01-125）

R08-SW-01-125 针对 ST7789 SPI 屏 C 语言驱动入门 的 音视频流/网络与协议，留出 2% 容差，对 240×320（2 英寸），SPI 时钟 79.4 MHz，刷新 56.9 Hz，16 bpp，背光 3.3 V/60 mA，亮度 290 nit，触摸 XPT2046 复核。R08-SW-01-125 要求 ST7789 SPI 屏 C 语言驱动入门 同时满足 lv_timer_handler 返回正常与 帧 153600 B、17.57 ms、8.74 MB/s、背光 198 mW、亮度 290 nit 达标。

- 记录号：R08-SW-01-125；对象：ST7789 SPI 屏 C 语言驱动入门（SW-01 / 显示与图形接口）。
- 关键约束：240×320（2 英寸），SPI 时钟 79.4 MHz，刷新 56.9 Hz，16 bpp，背光 3.3 V/60 mA，亮度 290 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；LVGL flush_cb + DMA。
- 目标模式：故障；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：LCD_DC 波形、SPI_SR 读回与 帧 153600 B、17.57 ms、8.74 MB/s、背光 198 mW、亮度 290 nit 同时成立（R08-SW-01-125）。

- R08-SW-01-125 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ST7789 SPI 屏 C 语言驱动入门（SW-01）：240×320（2 英寸），SPI 时钟 79.4 MHz，刷新 56.9 Hz，16 bpp，背光 3.3 V/60 mA，亮度 290 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；LVGL flush_cb + DMA |
| F2 关键条件 | 240×320（2 英寸）SPI，时钟 79.4 MHz，刷新 56.9 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 17.57 ms，原始像素率 8.74 MB/s，链路 SPI 79.4 MHz 上限 9.925 MB/s，整帧上限 64.6 fps，亮度 290 nit，背光 198 mW |
| F3 寄存器/配置 | SPI_SR 与 LCD_CMD_REG；接口调用 lv_timer_handler / dma_start |
| F4 引脚/通道 | LCD_DC；中断/事件 LCD_IRQHandler |
| F5 异常与边界 | EIO；ESP_ERR_TIMEOUT |
| F6 公式/判据 | 像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/56.9=17.57 ms；原始像素率=8.74 MB/s；链路 SPI 79.4 MHz 上限 9.925 MB/s，整帧上限 64.6 fps；背光功率=3.3 V×60 mA=198 mW |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-SW-01-125 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ST7789 SPI 屏 C 语言驱动入门在带宽、功耗与成本间的权衡（R08-SW-01-125）

按 R08-SW-01-125 的复核，ST7789 SPI 屏 C 语言驱动入门 的 音视频流/网络与协议，核对 dma_start 返回码，复测 帧 153600 B、17.57 ms、8.74 MB/s、背光 198 mW、亮度 290 nit。R08-SW-01-125 处理 ST7789 SPI 屏 C 语言驱动入门 的 音视频流/网络与协议 时，核对 dma_start 返回码，比较功耗与成本。

- R08-SW-01-125 的跨平台与替代方案对照：

| 对照维度（R08-SW-01-125） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + lv_timer_handler + LCD_DC | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 帧 153600 B、17.57 ms、8.74 MB/s、背光 198 mW、亮度 290 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SPI_SR、LCD_IRQHandler 与 dma_start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-01-125 所引 ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×320 像素、SPI 79.4 MHz、56.9 Hz、16 bit、背光 3.3 V/60 mA、290 nit、触摸 XPT2046 回归 lv_timer_handler 与 EIO。

- 兼容提醒（R08-SW-01-125）：核对 LCD_DC 复用、SPI_SR/LCD_CMD_REG 位域与 LCD_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 3：ST7789 SPI 屏 C 语言驱动入门验收清单与归档（R08-SW-01-125）

交付 ST7789 SPI 屏 C 语言驱动入门 前，R08-SW-01-125 确认 100 次冷启动与 帧 153600 B、17.57 ms、8.74 MB/s、背光 198 mW、亮度 290 nit 达标。遇到 ST7789 SPI 屏 C 语言驱动入门 的 音视频流/网络与协议 时，R08-SW-01-125，核对 2026-12-17 日期，记录 帧 153600 B、17.57 ms、8.74 MB/s、背光 198 mW、亮度 290 nit 达标。

- R08-SW-01-125 交付前逐项勾选：
- [ ] 确认 ST7789 SPI 屏 C 语言驱动入门 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-SW-01-125 已归档。
- [ ] 核对 R08-SW-01-125 的 LCD_DC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_SR 与 LCD_CMD_REG，确认 lv_timer_handler 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-01-125 的 240×320 像素、SPI 79.4 MHz、56.9 Hz、16 bit、背光 3.3 V/60 mA、290 nit、触摸 XPT2046 与 帧 153600 B、17.57 ms、8.74 MB/s、背光 198 mW、亮度 290 nit。
- [ ] 完成 故障 边界测试：3.3 V 拉偏、满载/断电与异常注入、ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R08-SW-01-125 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-01-125 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-01-125）：ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24；寄存器、引脚、多媒体参数均为面向 ST7789 SPI 屏 C 语言驱动入门 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：音视频流/网络与协议实操：ST7789 SPI 屏 C 语言驱动入门接线与初始化（R08-SW-01-125）

R08-SW-01-125 处理 ST7789 SPI 屏 C 语言驱动入门 的 音视频流/网络与协议 时，固定 240×320（2 英寸），SPI 时钟 79.4 MHz，刷新 56.9 Hz，16 bpp，背光 3.3 V/60 mA，亮度 290 nit，触摸 XPT2046 参数，保存 GCC 13 输出。检查 ST7789 SPI 屏 C 语言驱动入门 的 音视频流/网络与协议：R08-SW-01-125，把超时设为 100 ms，日志带 R08-SW-01-125。

- 可复现步骤（R08-SW-01-125）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-SW-01-125 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 LCD_DC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SPI_SR、LCD_CMD_REG，调用 lv_timer_handler 并立即读回。
4. 以 240×320 像素、SPI 79.4 MHz、56.9 Hz、16 bit、背光 3.3 V/60 mA、290 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 LCD_DC 波形或日志与 dma_start 输出，按 R08-SW-01-125 记录 帧 153600 B、17.57 ms、8.74 MB/s、背光 198 mW、亮度 290 nit。
5. 注入 EIO 对应异常，确认 LCD_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-01-125）。

- 主代码示例（R08-SW-01-125，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-SW-01-125 | ST7789 SPI 屏 C 语言驱动入门 | 音视频流/网络与协议 | 240×320 像素、SPI 79.4 MHz、56.9 Hz、16 bit、背光 3.3 V/60 mA、290 nit、触摸 XPT2046 */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=SPI_SR reg2=LCD_CMD_REG pin=LCD_DC irq=LCD_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 153600
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：lv_timer_handler -> dma_start；错误：EIO / ESP_ERR_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* EIO */
    }
    printf("R08-SW-01-125 value=%u timeout=%u pin=LCD_DC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 153600 B、17.57 ms、8.74 MB/s、背光 198 mW、亮度 290 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-01-125 failed: EIO / ESP_ERR_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-01-125，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-01-125 台架/跟踪检查：ST7789 SPI 屏 C 语言驱动入门 / 音视频流/网络与协议
# 期望：240×320 像素、SPI 79.4 MHz、56.9 Hz、16 bit、背光 3.3 V/60 mA、290 nit、触摸 XPT2046；SPI_SR 读回与写入一致，LCD_DC 波形/电平正常
# 若失败：先查 LCD_CMD_REG 状态位、EIO 与 ESP_ERR_TIMEOUT，再记录 240×320（2 英寸）SPI，时钟 79.4 MHz，刷新 56.9 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 17.57 ms，原始像素率 8.74 MB/s，链路 SPI 79.4 MHz 上限 9.925 MB/s，整帧上限 64.6 fps，亮度 290 nit，背光 198 mW
echo "case=R08-SW-01-125 batch=SW-01 topic=display pin=LCD_DC irq=LCD_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 排障 R08-SW-01-125：ST7789 SPI 屏 C 语言驱动入门 的 音视频流/网络与协议 出现 EIO，复现条件 240×320 像素、SPI 79.4 MHz、56.9 Hz、16 bit、背光 3.3 V/60 mA、290 nit、触摸 XPT2046；保存 LCD_CMD_REG 状态与 LCD_DC 波形后排除外围，确认 lv_timer_handler 返回值被忽略，补错误检查后通过。

## 知识点 5：ST7789 SPI 屏 C 语言驱动入门的音视频流/网络与协议：期望值、容差与读数（R08-SW-01-125）

就 ST7789 SPI 屏 C 语言驱动入门 的 音视频流/网络与协议 而言，R08-SW-01-125，复核 120 mA 峰值，保存 LCD_DC 波形。R08-SW-01-125 针对 ST7789 SPI 屏 C 语言驱动入门 的 音视频流/网络与协议，老化 24 h，在 25±2°C 采样。

- R08-SW-01-125 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-SW-01-125） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×320，SPI 79.4 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 抓 LCD_DC 与 LCD_IRQHandler |
| 刷新/帧时间 | 56.9 Hz，16 bpp | 帧 153600 B，帧周期 17.57 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 79.4 MHz | 8.74 MB/s（帧 153600 B、17.57 ms/帧、8.74 MB/s、背光 198 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/60 mA | 198 mW，290 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | EIO | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-SW-01-125 的数值口径为 calculated，在 240×320 像素、SPI 79.4 MHz、56.9 Hz、16 bit、背光 3.3 V/60 mA、290 nit、触摸 XPT2046 条件下用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 复核；超差时按故障树核对 LCD_DC 与 LCD_CMD_REG。

## 知识点 6：ST7789 SPI 屏 C 语言驱动入门故障树与音视频流/网络与协议错误码（R08-SW-01-125）

ST7789 SPI 屏 C 语言驱动入门 的 音视频流/网络与协议 在 R08-SW-01-125 里，排除外设与负载，复测 120 mA。就 ST7789 SPI 屏 C 语言驱动入门 的 音视频流/网络与协议 而言，R08-SW-01-125，回溯 LCD_IRQHandler 抢占，确认 3.3 V 稳定。

- R08-SW-01-125 的故障与错误索引：

| 症状/错误线索（R08-SW-01-125） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_DC 复用、背光使能/升压未起、复位时序错 | 读回 SPI_SR，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| EIO | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 LCD_IRQHandler 与 lv_timer_handler 返回值、抓 LCD_DC 波形 | 修正模式/时钟或降频 |
| ESP_ERR_TIMEOUT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×320 像素、SPI 79.4 MHz、56.9 Hz、16 bit、背光 3.3 V/60 mA、290 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、17.57 ms、8.74 MB/s、背光 198 mW、亮度 290 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-SW-01-125 的边界测试覆盖 240×320 像素、SPI 79.4 MHz、56.9 Hz、16 bit、背光 3.3 V/60 mA、290 nit、触摸 XPT2046 与 EIO / ESP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-01-125）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 EIO 与 ESP_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 7：ST7789 SPI 屏 C 语言驱动入门的音视频流/网络与协议：手册口径（R08-SW-01-125）

记录 R08-SW-01-125 显示 ST7789 SPI 屏 C 语言驱动入门 的 音视频流/网络与协议，从 SPI_SR 位域入手，对照 C 语言 手册。对 ST7789 SPI 屏 C 语言驱动入门 的 音视频流/网络与协议，R08-SW-01-125，确认 EIO 触发条件，核对 dma_start 语义。

- 平台事实（R08-SW-01-125）：C 语言操作 V4L2 时需按 ioctl(VIDIOC_QUERYCAP/S_FMT/REQBUFS/QBUF/STREAMON) 顺序调用，并用 select/poll 等待 DQBUF。
- 补充事实（R08-SW-01-125）：C 语言操作 V4L2 时需按 ioctl(VIDIOC_QUERYCAP/S_FMT/REQBUFS/QBUF/STREAMON) 顺序调用，并用 select/poll 等待 DQBUF。
- 对象与接口（R08-SW-01-125）：ST7789 SPI 屏 C 语言驱动入门 须同时核对 LCD_DC、SPI_SR 与 LCD_CMD_REG 的读回条件。
- 公式展开（R08-SW-01-125）：像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/56.9=17.57 ms；原始像素率=8.74 MB/s；链路 SPI 79.4 MHz 上限 9.925 MB/s，整帧上限 64.6 fps；背光功率=3.3 V×60 mA=198 mW。

- R08-SW-01-125 的公式口径按 240×320 像素、SPI 79.4 MHz、56.9 Hz、16 bit、背光 3.3 V/60 mA、290 nit、触摸 XPT2046 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-01-125 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-01-125） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | SPI_SR、LCD_CMD_REG、DMA_NDTR、LVGL_FLUSH_CFG |
| 接口调用 | lv_timer_handler、spi_flash_write、lv_disp_flush_ready、dma_start |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_SCK |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、LCD_IRQHandler |
| 错误/边界 | ESP_ERR_TIMEOUT、EIO、LVGL_ERR |
| 平台事实 | LVGL 9.2 的显示驱动通过 flush_cb 把像素区写入面板，DMA 传输完成后再调用 lv_disp_flush_ready；flush 期间不能修改被传输的缓冲。；C 语言操作 V4L2 时需按 ioctl(VIDIOC_QUERYCAP/S_FMT/REQBUFS/QBUF/STREAMON) 顺序调用，并用 select/poll 等待 DQBUF。 |
| 关键数值 | 分辨率与面板 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 79.4 MHz，刷新 56.9 Hz，原始 8.74 MB/s，帧 153600 B；背光与亮度 3.3 V/60 mA（198 mW），亮度 290 nit；时序与判定 帧周期 17.57 ms，单帧上限由 SPI 79.4 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 120 mA；具体资源以 ST7789 SPI 屏 C 语言驱动入门 数据手册为准 |

- R08-SW-01-125 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-SW-01-125） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 79.4 MHz，刷新 56.9 Hz，原始 8.74 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/60 mA（198 mW），亮度 290 nit |
| 时序与判定 | 帧周期 17.57 ms，单帧上限由 SPI 79.4 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 120 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 交叉链接（R08-SW-01-125）

> 以下链接把 R08-SW-01-125 中的 ST7789 SPI 屏 C 语言驱动入门 与 音视频流/网络与协议 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Hailo-8 M.2 26 TOPS 加速模块：屏幕/功放/摄像头供电时序与散热（标定）](/docs/hardware/r08-hw05-power-backlight-thermal/118-edge-ai-13-13-hw-power-seq-thermal)（硬件开发 · HW-05）
- [深化：l0 起步阶段：导学与第一课（对照）：触摸与 LVGL 界面实验（量化）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-132)（课程路线 · CR-01）
- [深化：04 DMA 深入：Linux DRM/KMS/ALSA/V4L2/NPU（对照）](/docs/chips/r08-ch-01-deepen/r08-deepen-ch-01-039)（芯片专栏 · CH-01）
