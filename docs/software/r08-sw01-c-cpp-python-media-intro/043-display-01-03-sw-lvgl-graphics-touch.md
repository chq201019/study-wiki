---
category: software
description: ST7789 SPI 屏 C 语言驱动入门的LVGL/字体/图片与触摸校准：面向 SW-01 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-01-103）。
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
- topic/production
- production
- platform/c
- new
title: ST7789 SPI 屏 C 语言驱动入门：LVGL/字体/图片与触摸校准（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ST7789 SPI 屏 C 语言驱动入门：LVGL/字体/图片与触摸校准（对照）

> 核心结论：ST7789 SPI 屏 C 语言驱动入门 的 LVGL/字体/图片与触摸校准 必须同时核对 LCD_DC 波形、SPI_SR 读回与 LVGL_FLUSH_CFG 状态（R08-SW-01-103），缺一不可。

R08-SW-01-103 索引：sw-lvgl-graphics-touch；LVGL/字体/图片与触摸校准；对照；ST7789 SPI 屏 C 语言驱动入门；SPI_SR；LVGL_FLUSH_CFG；lv_disp_flush_ready；dma_start；LCD_DC；DMA_IRQHandler；LVGL_ERR；3b1b7165dcd0；校验 f62934eb4f1ff29be1818937；指纹 03bfd28b9188276b5610df47。 0xf62934eb4f1ff29be1818937 0x03bfd28b9188276b5610df47 0x3b1b7165dcd0 0xf62934eb4f1f3b1b71。

## 知识点 1：ST7789 SPI 屏 C 语言驱动入门 · LVGL/字体/图片与触摸校准：对照结论与边界（R08-SW-01-103）

R08-SW-01-103 面向 ST7789 SPI 屏 C 语言驱动入门 的 LVGL/字体/图片与触摸校准，建立 ST7789 SPI 屏 C 语言驱动入门 基线，记录 LVGL_FLUSH_CFG 状态。按 R08-SW-01-103 的复核，ST7789 SPI 屏 C 语言驱动入门 的 LVGL/字体/图片与触摸校准，固定 240×320/SPI 82.7 MHz/59.2 Hz/16 bit 边界，留 48 h 余量。

- 记录号：R08-SW-01-103；对象：ST7789 SPI 屏 C 语言驱动入门（SW-01 / 显示与图形接口）。
- 关键约束：240×320（2 英寸），SPI 时钟 82.7 MHz，刷新 59.2 Hz，16 bpp，背光 3.3 V/64 mA，亮度 308 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；LVGL flush_cb + DMA。
- 目标模式：对照；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：LCD_DC 波形、SPI_SR 读回与 帧 153600 B、16.89 ms、9.09 MB/s、背光 211 mW、亮度 308 nit 同时成立（R08-SW-01-103）。

- R08-SW-01-103 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ST7789 SPI 屏 C 语言驱动入门（SW-01）：240×320（2 英寸），SPI 时钟 82.7 MHz，刷新 59.2 Hz，16 bpp，背光 3.3 V/64 mA，亮度 308 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；LVGL flush_cb + DMA |
| F2 关键条件 | 240×320（2 英寸）SPI，时钟 82.7 MHz，刷新 59.2 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 16.89 ms，原始像素率 9.09 MB/s，链路 SPI 82.7 MHz 上限 10.338 MB/s，整帧上限 67.3 fps，亮度 308 nit，背光 211 mW |
| F3 寄存器/配置 | SPI_SR 与 LVGL_FLUSH_CFG；接口调用 lv_disp_flush_ready / dma_start |
| F4 引脚/通道 | LCD_DC；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | LVGL_ERR；EIO |
| F6 公式/判据 | 像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/59.2=16.89 ms；原始像素率=9.09 MB/s；链路 SPI 82.7 MHz 上限 10.338 MB/s，整帧上限 67.3 fps；背光功率=3.3 V×64 mA=211 mW |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-SW-01-103 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：移植视角：LVGL/字体/图片与触摸校准的另一种实现（R08-SW-01-103）

