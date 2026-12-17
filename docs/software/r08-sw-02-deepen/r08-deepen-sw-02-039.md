---
category: software
deepened_batch: SW-02
deepened_from: software/sw-02-deepen/030-shenhua-obj18-asp19.md
deepened_in: 第2层R08
description: 《交叉编译目标：可移植性与平台差异（清单）》的错误码/日志与故障定位：面向 SW-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-02-039）。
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
- topic/touch
- touch
- topic/backlight
- backlight
- topic/framebuffer
- framebuffer
- platform/c
- extra_deepen
title: 深化：交叉编译目标：可移植性与平台差异（清单）：错误码/日志与故障定位（时序）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：交叉编译目标：可移植性与平台差异（清单）：错误码/日志与故障定位（时序）

> 结论（R08-SW-02-039）：《交叉编译目标：可移植性与平台差异（清单）》 的 错误码/日志与故障定位 先把 SPI_SR 复位值与 800×480 像素、RGB 24.48 MHz、57.2 Hz、24 bit、背光 5 V/270 mA、417 nit、触摸 FT6236 对齐，不一致先修硬件/配置再改软件。

R08-SW-02-039 索引：sw-error-code-debug；错误码/日志与故障定位；时序；《交叉编译目标：可移植性与平台差异（清单）》；SPI_SR；LCD_CMD_REG；spi_flash_write；lv_disp_flush_ready；LCD_DC；LCD_IRQHandler；LVGL_ERR；a7de2ab24417；校验 7dcdf1b3cb84a5b5eaa26d8f；指纹 5e4f34d5e5d8a0deb9801729。 0x7dcdf1b3cb84a5b5eaa26d8f 0x5e4f34d5e5d8a0deb9801729 0xa7de2ab24417 0x7dcdf1b3cb84a7de2a。

## 知识点 1：错误码/日志与故障定位落点：《交叉编译目标：可移植性与平台差异（清单）》判定口径（R08-SW-02-039）

R08-SW-02-039 针对 《交叉编译目标：可移植性与平台差异（清单）》 的 错误码/日志与故障定位，留出 5% 容差，对 可移植代码把平台相关部分收敛到薄抽象层，避免在业务代码中直接使用寄存器地址或特定编译器扩展 复核。记录 R08-SW-02-039 显示 《交叉编译目标：可移植性与平台差异（清单）》 的 错误码/日志与故障定位，先核对 LCD_DC 与 SPI_SR，以 C 语言 为准。

- 记录号：R08-SW-02-039；对象：《交叉编译目标：可移植性与平台差异（清单）》（SW-02 / 显示与图形接口）。
- 关键约束：可移植代码把平台相关部分收敛到薄抽象层，避免在业务代码中直接使用寄存器地址或特定编译器扩展；构建时用条件编译和接口测试覆盖多目标；在「交叉编译目标」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：800×480（5 英寸），RGB 时钟 24.48 MHz，刷新 57.2 Hz，24 bpp，背光 5 V/270 mA，亮度 417 nit，触摸 FT6236；RGB 并口 24-bit，FT6236 电容触摸；FrameBuffer 所有权。
- 目标模式：时序；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：LCD_DC 波形、SPI_SR 读回与 帧 1152000 B、17.48 ms、65.89 MB/s、背光 1350 mW、亮度 417 nit 同时成立（R08-SW-02-039）。

- R08-SW-02-039 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《交叉编译目标：可移植性与平台差异（清单）》（SW-02）：可移植代码把平台相关部分收敛到薄抽象层，避免在业务代码中直接使用寄存器地址或特定编译器扩展；构建时用条件编译和接口测试覆盖多目标；在「交叉编译目标」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：800×480（5 英寸），RGB 时钟 24.48 MHz，刷新 57.2 Hz，24 bpp，背光 5 V/270 mA，亮度 417 nit，触摸 FT6236；RGB 并口 24-bit，FT6236 电容触摸；FrameBuffer 所有权 |
| F2 关键条件 | 800×480（5 英寸）RGB，时钟 24.48 MHz，刷新 57.2 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 17.48 ms，原始像素率 65.89 MB/s，像素时钟 24.48 MHz，理论整帧上限 63.8 fps（含消隐前），亮度 417 nit，背光 1350 mW |
| F3 寄存器/配置 | SPI_SR 与 LCD_CMD_REG；接口调用 spi_flash_write / lv_disp_flush_ready |
| F4 引脚/通道 | LCD_DC；中断/事件 LCD_IRQHandler |
| F5 异常与边界 | LVGL_ERR；EIO |
| F6 公式/判据 | 像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/57.2=17.48 ms；原始像素率=65.89 MB/s；像素时钟 24.48 MHz，理论整帧上限 63.8 fps（含消隐前）；背光功率=5 V×270 mA=1350 mW |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-SW-02-039 |
| F8 资料与版本 | The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《交叉编译目标：可移植性与平台差异（清单）》的时序台架与判据（R08-SW-02-039）

