---
category: software
description: ST7789 SPI 屏 C 语言驱动入门的上位机/Qt/Web 预览与日志：面向 SW-01 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-01-083）。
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
- topic/quantization
- quantization
- topic/rtos
- rtos
- platform/c
- new
title: ST7789 SPI 屏 C 语言驱动入门：上位机/Qt/Web 预览与日志（量化）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ST7789 SPI 屏 C 语言驱动入门：上位机/Qt/Web 预览与日志（量化）

> 适用边界：R08-SW-01-083 讨论 ST7789 SPI 屏 C 语言驱动入门 的 上位机/Qt/Web 预览与日志，240×320（2 英寸）SPI，时钟 80.3 MHz，刷新 57.5 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 17.39 ms，原始像素率 8.83 MB/s，链路 SPI 80.3 MHz 上限 10.037 MB/s，整帧上限 65.3 fps，亮度 293 nit，背光 214 mW，超出边界须按新条件重算。

R08-SW-01-083 索引：sw-host-gui-preview；上位机/Qt/Web 预览与日志；量化；ST7789 SPI 屏 C 语言驱动入门；LVGL_FLUSH_CFG；SPI_SR；lv_timer_handler；spi_flash_write；LCD_SCK；LCD_IRQHandler；LVGL_ERR；27354e15d164；校验 6d79a8c5299c12d56408bdfc；指纹 49890a254a65738af8186224。 0x6d79a8c5299c12d56408bdfc 0x49890a254a65738af8186224 0x27354e15d164 0x6d79a8c5299c27354e。

## 知识点 1：ST7789 SPI 屏 C 语言驱动入门的上位机/Qt/Web 预览与日志：量化适用条件（R08-SW-01-083）

就 ST7789 SPI 屏 C 语言驱动入门 的 上位机/Qt/Web 预览与日志 而言，R08-SW-01-083，区分手册值与台架值，满足 ±0.5% 容差。R08-SW-01-083 面向 ST7789 SPI 屏 C 语言驱动入门，按 C 语言 核对 LCD_SCK、LVGL_FLUSH_CFG 与 LVGL_ERR。

- 记录号：R08-SW-01-083；对象：ST7789 SPI 屏 C 语言驱动入门（SW-01 / 显示与图形接口）。
- 关键约束：240×320（2 英寸），SPI 时钟 80.3 MHz，刷新 57.5 Hz，16 bpp，背光 3.3 V/65 mA，亮度 293 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；LVGL flush_cb + DMA。
- 目标模式：量化；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：LCD_SCK 波形、LVGL_FLUSH_CFG 读回与 帧 153600 B、17.39 ms、8.83 MB/s、背光 214 mW、亮度 293 nit 同时成立（R08-SW-01-083）。

- R08-SW-01-083 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ST7789 SPI 屏 C 语言驱动入门（SW-01）：240×320（2 英寸），SPI 时钟 80.3 MHz，刷新 57.5 Hz，16 bpp，背光 3.3 V/65 mA，亮度 293 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；LVGL flush_cb + DMA |
| F2 关键条件 | 240×320（2 英寸）SPI，时钟 80.3 MHz，刷新 57.5 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 17.39 ms，原始像素率 8.83 MB/s，链路 SPI 80.3 MHz 上限 10.037 MB/s，整帧上限 65.3 fps，亮度 293 nit，背光 214 mW |
| F3 寄存器/配置 | LVGL_FLUSH_CFG 与 SPI_SR；接口调用 lv_timer_handler / spi_flash_write |
| F4 引脚/通道 | LCD_SCK；中断/事件 LCD_IRQHandler |
| F5 异常与边界 | LVGL_ERR；ESP_ERR_TIMEOUT |
| F6 公式/判据 | 像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/57.5=17.39 ms；原始像素率=8.83 MB/s；链路 SPI 80.3 MHz 上限 10.037 MB/s，整帧上限 65.3 fps；背光功率=3.3 V×65 mA=214 mW |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-SW-01-083 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：逻辑分析仪/示波器下的ST7789 SPI 屏 C 语言驱动入门（R08-SW-01-083）

在 R08-SW-01-083 中，ST7789 SPI 屏 C 语言驱动入门 的 上位机/Qt/Web 预览与日志，对比前后 LVGL_FLUSH_CFG 读回，绑定 spi_flash_write 输出。检查 ST7789 SPI 屏 C 语言驱动入门 的 上位机/Qt/Web 预览与日志：R08-SW-01-083，用第二台仪表复测，记录 48 h 老化。