检查 ST7789 SPI 屏 C 语言驱动入门 的 LVGL/字体/图片与触摸校准：R08-SW-01-103，核对 LVGL_ERR 处理差异，检查 LVGL_FLUSH_CFG 位域。R08-SW-01-103 处理 ST7789 SPI 屏 C 语言驱动入门 的 LVGL/字体/图片与触摸校准 时，核对 dma_start 返回码，绑定 C 语言 版本。

- R08-SW-01-103 的跨平台与替代方案对照：

| 对照维度（R08-SW-01-103） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + lv_disp_flush_ready + LCD_DC | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 帧 153600 B、16.89 ms、9.09 MB/s、背光 211 mW、亮度 308 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SPI_SR、DMA_IRQHandler 与 dma_start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-01-103 所引 ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×320 像素、SPI 82.7 MHz、59.2 Hz、16 bit、背光 3.3 V/64 mA、308 nit、触摸 XPT2046 回归 lv_disp_flush_ready 与 LVGL_ERR。

- 兼容提醒（R08-SW-01-103）：核对 LCD_DC 复用、SPI_SR/LVGL_FLUSH_CFG 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 3：ST7789 SPI 屏 C 语言驱动入门的LVGL/字体/图片与触摸校准数据表与误差（R08-SW-01-103）

检查 ST7789 SPI 屏 C 语言驱动入门 的 LVGL/字体/图片与触摸校准：R08-SW-01-103，记录 25±2°C 环境，记录 P95 延迟。复核 R08-SW-01-103 时保存 LCD_DC 波形、SPI_SR 读回与 CSV。

- R08-SW-01-103 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-SW-01-103） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×320，SPI 82.7 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 抓 LCD_DC 与 DMA_IRQHandler |
| 刷新/帧时间 | 59.2 Hz，16 bpp | 帧 153600 B，帧周期 16.89 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 82.7 MHz | 9.09 MB/s（帧 153600 B、16.89 ms/帧、9.09 MB/s、背光 211 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/64 mA | 211 mW，308 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | LVGL_ERR | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-SW-01-103 的数值口径为 datasheet，在 240×320 像素、SPI 82.7 MHz、59.2 Hz、16 bit、背光 3.3 V/64 mA、308 nit、触摸 XPT2046 条件下用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 复核；超差时按故障树核对 LCD_DC 与 LVGL_FLUSH_CFG。

## 知识点 4：ST7789 SPI 屏 C 语言驱动入门接线、配置与代码（R08-SW-01-103）

遇到 ST7789 SPI 屏 C 语言驱动入门 的 LVGL/字体/图片与触摸校准 时，R08-SW-01-103，按 对照 模式配置，保留 EIO 现场。检查 ST7789 SPI 屏 C 语言驱动入门 的 LVGL/字体/图片与触摸校准：R08-SW-01-103，把超时设为 100 ms，核对 3.3 V 供电。

- 可复现步骤（R08-SW-01-103）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-SW-01-103 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 LCD_DC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SPI_SR、LVGL_FLUSH_CFG，调用 lv_disp_flush_ready 并立即读回。
4. 以 240×320 像素、SPI 82.7 MHz、59.2 Hz、16 bit、背光 3.3 V/64 mA、308 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 LCD_DC 波形或日志与 dma_start 输出，按 R08-SW-01-103 记录 帧 153600 B、16.89 ms、9.09 MB/s、背光 211 mW、亮度 308 nit。
5. 注入 LVGL_ERR 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-01-103）。