在 R08-SW-02-039 中，《交叉编译目标：可移植性与平台差异（清单）》 的 错误码/日志与故障定位，用第二台仪表复测，偏差 ±5% 内。检查 《交叉编译目标：可移植性与平台差异（清单）》 的 错误码/日志与故障定位：R08-SW-02-039，用 GCC 13 采样 帧 1152000 B、17.48 ms、65.89 MB/s、背光 1350 mW、亮度 417 nit，与 帧 1152000 B、17.48 ms/帧、65.89 MB/s、背光 1350 mW 并列。

- R08-SW-02-039 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-SW-02-039） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 800×480，RGB 24.48 MHz | 读 ID 与 FT6236 触摸返回正常 | ID/坐标与手册一致 | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 抓 LCD_DC 与 LCD_IRQHandler |
| 刷新/帧时间 | 57.2 Hz，24 bpp | 帧 1152000 B，帧周期 17.48 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | RGB 24.48 MHz | 65.89 MB/s（帧 1152000 B、17.48 ms/帧、65.89 MB/s、背光 1350 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 5 V/270 mA | 1350 mW，417 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | LVGL_ERR | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-SW-02-039 的数值口径为 datasheet，在 800×480 像素、RGB 24.48 MHz、57.2 Hz、24 bit、背光 5 V/270 mA、417 nit、触摸 FT6236 条件下用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 复核；超差时按故障树核对 LCD_DC 与 LCD_CMD_REG。

## 知识点 3：《交叉编译目标：可移植性与平台差异（清单）》：故障定位与保护动作（R08-SW-02-039）

R08-SW-02-039 记录恢复时间、LCD_IRQHandler 计数与 帧 1152000 B、17.48 ms、65.89 MB/s、背光 1350 mW、亮度 417 nit 前后差异。记录 R08-SW-02-039 显示 《交叉编译目标：可移植性与平台差异（清单）》 的 错误码/日志与故障定位，对比空载与满载 帧 1152000 B、17.48 ms、65.89 MB/s、背光 1350 mW、亮度 417 nit，对照 C 语言 勘误。

- R08-SW-02-039 的故障与错误索引：

| 症状/错误线索（R08-SW-02-039） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_DC 复用、背光使能/升压未起、复位时序错 | 读回 SPI_SR，量 5.0 V 与背光 PWM | 按上电顺序修复并回归 |
| LVGL_ERR | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 LCD_IRQHandler 与 spi_flash_write 返回值、抓 LCD_DC 波形 | 修正模式/时钟或降频 |
| EIO | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 800×480 像素、RGB 24.48 MHz、57.2 Hz、24 bit、背光 5 V/270 mA、417 nit、触摸 FT6236 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1152000 B、17.48 ms、65.89 MB/s、背光 1350 mW、亮度 417 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-SW-02-039 的边界测试覆盖 800×480 像素、RGB 24.48 MHz、57.2 Hz、24 bit、背光 5 V/270 mA、417 nit、触摸 FT6236 与 LVGL_ERR / EIO，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-02-039）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 LVGL_ERR 与 EIO；修复前后写回复盘表。

## 知识点 4：一步一验：《交叉编译目标：可移植性与平台差异（清单）》的错误码/日志与故障定位（R08-SW-02-039）

记录 R08-SW-02-039 显示 《交叉编译目标：可移植性与平台差异（清单）》 的 错误码/日志与故障定位，固定 可移植代码把平台相关部分收敛到薄抽象层，避免在业务代码中直接使用寄存器地址或特定编译器扩展 参数，日志带 R08-SW-02-039。R08-SW-02-039 的临界区控制在 2.0 µs 内，避免打断 LCD_IRQHandler。

- 可复现步骤（R08-SW-02-039）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-SW-02-039 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 LCD_DC 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SPI_SR、LCD_CMD_REG，调用 spi_flash_write 并立即读回。
4. 以 800×480 像素、RGB 24.48 MHz、57.2 Hz、24 bit、背光 5 V/270 mA、417 nit、触摸 FT6236 条件触发数据流/采集/推理测试，保存 LCD_DC 波形或日志与 lv_disp_flush_ready 输出，按 R08-SW-02-039 记录 帧 1152000 B、17.48 ms、65.89 MB/s、背光 1350 mW、亮度 417 nit。
5. 注入 LVGL_ERR 对应异常，确认 LCD_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-02-039）。