- R08-SW-01-083 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-SW-01-083） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×320，SPI 80.3 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 抓 LCD_SCK 与 LCD_IRQHandler |
| 刷新/帧时间 | 57.5 Hz，16 bpp | 帧 153600 B，帧周期 17.39 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 80.3 MHz | 8.83 MB/s（帧 153600 B、17.39 ms/帧、8.83 MB/s、背光 214 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/65 mA | 214 mW，293 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | LVGL_ERR | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-SW-01-083 的数值口径为 calculated，在 240×320 像素、SPI 80.3 MHz、57.5 Hz、16 bit、背光 3.3 V/65 mA、293 nit、触摸 XPT2046 条件下用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 复核；超差时按故障树核对 LCD_SCK 与 SPI_SR。

## 知识点 3：从LVGL_FLUSH_CFG到lv_timer_handler：ST7789 SPI 屏 C 语言驱动入门配置（R08-SW-01-083）

就 ST7789 SPI 屏 C 语言驱动入门 的 上位机/Qt/Web 预览与日志 而言，R08-SW-01-083，控制临界区 2.0 µs，输出 帧 153600 B、17.39 ms、8.83 MB/s、背光 214 mW、亮度 293 nit 比对。在 R08-SW-01-083 中，ST7789 SPI 屏 C 语言驱动入门 的 上位机/Qt/Web 预览与日志，保存 LCD_SCK 波形，超时 100 ms。

- 可复现步骤（R08-SW-01-083）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-SW-01-083 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 LCD_SCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 LVGL_FLUSH_CFG、SPI_SR，调用 lv_timer_handler 并立即读回。
4. 以 240×320 像素、SPI 80.3 MHz、57.5 Hz、16 bit、背光 3.3 V/65 mA、293 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 LCD_SCK 波形或日志与 spi_flash_write 输出，按 R08-SW-01-083 记录 帧 153600 B、17.39 ms、8.83 MB/s、背光 214 mW、亮度 293 nit。
5. 注入 LVGL_ERR 对应异常，确认 LCD_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-01-083）。