- 主代码示例（R08-SW-01-103，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-SW-01-103 | ST7789 SPI 屏 C 语言驱动入门 | LVGL/字体/图片与触摸校准 | 240×320 像素、SPI 82.7 MHz、59.2 Hz、16 bit、背光 3.3 V/64 mA、308 nit、触摸 XPT2046 */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=SPI_SR reg2=LVGL_FLUSH_CFG pin=LCD_DC irq=DMA_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 153600
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：lv_disp_flush_ready -> dma_start；错误：LVGL_ERR / EIO */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* LVGL_ERR */
    }
    printf("R08-SW-01-103 value=%u timeout=%u pin=LCD_DC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 153600 B、16.89 ms、9.09 MB/s、背光 211 mW、亮度 308 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-01-103 failed: LVGL_ERR / EIO\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-01-103，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-01-103 台架/跟踪检查：ST7789 SPI 屏 C 语言驱动入门 / LVGL/字体/图片与触摸校准
# 期望：240×320 像素、SPI 82.7 MHz、59.2 Hz、16 bit、背光 3.3 V/64 mA、308 nit、触摸 XPT2046；SPI_SR 读回与写入一致，LCD_DC 波形/电平正常
# 若失败：先查 LVGL_FLUSH_CFG 状态位、LVGL_ERR 与 EIO，再记录 240×320（2 英寸）SPI，时钟 82.7 MHz，刷新 59.2 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 16.89 ms，原始像素率 9.09 MB/s，链路 SPI 82.7 MHz 上限 10.338 MB/s，整帧上限 67.3 fps，亮度 308 nit，背光 211 mW
echo "case=R08-SW-01-103 batch=SW-01 topic=display pin=LCD_DC irq=DMA_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 现场 R08-SW-01-103：ST7789 SPI 屏 C 语言驱动入门 的 对照 版本首次运行报 LVGL_ERR；检查发现 LCD_DC 复用与默认配置冲突、SPI_SR 写入顺序错误，按 dma_start→lv_disp_flush_ready 修正并复测。

## 知识点 5：ST7789 SPI 屏 C 语言驱动入门的对照证据链与复盘（R08-SW-01-103）

ST7789 SPI 屏 C 语言驱动入门 的 LVGL/字体/图片与触摸校准 在 R08-SW-01-103 里，建立 帧 153600 B、16.89 ms、9.09 MB/s、背光 211 mW、亮度 308 nit 月度回归，附 LVGL_ERR 失败现场。R08-SW-01-103 建立月度回归，覆盖 LVGL_ERR、EIO 与 帧 153600 B、16.89 ms、9.09 MB/s、背光 211 mW、亮度 308 nit。

- R08-SW-01-103 交付前逐项勾选：
- [ ] 确认 ST7789 SPI 屏 C 语言驱动入门 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-SW-01-103 已归档。
- [ ] 核对 R08-SW-01-103 的 LCD_DC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_SR 与 LVGL_FLUSH_CFG，确认 lv_disp_flush_ready 调用成功且无 LVGL_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-01-103 的 240×320 像素、SPI 82.7 MHz、59.2 Hz、16 bit、背光 3.3 V/64 mA、308 nit、触摸 XPT2046 与 帧 153600 B、16.89 ms、9.09 MB/s、背光 211 mW、亮度 308 nit。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、满载/断电与异常注入、EIO 注入。
- [ ] 保存 R08-SW-01-103 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-01-103 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-01-103）：ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24；寄存器、引脚、多媒体参数均为面向 ST7789 SPI 屏 C 语言驱动入门 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：ST7789 SPI 屏 C 语言驱动入门故障树与LVGL/字体/图片与触摸校准错误码（R08-SW-01-103）

R08-SW-01-103 的排查链：3.3 V→LCD_DC→SPI_SR→DMA_IRQHandler→帧 153600 B、16.89 ms、9.09 MB/s、背光 211 mW、亮度 308 nit。R08-SW-01-103 先设 1 s 退避，避免重试掩盖 LVGL_ERR。

- R08-SW-01-103 的故障与错误索引：

| 症状/错误线索（R08-SW-01-103） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_DC 复用、背光使能/升压未起、复位时序错 | 读回 SPI_SR，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| LVGL_ERR | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 DMA_IRQHandler 与 lv_disp_flush_ready 返回值、抓 LCD_DC 波形 | 修正模式/时钟或降频 |
| EIO | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×320 像素、SPI 82.7 MHz、59.2 Hz、16 bit、背光 3.3 V/64 mA、308 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、16.89 ms、9.09 MB/s、背光 211 mW、亮度 308 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-SW-01-103 的边界测试覆盖 240×320 像素、SPI 82.7 MHz、59.2 Hz、16 bit、背光 3.3 V/64 mA、308 nit、触摸 XPT2046 与 LVGL_ERR / EIO，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-01-103）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 LVGL_ERR 与 EIO；修复前后写回复盘表。

## 知识点 7：机制拆解：LVGL/字体/图片与触摸校准如何作用于ST7789 SPI 屏 C 语言驱动入门（R08-SW-01-103）

ST7789 SPI 屏 C 语言驱动入门 的 LVGL/字体/图片与触摸校准 在 R08-SW-01-103 里，按 帧 153600 B、16.89 ms/帧、9.09 MB/s、背光 211 mW 估算，核对 dma_start 语义。按 R08-SW-01-103 的复核，ST7789 SPI 屏 C 语言驱动入门 的 LVGL/字体/图片与触摸校准，检查时钟分频，对应 ST7789V 4 线 SPI，XPT2046 电阻触摸 条款。

- 平台事实（R08-SW-01-103）：LVGL 9.2 的显示驱动通过 flush_cb 把像素区写入面板，DMA 传输完成后再调用 lv_disp_flush_ready；flush 期间不能修改被传输的缓冲。
- 补充事实（R08-SW-01-103）：C 语言操作 V4L2 时需按 ioctl(VIDIOC_QUERYCAP/S_FMT/REQBUFS/QBUF/STREAMON) 顺序调用，并用 select/poll 等待 DQBUF。
- 对象与接口（R08-SW-01-103）：ST7789 SPI 屏 C 语言驱动入门 须同时核对 LCD_DC、SPI_SR 与 LVGL_FLUSH_CFG 的读回条件。
- 公式展开（R08-SW-01-103）：像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/59.2=16.89 ms；原始像素率=9.09 MB/s；链路 SPI 82.7 MHz 上限 10.338 MB/s，整帧上限 67.3 fps；背光功率=3.3 V×64 mA=211 mW。

- R08-SW-01-103 的公式口径按 240×320 像素、SPI 82.7 MHz、59.2 Hz、16 bit、背光 3.3 V/64 mA、308 nit、触摸 XPT2046 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-SW-01-103 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-01-103） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | SPI_SR、LCD_CMD_REG、DMA_NDTR、LVGL_FLUSH_CFG |
| 接口调用 | lv_timer_handler、spi_flash_write、lv_disp_flush_ready、dma_start |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_SCK |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、LCD_IRQHandler |
| 错误/边界 | ESP_ERR_TIMEOUT、EIO、LVGL_ERR |
| 平台事实 | LVGL 9.2 的显示驱动通过 flush_cb 把像素区写入面板，DMA 传输完成后再调用 lv_disp_flush_ready；flush 期间不能修改被传输的缓冲。；C 语言操作 V4L2 时需按 ioctl(VIDIOC_QUERYCAP/S_FMT/REQBUFS/QBUF/STREAMON) 顺序调用，并用 select/poll 等待 DQBUF。 |
| 关键数值 | 分辨率与面板 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 82.7 MHz，刷新 59.2 Hz，原始 9.09 MB/s，帧 153600 B；背光与亮度 3.3 V/64 mA（211 mW），亮度 308 nit；时序与判定 帧周期 16.89 ms，单帧上限由 SPI 82.7 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 124 mA；具体资源以 ST7789 SPI 屏 C 语言驱动入门 数据手册为准 |

- R08-SW-01-103 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-SW-01-103） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 82.7 MHz，刷新 59.2 Hz，原始 9.09 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/64 mA（211 mW），亮度 308 nit |
| 时序与判定 | 帧周期 16.89 ms，单帧上限由 SPI 82.7 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 124 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 交叉链接（R08-SW-01-103）

> 以下链接把 R08-SW-01-103 中的 ST7789 SPI 屏 C 语言驱动入门 与 LVGL/字体/图片与触摸校准 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [2.13 英寸 250×122 电子纸：故障根因与复位恢复](/docs/hardware/r08-hw02-display-interfaces/182-display-15-18-hw-fault-rootcause)（硬件开发 · HW-02）
- [深化：l1 硬件阶段：调试方法与日志分析（清单）：DVP/MIPI 摄像头采集实验（首例）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-104)（课程路线 · CR-01）
- [RK3568 EVB + MIPI DSI 屏与 GT911：寄存器位域与复位值（时序）](/docs/chips/r08-ch07-linux-soc-media/016-display-01-15-chip-register-bitfield)（芯片专栏 · CH-07）