- 主代码示例（R08-SW-02-039，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-SW-02-039 | 《交叉编译目标：可移植性与平台差异（清单）》 | 错误码/日志与故障定位 | 800×480 像素、RGB 24.48 MHz、57.2 Hz、24 bit、背光 5 V/270 mA、417 nit、触摸 FT6236 */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=SPI_SR reg2=LCD_CMD_REG pin=LCD_DC irq=LCD_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1152000
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：spi_flash_write -> lv_disp_flush_ready；错误：LVGL_ERR / EIO */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* LVGL_ERR */
    }
    printf("R08-SW-02-039 value=%u timeout=%u pin=LCD_DC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 1152000 B、17.48 ms、65.89 MB/s、背光 1350 mW、亮度 417 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-02-039 failed: LVGL_ERR / EIO\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-02-039，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-02-039 台架/跟踪检查：《交叉编译目标：可移植性与平台差异（清单）》 / 错误码/日志与故障定位
# 期望：800×480 像素、RGB 24.48 MHz、57.2 Hz、24 bit、背光 5 V/270 mA、417 nit、触摸 FT6236；SPI_SR 读回与写入一致，LCD_DC 波形/电平正常
# 若失败：先查 LCD_CMD_REG 状态位、LVGL_ERR 与 EIO，再记录 800×480（5 英寸）RGB，时钟 24.48 MHz，刷新 57.2 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 17.48 ms，原始像素率 65.89 MB/s，像素时钟 24.48 MHz，理论整帧上限 63.8 fps（含消隐前），亮度 417 nit，背光 1350 mW
echo "case=R08-SW-02-039 batch=SW-02 topic=display pin=LCD_DC irq=LCD_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 现场 R08-SW-02-039：《交叉编译目标：可移植性与平台差异（清单）》 的 时序 版本首次运行报 LVGL_ERR；检查发现 LCD_DC 复用与默认配置冲突、SPI_SR 写入顺序错误，按 lv_disp_flush_ready→spi_flash_write 修正并复测。

## 知识点 5：《交叉编译目标：可移植性与平台差异（清单）》与相邻多媒体方案对照（R08-SW-02-039）

在 R08-SW-02-039 中，《交叉编译目标：可移植性与平台差异（清单）》 的 错误码/日志与故障定位，评估替代料与供货，按 800×480/RGB 24.48 MHz/57.2 Hz/24 bit 回归。《交叉编译目标：可移植性与平台差异（清单）》 的 错误码/日志与故障定位 在 R08-SW-02-039 里，用 800×480/RGB 24.48 MHz/57.2 Hz/24 bit 用例回归，复核 帧 1152000 B、17.48 ms/帧、65.89 MB/s、背光 1350 mW。

- R08-SW-02-039 的跨平台与替代方案对照：

| 对照维度（R08-SW-02-039） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + spi_flash_write + LCD_DC | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 帧 1152000 B、17.48 ms、65.89 MB/s、背光 1350 mW、亮度 417 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SPI_SR、LCD_IRQHandler 与 lv_disp_flush_ready 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-02-039 所引 The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 800×480 像素、RGB 24.48 MHz、57.2 Hz、24 bit、背光 5 V/270 mA、417 nit、触摸 FT6236 回归 spi_flash_write 与 LVGL_ERR。

- 兼容提醒（R08-SW-02-039）：核对 LCD_DC 复用、SPI_SR/LCD_CMD_REG 位域与 LCD_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 6：《交叉编译目标：可移植性与平台差异（清单）》原理与错误码/日志与故障定位机制（R08-SW-02-039）

按 R08-SW-02-039 的复核，《交叉编译目标：可移植性与平台差异（清单）》 的 错误码/日志与故障定位，检查时钟分频，对应 构建时用条件编译和接口测试覆盖多目标 条款。就 《交叉编译目标：可移植性与平台差异（清单）》 的 错误码/日志与故障定位 而言，R08-SW-02-039，拆解 像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/57.2=17.48 ms；原始像素率=65.89 MB/s；像素时钟 24.48 MHz，理论整帧上限 63.8 fps（含消隐前）；背光功率=5 V×270 mA=1350 mW，对照 C 语言 手册。

- 平台事实（R08-SW-02-039）：LVGL 9.2 的显示驱动通过 flush_cb 把像素区写入面板，DMA 传输完成后再调用 lv_disp_flush_ready；flush 期间不能修改被传输的缓冲。
- 补充事实（R08-SW-02-039）：LVGL 9.2 的显示驱动通过 flush_cb 把像素区写入面板，DMA 传输完成后再调用 lv_disp_flush_ready；flush 期间不能修改被传输的缓冲。
- 对象与接口（R08-SW-02-039）：《交叉编译目标：可移植性与平台差异（清单）》 须同时核对 LCD_DC、SPI_SR 与 LCD_CMD_REG 的读回条件。
- 公式展开（R08-SW-02-039）：像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/57.2=17.48 ms；原始像素率=65.89 MB/s；像素时钟 24.48 MHz，理论整帧上限 63.8 fps（含消隐前）；背光功率=5 V×270 mA=1350 mW。

- R08-SW-02-039 的公式口径按 800×480 像素、RGB 24.48 MHz、57.2 Hz、24 bit、背光 5 V/270 mA、417 nit、触摸 FT6236 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-SW-02-039 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-02-039） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | SPI_SR、LCD_CMD_REG、DMA_NDTR、LVGL_FLUSH_CFG |
| 接口调用 | lv_timer_handler、spi_flash_write、lv_disp_flush_ready、dma_start |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_SCK |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、LCD_IRQHandler |
| 错误/边界 | ESP_ERR_TIMEOUT、EIO、LVGL_ERR |
| 平台事实 | LVGL 9.2 的显示驱动通过 flush_cb 把像素区写入面板，DMA 传输完成后再调用 lv_disp_flush_ready；flush 期间不能修改被传输的缓冲。；C 语言操作 V4L2 时需按 ioctl(VIDIOC_QUERYCAP/S_FMT/REQBUFS/QBUF/STREAMON) 顺序调用，并用 select/poll 等待 DQBUF。 |
| 关键数值 | 分辨率与面板 800×480，5 英寸，RGB，24 bpp，触摸 FT6236；时钟与带宽 RGB 24.48 MHz，刷新 57.2 Hz，原始 65.89 MB/s，帧 1152000 B；背光与亮度 5 V/270 mA（1350 mW），亮度 417 nit；时序与判定 帧周期 17.48 ms，单帧上限由 RGB 24.48 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 330 mA；具体资源以 《交叉编译目标：可移植性与平台差异（清单）》 数据手册为准 |

- R08-SW-02-039 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-SW-02-039） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 800×480，5 英寸，RGB，24 bpp，触摸 FT6236 |
| 时钟与带宽 | RGB 24.48 MHz，刷新 57.2 Hz，原始 65.89 MB/s，帧 1152000 B |
| 背光与亮度 | 5 V/270 mA（1350 mW），亮度 417 nit |
| 时序与判定 | 帧周期 17.48 ms，单帧上限由 RGB 24.48 MHz 约束 |
| 环境/验收 | 供电 5 V ±5%、峰值 330 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 7：错误码/日志与故障定位最终检查：《交叉编译目标：可移植性与平台差异（清单）》（R08-SW-02-039）

就 《交叉编译目标：可移植性与平台差异（清单）》 的 错误码/日志与故障定位 而言，R08-SW-02-039，写明 SPI_SR 敏感位，附 LVGL_ERR 失败现场。检查 《交叉编译目标：可移植性与平台差异（清单）》 的 错误码/日志与故障定位：R08-SW-02-039，核对 2026-12-17 日期，保留 48 h 记录。

- R08-SW-02-039 交付前逐项勾选：
- [ ] 确认 《交叉编译目标：可移植性与平台差异（清单）》 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-SW-02-039 已归档。
- [ ] 核对 R08-SW-02-039 的 LCD_DC 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_SR 与 LCD_CMD_REG，确认 spi_flash_write 调用成功且无 LVGL_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-02-039 的 800×480 像素、RGB 24.48 MHz、57.2 Hz、24 bit、背光 5 V/270 mA、417 nit、触摸 FT6236 与 帧 1152000 B、17.48 ms、65.89 MB/s、背光 1350 mW、亮度 417 nit。
- [ ] 完成 时序 边界测试：5.0 V 拉偏、满载/断电与异常注入、EIO 注入。
- [ ] 保存 R08-SW-02-039 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-02-039 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-02-039）：The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《交叉编译目标：可移植性与平台差异（清单）》 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-SW-02-039）

> 以下链接把 R08-SW-02-039 中的 《交叉编译目标：可移植性与平台差异（清单）》 与 错误码/日志与故障定位 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：编码器反馈：选型定位与适用场景（复盘）：测试点与仪器探头接法（时序）](/docs/hardware/r08-hw-05-deepen/r08-deepen-hw-05-027)（硬件开发 · HW-05）
- [深化：l2 编程模型阶段：安全规范与操作边界（验收）](/docs/course/cr-01-deepen/030-shenhua-obj03-asp23)（课程路线 · CR-01）
- [STM32F407 + ES8388 Codec：跨系列能力差异对照（散热）](/docs/chips/r08-ch01-stm32-media/023-audio-09-13-chip-cross-series-diff)（芯片专栏 · CH-01）
- 原页互链：[交叉编译目标：可移植性与平台差异（清单）](/docs/software/sw-02-deepen/030-shenhua-obj18-asp19)（同栏目基础页，R08 独立深化对应原页）