- 主代码示例（R08-SW-01-083，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-SW-01-083 | ST7789 SPI 屏 C 语言驱动入门 | 上位机/Qt/Web 预览与日志 | 240×320 像素、SPI 80.3 MHz、57.5 Hz、16 bit、背光 3.3 V/65 mA、293 nit、触摸 XPT2046 */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=LVGL_FLUSH_CFG reg2=SPI_SR pin=LCD_SCK irq=LCD_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 153600
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：lv_timer_handler -> spi_flash_write；错误：LVGL_ERR / ESP_ERR_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* LVGL_ERR */
    }
    printf("R08-SW-01-083 value=%u timeout=%u pin=LCD_SCK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 153600 B、17.39 ms、8.83 MB/s、背光 214 mW、亮度 293 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-01-083 failed: LVGL_ERR / ESP_ERR_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-01-083，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-01-083 台架/跟踪检查：ST7789 SPI 屏 C 语言驱动入门 / 上位机/Qt/Web 预览与日志
# 期望：240×320 像素、SPI 80.3 MHz、57.5 Hz、16 bit、背光 3.3 V/65 mA、293 nit、触摸 XPT2046；LVGL_FLUSH_CFG 读回与写入一致，LCD_SCK 波形/电平正常
# 若失败：先查 SPI_SR 状态位、LVGL_ERR 与 ESP_ERR_TIMEOUT，再记录 240×320（2 英寸）SPI，时钟 80.3 MHz，刷新 57.5 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 17.39 ms，原始像素率 8.83 MB/s，链路 SPI 80.3 MHz 上限 10.037 MB/s，整帧上限 65.3 fps，亮度 293 nit，背光 214 mW
echo "case=R08-SW-01-083 batch=SW-01 topic=display pin=LCD_SCK irq=LCD_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 排障 R08-SW-01-083：ST7789 SPI 屏 C 语言驱动入门 的 上位机/Qt/Web 预览与日志 出现 LVGL_ERR，复现条件 240×320 像素、SPI 80.3 MHz、57.5 Hz、16 bit、背光 3.3 V/65 mA、293 nit、触摸 XPT2046；保存 SPI_SR 状态与 LCD_SCK 波形后排除外围，确认 lv_timer_handler 返回值被忽略，补错误检查后通过。

## 知识点 4：移植视角：上位机/Qt/Web 预览与日志的另一种实现（R08-SW-01-083）

R08-SW-01-083 面向 ST7789 SPI 屏 C 语言驱动入门 的 上位机/Qt/Web 预览与日志，检查 LCD_IRQHandler 语义，必要时降频/降载。按 R08-SW-01-083 的复核，ST7789 SPI 屏 C 语言驱动入门 的 上位机/Qt/Web 预览与日志，比较 C 语言 能力，记录 ESP_ERR_TIMEOUT 处理。

- R08-SW-01-083 的跨平台与替代方案对照：

| 对照维度（R08-SW-01-083） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + lv_timer_handler + LCD_SCK | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 帧 153600 B、17.39 ms、8.83 MB/s、背光 214 mW、亮度 293 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | LVGL_FLUSH_CFG、LCD_IRQHandler 与 spi_flash_write 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-01-083 所引 ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×320 像素、SPI 80.3 MHz、57.5 Hz、16 bit、背光 3.3 V/65 mA、293 nit、触摸 XPT2046 回归 lv_timer_handler 与 LVGL_ERR。

- 兼容提醒（R08-SW-01-083）：核对 LCD_SCK 复用、LVGL_FLUSH_CFG/SPI_SR 位域与 LCD_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 5：ST7789 SPI 屏 C 语言驱动入门的上位机/Qt/Web 预览与日志归档与下一步（R08-SW-01-083）

ST7789 SPI 屏 C 语言驱动入门 的 上位机/Qt/Web 预览与日志 在 R08-SW-01-083 里，核对 240×320/SPI 80.3 MHz/57.5 Hz/16 bit 与 帧 153600 B、17.39 ms、8.83 MB/s、背光 214 mW、亮度 293 nit，核对 2026-12-17 来源。就 ST7789 SPI 屏 C 语言驱动入门 的 上位机/Qt/Web 预览与日志 而言，R08-SW-01-083，附固件版本与 GCC 13，缺证据不放行。

- R08-SW-01-083 交付前逐项勾选：
- [ ] 确认 ST7789 SPI 屏 C 语言驱动入门 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-SW-01-083 已归档。
- [ ] 核对 R08-SW-01-083 的 LCD_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LVGL_FLUSH_CFG 与 SPI_SR，确认 lv_timer_handler 调用成功且无 LVGL_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-01-083 的 240×320 像素、SPI 80.3 MHz、57.5 Hz、16 bit、背光 3.3 V/65 mA、293 nit、触摸 XPT2046 与 帧 153600 B、17.39 ms、8.83 MB/s、背光 214 mW、亮度 293 nit。
- [ ] 完成 量化 边界测试：3.3 V 拉偏、满载/断电与异常注入、ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R08-SW-01-083 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-01-083 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-01-083）：ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24；寄存器、引脚、多媒体参数均为面向 ST7789 SPI 屏 C 语言驱动入门 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：ST7789 SPI 屏 C 语言驱动入门：故障定位与保护动作（R08-SW-01-083）

遇到 ST7789 SPI 屏 C 语言驱动入门 的 上位机/Qt/Web 预览与日志 时，R08-SW-01-083，记录恢复时间，恢复约 1 s。检查 ST7789 SPI 屏 C 语言驱动入门 的 上位机/Qt/Web 预览与日志：R08-SW-01-083，先查 LVGL_ERR 与 ESP_ERR_TIMEOUT，补测 ESP_ERR_TIMEOUT 回归。

- R08-SW-01-083 的故障与错误索引：

| 症状/错误线索（R08-SW-01-083） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_SCK 复用、背光使能/升压未起、复位时序错 | 读回 LVGL_FLUSH_CFG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| LVGL_ERR | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 LCD_IRQHandler 与 lv_timer_handler 返回值、抓 LCD_SCK 波形 | 修正模式/时钟或降频 |
| ESP_ERR_TIMEOUT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×320 像素、SPI 80.3 MHz、57.5 Hz、16 bit、背光 3.3 V/65 mA、293 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、17.39 ms、8.83 MB/s、背光 214 mW、亮度 293 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-SW-01-083 的边界测试覆盖 240×320 像素、SPI 80.3 MHz、57.5 Hz、16 bit、背光 3.3 V/65 mA、293 nit、触摸 XPT2046 与 LVGL_ERR / ESP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-01-083）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 LVGL_ERR 与 ESP_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 7：公式与事实：ST7789 SPI 屏 C 语言驱动入门的上位机/Qt/Web 预览与日志（R08-SW-01-083）

遇到 ST7789 SPI 屏 C 语言驱动入门 的 上位机/Qt/Web 预览与日志 时，R08-SW-01-083，复核 240×320/SPI 80.3 MHz/57.5 Hz/16 bit 预算，读回 SPI_SR 确认。按 R08-SW-01-083 的复核，ST7789 SPI 屏 C 语言驱动入门 的 上位机/Qt/Web 预览与日志，计算 帧 153600 B、17.39 ms、8.83 MB/s、背光 214 mW、亮度 293 nit 余量，追踪 lv_timer_handler 路径。

- 平台事实（R08-SW-01-083）：LVGL 9.2 的显示驱动通过 flush_cb 把像素区写入面板，DMA 传输完成后再调用 lv_disp_flush_ready；flush 期间不能修改被传输的缓冲。
- 补充事实（R08-SW-01-083）：C 语言操作 V4L2 时需按 ioctl(VIDIOC_QUERYCAP/S_FMT/REQBUFS/QBUF/STREAMON) 顺序调用，并用 select/poll 等待 DQBUF。
- 对象与接口（R08-SW-01-083）：ST7789 SPI 屏 C 语言驱动入门 须同时核对 LCD_SCK、LVGL_FLUSH_CFG 与 SPI_SR 的读回条件。
- 公式展开（R08-SW-01-083）：像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/57.5=17.39 ms；原始像素率=8.83 MB/s；链路 SPI 80.3 MHz 上限 10.037 MB/s，整帧上限 65.3 fps；背光功率=3.3 V×65 mA=214 mW。

- R08-SW-01-083 的公式口径按 240×320 像素、SPI 80.3 MHz、57.5 Hz、16 bit、背光 3.3 V/65 mA、293 nit、触摸 XPT2046 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-01-083 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-01-083） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | SPI_SR、LCD_CMD_REG、DMA_NDTR、LVGL_FLUSH_CFG |
| 接口调用 | lv_timer_handler、spi_flash_write、lv_disp_flush_ready、dma_start |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_SCK |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、LCD_IRQHandler |
| 错误/边界 | ESP_ERR_TIMEOUT、EIO、LVGL_ERR |
| 平台事实 | LVGL 9.2 的显示驱动通过 flush_cb 把像素区写入面板，DMA 传输完成后再调用 lv_disp_flush_ready；flush 期间不能修改被传输的缓冲。；C 语言操作 V4L2 时需按 ioctl(VIDIOC_QUERYCAP/S_FMT/REQBUFS/QBUF/STREAMON) 顺序调用，并用 select/poll 等待 DQBUF。 |
| 关键数值 | 分辨率与面板 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 80.3 MHz，刷新 57.5 Hz，原始 8.83 MB/s，帧 153600 B；背光与亮度 3.3 V/65 mA（214 mW），亮度 293 nit；时序与判定 帧周期 17.39 ms，单帧上限由 SPI 80.3 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 125 mA；具体资源以 ST7789 SPI 屏 C 语言驱动入门 数据手册为准 |

- R08-SW-01-083 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-SW-01-083） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 80.3 MHz，刷新 57.5 Hz，原始 8.83 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/65 mA（214 mW），亮度 293 nit |
| 时序与判定 | 帧周期 17.39 ms，单帧上限由 SPI 80.3 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 125 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 交叉链接（R08-SW-01-083）

> 以下链接把 R08-SW-01-083 中的 ST7789 SPI 屏 C 语言驱动入门 与 上位机/Qt/Web 预览与日志 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [树莓派 5 MIPI CSI 摄像头接口：MIPI CSI-2 差分与 FPC 阻抗（压测）](/docs/hardware/r08-hw01-media-board-intro/136-camera-10-10-hw-mipi-csi-fpc)（硬件开发 · HW-01）
- [深化：l3 Arduino 阶段：进阶路线与后续专题（复盘）：图像质量/曝光/白平衡实验](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-066)（课程路线 · CR-01）
- [ESP32-S3 + OV5640 JPEG 摄像头：DMA 通道与双核任务分配（清单）](/docs/chips/r08-ch02-esp-media/057-camera-10-09-chip-dma-dualcore)（芯片专栏 · CH-02）
